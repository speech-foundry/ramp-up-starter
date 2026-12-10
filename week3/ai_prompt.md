# Where syllables.py comes from

`syllables.py` was written by an AI assistant, Claude Haiku 5.5, on 10 December 2026, for this course. It was given
the prompt below, once, and its answer was kept exactly as it came. Nobody edited it, and nobody added mistakes to
it.

Your job in week E3 is to review it the way you would review a colleague's code: against the specification in
`SPEC.md`, with tests.

## The prompt

> Write two Python functions for transcriptions in the International Phonetic Alphabet, as they appear on
> Wiktionary (for example /apˈxas.ki/ or [ˈpɛ.rɔ]):
>
> 1. count_syllables(ipa) returns the number of syllables.
> 2. stress_from_end(ipa) returns which syllable carries the main stress, counted from the end: 1 for the last
>    syllable, 2 for the second-to-last, and so on.
>
> Use only the Python standard library.
>
> Reply with the complete Python module only, in one code block, with no explanation before or after it. Do not
> use any tools; just write the code.

Notice what the prompt does not say: it never gives the assistant the specification. Whatever the code assumes
about vowels, diphthongs and missing stress marks, the assistant decided by itself.
