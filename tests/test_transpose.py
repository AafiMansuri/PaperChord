import pytest
from paperchord_core.types import Mode
from paperchord_core.chord_vocab import parse, MAJOR_WHITELIST, MINOR_WHITELIST
from paperchord_core.transpose import (
    realize, chord_name, chord_tones, realize_progression,
)


def test_uppercase_numeral_stays_major():
    """The central bug: the old engine rendered III in C major as Em."""
    c = realize(parse("III"), 0, Mode.MAJOR)
    assert chord_tones(c, 0, Mode.MAJOR) == ["E", "G#", "B"]


def test_lowercase_numeral_stays_minor():
    c = realize(parse("i"), 0, Mode.MAJOR)
    assert chord_tones(c, 0, Mode.MAJOR) == ["C", "Eb", "G"]


def test_dominant_seven_in_minor_is_reachable():
    """Regression: the old engine rendered V in C minor as Gm, making the
    V7 -> i cadence -- the most important cadence in minor -- impossible."""
    c = realize(parse("V7"), 0, Mode.MINOR)
    assert chord_tones(c, 0, Mode.MINOR) == ["G", "B", "D", "F"]
    assert chord_name(c, 0, Mode.MINOR) == "G7"


def test_raised_seventh_spells_as_sharp_not_enharmonic():
    """F# minor's V is C#-E#-G#, and E# is not in the key signature."""
    c = realize(parse("V"), 6, Mode.MINOR)
    assert chord_tones(c, 6, Mode.MINOR) == ["C#", "E#", "G#"]


@pytest.mark.parametrize("symbol,key,mode,tones,name", [
    ("VImaj7", 0,  Mode.MINOR, ["Ab", "C", "Eb", "G"],       "Abmaj7"),
    ("i9",     0,  Mode.MINOR, ["C", "Eb", "G", "Bb", "D"],  "Cm9"),
    ("iim7b5", 0,  Mode.MINOR, ["D", "F", "Ab", "C"],        "Dm7b5"),
    ("bVI",    0,  Mode.MAJOR, ["Ab", "C", "Eb"],            "Ab"),
    ("bVII",   0,  Mode.MAJOR, ["Bb", "D", "F"],             "Bb"),
    ("iv",     0,  Mode.MAJOR, ["F", "Ab", "C"],             "Fm"),
    ("Isus4",  0,  Mode.MAJOR, ["C", "F", "G"],              "Csus4"),
    ("i6",     0,  Mode.MINOR, ["C", "Eb", "G", "A"],        "Cm6"),
    ("V9",     0,  Mode.MAJOR, ["G", "B", "D", "F", "A"],    "G9"),
    ("iv7",    6,  Mode.MINOR, ["B", "D", "F#", "A"],        "Bm7"),
    ("VImaj7", 6,  Mode.MINOR, ["D", "F#", "A", "C#"],       "Dmaj7"),
])
def test_known_realizations(symbol, key, mode, tones, name):
    c = realize(parse(symbol), key, mode)
    assert chord_tones(c, key, mode) == tones
    assert chord_name(c, key, mode) == name


def test_mode_relative_degrees():
    """VII in minor is already flat-VII and needs no accidental."""
    assert realize(parse("VII"), 0, Mode.MINOR).root_pc == 10
    assert realize(parse("V"), 0, Mode.MAJOR).root_pc == 7


def test_progression_transposes_to_two_keys():
    syms = ["i9", "iv7", "VImaj7", "v7"]
    in_c = [chord_name(c, 0, Mode.MINOR)
            for c in realize_progression(syms, 0, Mode.MINOR)]
    in_fs = [chord_name(c, 6, Mode.MINOR)
             for c in realize_progression(syms, 6, Mode.MINOR)]
    assert in_c == ["Cm9", "Fm7", "Abmaj7", "Gm7"]
    assert in_fs == ["F#m9", "Bm7", "Dmaj7", "C#m7"]


def test_chord_always_contains_its_root():
    for mode, wl in [(Mode.MAJOR, MAJOR_WHITELIST), (Mode.MINOR, MINOR_WHITELIST)]:
        for root_pc in range(12):
            for sym in wl:
                c = realize(parse(sym), root_pc, mode)
                pcs = {(c.root_pc + i) % 12 for i in c.intervals}
                assert c.root_pc in pcs, (sym, root_pc, mode)


def test_no_chord_repeats_a_pitch_class():
    for mode, wl in [(Mode.MAJOR, MAJOR_WHITELIST), (Mode.MINOR, MINOR_WHITELIST)]:
        for sym in wl:
            c = realize(parse(sym), 0, mode)
            pcs = [(c.root_pc + i) % 12 for i in c.intervals]
            assert len(pcs) == len(set(pcs)), sym


def test_no_chord_repeats_a_letter():
    for mode, wl in [(Mode.MAJOR, MAJOR_WHITELIST), (Mode.MINOR, MINOR_WHITELIST)]:
        for root_pc in range(12):
            for sym in wl:
                c = realize(parse(sym), root_pc, mode)
                letters = [t[0] for t in chord_tones(c, root_pc, mode)]
                assert len(letters) == len(set(letters)), (sym, root_pc, mode)


def test_transposing_by_n_semitones_shifts_root_by_n():
    """Real property test. The previous version of this test realized the same
    symbol in the same key twice and asserted equality -- a tautology that
    could not fail."""
    for mode, wl in [(Mode.MAJOR, MAJOR_WHITELIST), (Mode.MINOR, MINOR_WHITELIST)]:
        for sym in wl:
            base = realize(parse(sym), 0, mode)
            for n in range(1, 12):
                shifted = realize(parse(sym), n, mode)
                assert shifted.root_pc == (base.root_pc + n) % 12, (sym, n, mode)
                assert shifted.intervals == base.intervals, (sym, n, mode)
