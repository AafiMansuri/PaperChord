"""Core data types for the PaperChord theory engine."""
from dataclasses import dataclass
from enum import Enum


class Mode(Enum):
    MAJOR = "major"
    MINOR = "minor"


@dataclass(frozen=True)
class ChordSymbol:
    """A parsed Roman numeral chord symbol, independent of any key."""
    raw: str
    degree: int          # 1-7
    accidental: int      # -1 flat, 0 natural, +1 sharp
    is_upper: bool       # True = major third, False = minor third
    suffix: str          # "" | "7" | "maj7" | "9" | ...


@dataclass(frozen=True)
class Chord:
    """A chord placed in a concrete key. Intervals are from the root and
    are NOT reduced mod 12 -- a 9th's 14 must stay above the octave."""
    symbol: ChordSymbol
    root_pc: int                      # 0-11
    intervals: tuple[int, ...]
    letter_offsets: tuple[int, ...]   # letters above root, for spelling
