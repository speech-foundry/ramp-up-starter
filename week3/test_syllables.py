"""Tests for syllables.py, written from SPEC.md before reading the code.

Each case is a transcription copied from Wiktionary, the number of syllables it has, and which syllable
carries the main stress, counted from the end. Run them from the top folder of your repository:

    pytest week3
"""
import pytest

from syllables import count_syllables, stress_from_end

CASES = [
    # (transcription, syllables, stress from the end)   word, language, where it comes from
    ("/apˈxas.ki/", 3, 2),  # abchaski, Polish: https://en.wiktionary.org/wiki/abchaski#Polish
    ("/haʊs/", 1, 1),  # Haus, German: https://en.wiktionary.org/wiki/Haus#German
    # Your cases. Add at least six, copied from Wiktionary, so that every rule in SPEC.md is tested at least once.
]


@pytest.mark.parametrize("ipa, syllables, stress", CASES)
def test_count_syllables(ipa, syllables, stress):
    assert count_syllables(ipa) == syllables


@pytest.mark.parametrize("ipa, syllables, stress", CASES)
def test_stress_from_end(ipa, syllables, stress):
    assert stress_from_end(ipa) == stress
