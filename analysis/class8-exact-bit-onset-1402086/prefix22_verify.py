"""Offline verification of the physical class-8 q=22 prefix improvement."""

from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import re

from mass_prefix import DELETED_TV_26, HEAD_CYCLE_26, native_controls, retained_mass_charge
from phase_bounds import prefix_charge
from rankin_bound import short_split
from verify import LINEAR_26, TARGET, ledger_inputs, show, weighted_ledger

BLOCK = 22


def audit_pins():
    root = Path(__file__).resolve().parent
    sources = root / "sources"
    manifest = (sources / "RANKIN23_SHA256SUMS.txt").read_bytes()
    assert sha256(manifest).hexdigest() == "3148b3b8700715099f8bb04e79be2f210b592db20165a08cd58c70fef48cb20e"
    renamed = {"PROOF.md", "ROOT_REPLAY.txt", "SOURCES.md", "verify.py"}
    for line in manifest.decode().splitlines():
        digest, name = line.split("  ")
        path = sources / f"RANKIN23_{name}" if name in renamed else root / name
        assert sha256(path.read_bytes()).hexdigest() == digest, name

    body = (sources / "SIGNED_PREFIX_REPLAY.txt").read_text().split("Block floor q=27")[0]

    def upper(label):
        match = re.search(r"^  " + re.escape(label) + r" \[[^,]+, ([\d.]+)\]", body, re.M)
        return F(match[1])

    assert HEAD_CYCLE_26 == upper("Weighted prefix preperiod") + upper("Weighted prefix cycle rows")
    assert DELETED_TV_26 == upper("Weighted prefix deleted labels")
    assert HEAD_CYCLE_26 + DELETED_TV_26 == LINEAR_26


def main():
    assert __debug__
    audit_pins()
    # The pinned bit-support bound proves the same cap for all h<2^(2^24).
    split = short_split()
    assert 2**(BLOCK + 1) < 2**24
    inputs, limiting = ledger_inputs(geometry_block=BLOCK, with_weighted_prefix=True)
    weights, scores, _, _, clocks = inputs
    native_controls(weights)
    print("Native two-cut retained-mass and availability, shift-28 marks, and two kernel negative controls PASS.", flush=True)

    axis, deletion, improved = retained_mass_charge(BLOCK, scores[2], limiting, clocks)
    carried = prefix_charge(BLOCK, scores[2], clocks, LINEAR_26)
    show("Weighted limiting prefix energy", limiting)
    show("Raw exponent-rectangle excess", axis)
    show("Old TV deletion surcharge", DELETED_TV_26 * 2**(26-BLOCK))
    show("Retained-mass surcharge", deletion)
    assert carried == axis + DELETED_TV_26 * 2**(26-BLOCK)
    assert deletion < F("0.00000002")

    print("Baseline q=22 with carried short Rankin split, both cuts", flush=True)
    carried_support, carried_room = weighted_ledger(BLOCK, *inputs, tail_split=split)
    assert F("0.867450765731189955") <= carried_support <= F("0.867450765731189956")
    assert F("-0.000001435400218661") <= carried_room <= F("-0.000001435400218660")
    assert carried_support < TARGET and carried_room < 0

    print("Retained-mass q=22, both cuts", flush=True)
    support, room = weighted_ledger(BLOCK, *inputs, tail_split=split, weighted_prefix=improved)
    assert room == carried_room + carried - improved
    assert F("0.868714451360418653") <= support <= F("0.868714451360418654")
    assert F("0.000001864471878710") <= room <= F("0.000001864471878711")
    assert support > TARGET and room > 0

    print("Pinned q=23 bridge, both cuts", flush=True)
    bridge_support, bridge_room = weighted_ledger(BLOCK + 1, *inputs, tail_split=split)
    assert F("0.868240808490216098") <= bridge_support <= F("0.868240808490216099")
    assert bridge_room > 0
    show("Uniform class-8 lower bound for all real X >= 2^(2^22)", min(support, bridge_support))
    print("The carried q=23 half-line and the new q=22 block cover both cuts.", flush=True)


if __name__ == "__main__":
    main()
