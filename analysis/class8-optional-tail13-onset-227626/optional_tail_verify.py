"""Verify the optional mod-13 split, exact frozen inputs and adjacent onset."""

from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from pathlib import Path

from bit_onset_verify import floor_controls, report
from dyadic_support import q20_split
from endpoint_budget import TARGET, endpoint_budget, first_passing_bit_length
from first_digit_tail import filtered_harmonic, near_certificate, native_checks
from first_geometry import first_geometry_bound, geometry_constants
from optional_tail import digit_controls, extra_certificate, split_near
from projected_prefix import projected_coefficients
from rankin_bound import short_split
from signed_endpoint import conditional_rows, drop_prefix_cost, first_difference_cap
from signed_endpoint_verify import geometry17
from verify import ledger_inputs, show


def audit_pins():
    root = Path(__file__).resolve().parent
    sources = root / "sources"
    manifest = (sources / "FIRST_DIGIT_SHA256SUMS.txt").read_bytes()
    assert sha256(manifest).hexdigest() == "5df9c6726928678c201aa7a112e2233c1c51d0a982bea7d593f706ec67b6cabf"
    renamed = {"PROOF.md", "ROOT_REPLAY.txt", "SOURCES.md", "first_digit_tail.py"}
    for line in manifest.decode().splitlines():
        digest, name = line.split("  ")
        path = sources / f"FIRST_DIGIT_{name}" if name in renamed else root / name
        assert sha256(path.read_bytes()).hexdigest() == digest, name


def main():
    assert __debug__
    audit_pins()
    geometry17()
    floor_controls()
    _, split = q20_split()
    inputs, limit = ledger_inputs(geometry_block=18, with_weighted_prefix=True)
    weights, scores, bases, rows, clocks = inputs
    clocks = projected_coefficients(clocks)
    inputs = weights, scores, bases, rows, clocks
    geometry = geometry_constants(weights)
    signed_rows = conditional_rows(scores[0])
    first_digit = near_certificate(scores[2], rows[2])
    extra = extra_certificate(scores[2], first_digit)
    native_checks(scores[2], first_digit)
    digit_controls(scores[2])
    print("Native mod-13 screen, dyadic lift obstruction, signed lower-mass control and both true cuts PASS.", flush=True)

    @cache
    def evaluate(B, use_extra=True):
        drop = sum(drop_prefix_cost(B,scores[0],clocks,signed_rows).values())
        diff = first_difference_cap(B,weights)
        first = first_geometry_bound(B,weights,geometry)[0]
        near = split_near(B,split[0],first_digit,extra) if use_extra else filtered_harmonic(B,split[0],first_digit)
        return endpoint_budget(B,inputs,limit,split,drop_prefix=drop,first_difference=diff,
                               support_first=first,weighted_near=sum(near.values()))

    old_fail,old_pass = evaluate(233280,False),evaluate(233281,False)
    assert F("-0.000000000001738653") <= old_fail.slack <= F("-0.000000000001738652")
    assert F("0.000000000009590004") <= old_pass.slack <= F("0.000000000009590005")

    fail, passing = first_passing_bit_length(evaluate,182299,233281)
    assert (fail, passing) == (227625,227626)
    assert F("-0.000000000002520950") <= evaluate(fail).slack <= F("-0.000000000002520949")
    assert F("0.000000000009110544") <= evaluate(passing).slack <= F("0.000000000009110545")
    assert F("0.000006247680521517") <= evaluate(passing).margin <= F("0.000006247680521518")
    assert F("-0.000000664677483870") <= evaluate(182299).slack <= F("-0.000000664677483869")
    assert evaluate(fail).margin > 0 and evaluate(passing).margin > 0
    assert passing < 233281
    print(f"Adjacent joint threshold: fail={fail}, pass={passing}.", flush=True)
    for B in (fail,passing,262144,524288,1048576):
        old,new = evaluate(B,False),evaluate(B)
        assert old.weighted_first == new.weighted_first and old.margin == new.margin
        assert all(old.weighted_charges[term]==new.weighted_charges[term]
                   for term in old.weighted_charges if term!="typed harmonic")
        assert new.weighted_charges["typed harmonic"]<=old.weighted_charges["typed harmonic"]
        if B>=passing:
            assert new.support>TARGET and new.margin>0
        report(B,new)

    show("Old first-digit near at the new passing integer",evaluate(passing,False).weighted_charges["typed harmonic"])
    show("Old support room at the new passing integer",evaluate(passing,False).slack)
    show("Comparator-start support deficit",evaluate(182299).slack)
    original = filtered_harmonic(passing,split[0],first_digit)
    reduced = split_near(passing,split[0],first_digit,extra)
    for typ in original:
        show(f"Typed near saving from the optional factor {typ}",original[typ]-reduced[typ])
    bridge = endpoint_budget(2**21,inputs,limit,short_split())
    assert bridge.support>TARGET and bridge.margin>0
    print(f"Both original cuts jointly clear 86.8% and finite weighted improvement for every real X >= 2^{passing}.",flush=True)


if __name__ == "__main__":
    main()
