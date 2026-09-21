import json
from pathlib import Path

import pytest

from paperchord_core.chord_vocab import parse
from paperchord_core.transpose import chord_name, chord_tones, realize
from paperchord_core.types import Mode

GOLDEN = Path(__file__).parent / "golden" / "chord_golden.json"
CASES = json.loads(GOLDEN.read_text(encoding="utf-8"))["cases"]
MODES = {"major": Mode.MAJOR, "minor": Mode.MINOR}


@pytest.mark.parametrize("case", CASES, ids=lambda c: f"{c['symbol']}@{c['key_pc']}{c['mode'][:3]}")
def test_golden_case(case):
    mode = MODES[case["mode"]]
    chord = realize(parse(case["symbol"]), case["key_pc"], mode)
    assert chord_tones(chord, case["key_pc"], mode) == case["tones"]
    assert chord_name(chord, case["key_pc"], mode) == case["name"]


def test_golden_covers_every_whitelist_symbol_in_every_mode():
    """Per-(symbol, mode) coverage. Degrees are mode-relative, so the same
    symbol denotes different pitches per mode and each needs its own case.
    The previous version checked FORMULAS coverage, which passed while 15
    whitelist symbols had no display-name assertion anywhere in the suite."""
    from paperchord_core.chord_vocab import MAJOR_WHITELIST, MINOR_WHITELIST
    need = {(s, "major") for s in MAJOR_WHITELIST} | {
        (s, "minor") for s in MINOR_WHITELIST
    }
    have = {(c["symbol"], c["mode"]) for c in CASES}
    missing = need - have
    assert not missing, f"whitelist symbols with no golden case: {sorted(missing)}"


def test_golden_covers_both_modes_and_multiple_keys():
    assert {c["mode"] for c in CASES} == {"major", "minor"}
    assert len({c["key_pc"] for c in CASES}) >= 5
