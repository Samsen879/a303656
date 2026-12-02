#!/usr/bin/env python3
"""Derive and replay the seven native exponent-grid valuation gates."""

import argparse
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, product
import hashlib
import json
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import subprocess
import sys


PRIMES = (11, 23, 47, 199, 223, 331, 367)
PINNED_MANIFEST_SHA256 = "58a43912133dfff2a29b9848275dd1a3027ae4c845b24208a953e4db56bc3725"
ONE = (1, 0)


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def multiply(left, right, modulus=None):
    x, y = left
    u, v = right
    pair = (x*u + 10*y*v, x*v + y*u)
    return pair if modulus is None else tuple(c % modulus for c in pair)


def power(base, exponent, modulus=None):
    result = ONE
    while exponent:
        if exponent % 2:
            result = multiply(result, base, modulus)
        base = multiply(base, base, modulus)
        exponent //= 2
    return result


GAMMA = power(multiply((11, 3), (3, 1)), 2)
BETA = power((3, 1), 10)


def norm(pair):
    x, y = pair
    return x*x - 10*y*y


def phi(z):
    return 100*z*z + 36*z + 5


def source(a, b, w):
    d = a*a - 250*b*b
    u = a*b + w*d
    H = 100*b*b + 18*d
    F = 11*u*u + 2*H*u - 16*d*d
    V = 100*b**4 + 36*d*b*b + 5*d*d
    return F, V, 11*u + H


def check_source():
    require(norm(GAMMA) == 31**2 and norm(BETA) == 1, "Pell norms")
    require(GAMMA[1] % 5 == BETA[1] % 5 == 0, "native coefficient")
    for j, n, w in ((0, 0, Fraction(1, 3)), (1, 0, 1995589395946),
                    (2, 1, Fraction(-7, 11)), (1, 2, Fraction(5, 223))):
        a, b5 = multiply(power(GAMMA, j), power(BETA, n))
        b = b5 // 5
        F, V, r = source(a, b, w)
        d = 31**(2*j)
        require(a*a - 250*b*b == d, "source norm")
        expanded = ((11*w*w + 36*w - 16)*a**4 + (22*w + 36)*a**3*b
                    + (8011 - 17800*w - 5500*w*w)*a*a*b*b
                    - (8800 + 5500*w)*a*b**3
                    + (687500*w*w + 2200000*w - 1000000)*b**4)
        require(F == expanded and r*r - 11*F == 100*V, "source quartic and square completion")
        require(V == 5*a**4 - 2464*a*a*b*b + 303600*b**4, "expanded V")
        require(V == d*d*phi(Fraction(b*b, d)) and V > 0, "normalized V")
        if (j, n) == (1, 0):
            require((F, V) == (6360495053733130**2, 6461205380741),
                    "pinned integer-offset control")


def z_value(pair, m):
    return pow(pair[1]*pow(5, -1, m), 2, m)


def q_value(pair, m):
    return phi(z_value(pair, m)) % m


def mod_a(m):
    inverse = pow(31, -1, m)
    return tuple(c*inverse % m for c in GAMMA)


def native_q(j, n, m):
    return q_value(multiply(power(mod_a(m), j, m), power(BETA, n, m), m), m)


