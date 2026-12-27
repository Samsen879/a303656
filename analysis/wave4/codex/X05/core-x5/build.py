"""Optimize the actual same-residue panel on four frozen, deterministic gaps."""
from itertools import product
import json
from math import isqrt, prod
from pathlib import Path

SCALES = (10**3, 10**6, 10**9, 5*10**11)
MODULI = (32, 9, 49, 121)
PRIMES = (3, 7, 11)
M = prod(MODULI)


def shifts_at_most(n):
    return sorted({3**c+5**d for c in range(n.bit_length())
                   for d in range(n.bit_length()) if 3**c+5**d <= n})


def window(x):
    cuts = sorted({x, 2*x} | {s for s in shifts_at_most(2*x) if s >= x})
    return max(zip(cuts, cuts[1:]), key=lambda gap: gap[1]-gap[0])


def panel_masks(shifts, modulus):
    squares = {x*x % modulus for x in range(modulus)}
    norms = {(a+b) % modulus for a in squares for b in squares}
    representatives = {}
    for a in range(modulus):
        mask = sum(1 << i for i, s in enumerate(shifts) if (a-s) % modulus not in norms)
        representatives.setdefault(mask, a)
    return representatives


def fresh_primes(k):
    result = []
    for p in range(3, 10001, 4):
        if len(result) == k:
            break
        if p > k and p not in PRIMES and all(p % d for d in range(2, isqrt(p)+1)):
            result.append(p)
    assert len(result) == k
    return result


def main():
    results = []
    for x in SCALES:
        left, right = window(x)
        shifts = shifts_at_most(left)
        tables = [panel_masks(shifts, q) for q in MODULI]
        best = None
        for (u, a), (v, b), (w, c), (z, d) in product(*(t.items() for t in tables)):
            candidate = (len(shifts)-(u|v|w|z).bit_count(), (a,b,c,d), u|v|w|z)
            if best is None or candidate < best:
                best = candidate
        k, residues, mask = best
        uncovered = [s for i, s in enumerate(shifts) if not mask >> i & 1]
        qs = fresh_primes(k)
        m, lift = 1, 0
        for q, a in zip((*MODULI, *qs), (*residues, *uncovered)):
            lift += m*((a-lift)*pow(m, -1, q) % q)
            m *= q
        assert m == M*prod(qs)
        lo = (left-lift)//m+1
        hi = (right-1-lift)//m
        count = max(0, hi-lo+1)
        survivors = None
        if count <= k+1:
            survivors = [
                lift+j*m for j in range(lo, hi+1)
                if all((lift+j*m-s) % (q*q) for s,q in zip(uncovered,qs))
            ]
        results.append({"scale": x, "gap": [left,right], "shifts": len(shifts),
                        "panel_residues": residues, "uncovered": uncovered,
                        "fresh_primes": qs, "lift_modulus_bits": m.bit_length(),
                        "sufficient_width_bits": ((k+1)*m).bit_length(),
                        "least_nonnegative_lift": lift, "lifts_inside": count,
                        "valid_tried_lifts": survivors})
        print(f"x={x}, gap=({left},{right}), shifts={len(shifts)}, k={k}, residues={residues}, "
              f"cost bits={(m.bit_length(),((k+1)*m).bit_length())}, lifts={count}", flush=True)
    Path(__file__).with_name("windows.json").write_text(json.dumps(results, indent=2)+"\n")


if __name__ == "__main__":
    main()
