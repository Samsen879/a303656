"""Offline audit for the class-8 integer bit-length endpoint certificate."""

from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from pathlib import Path

from endpoint_budget import TARGET, endpoint_budget, first_passing_bit_length
from finite_arithmetic import integer_availability
from mass_prefix import retained_mass_charge, native_controls
from rankin_bound import labelled_controls, short_split
from verify import ledger_inputs, show, weighted_ledger


def audit_pins():
    root = Path(__file__).resolve().parent
    sources = root / "sources"
    manifest = (sources / "PREFIX22_SHA256SUMS.txt").read_bytes()
    assert sha256(manifest).hexdigest() == "df01dd84bcdfe05c88635ee59220ff135339544cb330f87423dbbabb4eb8e51c"
    renamed = {"PROOF.md", "ROOT_REPLAY.txt", "SOURCES.md", "mass_prefix.py", "phase_bounds.py", "repeat_uniform.py"}
    for line in manifest.decode().splitlines():
        digest, name = line.split("  ")
        path = sources / f"PREFIX22_{name}" if name in renamed else root / name
        assert sha256(path.read_bytes()).hexdigest() == digest, name


def floor_controls():
    for b in (5, 17):
        for X, expected, widths in (
            (F(2**b) - F(1, 4), (b-1, b), (2**b-1, 2**b)),
            (F(2**b), (b, b+1), (2**b, 2**b)),
        ):
            u0, u1 = X // 1, (2 * X) // 1
            cuts = ((0, u0), (u0, u1))
            assert tuple(U.bit_length()-1 for _, U in cuts) == expected
            assert tuple(U-L for L, U in cuts) == widths
            for L, U in cuts:
                assert integer_availability(L, U, U) == 1
                assert integer_availability(L, U, U+1) == 0


def report(B, budget):
    print(f"Exact integer B floor {B}, q={B.bit_length()-1}", flush=True)
    show("  Weighted first lower", budget.weighted_first)
    show("  Unweighted first upper", budget.unweighted_first_upper)
    show("  Raw rectangle prefix", budget.raw_prefix)
    show("  Retained-mass surcharge", budget.deletion)
    for name, term in budget.weighted_charges.items():
        show(f"  Direct weighted {name}", term)
    show("  Room at 86.8%", budget.slack)
    show("  Actual weighted-versus-finite-unweighted quotient margin", budget.margin)
    show("  Certified class-8 support lower bound", budget.support)


def main():
    assert __debug__
    audit_pins()
    split = short_split()
    floor_controls()
    labelled_controls()
    inputs, limiting = ledger_inputs(geometry_block=20, with_weighted_prefix=True)
    native_controls(inputs[0])
    print("Native marks, two literal floor jumps, single endpoints, signed failure and retained-mass controls PASS.", flush=True)

    evaluate = cache(lambda B: endpoint_budget(B, inputs, limiting, split))
    print("Carried cubic-repeat comparison on the full q=21 block.", flush=True)
    coarse_prefix = retained_mass_charge(21, inputs[1][2], limiting, inputs[4])[2]
    carried_support, carried_room = weighted_ledger(21, *inputs, tail_split=split,
                                                     weighted_prefix=coarse_prefix)
    assert carried_support > TARGET and carried_room > 0

    floor = evaluate(2**20)
    charges = floor.weighted_charges
    room_with_only_dominant_terms = floor.slack + sum(charges.values()) - charges["prefix"] - charges["typed harmonic"]
    assert room_with_only_dominant_terms < F("-0.00000132")

    fail, start = first_passing_bit_length(evaluate, 2**20, 2**21)
    assert (fail, start) == (1402085, 1402086)
    assert F("-0.000000000001493391") <= evaluate(fail).slack <= F("-0.000000000001493390")
    assert F("0.000000000001149027") <= evaluate(start).slack <= F("0.000000000001149028")
    assert evaluate(start).margin >= F("0.000014428357777507")
    print(f"Adjacent integer bit-length threshold: fail={fail}, pass={start}.", flush=True)
    for B in (2**20, fail, start, 2**21):
        report(B, evaluate(B))
    assert evaluate(fail).support <= TARGET < evaluate(start).support
    assert evaluate(start).margin > 0 and evaluate(2**21).margin > 0
    assert evaluate(2**21).slack > carried_room

    print("Pinned q=22 bridge, both cuts", flush=True)
    prefix22 = retained_mass_charge(22, inputs[1][2], limiting, inputs[4])[2]
    replay22, room22 = weighted_ledger(22, *inputs, tail_split=split, weighted_prefix=prefix22)
    assert F("0.868714451360418653") <= replay22 <= F("0.868714451360418654")
    assert room22 > 0
    # The already-pinned s=23 half-line has support above 0.8682408084.
    assert evaluate(start).support < F("0.8682408084") < replay22
    print(f"Both cuts clear 86.8% for every real X >= 2^{start}.", flush=True)


if __name__ == "__main__":
    main()
