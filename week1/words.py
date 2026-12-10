"""The ten most frequent words of Pan Tadeusz, counted in Python.

Compare the result with the shell pipeline from the start of week E1:

    python week1/words.py
"""
import re
from collections import Counter

with open("data/pan-tadeusz.txt", encoding="utf-8") as f:
    text = f.read().lower()

# \w+ means "one or more word characters". In Python, a word character is any letter or digit
# of any script, so ł, ś and ź count as letters, which the shell's 'A-Za-z' did not.
words = re.findall(r"\w+", text)

for word, count in Counter(words).most_common(10):
    print(f"{count:7} {word}")
