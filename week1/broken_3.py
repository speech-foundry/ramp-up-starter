"""Count how many transcriptions in the probe list are phonetic, in square brackets.

Optional. This script has one mistake. Run it, read the last line of the error, and fix it:

    python week1/broken_3.py
"""
import csv

with open("data/probe-polish.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

phonetic = 0
for row in rows:
    if row["IPA"].startswith("["):
        phonetic = phonetic + 1

print(phonetic, "of", len(rows), "transcriptions are phonetic")
