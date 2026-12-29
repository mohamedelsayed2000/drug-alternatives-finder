# Drug Alternatives Finder

A small Python console program that finds cheaper alternatives to a medicine. Type a drug name and it lists every drug with the same active ingredient, cheapest first. If the name is misspelled, it suggests the closest match and remembers the correction for next time.

Based on a team project for our university Algorithms course.

## Example

```
Enter drug name: panadl
Did you mean: panadol? (y/n): y
Alternatives (cheapest first):
adol - 20 EGP
cetal - 25 EGP
panadol - 30 EGP
```

The next time the same typo is entered, the program does not need to ask:

```
Enter drug name: panadl
(Learned) Using: panadol
Alternatives (cheapest first):
adol - 20 EGP
cetal - 25 EGP
panadol - 30 EGP
```

## Run it

You need Python 3.7 or newer. There is nothing else to install.

```
python main.py
```

## How it works

| Step | Technique | Time complexity |
| --- | --- | --- |
| Sort the drugs by name | Built-in `sorted` | O(n log n) comparisons |
| Look up the drug | Binary search | O(log n) comparisons |
| Suggest the closest name | Edit distance (dynamic programming) against every name | O(n × a × b) |
| List the alternatives | Filter by ingredient, then sort by price | O(n + k log k) |

Here `n` is the number of drugs, `a` and `b` are the lengths of the two words being compared, and `k` is the number of alternatives found.

Names that are too different from every drug are rejected instead of guessed. Confirmed corrections are saved in `learned.json`, which the program creates next to `main.py`.

## Limitations

The data is a sample of five drugs with example prices, written directly in the code.

## Possible improvements

- Load drugs from a file or database
- Add a graphical or web interface

## Team

- Mohamed El-Sayed ([@mohamedelsayed2000](https://github.com/mohamedelsayed2000))

## Disclaimer

This is a learning project, not medical advice. Ask a doctor or pharmacist before replacing any medicine.
