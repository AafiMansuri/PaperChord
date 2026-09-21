"""Display-layer note spelling.

Internals elsewhere use pitch-class integers. This module exists only to
produce names a musician would recognise. A chromatic-index representation
misspells 12 of 24 keys -- C minor shows D# where every chart prints Eb.

Spelling is derived by letter-stepping, not by table lookup of every note:
a scale uses seven consecutive letters, and each accidental is whatever
makes its letter match the required pitch.
"""
from .types import Mode

LETTERS = "CDEFGAB"

_LETTER_PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
_ACCIDENTALS = {-2: "bb", -1: "b", 0: "", 1: "#", 2: "##"}

MAJOR_STEPS = (0, 2, 4, 5, 7, 9, 11)
MINOR_STEPS = (0, 2, 3, 5, 7, 8, 10)

# Conventional tonic spelling per key, chosen for the smaller key signature.
# Eb minor over D# minor (both 6 accidentals) because Eb minor is standard.
TONIC_LETTER: dict[tuple[int, Mode], str] = {
    (0,  Mode.MAJOR): "C",  (1,  Mode.MAJOR): "Db", (2,  Mode.MAJOR): "D",
    (3,  Mode.MAJOR): "Eb", (4,  Mode.MAJOR): "E",  (5,  Mode.MAJOR): "F",
    (6,  Mode.MAJOR): "F#", (7,  Mode.MAJOR): "G",  (8,  Mode.MAJOR): "Ab",
    (9,  Mode.MAJOR): "A",  (10, Mode.MAJOR): "Bb", (11, Mode.MAJOR): "B",
    (0,  Mode.MINOR): "C",  (1,  Mode.MINOR): "C#", (2,  Mode.MINOR): "D",
    (3,  Mode.MINOR): "Eb", (4,  Mode.MINOR): "E",  (5,  Mode.MINOR): "F",
    (6,  Mode.MINOR): "F#", (7,  Mode.MINOR): "G",  (8,  Mode.MINOR): "G#",
    (9,  Mode.MINOR): "A",  (10, Mode.MINOR): "Bb", (11, Mode.MINOR): "B",
}


def spell_pc(pc: int, letter: str) -> str:
    """Spell pitch class `pc` using `letter`, choosing the accidental.

    spell_pc(5, "E") == "E#"   -- F# minor's raised seventh
    spell_pc(9, "B") == "Bbb"  -- C dim7's diminished seventh

    Raises ValueError if the pair needs more than a double accidental
    (bb/##) to spell -- e.g. a tritone from the letter's natural pitch.
    """
    diff = (pc - _LETTER_PC[letter]) % 12
    if diff > 6:
        diff -= 12
    if diff not in _ACCIDENTALS:
        raise ValueError(f"cannot spell pitch class {pc} as letter {letter!r}")
    return letter + _ACCIDENTALS[diff]


def scale_spelling(root_pc: int, mode: Mode) -> list[str]:
    """The seven spelled degrees of a key, using all seven letters once."""
    tonic = TONIC_LETTER[(root_pc, mode)]
    start = LETTERS.index(tonic[0])
    steps = MAJOR_STEPS if mode is Mode.MAJOR else MINOR_STEPS
    return [
        spell_pc((root_pc + step) % 12, LETTERS[(start + i) % 7])
        for i, step in enumerate(steps)
    ]
