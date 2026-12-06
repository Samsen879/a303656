"""Offline first-digit near-tail replay with the unchanged two-cut comparator."""

from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from pathlib import Path

from bit_onset_verify import floor_controls, report
from dyadic_support import q20_split
from endpoint_budget import TARGET, endpoint_budget, first_passing_bit_length
from first_digit_tail import filtered_harmonic, near_certificate, native_checks
from first_geometry import first_geometry_bound, geometry_constants
from projected_prefix import projected_coefficients
from rankin_bound import short_split
from signed_endpoint import conditional_rows, drop_prefix_cost, first_difference_cap
from signed_endpoint_verify import geometry17
from verify import ledger_inputs, show


def audit_pins():
    root = Path(__file__).resolve().parent
    sources = root / "sources"
    manifest = (sources / "FIRST_GEOMETRY_SHA256SUMS.txt").read_bytes()
    assert sha256(manifest).hexdigest() == "f65d39a18b0d34b2d007987719aecfe102f15421fe61ed61d8efe4dd7a0da8dc"
    renamed = {"PROOF.md", "ROOT_REPLAY.txt", "SOURCES.md", "endpoint_budget.py", "first_geometry.py"}
    for line in manifest.decode().splitlines():
        digest, name = line.split("  ")
        path = sources / f"FIRST_GEOMETRY_{name}" if name in renamed else root / name
        assert sha256(path.read_bytes()).hexdigest() == digest, name


def main():
    assert __debug__
    audit_pins()
    geometry17()
    floor_controls()
    _, split = q20_split()
    inputs, limit = ledger_inputs(geometry_block=18, with_weighted_prefix=True)
    weights, scores, bases, rows, old_clocks = inputs
    clocks = projected_coefficients(old_clocks)
    inputs = weights, scores, bases, rows, clocks
    geometry = geometry_constants(weights)
    signed_rows = conditional_rows(scores[0])
    certificate = near_certificate(scores[2], rows[2])
    native_checks(scores[2], certificate)
    print("Native fixed-digit head, forced parity, true marks and literal two-cut controls PASS.", flush=True)
    for typ, (mean, te, se, th) in certificate.items():
        show(f"Type {typ} target-cycle first-digit average", mean)

    @cache
    def evaluate(B, use_filter=True):
        drop = sum(drop_prefix_cost(B, scores[0], clocks, signed_rows).values())
        difference = first_difference_cap(B, weights)
        first = first_geometry_bound(B, weights, geometry)[0]
        near = sum(filtered_harmonic(B, split[0], certificate).values()) if use_filter else None
        return endpoint_budget(B, inputs, limit, split, drop_prefix=drop, first_difference=difference,
                               support_first=first, weighted_near=near)

    prior_fail, prior_pass = evaluate(378559, False), evaluate(378560, False)
    assert F("-0.000000000004662240") <= prior_fail.slack <= F("-0.000000000004662239")
    assert F("0.000000000002166137") <= prior_pass.slack <= F("0.000000000002166138")

    floor = evaluate(2**18)
    show("q=18 old direct weighted near", evaluate(2**18, False).weighted_charges["typed harmonic"])
    show("q=18 filtered direct weighted near", floor.weighted_charges["typed harmonic"])
    for typ, value in filtered_harmonic(2**18, split[0], certificate).items():
        show(f"q=18 filtered type {typ}", value)
    show("q=18 directed support room", floor.slack)
    assert evaluate(182299).slack < 0
    if evaluate(2**18-1).slack > 0:
        fail, start = first_passing_bit_length(evaluate, 182299, 2**18-1)
    elif floor.slack > 0:
        fail, start = 2**18-1, 2**18
    else:
        fail, start = first_passing_bit_length(evaluate, 2**18, 378560)
    assert (fail, start) == (233280, 233281)
    assert F("-0.000000000001738653") <= evaluate(fail).slack <= F("-0.000000000001738652")
    assert F("0.000000000009590004") <= evaluate(start).slack <= F("0.000000000009590005")
    assert F("0.000006856099479845") <= evaluate(start).margin <= F("0.000006856099479846")
    assert F("0.000000289827941424") <= floor.slack <= F("0.000000289827941425")
    assert evaluate(fail).slack < 0 < evaluate(start).slack
    assert evaluate(fail).margin > 0 and evaluate(start).margin > 0
    assert start < 378560
    print(f"Adjacent joint threshold: fail={fail}, pass={start}.", flush=True)
    for B in sorted({fail, start, 2**18, 2**19, 2**20}):
        old, new = evaluate(B, False), evaluate(B)
        assert new.weighted_first == old.weighted_first and new.margin == old.margin
        for term in old.weighted_charges:
            if term != "typed harmonic":
                assert old.weighted_charges[term] == new.weighted_charges[term]
        assert new.weighted_charges["typed harmonic"] < old.weighted_charges["typed harmonic"]
        if B>=start:
            assert new.support > TARGET and new.margin > 0
        report(B,new)
    bridge = endpoint_budget(2**21, inputs, limit, short_split())
    assert bridge.support > TARGET and bridge.margin > 0
    print(f"Both original cuts jointly clear 86.8% and the finite comparison for every real X >= 2^{start}.", flush=True)


if __name__ == "__main__":
    main()
