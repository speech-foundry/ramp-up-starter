"""Print the first five words of the probe list, with their pronunciations.

This script has one mistake. Run it, read the last line of the error, and fix it:

    python week1/broken_1.py
"""
import csv

with open("data/probe_polish.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

for row in rows[:5]:
    print(row["word"], row["ipa"])
