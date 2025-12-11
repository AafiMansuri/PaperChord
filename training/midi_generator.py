import mido
from mido import Message, MidiFile, MidiTrack
from typing import List

TICKS_PER_BEAT = 480 
BEATS_PER_CHORD = 4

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
    """Parse a chord name into root note and quality."""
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
    """Get the raw MIDI notes for a chord in the default 4th octave."""
    root, quality = parse_chord_structure(chord_name)
    
    try:
        base_note = NOTE_TO_MIDI[root]
        intervals = CHORD_FORMULAS[quality]
        return [base_note + interval for interval in intervals]
    except KeyError:
        print(f"Warning: Could not parse chord '{chord_name}'. Skipping.")
        return []

def get_optimal_notes(current_chord_name: str, previous_avg_pitch: float) -> (List[int], float):
    """Calculate the best octave for the current chord to minimize pitch jump."""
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
        avg_pitch = sum(best_notes) / len(best_notes)
        return best_notes, avg_pitch

    best_notes = min(options, key=lambda notes: abs((sum(notes)/len(notes)) - previous_avg_pitch))
    new_avg_pitch = sum(best_notes) / len(best_notes)
    return best_notes, new_avg_pitch


def create_midi_file(chord_names: List[str], filename: str = "output.mid"):
    """Generate a MIDI file with smart voice leading."""
    mid = MidiFile(ticks_per_beat=TICKS_PER_BEAT)
    track = MidiTrack()
    mid.tracks.append(track)

    prev_avg_pitch = None

    for chord in chord_names:
        notes, avg_pitch = get_optimal_notes(chord, prev_avg_pitch)

        if not notes:
            continue

        prev_avg_pitch = avg_pitch
        duration = TICKS_PER_BEAT * BEATS_PER_CHORD

        for note in notes:
            track.append(Message('note_on', note=note, velocity=80, time=0))

        track.append(Message('note_off', note=notes[0], velocity=80, time=duration))
        for note in notes[1:]:
            track.append(Message('note_off', note=note, velocity=80, time=0))

    mid.save(filename)
    print(f"Saved MIDI file: {filename}")

if __name__ == "__main__":
    test_progression = ["Cm", "Bdim", "Cm", "G"]
    create_midi_file(test_progression, "test_smart_voicing.mid")