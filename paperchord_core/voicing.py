"""Place realized chords into a MIDI register.

Goal: adjacent chords must not sit octaves apart. Nothing more ambitious.

Root position only. Two alternatives were prototyped and measured worse:
separating the root as a bass note (bass jumped 48->53->44->43, average
voice movement rose from 5.3 to 9.0), and inversion search minimising voice
displacement (better for pop in isolation, but it moves the root out of the
bass, which undermines trap, and it introduces semitone clusters).
"""
from .types import Chord

TARGET_CENTROID = 62      # D4
MIDI_LO, MIDI_HI = 45, 84
DRIFT_WEIGHT = 0.4


def _candidates(chord: Chord) -> list[list[int]]:
    """Root-position placements across octaves, filtered to the usable range."""
    out = []
    for octave in range(2, 8):
        notes = [12 * octave + chord.root_pc + iv for iv in chord.intervals]
        if MIDI_LO <= min(notes) and max(notes) <= MIDI_HI:
            out.append(notes)
    return out


def voice(chord: Chord, prev_centroid: float | None) -> tuple[list[int], float]:
    """Choose an octave placement. Returns (midi_notes, centroid).

    The drift term is what fixes the register bug: it applies to the first
    chord too, so a progression cannot start in the wrong octave.
    """
    cands = _candidates(chord)
    if not cands:
        raise ValueError(
            f"no placement in MIDI {MIDI_LO}-{MIDI_HI} for chord "
            f"{chord.symbol.raw} with intervals {chord.intervals}"
        )

    ref = TARGET_CENTROID if prev_centroid is None else prev_centroid

    def cost(notes: list[int]) -> float:
        c = sum(notes) / len(notes)
        return abs(c - ref) + DRIFT_WEIGHT * abs(c - TARGET_CENTROID)

    best = min(cands, key=cost)
    return best, sum(best) / len(best)


def voice_progression(chords: list[Chord]) -> list[list[int]]:
    """Voice a whole progression, carrying the centroid forward."""
    out, prev = [], None
    for chord in chords:
        notes, prev = voice(chord, prev)
        out.append(notes)
    return out
