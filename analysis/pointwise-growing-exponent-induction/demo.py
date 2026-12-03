#!/usr/bin/env python3
"""Generate the pinned recurrence proofs and adverse controls."""
import argparse
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path

from inductive_menu import Rejected, prepare, require, verify


def body(obj):
    return (json.dumps(obj, sort_keys=True, separators=(",", ":")) + "\n").encode()


def var(name):
    return [[1, {name: 1}]]


def constant(value):
    return [[value, {}]] if value else []


def defect(name, a, b):
    return var(name) + [[-a, {"P3": 1}], [-b, {"P5": 1}]]


def phase(a, b, increment, factor):
    even_or_odd = ((1, 1), (a, b), (9, 25), (9 * a, 25 * b))
    return {
        "increment": increment,
        "aux_step": {"w": [[factor, {"w": 1}]]},
        "invariants": [
            *(defect(name, u, v) for name, (u, v) in zip("hijl", even_or_odd, strict=True)),
            [[1, {"w": 2}], [-1, {"P3": 1, "P5": 1}]],
        ],
        "transport": [
            [[], constant(1), [], [], []],
            [[], [], constant(1), [], []],
            [[], [], [], constant(1), []],
            [constant(-225), [], constant(34), [], []],
            [[], [], [], [], constant(factor * factor)],
        ],
        "witness": [var("w"), var("w")],
        "readout": [var("h") + var("P3") + var("P5"), [], [], [], constant(-2)],
    }


def recurrence():
    target = {
        "schema": "integer-polynomial-orbit-v1",
        "initial": {"h": 2, "i": 10, "j": 34, "l": 106},
        "step": {"h": var("i"), "i": var("j"), "j": var("l"),
                 "l": [[34, {"j": 1}], [-225, {"h": 1}]]},
        "output": [[1, {"h": 2}]],
    }
    proof = {
        "schema": "A303656-phase-induction-v1",
        "target_sha256": sha256(body(target)).hexdigest(),
        "power_offsets": [0, 0], "power_scales": [2, 2], "aux_initial": {"w": 1},
        "phases": [phase(9, 1, [2, 0], 3), phase(1, 25, [0, 2], 5)],
    }
    return target, proof


def zero_control():
    target = {
        "schema": "integer-polynomial-orbit-v1",
        "initial": {"x": 1, "y": 1},
        "step": {"x": [[9, {"x": 1}]], "y": [[125, {"y": 1}]]},
        "output": var("x") + var("y"),
    }
    proof = {
        "schema": "A303656-phase-induction-v1",
        "target_sha256": sha256(body(target)).hexdigest(),
        "power_offsets": [0, 0], "power_scales": [1, 1], "aux_initial": {},
        "phases": [{
            "increment": [2, 3], "aux_step": {},
            "invariants": [var("x") + [[-1, {"P3": 1}]], var("y") + [[-1, {"P5": 1}]]],
            "transport": [[constant(9), []], [[], constant(125)]],
            "witness": [[], []], "readout": [constant(1), constant(1)],
        }],
    }
    return target, proof


def check(t, p):
    return verify(body(t), body(p), p["target_sha256"])


def reject(t, p, reason):
    try:
        check(t, p)
    except Rejected as err:
        require(reason in str(err), f"unexpected rejection: {err}")
        return str(err)
    raise Rejected("bad certificate accepted")


def after_one(target, proof):
    ring, initial, output, shifts, phases = prepare(target, proof)
    new = {key: ring.evaluate(poly, initial) for key, poly in phases[0][0].items()}
    a, b = (abs(ring.evaluate(w, new)) for w in phases[1][2])
    n = ring.evaluate(output, new)
    value = a*a + b*b + ring.evaluate(shifts, new)
    c, d = (offset + delta for offset, delta in
            zip(proof["power_offsets"], phases[0][3], strict=True))
    c, d = c * proof["power_scales"][0], d * proof["power_scales"][1]
    return dict(target=n, readout=value, witness=[a, b, c, d])


def build():
    target, proof = recurrence()
    standalone_zero, zero_proof = zero_control()
    bad = deepcopy(proof)
    left, right = bad["phases"]
    for key in ("increment", "aux_step"):
        left[key], right[key] = right[key], left[key]

    # Equality of the purported two-step maps is symbolic, over the whole state.
    ring, _, _, _, true_phases = prepare(target, proof)
    _, _, _, _, bad_phases = prepare(target, bad)
    for name in ring.names:
        require(ring.substitute(true_phases[1][0][name], true_phases[0][0]) ==
                ring.substitute(bad_phases[1][0][name], bad_phases[0][0]),
                "swapped maps should have identical cycle composition")
    exact = after_one(target, proof)
    wrong = after_one(target, bad)
    require(exact == dict(target=100, readout=100, witness=[3, 3, 4, 0]),
            "unexpected true middle boundary")
    require(wrong == dict(target=100, readout=676, witness=[5, 5, 0, 4]),
            "unexpected false middle boundary")
    bad_readout = deepcopy(proof)
    bad_readout["phases"][0]["witness"][0] = var("w") + var("P3") + constant(-1)
    r0, seed, output, shifts, frames = prepare(target, bad_readout)
    seed_readout = sum(r0.evaluate(w, seed)**2 for w in frames[0][2])
    require(seed_readout + r0.evaluate(shifts, seed) == r0.evaluate(output, seed),
            "forged witness should agree at the seed")
    bad_target = deepcopy(target)
    bad_target["step"]["l"][0][0] = 35
    receipt = {
        "recurrence": check(target, proof),
        "zero": check(standalone_zero, zero_proof),
        "valid_middle": exact,
        "swapped_middle": wrong,
        "symbolically_equal_two_step_maps": True,
        "rejections": {
            "swapped": reject(target, bad, "transport identity 0->1"),
            "readout": reject(target, bad_readout, "phase 0 readout identity failed"),
            "target": reject(bad_target, proof, "wrong pinned target bytes"),
        },
    }
    fixtures = {
        "orbit": target, "proof": proof, "mutant_swapped": bad,
        "mutant_readout": bad_readout, "mutant_orbit": bad_target,
        "zero_orbit": standalone_zero, "zero_proof": zero_proof, "expected": receipt,
    }
    return receipt, fixtures


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--emit", type=Path)
    p.add_argument("--expect", type=Path)
    opts = p.parse_args()
    report, fixtures = build()
    if opts.emit:
        opts.emit.mkdir()
        for name, value in fixtures.items():
            (opts.emit / (name + ".json")).write_bytes(body(value))
    if opts.expect:
        require(body(report) == opts.expect.read_bytes(), "replay receipt differs")
    print(body(report).decode(), end="")


if __name__ == "__main__":
    main()
