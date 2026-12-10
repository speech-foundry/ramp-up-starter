# Language probe: <language>, <the claim in a few words>

Fill this in from top to bottom, in the order the headings give, and commit after each part. The history then
shows that the decisions and the prediction came before the data.

## 1. The claim

- The claim, in one sentence:
- Its source, with a link:
- The data: `data/probe-<language>.csv`, a random sample of Wiktionary entries (CC BY-SA 4.0).

## 2. Decisions, made before opening the data

- Which words count, and which are left out:
- Words with more than one transcription:
- Words with one syllable, and words without a stress mark:
- The settings at the top of `probe.py` (`LANGUAGE`, `CLAIM`, `ONE_PER_WORD`):

## 3. Prediction, committed before running the count

- The claim will hold for ___ % of the words tested, because:

## 4. Result

- Words tested, and words left out:
- The claim holds for:
- Where the stress falls when it does not:
- Baseline, "always the first syllable":
- How far was the prediction from the result, and why do you think it was?

## 5. Checking the instrument

- Ten rows of the list, read by hand: for how many did `count_syllables` and `stress_from_end` give what you read?

## 6. The exceptions

Every exception is in `exceptions.csv`, with the kind you gave it.

| Kind | How many | Example |
| --- | --- | --- |
| | | |

- What the kinds say about the claim:

## 7. A listener's view

- Three exceptions spoken by eSpeak NG: did it put the stress where Wiktionary does?
- Which of your exceptions would a listener be most likely to misunderstand, if a synthesiser got them wrong?

## How to repeat this

1. Open this repository in a GitHub Codespace. The data downloads by itself.
2. Run `python week4/probe.py`. The settings are at the top of the file.
