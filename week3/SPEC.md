# Specification: syllables and stress in a Wiktionary transcription

Two functions in `syllables.py`. Both take one transcription as Wiktionary writes it, with its slashes or
brackets, for example `/apˈxas.ki/` or `[mjɛˈlɔw̃z.ɡat͡ɕ]`.

## count_syllables(ipa) -> int

The number of syllable nuclei in the transcription.

1. **A nucleus is a vowel symbol** of the IPA chart:
   `i y ɨ ʉ ɯ u ɪ ʏ ʊ e ø ɘ ɵ ɤ o ə ɛ œ ɜ ɞ ʌ ɔ æ ɐ a ɶ ɑ ɒ`.
   Polish *y* is written `ɘ` or `ɨ` on Wiktionary, and Turkish *ı* is `ɯ`: both are vowels.
2. **Marks that are not sounds of their own are skipped**: the brackets and slashes, the stress marks `ˈ` and `ˌ`,
   the length marks `ː` and `ˑ`, the syllable dot `.`, the tie bar `͡` (as in `t͡ʃ`), and every combining mark
   written above or below a letter (as in `ɒ̃`, `w̃`, `r̝`).
3. **A vowel followed by the non-syllabic mark `̯`** (as in `aɪ̯`) is not a nucleus.
4. **The diphthongs `aɪ`, `aʊ` and `ɔʏ`** count as one nucleus each, even without the mark. German entries on
   Wiktionary write them that way: *Haus* is `/haʊs/`, one syllable.

## stress_from_end(ipa) -> int or None

Which syllable carries the main stress, counted from the end: 1 is the last syllable, 2 the second-to-last, and so on.

1. The main stress mark `ˈ` stands at the start of the stressed syllable. The answer is the number of nuclei from
   the mark to the end of the transcription.
2. The secondary stress mark `ˌ` is ignored.
3. With no `ˈ`, a word of **one** syllable has its stress on that syllable: the answer is 1.
4. With no `ˈ` and **more than one** syllable, the stress is unknown: the answer is `None`.
   Never guess. A guess would be counted in week E4 as if Wiktionary had said so.

## Examples

| Transcription | Language | count_syllables | stress_from_end |
| --- | --- | --- | --- |
| `/apˈxas.ki/` | Polish *abchaski* | 3 | 2 |
| `/haʊs/` | German *Haus* | 1 | 1 |
