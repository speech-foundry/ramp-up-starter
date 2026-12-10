"""Syllable counting and stress position for IPA transcriptions.

Accepts transcriptions as they appear on Wiktionary, in / / or [ ] brackets.
Syllable breaks are optional dots. Primary stress is marked with U+02C8 (ˈ)
and applies to the syllable whose nucleus follows the mark. Secondary stress
(ˌ) is ignored. A syllabic consonant is marked with a combining vertical line
below (U+0329) or above (U+030D). Consecutive vowels form one nucleus
(diphthong) unless a dot separates them. Glides j, w and ɥ are consonants
unless they directly follow a vowel within the same nucleus.
"""

import unicodedata

PRIMARY_STRESS = "ˈ"

_VOWELS = frozenset("aeiouyɑɐɒæɔɛɜəɪɨʉɯɵøœɶʊʏɤɘɞɚɝʌᵻ")
_GLIDES = frozenset("jwɥɰ")
_SYLLABIC_MARKS = frozenset("̩̍")
_CONSONANT_CATEGORIES = frozenset({"Lu", "Ll", "Lt", "Lo"})


def _tokens(ipa):
    """Yield (kind, char) pairs.

    Kinds: S stress mark, B syllable break or space, V vowel, G glide,
    C consonant, N syllabic consonant. Brackets, slashes, length marks,
    tie bars and other diacritics produce no token.
    """
    out = []
    for ch in unicodedata.normalize("NFD", ipa):
        if ch == PRIMARY_STRESS:
            out.append(("S", ch))
        elif ch == "." or ch.isspace():
            out.append(("B", ch))
        elif unicodedata.combining(ch):
            if ch in _SYLLABIC_MARKS and out and out[-1][0] == "C":
                out[-1] = ("N", out[-1][1])
        elif ch in _VOWELS:
            out.append(("V", ch))
        elif ch in _GLIDES:
            out.append(("G", ch))
        elif unicodedata.category(ch) in _CONSONANT_CATEGORIES:
            out.append(("C", ch))
        # anything else (brackets, slashes, length, modifier letters) is ignored
    return out


def _analyse(ipa):
    """Return (syllable_count, index_of_primary_stressed_syllable_or_None).

    The index is 0-based from the start of the word.
    """
    count = 0
    stressed = None
    pending_stress = False
    in_nucleus = False

    for kind, _ch in _tokens(ipa):
        if kind == "S":
            pending_stress = True
        elif kind == "B":
            in_nucleus = False
        elif kind == "G":
            in_nucleus = False
        elif kind == "C":
            in_nucleus = False
        elif kind == "V":
            if not in_nucleus:
                if pending_stress and stressed is None:
                    stressed = count
                pending_stress = False
                count += 1
            in_nucleus = True
        elif kind == "N":
            if pending_stress and stressed is None:
                stressed = count
            pending_stress = False
            count += 1
            in_nucleus = False

    return count, stressed


def count_syllables(ipa):
    """Return the number of syllables in an IPA transcription."""
    count, _ = _analyse(ipa)
    return count


def stress_from_end(ipa):
    """Return the position of the primary-stressed syllable counted from the end.

    1 is the last syllable, 2 the second-to-last, and so on. If the
    transcription has no primary stress mark, a monosyllable returns 1 and
    any longer word returns None. Raises ValueError if no syllable is found.
    """
    count, stressed = _analyse(ipa)
    if count == 0:
        raise ValueError("no syllable nucleus found in %r" % (ipa,))
    if stressed is None:
        return 1 if count == 1 else None
    return count - stressed
