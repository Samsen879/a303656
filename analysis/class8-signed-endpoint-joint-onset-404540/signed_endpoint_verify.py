"""Offline verification of the coupled signed class-8 quotient comparison."""

from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from pathlib import Path

from bit_onset_verify import floor_controls
from dyadic_support import q20_split
from endpoint_budget import TARGET, endpoint_budget
from projected_prefix import projected_coefficients
from rankin_bound import short_split
from signed_endpoint import conditional_rows, drop_prefix_cost, first_difference_cap, native_signed_checks
from verify import ledger_inputs, show


def audit_pins():
    root = Path(__file__).resolve().parent
    sources = root / "sources"
    manifest = (sources / "PROJECTED_SHA256SUMS.txt").read_bytes()
    assert sha256(manifest).hexdigest() == "316f6a9b0de8e25f93884d01bd0f6ea5458d62d8fd29afbb9590367500b4223e"
    renamed = {"PROOF.md", "ROOT_REPLAY.txt", "SOURCES.md", "endpoint_budget.py", "repeat_uniform.py"}
    for line in manifest.decode().splitlines():
        digest, name = line.split("  ")
        path = sources / f"PROJECTED_{name}" if name in renamed else root / name
        assert sha256(path.read_bytes()).hexdigest() == digest, name


def geometry17():
    q = 17
    B = 2**q
    root = 2**((q+4)//4)
    assert root**4 >= 2**(q+1)
    assert 54+5*(q+2)+104*root <= B//32
    assert 53+q+2 <= B//32
    assert B//32 >= 81 and B//6 >= 109 and B//2 >= 99


def compare_first(evaluate, lo, hi):
    assert evaluate(lo).margin < 0 < evaluate(hi).margin
    while hi-lo > 1:
        mid = (lo+hi)//2
        if evaluate(mid).margin > 0:
            hi = mid
        else:
            lo = mid
    return lo, hi


def main():
    assert __debug__
    audit_pins()
    geometry17()
    floor_controls()
    _, tail = q20_split()
    inputs, limit = ledger_inputs(geometry_block=18, with_weighted_prefix=True)
    native_signed_checks(inputs[0], inputs[1][0])
    print("Literal cuts, signed normalization controls, separate equal tags, and true canonical quotient identity PASS.", flush=True)
    clocks = projected_coefficients(inputs[4])
    new_inputs = (*inputs[:4], clocks)
    score = inputs[1][0]
    caps = conditional_rows(score)
    for name, x in zip(("positive cycle rows","negative cycle rows","positive raw TV coefficient","negative raw TV coefficient"), caps):
        show(name, x)

    @cache
    def evaluate(B):
        prefix = sum(drop_prefix_cost(B, score, clocks, caps).values())
        cap = first_difference_cap(B, inputs[0])
        return endpoint_budget(B, new_inputs, limit, tail, drop_prefix=prefix, first_difference=cap)

    fail, passing = compare_first(evaluate, 2**17, 2**18-1)
    assert evaluate(fail).margin < 0 < evaluate(passing).margin
    assert (fail, passing) == (182298, 182299)
    assert F("-0.000000000107071196") <= evaluate(fail).margin <= F("-0.000000000107071195")
    assert F("0.000000000065214903") <= evaluate(passing).margin <= F("0.000000000065214904")
    print(f"Adjacent finite comparison threshold: fail={fail}, pass={passing}.", flush=True)
    for B in (fail, passing, 404539, 404540, 2**18, 2**19, 2**20):
        budget = evaluate(B)
        show(f"B={B} comparison margin", budget.margin)
        show(f"B={B} support room", budget.slack)
        assert budget.slack == endpoint_budget(B, new_inputs, limit, tail).slack
    assert F("-0.000000000004747649") <= evaluate(404539).slack <= F("-0.000000000004747648")
    assert F("0.000000000001631716") <= evaluate(404540).slack <= F("0.000000000001631717")
    assert F("0.000017205454493277") <= evaluate(404540).margin <= F("0.000017205454493278")
    assert evaluate(404539).slack < 0 < evaluate(404540).slack
    assert all(evaluate(B).margin > 0 for B in (2**18, 404540, 2**19, 2**20))
    assert all(evaluate(B).slack > 0 for B in (404540, 2**19, 2**20))
    for name, x in drop_prefix_cost(404540, score, clocks, caps).items():
        show("B=404540 mixed prefix "+name, x)
    show("B=404540 joint upper first difference", first_difference_cap(404540, inputs[0]))

    old = endpoint_budget(404540, new_inputs, limit, tail)
    joint_only = endpoint_budget(404540, new_inputs, limit, tail,
                                first_difference=first_difference_cap(404540, inputs[0]))
    restriction_only = endpoint_budget(404540, new_inputs, limit, tail,
                                     drop_prefix=sum(drop_prefix_cost(404540, score, clocks, caps).values()))
    assert F("-0.000024439986471667") <= old.margin <= F("-0.000024439986471666")
    assert old.margin <= joint_only.margin < 0 < restriction_only.margin <= evaluate(404540).margin
    show("B=404540 old comparison", old.margin)
    show("B=404540 coupled first only", joint_only.margin)
    show("B=404540 signed restriction only", restriction_only.margin)

    later = endpoint_budget(2**21, inputs, limit, short_split())
    assert later.support > TARGET and later.margin > 0
    print("Both cuts jointly clear 86.8% and finite weighted improvement for every real X >= 2^404540.", flush=True)


if __name__ == "__main__":
    main()