def native_v(j, n, m):
    a, b5 = multiply(power(GAMMA, j, 5*m), power(BETA, n, 5*m), 5*m)
    require(b5 % 5 == 0, "native modular coefficient")
    return source(a, b5 // 5, 0)[1] % m


@dataclass(frozen=True)
class Clock:
    p: int
    order: int
    a: int
    roots: tuple
    states: tuple
    period: int
    labels: tuple

    @property
    def odd_probability(self):
        return Fraction(1) if self.p in PRIMES[:2] else Fraction(self.p, self.p + 1)


def prime_divisors(n):
    for divisor in range(2, isqrt(n) + 1):
        if n % divisor == 0:
            yield divisor
            while n % divisor == 0:
                n //= divisor
    if n > 1:
        yield n


def derive_clock(p):
    require(tuple(prime_divisors(p)) == (p,), f"{p}: primality")
    # For p not dividing 10, this is the size of the norm-one group.
    group_size = p - (1 if pow(10, (p-1)//2, p) == 1 else -1)
    orbit = [ONE]
    state = multiply(ONE, BETA, p)
    while state != ONE and len(orbit) < group_size:
        orbit.append(state)
        state = multiply(state, BETA, p)
    order = len(orbit)
    require(state == ONE and len(set(orbit)) == order and group_size % order == 0,
            f"{p}: complete orbit")
    require(power(BETA, order, p) == ONE and all(
        power(BETA, order//factor, p) != ONE for factor in prime_divisors(order)),
        f"{p}: exact order")
    a = orbit.index(mod_a(p))
    roots = tuple(h for h, state in enumerate(orbit) if q_value(state, p) == 0)
    # Keep the full orbit clock for lifting gates. Reduce the two rigid tests.
    period = order
    if p in PRIMES[:2]:
        period = next(d for d in range(1, order + 1) if order % d == 0
                      and {(h + d) % order for h in roots} == set(roots))
        require(roots == tuple(h for h, (x, _) in enumerate(orbit) if x == 0)
                and 303600 % p == 0 and 303600 % (p*p) != 0, f"{p}: rigid root")
        if p == 11:
            require(2464 % p == 0 and pow(-1, 5, p) == p-1 and
                    (100*(303600//p)) % p == 1, "11: ramified norm obstruction")
        if p == 23:
            require(pow(3*pow(5, -1, p), 11, p) == p-1, "23: rigid root factor")
    if p != 11:
        require(pow(11, (p-1)//2, p) == p-1, f"{p}: 11 is a nonsquare")
    labels = tuple(sorted({h % period for h in roots}))
    return Clock(p, order, a, roots, tuple(orbit[h] for h in roots), period, labels)


def derivative(state, c, p):
    x, y = state
    return (200*z_value(state, p) + 36)*2*x*y*c*pow(25, -1, p) % p


def lift_report(clock, stride):
    p, order = clock.p, clock.order
    porbit = power(BETA, order, p*p)
    step = power(BETA, stride, p*p)
    require(porbit[0] == step[0] == 1 and porbit[1] % p == step[1] % p == 0,
            f"{p}: first step is purely imaginary")
    c = (porbit[1]//p)* (stride//order) % p
    require(c == step[1]//p != 0, f"{p}: unit stride coefficient")
    slopes = [derivative(state, c, p) for state in clock.states]
    for h, slope in zip(clock.roots, slopes):
        require(slope != 0, f"{p}: root {h} is simple")
        original = power(BETA, h, p*p)
        delta = (q_value(multiply(original, step, p*p), p*p) - q_value(original, p*p)) % (p*p)
        require(delta == p*slope, f"{p}: root {h} modular difference")
    for e in range(1, 5):
        require(power(BETA, stride*p**(e-1), p**(e+1)) == (1, c*p**e),
                f"{p}: binomial stride at depth {e}")
    return {"order_imaginary_div_p": porbit[1]//p, "stride_slopes": slopes}


def base_profiles(clocks, base_period):
    """Count every old cell, grouped by old root mask and new root multiplicities."""
    old, added = clocks[:4], clocks[4:]
    shared = [gcd(base_period, gate.period) for gate in added]
    quotients = [gate.period//g for gate, g in zip(added, shared)]
    require(all(gcd(a, b) == 1 for a, b in combinations(quotients, 2)),
            "quotient orders must be pairwise coprime for this count")
    histograms = [Counter(h % g for h in gate.labels) for gate, g in zip(added, shared)]
    profiles = Counter()
    old_labels = [set(gate.labels) for gate in old]
    for j in range(base_period):
        old_offsets = [gate.a*j % gate.period for gate in old]
        added_offsets = [gate.a*j % g for gate, g in zip(added, shared)]
        for n in range(base_period):
            mask = sum(1 << i for i, gate in enumerate(old)
                       if (old_offsets[i] + n) % gate.period in old_labels[i])
            h = tuple(hist[(offset + n) % g]
                      for hist, offset, g in zip(histograms, added_offsets, shared))
            profiles[mask, h] += 1
    return profiles, shared, quotients


def from_profiles(clocks, base_period):
    """Evaluate the exact output-mask law using conditional products."""
    profiles, shared, quotients = base_profiles(clocks, base_period)
    law = Counter()
    weighted = Counter()
    for (mask, h), count in sorted(profiles.items()):
        if mask & 3 == 0:
            weight = prod(1 if mask & (1 << i) else gate.p + 1
                          for i, gate in enumerate(clocks[:4]) if i >= 2)
            weighted[h] += count*weight
        probabilities = [gate.odd_probability if mask & (1 << i) else Fraction(0)
                         for i, gate in enumerate(clocks[:4])]
        probabilities.extend(gate.odd_probability*Fraction(hits, q)
                             for gate, hits, q in zip(clocks[4:], h, quotients))
        row = {0: Fraction(count, base_period**2)}
        for i, probability in enumerate(probabilities):
            row = {**{m: f*(1-probability) for m, f in row.items() if probability < 1},
                   **{m | (1 << i): f*probability for m, f in row.items() if probability > 0}}
        law.update(row)
    return law, weighted, shared, quotients


def join_congruence(a, m, b, n):
    """Intersect two residue classes, returning (residue, modulus) or None."""
    d = gcd(m, n)
    if (b-a) % d:
        return None
    k = ((b-a)//d)*pow(m//d, -1, n//d) % (n//d)
    return a + m*k, m*(n//d)


def joint_root_density(clocks):
    """Exact joint modular-root density, with arbitrary overlaps of the clock periods."""
    n_period = lcm(*(gate.period for gate in clocks))
    density = Fraction(0)
    for labels in product(*(gate.labels for gate in clocks)):
        j_class = (0, 1)
        for (left, a), (right, b) in combinations(zip(clocks, labels), 2):
            m = gcd(left.period, right.period)
            coefficient = left.a - right.a
            d = gcd(coefficient, m)
            if (a-b) % d:
                j_class = None
                break
            period = m//d
            residue = ((a-b)//d)*pow(coefficient//d, -1, period) % period
            j_class = join_congruence(*j_class, residue, period)
            if j_class is None:
                break
        if j_class is not None:
            density += Fraction(1, j_class[1]*n_period)
    return density


def from_intersections(clocks):
    """Solve simultaneous clock labels by CRT and invert subset intersections."""
    mask_range = range(1 << len(clocks))
    law = []
    for mask in mask_range:
        subset = tuple(gate for i, gate in enumerate(clocks) if mask & (1 << i))
        law.append(joint_root_density(subset)*prod(gate.odd_probability for gate in subset))
    for i in range(len(clocks)):
        bit = 1 << i
        for mask in mask_range:
            if mask & bit == 0:
                law[mask] -= law[mask | bit]
    require(all(f >= 0 for f in law), "intersection count must yield nonnegative frequencies")
    return Counter({i: f for i, f in enumerate(law) if f})


def control(clocks, index, stride, seed):
    clock = clocks[index]
    p = clock.p
    j, n = seed
    h = (clock.a*j + n) % clock.order
    slot = clock.roots.index(h)
    c = power(BETA, stride, p*p)[1]//p
    slope = derivative(clock.states[slot], c, p)
    r1 = native_q(j, n, p*p)
    require(r1 % p == 0 and r1 != 0, f"{p}: valuation-one control")
    t = -(r1//p)*pow(slope, -1, p) % p
    advances = [digit for digit in range(p) if native_q(j, n + digit*stride, p*p) == 0]
    require(advances == [t] and t != 0, f"{p}: unique first lift at actual address")
    # Stay in the first lifted class and choose a second digit of exact valuation two.
    second = [native_q(j, n + (t + digit*p)*stride, p**3) for digit in range(p)]
    require(all(r % (p*p) == 0 for r in second) and second.count(0) == 1,
            f"{p}: unique second lift at actual address")
    digit = next(k for k, residue in enumerate(second) if residue)
    n2 = n + (t + digit*p)*stride
    earlier = [item.p for item in clocks[:index]]
    prior = [native_q(j, n, q) for q in earlier]
    require(all(prior) and [native_q(j, n2, q) for q in earlier] == prior,
            f"{p}: both controls pass all earlier gates with unchanged unit residues")
    for address, modulus, residue in ((n, p*p, r1), (n2, p**3, second[digit])):
        require(native_v(j, address, modulus) == pow(31, 4*j, modulus)*residue % modulus,
                f"{p}: direct native and normalized forms disagree")
    return {"j": j, "odd_n": n, "even_n": n2, "odd_Q_mod_p2": r1,
            "even_Q_mod_p3": second[digit], "first_lift_digit": t,
            "second_digit_chosen": digit, "second_lift_digit": second.index(0),
            "earlier_Q_residues": prior}


def derive():
    check_source()
    clocks = tuple(derive_clock(p) for p in PRIMES)
    base_period = lcm(*(gate.period for gate in clocks[:4]))
    stride = lcm(*(gate.order for gate in clocks))
    require(gcd(stride, prod(PRIMES[2:])) == 1, "base period coprime to higher digit primes")
    law, weighted, shared, quotients = from_profiles(clocks, base_period)
    require(law == from_intersections(clocks) and sum(law.values()) == 1,
            "two exact joint counts disagree")
    unions = [sum(f for mask, f in law.items() if mask & ((1 << k) - 1)) for k in range(4, 8)]
    clock_rows = {}
    for gate in clocks:
        row = {"order": gate.order, "A_exponent": gate.a, "roots": list(gate.roots),
               "period": gate.period, "labels": list(gate.labels)}
        if gate.p in PRIMES[2:]:
            row.update(lift_report(gate, stride))
        clock_rows[str(gate.p)] = row
    pairs = ((99, 62), (99, 7), (99, 169))
    controls = {str(clocks[index].p): control(clocks, index, stride, seed)
                for index, seed in enumerate(pairs, 4)}
    return {
        "gamma": list(GAMMA), "beta": list(BETA), "prime_bit_order": list(PRIMES),
        "base_period": base_period, "common_stride": stride, "shared": shared,
        "quotients": quotients, "clocks": clock_rows,
        "weighted_profiles": {",".join(map(str, h)): w for h, w in sorted(weighted.items())},
        "prefix_exclusion": [str(f) for f in unions],
        "joint_exact_masks": {str(m): str(f) for m, f in sorted(law.items())},
        "controls": controls,
    }


def pinned_replay(directory):
    manifest = (directory / "SHA256SUMS").read_bytes()
    require(hashlib.sha256(manifest).hexdigest() == PINNED_MANIFEST_SHA256, "pinned manifest")
    for line in manifest.decode("ascii").splitlines():
        expected, name = line.split()
        actual = hashlib.sha256((directory / name).read_bytes()).hexdigest()
        require(actual == expected, f"pinned file checksum for {name}")
    replay = subprocess.check_output([sys.executable, "-B", str(directory / "replay_coupled.py")])
    require(replay == (directory / "ROOT_REPLAY.txt").read_bytes(), "pinned replay stdout")
    print("PASS public PR #2616 manifest, nine files, and exact replay stdout")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--derive-json", action="store_true", help="print computed data without the fixture")
    parser.add_argument("--pinned-replay", type=Path, help="run the optional PR #2616 comparison")
    args = parser.parse_args()
    result = derive()
    if args.derive_json:
        print(json.dumps(result, indent=2))
        return
    fixture = Path(__file__).with_name("fixture.json")
    require(result == json.loads(fixture.read_text(encoding="utf-8")), "derived data differs from fixture")
    print("PASS native source identity, complete modular orbits, unit slopes, binomial steps")
    print(f"PASS two exact counts agree on {len(result['joint_exact_masks'])} nonzero gate masks")
    for p, fraction in zip(PRIMES[3:], result["prefix_exclusion"]):
        print(f"  through {p}: {fraction} ({float(Fraction(fraction)):.6%})")
    for p, row in result["controls"].items():
        print(f"PASS {p}: j={row['j']}, n={row['odd_n']} gives v=1, n={row['even_n']} gives v=2")
    if args.pinned_replay:
        pinned_replay(args.pinned_replay.resolve())


if __name__ == "__main__":
    main()
