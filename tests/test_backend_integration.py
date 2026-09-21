"""The backend must produce chords and MIDI through paperchord_core only."""
from pathlib import Path

from paperchord_core.midi_render import STYLES, render
from paperchord_core.transpose import chord_name, realize_progression
from paperchord_core.types import Mode


def test_end_to_end_progression_to_midi(tmp_path):
    chords = realize_progression(["i9", "iv7", "VImaj7", "v7"], 0, Mode.MINOR)
    names = [chord_name(c, 0, Mode.MINOR) for c in chords]
    assert names == ["Cm9", "Fm7", "Abmaj7", "Gm7"]

    out = tmp_path / "gen.mid"
    render(chords, str(out), style="block", bpm=88)
    assert out.exists() and out.stat().st_size > 0


def test_no_duplicate_engine_files_remain():
    root = Path(__file__).resolve().parent.parent
    stale = [
        "backend/app/music_theory_rules.py",
        "backend/app/midi_generator.py",
        "training/music_theory_rules.py",
        "training/data_generation/music_theory_rules.py",
        "training/midi_generator.py",
    ]
    present = [p for p in stale if (root / p).exists()]
    assert not present, f"duplicate engine copies still present: {present}"


def test_every_frontend_style_value_is_accepted_by_the_engine():
    """The UI's style values must all be renderable.

    Regression guard: the UI offered "basic" while the engine accepted only
    "block", and the old permissive fallback that hid this was deleted. Every
    generation request on the default path returned HTTP 500.
    """
    import re
    root = Path(__file__).resolve().parent.parent
    tsx = (root / "frontend" / "src" / "components" / "control-panel.tsx").read_text(
        encoding="utf-8"
    )
    block = re.search(r"const STYLES\s*=\s*\[(.*?)\]", tsx, re.S)
    assert block, "could not locate the STYLES array in control-panel.tsx"
    values = re.findall(r'value:\s*"([^"]+)"', block.group(1))
    assert values, "no style values parsed from control-panel.tsx"
    unknown = [v for v in values if v not in STYLES]
    assert not unknown, f"UI offers styles the engine rejects: {unknown}"


def test_handler_path_renders_every_ui_style(tmp_path):
    """Mirror main.py's per-candidate path for each UI style value."""
    import re
    from paperchord_core.chord_vocab import MODE_TOKENS

    root = Path(__file__).resolve().parent.parent
    tsx = (root / "frontend" / "src" / "components" / "control-panel.tsx").read_text(
        encoding="utf-8"
    )
    block = re.search(r"const STYLES\s*=\s*\[(.*?)\]", tsx, re.S)
    values = re.findall(r'value:\s*"([^"]+)"', block.group(1))

    NOTE_NAME_TO_PC = {
        "C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5,
        "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11,
    }

    for style in values:
        for decoded, key_root, key_type in [
            ("i iv i VI", "C", "minor"),
            ("I V vi IV", "F", "major"),
            ("<minor> i9 iv7 VImaj7 v7", "F#", "minor"),
        ]:
            roman_list = decoded.split()
            if roman_list and roman_list[0] in MODE_TOKENS:
                mode = Mode.MAJOR if roman_list[0] == MODE_TOKENS[0] else Mode.MINOR
                roman_list = roman_list[1:]
            else:
                mode = Mode.MAJOR if key_type == "major" else Mode.MINOR
            assert len(roman_list) == 4
            pc = NOTE_NAME_TO_PC[key_root]
            chords = realize_progression(roman_list, pc, mode)
            assert [chord_name(c, pc, mode) for c in chords]
            out = tmp_path / f"{style}_{key_root}_{key_type}.mid"
            render(chords, str(out), style=style, bpm=90)
            assert out.stat().st_size > 0


def test_main_note_name_to_pc_matches_reference():
    """Parse main.py's NOTE_NAME_TO_PC as source text rather than importing it.

    Importing backend.app.main pulls in torch and transformers, which costs
    ~4s and emits third-party DeprecationWarnings. The engine's tests must not
    depend on the ML stack.
    """
    import ast
    import re

    root = Path(__file__).resolve().parent.parent
    src = (root / "backend" / "app" / "main.py").read_text(encoding="utf-8")
    match = re.search(r"NOTE_NAME_TO_PC\s*=\s*(\{.*?\})", src, re.S)
    assert match, "could not locate NOTE_NAME_TO_PC in backend/app/main.py"
    mapping = ast.literal_eval(match.group(1))

    expected = {
        "C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5,
        "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11,
    }
    assert mapping == expected
