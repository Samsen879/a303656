"""Enumerate local masks, then CRT-lift the deepest jointly blocked prefix."""
from collections import defaultdict
from itertools import product
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
import fibrekit

PRIMES = (3, 7, 11, 19)  # Ordinary Gaussian inert primes include 3.
SHIFTS = (2, 4, 6, 8, 10, 14)
MODULI = tuple(p * p for p in PRIMES)
MODULUS = prod(MODULI)


def local_masks(p, modulus):
    classes = defaultdict(list)
    for a in range(modulus):
        mask = sum(
            1 << i for i, s in enumerate(SHIFTS)
            if (a - s) % p == 0 and (a - s) % modulus != 0
        )
        classes[mask].append(a)
    return classes


def main():
    assert fibrekit.is_prime(3) and all(map(fibrekit.is_inert, PRIMES[1:]))
    tables = [local_masks(p, q) for p, q in zip(PRIMES, MODULI)]
    histogram = [0] * (len(SHIFTS) + 1)
    deepest_classes = []
    for masks in product(*tables):
        union = 0
        for mask in masks:
            union |= mask
        depth = next((i for i in range(len(SHIFTS)) if not union >> i & 1), len(SHIFTS))
        residue_lists = [table[mask] for table, mask in zip(tables, masks)]
        histogram[depth] += prod(map(len, residue_lists))
        if depth == 5:
            deepest_classes.append(residue_lists)

    coefficients = [MODULUS // q * pow(MODULUS // q, -1, q) for q in MODULI]
    lift, residues = min(
        (sum(a * b for a, b in zip(residues, coefficients)) % MODULUS or MODULUS, residues)
        for residue_lists in deepest_classes for residues in product(*residue_lists)
    )
    assert sum(histogram) == MODULUS
    assert histogram == [11459973, 5387348, 1912864, 383640, 106536, 12960, 0]
    assert (lift, residues) == (3445, (7, 15, 57, 196))

    shifts = sorted(
        (3**c + 5**d, c, d)
        for c in range(lift.bit_length()) for d in range(lift.bit_length())
        if 3**c + 5**d <= lift
    )
    assert tuple(s for s, _, _ in shifts[:6]) == SHIFTS
    good = []
    panel_blocked = 0
    for s, c, d in shifts:
        residual = lift - s
        factors = fibrekit.factorize(residual) if residual else {}
        bad_primes = {p for p, e in factors.items() if p % 4 == 3 and e % 2}
        panel_blocked += any(factors.get(p) == 1 for p in PRIMES)
        if not bad_primes:
            good.append((s, c, d, residual))
    assert (len(shifts), panel_blocked, len(good)) == (46, 23, 9)
    assert good[0] == (32, 3, 1, 3413)
    print(f"M={MODULUS} depth histogram={histogram}")
    print(f"least lift={lift} residues={residues}")
    print(f"pairs={len(shifts)} panel-blocked={panel_blocked} norms={len(good)} first={good[0]}")


if __name__ == "__main__":
    main()
