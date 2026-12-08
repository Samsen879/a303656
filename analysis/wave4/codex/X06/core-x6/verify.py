"""Replay small grouped-completion exclusions using only the standard library."""

import json
from math import gcd, isqrt, prod
from pathlib import Path

PANEL = (32, 9, 49, 121)
M = prod(PANEL)
WITNESSES = (
    (),
    (),
    (48828854, 22808, 268),
    (2812, 3134, 78126, 244142812, 1162262092, 6232655788, 652),
)


def powers(base, limit):
    value = 1
    while value <= limit:
        yield value
        value *= base


def matches(n, shift, primes, exact):
    return any((n - shift) % q == 0 and
               (not exact or (n - shift) % (q*q) != 0) for q in primes)


def seed_pair(first, second, n0, count, primes, step=M):
    """Generate only indices satisfying the first two divisibility clauses."""
    candidates = set()
    for q in primes:
        a = (first - n0) * pow(step, -1, q) % q
        for r in primes:
            b = (second - n0) * pow(step, -1, r) % r
            if q == r:
                if a == b:
                    candidates.update(range(a, count, q))
            else:
                start = a + q * ((b - a) * pow(q, -1, r) % r)
                candidates.update(range(start, count, q*r))
    return candidates


def replay():
    source = Path(__file__).resolve().parents[2] / "X05/core-x5/windows.json"
    rows = json.loads(source.read_text())
    assert len(rows) == len(WITNESSES)
    norms = [{(a*a + b*b) % m for a in range(m) for b in range(m)}
             for m in PANEL]
    for row, witness, expected_count in zip(rows, WITNESSES, (0, 0, 229, 153986)):
        l, u = row["gap"]
        residues = row["panel_residues"]
        primes = row["fresh_primes"]
        assert len(set(primes)) == len(primes)
        assert all(q % 4 == 3 and gcd(q, M) == 1 and
                   all(q % d for d in range(2, isqrt(q) + 1)) for q in primes)
        shifts = {p + q for p in powers(3, u) for q in powers(5, u)
                  if p + q < u}
        assert all(s <= l for s in shifts)
        assert len(shifts) == row["shifts"]
        survivors = {s for s in shifts if all(
            (a - s) % m in allowed for a, m, allowed in zip(residues, PANEL, norms)
        )}
        assert sorted(survivors) == row["uncovered"]
        assert set(witness) <= survivors
        base = sum(a * (M // m) * pow(M // m, -1, m)
                   for a, m in zip(residues, PANEL)) % M
        n0 = l + 1 + (base - l - 1) % M
        count = max(0, (u - 1 - n0) // M + 1)
        assert count == expected_count
        print(f"gap=({l},{u}) base={base} interior={count}")
        if not count:
            assert not witness
            continue
        seed = seed_pair(*witness[:2], n0, count, primes)
        for exact in (False, True):
            remaining = {n0 + j*M for j in seed}
            remaining = {n for n in remaining
                         if all(matches(n, s, primes, exact) for s in witness[:2])}
            counts = [len(remaining)]
            for s in witness[2:]:
                if s == witness[-1]:
                    print(f"  exact={exact} before last={sorted(remaining)}")
                remaining = {n for n in remaining if matches(n, s, primes, exact)}
                counts.append(len(remaining))
            print(f"  exact={exact} prefix counts from length 2: {counts}")
            assert not remaining

    # Both shifts share a class modulo 7, with two different classes modulo 49.
    # Check the same-prime CRT branch and two different square vetoes.
    assert seed_pair(2, 9, 51, 15, (7,), step=1) == {0, 7, 14}
    for n, expected in ((51, (False, True)), (58, (True, False)),
                        (65, (True, True))):
        assert all(matches(n, s, (7,), False) for s in (2, 9))
        assert tuple(matches(n, s, (7,), True) for s in (2, 9)) == expected
    print("grouped square-veto control passed")


if __name__ == "__main__":
    replay()
