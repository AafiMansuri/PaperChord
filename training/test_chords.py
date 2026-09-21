"""Manual sanity check. Run: python training/test_chords.py"""
from paperchord_core.midi_render import render
from paperchord_core.transpose import chord_name, realize_progression
from paperchord_core.types import Mode

CASES = [
    ("trap_dark",   ["i", "VI", "iv", "v"],          0, Mode.MINOR, "block"),
    ("pop_bright",  ["I", "V", "vi", "IV"],          5, Mode.MAJOR, "rhythmic_1"),
    ("rnb_lush",    ["i9", "iv7", "VImaj7", "v7"],   7, Mode.MINOR, "pulse"),
]

for name, syms, key_pc, mode, style in CASES:
    chords = realize_progression(syms, key_pc, mode)
    print(f"{name}: {[chord_name(c, key_pc, mode) for c in chords]}")
    render(chords, f"{name}.mid", style=style, bpm=90)
    print(f"  -> {name}.mid")
