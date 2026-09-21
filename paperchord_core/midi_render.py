"""Write voiced chords to a MIDI file.

Takes structured Chord objects and pre-voiced MIDI notes. The old
implementation returned display strings from transposition and re-parsed
them here, which was fragile for triads and ambiguous for extensions
("C#m7b5").
"""
import mido
from mido import Message, MidiFile, MidiTrack

from .types import Chord
from .voicing import MIDI_LO, voice_progression

TICKS_PER_BEAT = 480
BEATS_PER_CHORD = 4
BAR_TICKS = TICKS_PER_BEAT * BEATS_PER_CHORD

STYLES = ("block", "strum", "pulse", "rhythmic_1", "rhythmic_2")

_PROGRAM = {"strum": 25}    # acoustic guitar for strum, piano otherwise


def _block(notes, ticks):
    msgs = [Message("note_on", note=n, velocity=90, time=0) for n in notes]
    msgs.append(Message("note_off", note=notes[0], velocity=90, time=ticks))
    msgs += [Message("note_off", note=n, velocity=90, time=0) for n in notes[1:]]
    return msgs


def _strum(notes, ticks):
    speed = 25
    msgs = [
        Message("note_on", note=n, velocity=90, time=0 if i == 0 else speed)
        for i, n in enumerate(notes)
    ]
    sustain = max(ticks - speed * (len(notes) - 1), 1)
    msgs.append(Message("note_off", note=notes[0], velocity=90, time=sustain))
    msgs += [Message("note_off", note=n, velocity=90, time=0) for n in notes[1:]]
    return msgs


def _pulse(notes, ticks):
    step = ticks // 4
    msgs = []
    for _ in range(4):
        msgs += [Message("note_on", note=n, velocity=90, time=0) for n in notes]
        msgs.append(Message("note_off", note=notes[0], velocity=90, time=step))
        msgs += [Message("note_off", note=n, velocity=90, time=0) for n in notes[1:]]
    return msgs


def _rhythmic_1(notes, ticks):
    step = ticks // 4
    bass = max(notes[0] - 12, MIDI_LO)
    msgs = [
        Message("note_on", note=bass, velocity=100, time=0),
        Message("note_off", note=bass, velocity=100, time=step),
    ]
    for _ in range(3):
        msgs += [Message("note_on", note=n, velocity=85, time=0) for n in notes]
        msgs.append(Message("note_off", note=notes[0], velocity=85, time=step))
        msgs += [Message("note_off", note=n, velocity=85, time=0) for n in notes[1:]]
    return msgs


def _rhythmic_2(notes, ticks):
    step = ticks // 4
    msgs = []
    for i in range(4):
        on_beat = i % 2 == 0
        current = [max(notes[0] - 12, MIDI_LO)] if on_beat else notes
        vel = 100 if on_beat else 85
        msgs += [Message("note_on", note=n, velocity=vel, time=0) for n in current]
        msgs.append(Message("note_off", note=current[0], velocity=vel, time=step))
        msgs += [
            Message("note_off", note=n, velocity=vel, time=0) for n in current[1:]
        ]
    return msgs


_RENDERERS = {
    "block": _block, "strum": _strum, "pulse": _pulse,
    "rhythmic_1": _rhythmic_1, "rhythmic_2": _rhythmic_2,
}


def render(
    chords: list[Chord], path: str, style: str = "block", bpm: int = 120
) -> None:
    """Voice and write a progression to a MIDI file."""
    if style not in _RENDERERS:
        raise ValueError(f"unknown style {style!r}; expected one of {STYLES}")

    mid = MidiFile(ticks_per_beat=TICKS_PER_BEAT)
    track = MidiTrack()
    mid.tracks.append(track)

    track.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(bpm), time=0))
    track.append(Message("program_change", program=_PROGRAM.get(style, 0), time=0))

    for notes in voice_progression(chords):
        for msg in _RENDERERS[style](sorted(notes), BAR_TICKS):
            track.append(msg)

    mid.save(path)
