"""Render one representative progression per genre for listening.

Run: python scripts/audition.py
Then open the files in a DAW and listen for:
  - chords jumping octaves between changes
  - muddy low-register 9th chords
  - whether dropping the 5th on 9th chords sounds better (spec open question)
"""
from pathlib import Path

from paperchord_core.midi_render import render
from paperchord_core.transpose import chord_name, realize_progression
from paperchord_core.types import Mode

OUT = Path("audition_out")
OUT.mkdir(exist_ok=True)

CASES = [
    ("trap_minor",     ["i", "iv", "i", "VI"],            0,  Mode.MINOR, "block",      140),
    ("trap_high_key",  ["i", "VI", "VII", "i"],           11, Mode.MINOR, "block",      140),
    ("pop_major",      ["I", "V", "vi", "IV"],            5,  Mode.MAJOR, "rhythmic_1", 120),
    ("pop_sus",        ["Isus4", "V", "vi7", "I6"],       0,  Mode.MAJOR, "strum",      118),
    ("pop_borrowed",   ["I", "bVII", "bVI", "iv"],        0,  Mode.MAJOR, "block",      112),
    ("rnb_ninths",     ["i9", "iv7", "VImaj7", "v7"],     7,  Mode.MINOR, "pulse",      88),
    ("rnb_dense",      ["Imaj9", "vi9", "ii7", "V9"],     0,  Mode.MAJOR, "pulse",      92),
    ("minor_cadence",  ["i7", "iv7", "V7", "i"],          0,  Mode.MINOR, "block",      100),
]

for name, syms, key_pc, mode, style, bpm in CASES:
    chords = realize_progression(syms, key_pc, mode)
    names = [chord_name(c, key_pc, mode) for c in chords]
    path = OUT / f"{name}.mid"
    render(chords, str(path), style=style, bpm=bpm)
    print(f"{name:15s} {' '.join(syms):34s} -> {' '.join(names)}")
    print(f"{'':15s} {path}")
