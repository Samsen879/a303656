"""Exact two-cut replay for the clipped first-moment geometry."""

from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from pathlib import Path

from bit_onset_verify import floor_controls, report
from dyadic_support import q20_split
from endpoint_budget import TARGET, endpoint_budget, first_passing_bit_length
from first_geometry import first_geometry_bound, geometry_constants, native_geometry_controls
from phase_bounds import first_cost
from projected_prefix import projected_coefficients
from rankin_bound import short_split
from signed_endpoint import conditional_rows, drop_prefix_cost, first_difference_cap
from verify import ledger_inputs, show


def audit_pins():
    root = Path(__file__).resolve().parent
    sources = root / "sources"
    manifest = (sources / "SIGNED_ENDPOINT_SHA256SUMS.txt").read_bytes()
    assert sha256(manifest).hexdigest() == "2593d38a71e2f49ae88d6a5baab0c5f89f7a627c96a4c6488f2a42d55c280884"
    renamed = {"PROOF.md", "ROOT_REPLAY.txt", "SOURCES.md", "endpoint_budget.py"}
    for line in manifest.decode().splitlines():
        digest, name = line.split("  ")
        path = sources / f"SIGNED_ENDPOINT_{name}" if name in renamed else root / name
        assert sha256(path.read_bytes()).hexdigest() == digest, name


def main():
    assert __debug__
    audit_pins()
    floor_controls()
    _, split = q20_split()
    inputs, limit = ledger_inputs(geometry_block=18, with_weighted_prefix=True)
    weights, scores = inputs[:2]
    clocks = projected_coefficients(inputs[4])
    inputs = (*inputs[:4], clocks)
    geometry = geometry_constants(weights)
    native_geometry_controls(weights, geometry)
    print("Native clipped and affine inequalities on both cuts, signed failure and terminal-rotation negative control PASS.", flush=True)
    for name,value in zip(("3-terminal rotation upper","5-terminal rotation upper",
                           "opposing 5 head/cycle surcharge","opposing 3 head/cycle surcharge"),geometry):
        show(name,value)
    rows = conditional_rows(scores[0])

    @cache
    def evaluate(B, use_geometry=True):
        drop = sum(drop_prefix_cost(B, scores[0], clocks, rows).values())
        difference = first_difference_cap(B, weights)
        improved = first_geometry_bound(B, weights, geometry)[0] if use_geometry else None
        return endpoint_budget(B, inputs, limit, split, drop_prefix=drop,
                               first_difference=difference, support_first=improved)

    lo, hi = first_passing_bit_length(evaluate, 2**18, 2**19-1)
    print(f"Adjacent support and joint threshold: fail={lo}, pass={hi}.", flush=True)
    assert (lo, hi) == (378559, 378560)
    assert F("-0.000000000004662240") <= evaluate(lo).slack <= F("-0.000000000004662239")
    assert F("0.000000000002166137") <= evaluate(hi).slack <= F("0.000000000002166138")
    assert F("0.000016239424296217") <= evaluate(hi).margin <= F("0.000016239424296218")
    assert evaluate(lo).slack < 0 < evaluate(hi).slack
    assert evaluate(lo).margin > 0 and evaluate(hi).margin > 0
    old_fail, old_pass = evaluate(404539, False), evaluate(404540, False)
    assert F("-0.000000000004747649") <= old_fail.slack <= F("-0.000000000004747648")
    assert F("0.000000000001631716") <= old_pass.slack <= F("0.000000000001631717")
    for B in (2**18, lo, hi, 404540, 2**19, 2**20):
        new, old = evaluate(B), evaluate(B, False)
        assert new.weighted_charges == old.weighted_charges and new.margin == old.margin
        assert new.weighted_first > old.weighted_first
        report(B,new)
    assert all(evaluate(B).slack > 0 and evaluate(B).margin > 0 for B in (hi,2**19,2**20))
    _, breakdown = first_geometry_bound(hi, weights, geometry)
    for label,value in breakdown.items():
        show("  First geometry "+label,value)
    show("Old support room at the new passing bit length", evaluate(hi, False).slack)
    show("New first lower gain at the passing bit length", evaluate(hi).weighted_first-evaluate(hi, False).weighted_first)

    # Keep the existing near charge at the q=18 floor and grant the first
    # moment its certified upper bound. Waive every other finite second charge.
    B = 2**18
    _, _, first_upper, _, _ = first_cost(18, weights, log_floor=B)
    near = evaluate(B).weighted_charges["typed harmonic"]
    generous = 60*first_upper**2 / ((1+F(1,2**40))*TARGET)-inputs[2][2]-near
    assert F("-0.000000077988723528") <= generous <= F("-0.000000077988723527")
    show("q=18 floor room with first upper and only the near allowance", generous)
    bridge = endpoint_budget(2**21, inputs, limit, short_split())
    assert bridge.slack > 0 and bridge.margin > 0
    print(f"Both exact cuts jointly clear 86.8% and finite weighted improvement for every real X >= 2^{hi}.", flush=True)


if __name__ == "__main__":
    main()
