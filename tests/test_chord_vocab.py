import pytest
from paperchord_core.chord_vocab import (
    parse, FORMULAS, MAJOR_WHITELIST, MINOR_WHITELIST, MODE_TOKENS,
)


def test_parses_plain_uppercase_triad():
    s = parse("IV")
    assert (s.degree, s.accidental, s.is_upper, s.suffix) == (4, 0, True, "")


def test_parses_plain_lowercase_triad():
    s = parse("vi")
    assert (s.degree, s.accidental, s.is_upper, s.suffix) == (6, 0, False, "")


def test_parses_suffix():
    s = parse("VImaj7")
    assert (s.degree, s.is_upper, s.suffix) == (6, True, "maj7")


def test_parses_flat_accidental():
    s = parse("bVII")
    assert (s.degree, s.accidental, s.is_upper, s.suffix) == (7, -1, True, "")


def test_longest_numeral_wins_not_prefix():
    # "VII" must not parse as "V" + suffix "II"
    assert parse("VII").degree == 7
    assert parse("VII7").degree == 7 and parse("VII7").suffix == "7"
    assert parse("iidim").degree == 2 and parse("iidim").suffix == "dim"


def test_dominant_seven_differs_from_major_seven():
    assert FORMULAS[(True, "7")][0] == (0, 4, 7, 10)
    assert FORMULAS[(True, "maj7")][0] == (0, 4, 7, 11)


def test_ninth_interval_exceeds_octave():
    assert 14 in FORMULAS[(False, "9")][0]


@pytest.mark.parametrize("bad", [
    "isus4",     # suspended must be uppercase
    "Isus4x",    # trailing garbage
    "IIdim",     # diminished must be lowercase
    "imaj7",     # maj7 requires a major third
    "VIII",      # no eighth degree
    "H7",        # not a numeral
    "",          # empty
])
def test_rejects_invalid_symbols(bad):
    with pytest.raises(ValueError):
        parse(bad)


def test_every_whitelist_symbol_parses():
    for sym in MAJOR_WHITELIST + MINOR_WHITELIST:
        s = parse(sym)
        assert (s.is_upper, s.suffix) in FORMULAS, sym


def test_whitelist_sizes_match_spec():
    assert len(MAJOR_WHITELIST) == 25
    assert len(MINOR_WHITELIST) == 23
    assert len(set(MAJOR_WHITELIST) | set(MINOR_WHITELIST)) == 42


def test_excluded_symbols_absent_from_whitelists():
    both = set(MAJOR_WHITELIST) | set(MINOR_WHITELIST)
    assert not any("dim7" in s for s in both)
    assert not any(s.startswith(("i", "v")) and s.endswith("add9") for s in both)


def test_no_formula_has_adjacent_tones_closer_than_two_semitones():
    for key, (intervals, _) in FORMULAS.items():
        gaps = [b - a for a, b in zip(intervals, intervals[1:])]
        assert all(g >= 2 for g in gaps), key


def test_every_formula_has_matching_letter_offset_count():
    for key, (intervals, letters) in FORMULAS.items():
        assert len(intervals) == len(letters), key


def test_mode_tokens():
    assert MODE_TOKENS == ("<major>", "<minor>")
