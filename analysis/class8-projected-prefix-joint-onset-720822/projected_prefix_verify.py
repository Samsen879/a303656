"""Verify the projected-cycle prefix and the original finite comparison."""

from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from pathlib import Path

from bit_onset_verify import floor_controls, report
from dyadic_support import q20_split
from endpoint_budget import TARGET, endpoint_budget
from mass_prefix import retained_mass_charge, native_controls
from projected_prefix import native_projection_control, projected_coefficients
from rankin_bound import short_split
from verify import ledger_inputs, show


def audit_pins():
    root = Path(__file__).resolve().parent
    sources = root / "sources"
    manifest = (sources / "DYADIC20_SHA256SUMS.txt").read_bytes()
    assert sha256(manifest).hexdigest() == "8459b9963063eb8b81b6368e85272a1cad979a7c47f20decd35788e0420de56c"
    renamed = {"PROOF.md", "ROOT_REPLAY.txt", "SOURCES.md", "endpoint_budget.py", "repeat_uniform.py"}
    for line in manifest.decode().splitlines():
        digest, name = line.split("  ")
        path = sources / f"DYADIC20_{name}" if name in renamed else root / name
        assert sha256(path.read_bytes()).hexdigest() == digest, name


def find_first(evaluate, test):
    """First passing integer, checking the distinct dyadic blocks in order."""
    for q in (18, 19, 20):
        lo, hi = 2**q, 2**(q+1)-1
        if test(evaluate(lo)):
            return lo
        if not test(evaluate(hi)):
            continue
        while hi-lo > 1:
            mid = (lo+hi)//2
            if test(evaluate(mid)):
                hi = mid
            else:
                lo = mid
        return hi
    raise AssertionError("No passing bit length in the proved interval")


def main():
    assert __debug__
    audit_pins()
    _, tail = q20_split()
    inputs, limiting = ledger_inputs(geometry_block=18, with_weighted_prefix=True)
    native_controls(inputs[0])
    native_projection_control(inputs[0])
    floor_controls()
    print("Both literal cuts, exact signed product terms at r=7 and 9, true head marks, and joint-period negative control PASS.", flush=True)

    old_clocks = inputs[4]
    new_clocks = projected_coefficients(old_clocks)
    new_inputs = (*inputs[:4], new_clocks)
    for degree, (old, new) in enumerate(zip(old_clocks[2], new_clocks[2]), 2):
        show(f"Degree {degree} old rectangle coefficient", old)
        show(f"Degree {degree} projected rectangle coefficient", new)
    evaluate = cache(lambda B: endpoint_budget(B, new_inputs, limiting, tail))
    support = lambda b: b.slack > 0
    comparison = lambda b: b.margin > 0
    both = lambda b: support(b) and comparison(b)
    support_start = find_first(evaluate, support)
    start = find_first(evaluate, both)
    assert (support_start, start) == (404540, 720822)
    assert F("-0.000000000004747649") <= evaluate(support_start-1).slack <= F("-0.000000000004747648")
    assert F("0.000000000001631716") <= evaluate(support_start).slack <= F("0.000000000001631717")
    assert F("-0.000000000041161802") <= evaluate(start-1).margin <= F("-0.000000000041161801")
    assert F("0.000000000002198242") <= evaluate(start).margin <= F("0.000000000002198243")
    print(f"First passing support bit length: {support_start}.", flush=True)
    print(f"Adjacent joint threshold: fail={start-1}, pass={start}.", flush=True)
    assert support_start >= 2**18+1
    assert not support(evaluate(support_start-1)) and support(evaluate(support_start))
    assert not both(evaluate(start-1)) and both(evaluate(start))
    for B in sorted({support_start-1, support_start, start-1, start, 2**19, 2**20}):
        report(B, evaluate(B))

    for q in (18, 19, 20):
        if 2**q > support_start:
            assert support(evaluate(2**q))
        if 2**q > start:
            assert both(evaluate(2**q))
    old_fail = endpoint_budget(1160544, inputs, limiting, tail)
    old_pass = endpoint_budget(1160545, inputs, limiting, tail)
    assert F("-0.000000000000757678") <= old_fail.slack <= F("-0.000000000000757677")
    assert F("0.000000000002884207") <= old_pass.slack <= F("0.000000000002884208")
    orig_raw = retained_mass_charge(20, inputs[1][2], limiting, old_clocks, log_floor=1160545)[0]
    new_raw = evaluate(1160545).raw_prefix
    show("Old raw rectangle excess at B=1160545", orig_raw)
    show("Projected raw rectangle excess at B=1160545", new_raw)
    assert F(119, 5) * new_raw < orig_raw
    bridge = endpoint_budget(2**21, inputs, limiting, short_split())
    assert F("0.868422066036856043") <= bridge.support <= F("0.868422066036856044")
    assert both(bridge)
    assert evaluate(start).support > TARGET and 0 < evaluate(start).margin
    print(f"Both original cuts clear 86.8% and the finite comparison for every real X >= 2^{start}.", flush=True)


if __name__ == "__main__":
    main()
