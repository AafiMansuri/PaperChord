"""
Music theory utilities for chord transposition and key handling.
"""
from typing import Dict, List, Tuple
from .schemas import KeyType

CHROMATIC_NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
MAJOR_SCALE_INTERVALS = [0, 2, 4, 5, 7, 9, 11]
MINOR_SCALE_INTERVALS = [0, 2, 3, 5, 7, 8, 10]
ROMAN_TO_DEGREE = {
    # Major scale degrees
    "I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7,
    # Minor scale degrees  
    "i": 1, "ii": 2, "iii": 3, "iv": 4, "v": 5, "vi": 6, "vii": 7
}

DEGREE_TO_CHORD_QUALITY = {
    # Major scale
    (1, KeyType.MAJOR): "maj",    # I
    (2, KeyType.MAJOR): "min",    # ii
    (3, KeyType.MAJOR): "min",    # iii
    (4, KeyType.MAJOR): "maj",    # IV
    (5, KeyType.MAJOR): "maj",    # V
    (6, KeyType.MAJOR): "min",    # vi
    (7, KeyType.MAJOR): "dim",    # viidim
    
    # Minor scale
    (1, KeyType.MINOR): "min",    # i
    (2, KeyType.MINOR): "dim",    # iidim
    (3, KeyType.MINOR): "maj",    # III
    (4, KeyType.MINOR): "min",    # iv
    (5, KeyType.MINOR): "min",    # v
    (6, KeyType.MINOR): "maj",    # VI
    (7, KeyType.MINOR): "maj",    # VII
}


def get_key_info(key_name: str) -> Tuple[int, KeyType]:
    """
    Parse key name and return root note index and key type.
    
    Args:
        key_name: e.g., "C major", "A minor", "F# major"
    
    Returns:
        (root_note_index, key_type)
    """
    parts = key_name.lower().split()
    root_note = parts[0].title()
    key_type_str = parts[1] if len(parts) > 1 else "major"
    
    if root_note == "Bb":
        root_note = "A#"
    elif root_note == "Eb":
        root_note = "D#"
    elif root_note == "Ab":
        root_note = "G#"
    elif root_note == "Db":
        root_note = "C#"
    elif root_note == "Gb":
        root_note = "F#"
    
    try:
        root_index = CHROMATIC_NOTES.index(root_note)
    except ValueError:
        raise ValueError(f"Invalid root note: {root_note}")
    
    key_type = KeyType.MAJOR if key_type_str == "major" else KeyType.MINOR
    
    return root_index, key_type


def get_scale_notes(root_index: int, key_type: KeyType) -> List[str]:
    """
    Get the notes in a scale given root and key type.
    
    Args:
        root_index: Root note index (0-11)
        key_type: Major or minor
    
    Returns:
        List of note names in the scale
    """
    intervals = MAJOR_SCALE_INTERVALS if key_type == KeyType.MAJOR else MINOR_SCALE_INTERVALS
    scale_notes = []
    
    for interval in intervals:
        note_index = (root_index + interval) % 12
        scale_notes.append(CHROMATIC_NOTES[note_index])
    
    return scale_notes


def roman_to_chord(roman_numeral: str, key_name: str) -> str:
    """
    SIMPLIFIED VERSION - NO EXTENSIONS
    Convert a Roman numeral to actual chord name.
    
    Args:
        roman_numeral: e.g., "i", "IV", "vi", "III"
        key_name: e.g., "C major", "A minor"
    
    Returns:
        Chord name, e.g., "Cm", "F", "Am", "E"
    """
    root_index, key_type = get_key_info(key_name)
    scale_notes = get_scale_notes(root_index, key_type)

    is_explicit_dim = roman_numeral.endswith("dim")

    clean_roman = roman_numeral.replace("dim", "")
    
    if clean_roman not in ROMAN_TO_DEGREE:
        raise ValueError(f"Invalid roman numeral: {roman_numeral} (parsed as {clean_roman})")
    
    degree = ROMAN_TO_DEGREE[clean_roman]
    
    root_note = scale_notes[degree - 1]
    
    if is_explicit_dim:
        return root_note + "dim"
    else:
        chord_quality = DEGREE_TO_CHORD_QUALITY[(degree, key_type)]
        
        if chord_quality == "maj":
            return root_note
        elif chord_quality == "min":
            return root_note + "m"
        elif chord_quality == "dim":
            return root_note + "dim"
        else:
            return root_note

def transpose_progression(roman_numerals: List[str], key_name: str) -> List[str]:
    """
    Transpose a Roman numeral progression to a specific key.
    
    Args:
        roman_numerals: List of Roman numerals, e.g., ["i", "iv", "i", "VI"]
        key_name: Target key, e.g., "C minor"
    
    Returns:
        List of chord names, e.g., ["Cm", "Fm", "Cm", "Ab"]
    """
    return [roman_to_chord(roman, key_name) for roman in roman_numerals]


def test_transposition():
    """Test the transposition logic with some examples."""
    print("Testing key transposition...")
    
    progression = ["I", "V", "vi", "IV"]
    key = "C major"
    chords = transpose_progression(progression, key)
    print(f"{progression} in {key}: {chords}")
    
    progression = ["i", "iv", "i", "VI"]
    key = "A minor"
    chords = transpose_progression(progression, key)
    print(f"{progression} in {key}: {chords}")
    
    trap_pattern = ["i", "iv", "i", "VI"]
    for key in ["C minor", "F minor", "G minor"]:
        chords = transpose_progression(trap_pattern, key)
        print(f"Trap pattern {trap_pattern} in {key}: {chords}")


if __name__ == "__main__":
    test_transposition()
