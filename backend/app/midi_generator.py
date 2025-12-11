import mido
import random
from mido import Message, MidiFile, MidiTrack
from typing import List

TICKS_PER_BEAT = 480
BEATS_PER_CHORD = 4
TOTAL_BAR_TICKS = TICKS_PER_BEAT * BEATS_PER_CHORD

NOTE_TO_MIDI = {
    'C': 60, 'C#': 61, 'Db': 61, 'D': 62, 'D#': 63, 'Eb': 63,
    'E': 64, 'F': 65, 'F#': 66, 'Gb': 66, 'G': 67, 'G#': 68,
    'Ab': 68, 'A': 69, 'A#': 70, 'Bb': 70, 'B': 71
}

CHORD_FORMULAS = {
    "maj": [0, 4, 7],
    "min": [0, 3, 7],
    "dim": [0, 3, 6],
}

def parse_chord_structure(chord_name: str):
    if len(chord_name) > 1 and chord_name[1] in ['#', 'b']:
        root = chord_name[:2]
        remainder = chord_name[2:]
    else:
        root = chord_name[:1]
        remainder = chord_name[1:]

    if remainder == "m":
        quality = "min"
    elif remainder == "dim":
        quality = "dim"
    else:
        quality = "maj"
    return root, quality

def get_base_midi_notes(chord_name: str) -> List[int]:
    root, quality = parse_chord_structure(chord_name)
    try:
        base_note = NOTE_TO_MIDI[root]
        intervals = CHORD_FORMULAS[quality]
        return [base_note + interval for interval in intervals]
    except KeyError:
        return []

def get_optimal_notes(current_chord_name: str, previous_avg_pitch: float):
    """Smart voice leading: keeps chords close together."""
    base_notes = get_base_midi_notes(current_chord_name)
    if not base_notes:
        return [], previous_avg_pitch

    options = [
        [n - 12 for n in base_notes],
        base_notes,
        [n + 12 for n in base_notes]
    ]

    if previous_avg_pitch is None:
        best_notes = base_notes
    else:
        best_notes = min(options, key=lambda notes: abs((sum(notes)/len(notes)) - previous_avg_pitch))
    
    new_avg_pitch = sum(best_notes) / len(best_notes)
    return best_notes, new_avg_pitch

def apply_style(notes: List[int], total_ticks: int, style: str = "block") -> List[Message]:
    messages = []
    velocity = 90
    notes = sorted(notes) 
    
    if not notes: return []

    if style == "strum":
        strum_speed = 25 
        for i, note in enumerate(notes):
            delta = 0 if i == 0 else strum_speed
            messages.append(Message('note_on', note=note, velocity=velocity, time=delta))
        
        strum_duration = strum_speed * (len(notes) - 1)
        sustain = total_ticks - strum_duration
        
        messages.append(Message('note_off', note=notes[0], velocity=velocity, time=sustain))
        for note in notes[1:]:
            messages.append(Message('note_off', note=note, velocity=velocity, time=0))

    elif style == "pulse":
        steps = 4
        step_ticks = int(total_ticks / steps)

        for i in range(steps):
            for note in notes:
                messages.append(Message('note_on', note=note, velocity=velocity, time=0))

            for j, note in enumerate(notes):
                delta = step_ticks if j == 0 else 0
                messages.append(Message('note_off', note=note, velocity=velocity, time=delta))

    elif style == "rhythmic_2":
        steps = 4
        step_ticks = int(total_ticks / steps)
        
        for i in range(steps):
            is_bass_beat = (i % 2 == 0)
            current_notes = [notes[0] - 12] if is_bass_beat else notes
            vel = 100 if is_bass_beat else 85

            for j, note in enumerate(current_notes):
                messages.append(Message('note_on', note=note, velocity=vel, time=0))
            
            for j, note in enumerate(current_notes):
                delta = step_ticks if j == 0 else 0
                messages.append(Message('note_off', note=note, velocity=vel, time=delta))


    elif style == "rhythmic_1":
        step_ticks = int(total_ticks / 4)
        
        bass_note = notes[0] - 12
        messages.append(Message('note_on', note=bass_note, velocity=100, time=0))
        messages.append(Message('note_off', note=bass_note, velocity=100, time=step_ticks))
        
        for i in range(3):
            for j, note in enumerate(notes):
                messages.append(Message('note_on', note=note, velocity=85, time=0))
            
            messages.append(Message('note_off', note=notes[0], velocity=85, time=step_ticks))
            for note in notes[1:]:
                messages.append(Message('note_off', note=note, velocity=85, time=0))

    else:
        for note in notes:
            messages.append(Message('note_on', note=note, velocity=velocity, time=0))
        messages.append(Message('note_off', note=notes[0], velocity=velocity, time=total_ticks))
        for note in notes[1:]:
            messages.append(Message('note_off', note=note, velocity=velocity, time=0))
            
    return messages


def create_midi_file(chord_names: List[str], filename: str = "output.mid", style: str = "block"):
    mid = MidiFile(ticks_per_beat=TICKS_PER_BEAT)
    track = MidiTrack()
    mid.tracks.append(track)

    prog = 0
    if style == "strum":
        prog = 25

    track.append(Message('program_change', program=prog, time=0))

    print(f"🎹 Generating MIDI ({style}): {filename}")

    prev_avg_pitch = None

    for chord in chord_names:
        notes, avg_pitch = get_optimal_notes(chord, prev_avg_pitch)
        if not notes:
            continue
        prev_avg_pitch = avg_pitch

        duration = TOTAL_BAR_TICKS
        style_msgs = apply_style(notes, duration, style)

        for msg in style_msgs:
            track.append(msg)

    mid.save(filename)