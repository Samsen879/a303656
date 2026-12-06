"""Recompute both cut certificates with the short Rankin split."""

from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path

from adaptive_input import cutoff_power
from phase_bounds import tail_cost
from rankin_bound import BLOCK, labelled_controls, rankin_log_budget, short_split
from verify import TARGET, ledger_inputs, show, weighted_ledger


def audit_pins():
    root = Path(__file__).resolve().parent
    sources = root / "sources"
    manifest = (sources / "PHASE_LEDGER_SHA256SUMS.txt").read_bytes()
    assert sha256(manifest).hexdigest() == "6ad7e8c1d9efbde6e81a471ac9c9087de2dccf543d54d118499483e3c97b7c67"
    upstream_files = {"PROOF.md", "ROOT_REPLAY.txt", "SOURCES.md", "phase_bounds.py", "verify.py"}
    for line in manifest.decode().splitlines():
        digest, name = line.split("  ")
        path = sources / f"PHASE_LEDGER_{name}" if name in upstream_files else root / name
        assert sha256(path.read_bytes()).hexdigest() == digest, name


def main():
    assert __debug__
    audit_pins()
    cutoff, cap = short_split()
    below, above, log_bound = rankin_log_budget()
    show("Small-support prime sum upper", below)
    show("Large-support bit-budget upper", above)
    show("Euler product log2 upper", log_bound)
    print(f"Block q={BLOCK}: cutoff 2^{cutoff}, strict reciprocal-tail cap {cap}.", flush=True)
    labelled_controls()
    print("Native active large-prime omission, marked duplicate, strict divisor cutoff and exact two-cut controls PASS.", flush=True)

    inputs = ledger_inputs()
    print("Legacy q=23 split, both cuts", flush=True)
    old_support, old_room = weighted_ledger(BLOCK, *inputs)
    assert F("0.867569372135185178") <= old_support <= F("0.867569372135185179")
    assert F("-0.000001125279677958") <= old_room <= F("-0.000001125279677957")

    print("Short q=23 split, both cuts", flush=True)
    new_support, new_room = weighted_ledger(BLOCK, *inputs, tail_split=(cutoff, cap))
    scores, rows = inputs[1], inputs[3]
    total_savings = []
    for score, row in zip(scores, rows):
        _, old_order, old_near = tail_cost(BLOCK, row)
        _, new_order, new_near = tail_cost(BLOCK, row, cutoff)
        E = max(abs(s) for entries in score for s in entries)
        near_saving = sum(old_near.values()) - sum(new_near.values())
        far_saving = F(3, 4) * E * (F(4, 2**BLOCK) - cap)
        assert old_order == new_order
        assert near_saving > 0 and far_saving > 0
        total_savings.append(near_saving + far_saving)
    assert new_room == old_room + total_savings[2]
    assert cutoff < cutoff_power(BLOCK)
    assert F("0.868240808490216098") <= new_support <= F("0.868240808490216099")
    assert F("0.000000628773398039") <= new_room <= F("0.000000628773398040")
    assert new_support > TARGET and new_room > 0

    # The legacy q=24 half-line still applies to any larger physical upper endpoint.
    print("Legacy q=24 half-line, both cuts", flush=True)
    large_support, large_room = weighted_ledger(BLOCK + 1, *inputs)
    assert large_support > F("0.8682621425") > TARGET and large_room > 0
    show("Uniform class-8 lower bound for all real X >= 2^(2^23)", min(new_support, large_support))
    print("Pure cut-off substitution closes the q=23 ledger.", flush=True)


if __name__ == "__main__":
    main()
