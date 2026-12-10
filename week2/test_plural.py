"""Tests for plural(). Each test is a claim about Turkish, with its evidence.

Run them from the top folder of your repository:

    pytest week2
"""
from plural import plural


def test_front_vowel():
    # ev 'house' -> evler. Evidence: https://en.wiktionary.org/wiki/ev#Turkish
    assert plural("ev") == "evler"


def test_back_vowel():
    # kitap 'book' -> kitaplar. Evidence: https://en.wiktionary.org/wiki/kitap#Turkish
    assert plural("kitap") == "kitaplar"


# Your claims. Add at least four more tests in the same shape, each with its evidence:
# words whose last vowel is i, ö or ü, and words whose last vowel is ı, o or u.
