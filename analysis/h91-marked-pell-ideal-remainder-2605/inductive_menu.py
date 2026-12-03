#!/usr/bin/env python3
"""Check integer-polynomial induction certificates for the original A303656."""
import argparse
import hashlib
import json
from math import prod
from pathlib import Path
import re


class Rejected(ValueError):
    pass


def require(test, message):
    if not test:
        raise Rejected(message)


def fields(obj, keys):
    require(type(obj) is dict and set(obj) == set(keys.split()), "wrong record fields")


def integer(x):
    require(type(x) is int, "expected an integer")
    return x


def natural(x):
    require(integer(x) >= 0, "negative exponent or increment")
    return x


def vector(raw, size, parse):
    require(type(raw) is list and len(raw) == size, "wrong vector length")
    return tuple(map(parse, raw))


def read_json(raw):
    def unique(pairs):
        obj = {}
        for key, value in pairs:
            require(key not in obj, "duplicate JSON key")
            obj[key] = value
        return obj
    return json.loads(raw, object_pairs_hook=unique)


def accumulate(out, monomial, coefficient):
    coefficient += out.get(monomial, 0)
    if coefficient:
        out[monomial] = coefficient
    else:
        out.pop(monomial, None)


def add(*polynomials):
    out = {}
    for polynomial in polynomials:
        for monomial, coefficient in polynomial.items():
            accumulate(out, monomial, coefficient)
    return out


def scale(polynomial, scalar):
    return {m: c * scalar for m, c in polynomial.items()} if scalar else {}


def mul(left, right):
    out = {}
    for m, a in left.items():
        for n, b in right.items():
            powers = tuple(i + j for i, j in zip(m, n, strict=True))
            accumulate(out, powers, a * b)
    return out


class Ring:
    def __init__(self, names):
        self.names = tuple(names)
        self.one = {(0,) * len(names): 1}
        self.vars = {
            name: {tuple(int(i == j) for j in range(len(names))): 1}
            for i, name in enumerate(names)
        }

    def power(self, polynomial, exponent):
        out = self.one
        while exponent:
            if exponent % 2:
                out = mul(out, polynomial)
            exponent //= 2
            if exponent:
                polynomial = mul(polynomial, polynomial)
        return out

    def parse(self, raw, permitted=None):
        require(type(raw) is list, "polynomial must be a list of terms")
        allowed = self.vars if permitted is None else permitted
        out = {}
        for term in raw:
            coefficient, exponents = vector(term, 2, lambda x: x)
            require(type(exponents) is dict and set(exponents) <= allowed.keys(),
                    "unknown or forbidden variable")
            for exponent in exponents.values():
                natural(exponent)
            m = tuple(exponents.get(name, 0) for name in self.names)
            accumulate(out, m, integer(coefficient))
        return out

    def substitute(self, polynomial, transition):
        out = {}
        for monomial, coefficient in polynomial.items():
            term = scale(self.one, coefficient)
            for name, degree in zip(self.names, monomial, strict=True):
                if degree:
                    term = mul(term, self.power(transition[name], degree))
            out = add(out, term)
        return out

    def evaluate(self, polynomial, state):
        return sum(coefficient * prod(state[x] ** e for x, e in
                   zip(self.names, monomial, strict=True) if e)
                   for monomial, coefficient in polynomial.items())

    def combination(self, invariants, raw_multipliers):
        multipliers = vector(raw_multipliers, len(invariants), self.parse)
        return add(*(mul(i, m) for i, m in zip(invariants, multipliers, strict=True)))


def named_initial(raw):
    require(type(raw) is dict, "initial state must be a named object")
    require(all(re.fullmatch("[A-Za-z][A-Za-z0-9_]*", k) for k in raw),
            "invalid state variable name")
    return {name: integer(x) for name, x in raw.items()}


