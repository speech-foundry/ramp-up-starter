"""The language probe: how often does a claim about stress hold, and where does it not?

Run it from the top folder of your repository, after you have committed your prediction in PROBE.md:

    python week4/probe.py

It uses your functions from week E3 (week3/syllables.py), so it is only as good as they are.
"""
import csv
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "week3"))
from syllables import count_syllables, stress_from_end  # noqa: E402

# --- Your decisions. Write them in PROBE.md before you run this. ---
LANGUAGE = "polish"  # polish, spanish, turkish or german: the list in data/probe-<language>.csv
CLAIM = 2  # the claim: main stress falls on this syllable, counted from the end (1 = last)
ONE_PER_WORD = True  # True: use only the first transcription of each word; False: use every transcription

source = os.path.join("data", f"probe-{LANGUAGE}.csv")
with open(source, encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

seen = set()
used, one_syllable, unknown = [], [], []
for row in rows:
    if ONE_PER_WORD and row["word"] in seen:
        continue
    seen.add(row["word"])
    syllables = count_syllables(row["ipa"])
    stress = stress_from_end(row["ipa"])
    if syllables < 2:
        one_syllable.append(row)
    elif stress is None:
        unknown.append(row)
    else:
        used.append((row, syllables, stress))

print(f"{LANGUAGE}: {len({r['word'] for r in rows})} words, {len(rows)} transcriptions in {source}")
print(f"tested: {len(used)}  (left out: {len(one_syllable)} of one syllable, {len(unknown)} with no stress mark)")

if not used:
    sys.exit("Nothing to test. Check LANGUAGE and run python get_data.py.")

holds = [u for u in used if u[2] == CLAIM]
print(f"\nThe claim, stress on syllable {CLAIM} from the end, holds for {len(holds)} of {len(used)} words: "
      f"{100 * len(holds) / len(used):.1f}%")

print("\nWhere the stress actually falls, counted from the end:")
for position in sorted({u[2] for u in used}):
    n = sum(1 for u in used if u[2] == position)
    print(f"  syllable {position}: {n:4} words  {100 * n / len(used):5.1f}%")

always_first = sum(1 for u in used if u[2] == u[1])
print(f"\nBaseline 'always the first syllable': {100 * always_first / len(used):.1f}%")

exceptions = [u for u in used if u[2] != CLAIM]
target = os.path.join("week4", "exceptions.csv")
with open(target, "w", encoding="utf-8", newline="") as f:
    out = csv.writer(f)
    out.writerow(["word", "ipa", "syllables", "stress_from_end", "kind", "source"])
    for row, syllables, stress in exceptions:
        out.writerow([row["word"], row["ipa"], syllables, stress, "", row["source"]])
print(f"\n{len(exceptions)} exceptions written to {target}. Read them all, and fill in the column 'kind'.")
