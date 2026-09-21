import pytest
from paperchord_core.types import Mode
from paperchord_core.note_spelling import (
    spell_pc, scale_spelling, TONIC_LETTER, LETTERS,
)


def test_spell_pc_natural():
    assert spell_pc(0, "C") == "C"
    assert spell_pc(4, "E") == "E"


def test_spell_pc_flat():
    assert spell_pc(3, "E") == "Eb"
    assert spell_pc(10, "B") == "Bb"


def test_spell_pc_sharp():
    assert spell_pc(1, "C") == "C#"
    assert spell_pc(5, "E") == "E#"     # F# minor's raised seventh


def test_spell_pc_double_accidental():
    assert spell_pc(9, "B") == "Bbb"    # diminished seventh of C dim7


def test_spell_pc_wraps_octave():
    assert spell_pc(11, "C") == "Cb"    # Eb minor's sixth degree


def test_spell_pc_rejects_unspellable_pair():
    with pytest.raises(ValueError):
        spell_pc(6, "C")   # a tritone from C needs a triple accidental


@pytest.mark.parametrize("root_pc,mode,expected", [
    (0, Mode.MINOR, ["C", "D", "Eb", "F", "G", "Ab", "Bb"]),
    (2, Mode.MINOR, ["D", "E", "F", "G", "A", "Bb", "C"]),
    (5, Mode.MAJOR, ["F", "G", "A", "Bb", "C", "D", "E"]),
    (7, Mode.MINOR, ["G", "A", "Bb", "C", "D", "Eb", "F"]),
    (3, Mode.MINOR, ["Eb", "F", "Gb", "Ab", "Bb", "Cb", "Db"]),
    (0, Mode.MAJOR, ["C", "D", "E", "F", "G", "A", "B"]),
    (6, Mode.MINOR, ["F#", "G#", "A", "B", "C#", "D", "E"]),
])
def test_known_scale_spellings(root_pc, mode, expected):
    assert scale_spelling(root_pc, mode) == expected


def test_every_scale_uses_all_seven_letters_exactly_once():
    """The invariant the old chromatic-index engine violated in 12 of 24 keys."""
    for root_pc in range(12):
        for mode in Mode:
            notes = scale_spelling(root_pc, mode)
            letters = [n[0] for n in notes]
            assert sorted(letters) == sorted(LETTERS), (root_pc, mode, notes)


def test_tonic_letter_table_is_complete():
    assert len(TONIC_LETTER) == 24
    for root_pc in range(12):
        for mode in Mode:
            assert (root_pc, mode) in TONIC_LETTER
