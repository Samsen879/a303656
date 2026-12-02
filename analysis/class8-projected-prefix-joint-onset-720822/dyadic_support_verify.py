"""Verify the shorter Rankin split and its adjacent real-X onset."""

from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from pathlib import Path

from bit_onset_verify import floor_controls, report
from dyadic_support import q20_split, support_controls
from endpoint_budget import TARGET, endpoint_budget, first_passing_bit_length
from mass_prefix import native_controls
from phase_bounds import tail_cost
from rankin_bound import labelled_controls, short_split
from verify import ledger_inputs, show


def audit_pins():
    root = Path(__file__).resolve().parent
    sources = root / "sources"
    manifest = (sources / "BIT_ONSET21_SHA256SUMS.txt").read_bytes()
    assert sha256(manifest).hexdigest() == "c648de6e40a6a8ef2079eecbab3fd19c7a8d04204e2d75b637cf4fe96645d6cd"
    for line in manifest.decode().splitlines():
        digest, name = line.split("  ")
        path = sources / f"BIT_ONSET21_{name}" if name in {"PROOF.md", "ROOT_REPLAY.txt", "SOURCES.md"} else root / name
        assert sha256(path.read_bytes()).hexdigest() == digest, name


def main():
    assert __debug__
    audit_pins()
    log_bound, improved = q20_split()
    show("Dyadic support Euler product log2 upper", log_bound)
    print(f"Uniform q=20 cutoff: 2^{improved[0]}, far reciprocal sum at most {improved[1]}.", flush=True)
    carried = short_split()
    support_controls()
    floor_controls()
    labelled_controls()
    inputs, limiting = ledger_inputs(geometry_block=20, with_weighted_prefix=True)
    native_controls(inputs[0])
    print("Prime-bin capacity, charged remainder, native active large prime, marked labels and both exact cuts PASS.", flush=True)

    adverse_delta = []
    upper_B = 2**21 - 1
    for score, row in zip(inputs[1], inputs[3]):
        _, order_old, near_old = tail_cost(20, row, carried[0], log_floor=upper_B)
        _, order_new, near_new = tail_cost(20, row, improved[0], log_floor=upper_B)
        size = max(abs(z) for entries in score for z in entries)
        saving = sum(near_old.values()) - sum(near_new.values()) - F(3, 4)*size*(improved[1]-carried[1])
        assert order_old == order_new and saving > 0
        adverse_delta.append(saving)
    show("Minimum weighted combined tail saving on q=20", adverse_delta[2])

    evaluate = cache(lambda B: endpoint_budget(B, inputs, limiting, improved))
    fail, start = first_passing_bit_length(evaluate, 2**20, upper_B)
    assert (fail, start) == (1160544, 1160545)
    assert F("-0.000000000000757678") <= evaluate(fail).slack <= F("-0.000000000000757677")
    assert F("0.000000000002884207") <= evaluate(start).slack <= F("0.000000000002884208")
    assert evaluate(start).margin >= F("0.000010903226869152")
    assert adverse_delta[2] >= F("0.000000451385118357")
    print(f"Adjacent bit thresholds: fail={fail}, pass={start}.", flush=True)
    assert evaluate(fail).support < TARGET < evaluate(start).support
    assert evaluate(start).margin > 0
    for B in (2**20, fail, start):
        report(B, evaluate(B))

    old_fail = endpoint_budget(1402085, inputs, limiting, carried)
    old_pass = endpoint_budget(1402086, inputs, limiting, carried)
    assert F("-0.000000000001493391") <= old_fail.slack <= F("-0.000000000001493390")
    assert F("0.000000000001149027") <= old_pass.slack <= F("0.000000000001149028")
    original = endpoint_budget(start, inputs, limiting, carried)
    new = evaluate(start)
    for term in original.weighted_charges:
        if term not in {"typed harmonic", "far reciprocal"}:
            assert original.weighted_charges[term] == new.weighted_charges[term]
    assert new.weighted_first == original.weighted_first
    assert new.unweighted_first_upper == original.unweighted_first_upper and original.slack < 0
    show("Old split room at the new passing bit length", original.slack)
    for term in ("typed harmonic", "far reciprocal"):
        show("Old split weighted " + term, original.weighted_charges[term])
    bridge = endpoint_budget(2**21, inputs, limiting, carried)
    assert F("0.868422066036856043") <= bridge.support <= F("0.868422066036856044")
    assert bridge.margin > 0 and bridge.support > new.support
    print(f"Both literal cuts clear 86.8% for every real X >= 2^{start}.", flush=True)


if __name__ == "__main__":
    main()