def prepare(target, certificate):
    """Parse once. The original power channels and target transition are derived."""
    fields(target, "schema initial step output")
    require(target["schema"] == "integer-polynomial-orbit-v1", "wrong target schema")
    fields(certificate, "schema target_sha256 power_offsets power_scales aux_initial phases")
    require(certificate["schema"] == "A303656-phase-induction-v1", "wrong proof schema")
    target_init = named_initial(target["initial"])
    aux_init = named_initial(certificate["aux_initial"])
    require(target_init and not (set(target_init) & set(aux_init)) and
            not ({"P3", "P5"} & (set(target_init) | set(aux_init))),
            "colliding state namespaces or empty target")
    ring = Ring(sorted(set(target_init) | set(aux_init) | {"P3", "P5"}))
    fields(target["step"], " ".join(target_init))
    target_step = {key: ring.parse(x, target_init) for key, x in target["step"].items()}
    output = ring.parse(target["output"], target_init)

    c0, d0 = vector(certificate["power_offsets"], 2, natural)
    s3, s5 = vector(certificate["power_scales"], 2, natural)
    require(s3 > 0 and s5 > 0, "power readout scales must be positive")
    initial = {**target_init, **aux_init, "P3": 3**c0, "P5": 5**d0}
    shifts = add(ring.power(ring.vars["P3"], s3), ring.power(ring.vars["P5"], s5))

    raw = certificate["phases"]
    require(type(raw) is list and raw, "need a nonempty cycle")
    phases = []
    for phase in raw:
        fields(phase, "increment aux_step invariants transport witness readout")
        dc, dd = vector(phase["increment"], 2, natural)
        fields(phase["aux_step"], " ".join(aux_init))
        step = {
            **target_step,
            **{key: ring.parse(p) for key, p in phase["aux_step"].items()},
            "P3": scale(ring.vars["P3"], 3**dc),
            "P5": scale(ring.vars["P5"], 5**dd),
        }
        require(type(phase["invariants"]) is list, "invalid invariant list")
        invariants = tuple(map(ring.parse, phase["invariants"]))
        witnesses = vector(phase["witness"], 2, ring.parse)
        phases.append((step, invariants, witnesses, (dc, dd)))
    return ring, initial, output, shifts, phases


def verify(target_bytes, certificate_bytes, expected_target_sha256):
    target_hash = hashlib.sha256(target_bytes).hexdigest()
    require(target_hash == expected_target_sha256, "wrong pinned target bytes")
    target, certificate = read_json(target_bytes), read_json(certificate_bytes)
    require(type(certificate) is dict and certificate.get("target_sha256") == target_hash,
            "certificate is bound to a different target")
    ring, initial, output, shifts, phases = prepare(target, certificate)
    for invariant in phases[0][1]:
        require(ring.evaluate(invariant, initial) == 0, "phase 0 invariant fails at seed")
    for i, (step, invariants, (a, b), _) in enumerate(phases):
        cert = certificate["phases"][i]
        then = (i + 1) % len(phases)
        future = phases[then][1]
        rows = vector(cert["transport"], len(future), lambda x: x)
        for j, (invariant, multipliers) in enumerate(zip(future, rows, strict=True)):
            require(ring.substitute(invariant, step) == ring.combination(invariants, multipliers),
                    f"transport identity {i}->{then}, invariant {j} failed")
        discrepancy = add(output, scale(add(mul(a, a), mul(b, b), shifts), -1))
        require(discrepancy == ring.combination(invariants, cert["readout"]),
                f"phase {i} readout identity failed")
    total_increment = [sum(p[3][i] for p in phases) for i in range(2)]
    label_gain = [s * d for s, d in zip(certificate["power_scales"], total_increment, strict=True)]
    return {"verdict": "ALL_ORBIT_INDICES_REPRESENTED",
            "target_sha256": target_hash, "phases": len(phases),
            "transport_identities": sum(len(p[1]) for p in phases),
            "readout_identities": len(phases), "label_gain_per_cycle": label_gain,
            "infinitely_many_distinct_targets": any(label_gain)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path)
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--target-sha256", required=True)
    args = parser.parse_args()
    try:
        verdict = verify(args.target.read_bytes(), args.certificate.read_bytes(),
                         args.target_sha256)
    except (ValueError, OSError) as exc:
        print(json.dumps({"verdict": "REJECTED", "reason": str(exc)}, sort_keys=True))
        return 1
    print(json.dumps(verdict, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
