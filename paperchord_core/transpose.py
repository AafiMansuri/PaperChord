"""Transposition: place a key-agnostic chord symbol into a concrete key.

Chord quality comes from the symbol. It is never re-derived from the scale
degree -- that was the defect that made extensions inexpressible and
silently rewrote the model's predictions.
"""
from .chord_vocab import FORMULAS, parse
from .note_spelling import (
    LETTERS, MAJOR_STEPS, MINOR_STEPS, scale_spelling, spell_pc,
)
from .types import Chord, ChordSymbol, Mode


def realize(symbol: ChordSymbol, key_root_pc: int, mode: Mode) -> Chord:
    """Place a chord symbol in a key. Degrees are mode-relative."""
    steps = MAJOR_STEPS if mode is Mode.MAJOR else MINOR_STEPS
    root_pc = (key_root_pc + steps[symbol.degree - 1] + symbol.accidental) % 12
    intervals, letter_offsets = FORMULAS[(symbol.is_upper, symbol.suffix)]
    return Chord(
        symbol=symbol,
        root_pc=root_pc,
        intervals=intervals,
        letter_offsets=letter_offsets,
    )


def _root_letter(chord: Chord, key_root_pc: int, mode: Mode) -> str:
    """The letter the chord root is spelled with, taken from the key's scale.

    An accidental keeps the letter and shifts only the pitch: bVI in C major
    sits on degree 6, whose letter is A, so it spells Ab -- not G#.
    """
    return scale_spelling(key_root_pc, mode)[chord.symbol.degree - 1][0]


def chord_tones(chord: Chord, key_root_pc: int, mode: Mode) -> list[str]:
    """Spelled chord tones, by stacking letters up from the root.

    A key-signature lookup alone cannot do this: V in F# minor is C#-E#-G#
    and E# never appears in F# minor's key signature.
    """
    root_letter = _root_letter(chord, key_root_pc, mode)
    start = LETTERS.index(root_letter)
    return [
        spell_pc((chord.root_pc + iv) % 12, LETTERS[(start + off) % 7])
        for iv, off in zip(chord.intervals, chord.letter_offsets)
    ]


def chord_name(chord: Chord, key_root_pc: int, mode: Mode) -> str:
    """Display name: root spelling plus a quality fragment."""
    root = chord_tones(chord, key_root_pc, mode)[0]
    suffix = chord.symbol.suffix
    if suffix in ("dim", "dim7", "m7b5"):
        # these suffixes are lowercase-only and already encode minor quality
        return f"{root}{suffix}"
    if suffix in ("sus2", "sus4", "add9", "maj7", "maj9", "6"):
        prefix = "" if chord.symbol.is_upper else "m"
        return f"{root}{prefix}{suffix}"
    if suffix == "":
        return root if chord.symbol.is_upper else f"{root}m"
    # "7" and "9": uppercase is dominant (G7), lowercase is minor (Gm7)
    return f"{root}{'' if chord.symbol.is_upper else 'm'}{suffix}"


def realize_progression(
    symbols: list[str], key_root_pc: int, mode: Mode
) -> list[Chord]:
    """Realize a whole progression. Raises ValueError on any bad symbol."""
    return [realize(parse(s), key_root_pc, mode) for s in symbols]
