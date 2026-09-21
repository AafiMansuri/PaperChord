import mido
import pytest

from paperchord_core.midi_render import BAR_TICKS, STYLES, render
from paperchord_core.transpose import realize_progression
from paperchord_core.types import Mode


@pytest.fixture
def progression():
    return realize_progression(["i9", "iv7", "VImaj7", "v7"], 0, Mode.MINOR)


def test_writes_a_readable_file(tmp_path, progression):
    out = tmp_path / "t.mid"
    render(progression, str(out))
    mid = mido.MidiFile(str(out))
    assert len(mid.tracks) >= 1
    note_ons = [m for tr in mid.tracks for m in tr if m.type == "note_on"]
    tempos = [m for tr in mid.tracks for m in tr if m.type == "set_tempo"]
    assert note_ons
    assert len(tempos) == 1


def test_writes_tempo_from_bpm(tmp_path, progression):
    """bpm_range was carried through the schema and never used, leaving
    every file at the default 120."""
    out = tmp_path / "t.mid"
    render(progression, str(out), bpm=88)
    mid = mido.MidiFile(str(out))
    tempos = [m for tr in mid.tracks for m in tr if m.type == "set_tempo"]
    assert tempos, "no set_tempo message written"
    assert round(mido.tempo2bpm(tempos[0].tempo)) == 88


EXPECTED_NOTE_ON_COUNTS = {
    "block": 17,
    "strum": 17,
    "pulse": 68,
    "rhythmic_1": 55,
    "rhythmic_2": 42,
}


@pytest.mark.parametrize("style", STYLES)
def test_every_style_produces_notes(tmp_path, progression, style):
    out = tmp_path / f"{style}.mid"
    render(progression, str(out), style=style)
    mid = mido.MidiFile(str(out))
    ons = [m for tr in mid.tracks for m in tr if m.type == "note_on"]
    assert len(ons) == EXPECTED_NOTE_ON_COUNTS[style]


@pytest.mark.parametrize("style", STYLES)
def test_note_on_off_are_balanced(tmp_path, progression, style):
    out = tmp_path / f"{style}.mid"
    render(progression, str(out), style=style)
    mid = mido.MidiFile(str(out))
    ons = sum(1 for tr in mid.tracks for m in tr if m.type == "note_on")
    offs = sum(1 for tr in mid.tracks for m in tr if m.type == "note_off")
    assert ons == offs


def test_unknown_style_raises(tmp_path, progression):
    with pytest.raises(ValueError):
        render(progression, str(tmp_path / "t.mid"), style="nope")


@pytest.mark.parametrize("style", STYLES)
def test_rendered_pitches_respect_the_midi_floor(tmp_path, progression, style):
    """voicing enforces MIDI_LO on voiced chords, but rhythmic styles drop the
    bass an octave. That must not breach the floor."""
    from paperchord_core.voicing import MIDI_LO
    out = tmp_path / f"{style}.mid"
    render(progression, str(out), style=style)
    mid = mido.MidiFile(str(out))
    pitches = [m.note for tr in mid.tracks for m in tr if m.type == "note_on"]
    assert pitches and min(pitches) >= MIDI_LO


@pytest.mark.parametrize("style", STYLES)
def test_bar_length_is_pinned_per_chord(tmp_path, progression, style):
    """Each chord must occupy exactly BAR_TICKS of note time, so a 4-chord
    progression totals 4 * BAR_TICKS ticks of note time."""
    out = tmp_path / f"{style}.mid"
    render(progression, str(out), style=style)
    mid = mido.MidiFile(str(out))
    total = sum(
        m.time
        for tr in mid.tracks
        for m in tr
        if m.type in ("note_on", "note_off")
    )
    assert total == len(progression) * BAR_TICKS, (style, total)
