"""Find the longest word in the probe list.

This script has one mistake. Run it, read the last line of the error, and fix it:

    python week1/broken_2.py
"""
import csv

with open("data/probe-polish.csv", encoding="ascii", newline="") as f:
    rows = list(csv.DictReader(f))

longest = ""
for row in rows:
    if len(row["word"]) > len(longest):
        longest = row["word"]

print(longest, "has", len(longest), "letters")
