"""Drug Alternatives Finder: find cheaper drugs with the same active ingredient."""

import json
from dataclasses import dataclass
from pathlib import Path

LEARNED_FILE = Path(__file__).with_name("learned.json")


@dataclass
class Drug:
    name: str
    ingredient: str
    price: int


# Sample data
DRUGS = [
    Drug("panadol", "paracetamol", 30),
    Drug("adol", "paracetamol", 20),
    Drug("cetal", "paracetamol", 25),
    Drug("brufen", "ibuprofen", 35),
    Drug("cataflam", "diclofenac", 40),
]


def binary_search(drugs, name):
    """Return the drug with this name, or None. The list must be sorted by name."""
    low, high = 0, len(drugs) - 1
    while low <= high:
        mid = (low + high) // 2
        if drugs[mid].name == name:
            return drugs[mid]
        if drugs[mid].name < name:
            low = mid + 1
        else:
            high = mid - 1
    return None


def edit_distance(a, b):
    """Return the minimum number of edits needed to turn word a into word b."""
    rows, cols = len(a) + 1, len(b) + 1
    d = [[0] * cols for _ in range(rows)]
    for i in range(rows):
        d[i][0] = i
    for j in range(cols):
        d[0][j] = j
    for i in range(1, rows):
        for j in range(1, cols):
            d[i][j] = min(
                d[i - 1][j] + 1,  # delete
                d[i][j - 1] + 1,  # insert
                d[i - 1][j - 1] + (a[i - 1] != b[j - 1]),  # replace
            )
    return d[-1][-1]


def closest_drug(drugs, name):
    """Return the drug with the closest name, or None if nothing is close enough."""
    best = min(drugs, key=lambda drug: edit_distance(name, drug.name))
    max_edits = max(2, len(name) // 3)
    return best if edit_distance(name, best.name) <= max_edits else None


def find_alternatives(drugs, drug):
    """Return all drugs with the same active ingredient, cheapest first."""
    same = [d for d in drugs if d.ingredient == drug.ingredient]
    return sorted(same, key=lambda d: d.price)


def load_learned():
    """Load the typos the user confirmed before, as {typo: drug name}."""
    if not LEARNED_FILE.exists():
        return {}
    return json.loads(LEARNED_FILE.read_text(encoding="utf-8"))


def save_learned(learned):
    LEARNED_FILE.write_text(json.dumps(learned, indent=2), encoding="utf-8")


def find_drug(drugs, name):
    """Find a drug by exact name, then learned typos, then the closest name."""
    drug = binary_search(drugs, name)
    if drug:
        return drug

    learned = load_learned()
    if name in learned:
        drug = binary_search(drugs, learned[name])
        if drug:
            print(f"(Learned) Using: {drug.name}")
            return drug

    drug = closest_drug(drugs, name)
    if drug and input(f"Did you mean: {drug.name}? (y/n): ").strip().lower() == "y":
        learned[name] = drug.name
        save_learned(learned)
        return drug
    return None


def main():
    drugs = sorted(DRUGS, key=lambda drug: drug.name)
    name = input("Enter drug name: ").strip().lower()
    drug = find_drug(drugs, name)
    if drug is None:
        print("Drug not found. Please try another name.")
        return

    print("Alternatives (cheapest first):")
    for alt in find_alternatives(drugs, drug):
        print(f"{alt.name} - {alt.price} EGP")


if __name__ == "__main__":
    main()
