"""Count what is in the Polish probe list.

Run it from the top folder of your repository:

    python week1/count.py
"""
import csv

PATH = "data/probe-polish.csv"

with open(PATH, encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

words = set()
for row in rows:
    words.add(row["word"])

with_stress_mark = 0
for row in rows:
    if "ˈ" in row["ipa"]:
        with_stress_mark = with_stress_mark + 1

print("transcriptions:", len(rows))
print("different words:", len(words))
print("transcriptions with a stress mark:", with_stress_mark)
