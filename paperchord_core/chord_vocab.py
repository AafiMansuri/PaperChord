"""Chord symbol grammar, interval formulas, and per-mode whitelists.

Single source of truth for what chords exist. Consumed by transposition,
spelling, voicing, dataset generation, and the tokenizer extension.

Each formula is (semitone_intervals, letter_offsets). The letter offsets say
how many letters above the root each tone is spelled, which disambiguates
intervals that are pitch-identical but spelled differently -- 9 semitones is
a major 6th (5 letters) in a 6th chord but a diminished 7th (6 letters) in
a dim7 chord.
"""
import re

from .types import ChordSymbol

# (is_upper, suffix) -> (semitone intervals, letter offsets above root)
FORMULAS: dict[tuple[bool, str], tuple[tuple[int, ...], tuple[int, ...]]] = {
    (True,  ""):     ((0, 4, 7),          (0, 2, 4)),
    (False, ""):     ((0, 3, 7),          (0, 2, 4)),
    (True,  "7"):    ((0, 4, 7, 10),      (0, 2, 4, 6)),
    (False, "7"):    ((0, 3, 7, 10),      (0, 2, 4, 6)),
    (True,  "maj7"): ((0, 4, 7, 11),      (0, 2, 4, 6)),
    (True,  "9"):    ((0, 4, 7, 10, 14),  (0, 2, 4, 6, 1)),
    (False, "9"):    ((0, 3, 7, 10, 14),  (0, 2, 4, 6, 1)),
    (True,  "maj9"): ((0, 4, 7, 11, 14),  (0, 2, 4, 6, 1)),
    (True,  "6"):    ((0, 4, 7, 9),       (0, 2, 4, 5)),
    (False, "6"):    ((0, 3, 7, 9),       (0, 2, 4, 5)),
    (True,  "add9"): ((0, 4, 7, 14),      (0, 2, 4, 1)),
    (False, "add9"): ((0, 3, 7, 14),      (0, 2, 4, 1)),
    (True,  "sus2"): ((0, 2, 7),          (0, 1, 4)),
    (True,  "sus4"): ((0, 5, 7),          (0, 3, 4)),
    (False, "dim"):  ((0, 3, 6),          (0, 2, 4)),
    (False, "dim7"): ((0, 3, 6, 9),       (0, 2, 4, 6)),
    (False, "m7b5"): ((0, 3, 6, 10),      (0, 2, 4, 6)),
}

_NUMERALS = {
    "I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7,
    "i": 1, "ii": 2, "iii": 3, "iv": 4, "v": 5, "vi": 6, "vii": 7,
}

# Longest-first alternation so "VII" never parses as "V" + "II".
_PATTERN = re.compile(
    r"^([b#]?)(VII|VI|V|IV|III|II|I|vii|vi|v|iv|iii|ii|i)(.*)$"
)

MODE_TOKENS: tuple[str, str] = ("<major>", "<minor>")

MAJOR_WHITELIST: tuple[str, ...] = (
    "I", "ii", "iii", "IV", "V", "vi", "viidim",
    "Imaj7", "ii7", "IVmaj7", "V7", "vi7",
    "Imaj9", "IVmaj9", "vi9", "V9",
    "Isus4", "Isus2", "Vsus4",
    "Iadd9", "IVadd9", "I6",
    "iv", "bVI", "bVII",           # borrowed from minor
)

MINOR_WHITELIST: tuple[str, ...] = (
    "i", "iidim", "III", "iv", "v", "VI", "VII",
    "i7", "iim7b5", "IIImaj7", "iv7", "v7", "VImaj7", "VII7",
    "V", "V7",                     # from harmonic minor; enables V7 -> i
    "i9", "iv9", "VImaj9",
    "Isus4", "Isus2", "Vsus4", "i6",
)


def parse(symbol: str) -> ChordSymbol:
    """Parse a Roman numeral chord symbol.

    Raises ValueError if the symbol is malformed or names a
    quality/suffix combination that does not exist.
    """
    m = _PATTERN.match(symbol)
    if not m:
        raise ValueError(f"unparseable chord symbol: {symbol!r}")

    acc_str, numeral, suffix = m.groups()
    accidental = {"": 0, "b": -1, "#": 1}[acc_str]
    is_upper = numeral[0].isupper()

    if (is_upper, suffix) not in FORMULAS:
        raise ValueError(
            f"invalid chord symbol {symbol!r}: "
            f"{'uppercase' if is_upper else 'lowercase'} numeral "
            f"cannot take suffix {suffix!r}"
        )

    return ChordSymbol(
        raw=symbol,
        degree=_NUMERALS[numeral],
        accidental=accidental,
        is_upper=is_upper,
        suffix=suffix,
    )
