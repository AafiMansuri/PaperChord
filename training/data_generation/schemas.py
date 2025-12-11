"""
Data schemas for genre patterns and chord progressions.
"""
from dataclasses import dataclass
from typing import List, Tuple
from enum import Enum

class KeyType(Enum):
    """Musical key types."""
    MAJOR = "major"
    MINOR = "minor"

@dataclass(frozen=True)
class Pattern:
    """A single chord progression pattern."""
    id: str
    roman: List[str]
    description: str
    key_type: KeyType

@dataclass(frozen=True)
class GenreSpec:
    """Genre with its patterns."""
    name: str
    major_patterns: List[Pattern]
    minor_patterns: List[Pattern]
    bpm_range: Tuple[int, int]
    moods: List[str]

@dataclass(frozen=True)
class ChordProgression:
    """A concrete chord progression after transposition."""
    chords: List[str]
    pattern_id: str
    key: str
    genre: str 