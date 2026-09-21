import pytest

from paperchord_core.chord_vocab import MAJOR_WHITELIST, MINOR_WHITELIST, parse
from paperchord_core.transpose import realize, realize_progression
from paperchord_core.types import Chord, Mode
from paperchord_core.voicing import (
    MIDI_HI, MIDI_LO, TARGET_CENTROID, voice, voice_progression,
)


def _centroid(notes):
    return sum(notes) / len(notes)


def test_first_chord_is_anchored_near_target():
    """Regression: the old engine built at 60 + pitch_class with no anchor,
    so a B-rooted 9th chord reached MIDI 85 and the progression stayed there."""
    chord = realize(parse("i9"), 11, Mode.MINOR)   # B minor 9
    notes, _ = voice(chord, None)
    assert abs(_centroid(notes) - TARGET_CENTROID) <= 6
    assert max(notes) <= 78


def test_b_key_progression_stays_in_register():
    chords = realize_progression(["i9", "iv7", "VImaj7", "v7"], 11, Mode.MINOR)
    voiced = voice_progression(chords)
    assert max(max(v) for v in voiced) <= 80
    assert min(min(v) for v in voiced) >= 45


def test_root_is_always_lowest_note():
    """Root position, no inversions."""
    for mode, wl in [(Mode.MAJOR, MAJOR_WHITELIST), (Mode.MINOR, MINOR_WHITELIST)]:
        for root_pc in range(12):
            for sym in wl:
                chord = realize(parse(sym), root_pc, mode)
                notes, _ = voice(chord, None)
                assert min(notes) % 12 == chord.root_pc, (sym, root_pc, mode)


def test_all_voicings_within_range():
    for mode, wl in [(Mode.MAJOR, MAJOR_WHITELIST), (Mode.MINOR, MINOR_WHITELIST)]:
        for root_pc in range(12):
            for sym in wl:
                notes, _ = voice(realize(parse(sym), root_pc, mode), None)
                assert MIDI_LO <= min(notes) and max(notes) <= MIDI_HI


PROGRESSIONS = [
    (Mode.MINOR, ["i9", "iv7", "VImaj7", "v7"]),
    (Mode.MINOR, ["i", "VI", "VII", "i"]),
    (Mode.MINOR, ["i", "VI", "iidim", "v7"]),
    (Mode.MINOR, ["VII", "iv7", "i9", "V7"]),
    (Mode.MAJOR, ["I", "vi", "IV", "V"]),
    (Mode.MAJOR, ["Imaj9", "vi7", "ii7", "V7"]),
    (Mode.MAJOR, ["IVmaj7", "V7", "iii", "vi7"]),
    (Mode.MAJOR, ["Isus4", "V", "vi7", "I6"]),
]


def test_no_chord_relocates_by_a_full_octave():
    """The actual goal of this stage, across all 24 keys.

    Measured worst case is 8.80 semitones. Note that centroid is BIASED BY
    CHORD DENSITY -- a maj9's centroid sits 7.20 semitones above its root
    while a diminished triad's sits 3.00, a 4.2-semitone spread from note
    count alone. Roughly 3.5 of the worst case is that artifact; real
    register movement is near 5 semitones. Do not tighten this bound below
    12 -- it will fail on legitimate triad-to-9th transitions.
    """
    for root_pc in range(12):
        for mode, syms in PROGRESSIONS:
            voiced = voice_progression(realize_progression(syms, root_pc, mode))
            cents = [_centroid(v) for v in voiced]
            hops = [abs(cents[i] - cents[i - 1]) for i in range(1, len(cents))]
            assert max(hops) < 12, (root_pc, mode, syms, max(hops))


def test_ninth_stays_above_the_octave():
    """Intervals must not be reduced mod 12 -- a 9th collapsing to a 2nd
    would sit next to the root and destroy the voicing."""
    chord = realize(parse("i9"), 0, Mode.MINOR)
    notes, _ = voice(chord, None)
    assert max(notes) - min(notes) == 14


def test_voice_raises_when_no_placement_fits():
    """A chord spanning wider than the 45-84 window has no octave that
    places every tone inside the range."""
    chord = Chord(symbol=parse("i"), root_pc=0, intervals=(0, 48), letter_offsets=(0, 2))
    with pytest.raises(ValueError):
        voice(chord, None)
