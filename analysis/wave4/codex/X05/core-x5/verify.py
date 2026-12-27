"""Independent powers, raw CRT-class optimization, and completion checks."""
import itertools
import json
from math import prod
from pathlib import Path

MODULI = (32, 9, 49, 121)


def menu(limit):
    sums = set()
    a = 1
    while a < limit:
        b = 1
        while a+b <= limit:
            sums.add(a+b)
            b *= 5
        a *= 3
    return sums


def optimize(shifts):
    tables = []
    for q in MODULI:
        allowed = [False]*q
        for a in range(q):
            for b in range(q):
                allowed[(a*a+b*b) % q] = True
        table = []
        for residue in range(q):
            word = 0
            for s in reversed(shifts):
                word = 2*word+int(not allowed[(residue-s) % q])
            table.append(word)
        tables.append(table)
    best_count = len(shifts)+1
    for indices in itertools.product(*(range(q) for q in MODULI)):
        a,b,c,d = indices
        word = tables[0][a]|tables[1][b]|tables[2][c]|tables[3][d]
        count = len(shifts)-word.bit_count()
        if count < best_count:
            best_count = count
            best = indices
            uncovered = [s for i,s in enumerate(shifts) if not (word >> i)&1]
    return best, uncovered


def sieve(bound):
    primes = set(range(2,bound+1))
    for q in range(2,bound+1):
        if q in primes:
            primes.difference_update(range(q*q,bound+1,q))
    return primes


def main():
    rows = json.loads(Path(__file__).with_name("windows.json").read_text())
    assert [r["scale"] for r in rows] == [1000,1000000,1000000000,500000000000]
    for row, expected in zip(rows, [2,16,44,61]):
        x = row["scale"]
        lo, hi = row["gap"]
        all_shifts = menu(2*x)
        assert x <= lo < hi <= 2*x <= 10**12
        assert not any(lo < s < hi for s in all_shifts)
        cuts = sorted({x,2*x}|{s for s in all_shifts if x <= s <= 2*x})
        offsets = [j-i for i,j in zip(cuts,cuts[1:])]
        cut = offsets.index(max(offsets))
        assert [lo,hi] == cuts[cut:cut+2]
        shifts = sorted(s for s in all_shifts if s <= lo)
        assert len(shifts) == row["shifts"]
        residues, uncovered = optimize(shifts)
        assert list(residues) == row["panel_residues"]
        assert len(uncovered) == expected and uncovered == row["uncovered"]
        qs = row["fresh_primes"]
        primes = sieve(max(qs))
        assert qs == sorted(q for q in primes if q > expected and q % 4 == 3
                            and 3*7*11 % q != 0)[:expected]
        period = prod(MODULI)*prod(qs)
        assert period.bit_length() == row["lift_modulus_bits"]
        assert ((expected+1)*period).bit_length() == row["sufficient_width_bits"]
        a = row["least_nonnegative_lift"]
        assert 0 <= a < period and [a%q for q in MODULI] == list(residues)
        assert all((a-s)%q == 0 for s,q in zip(uncovered,qs))
        j = -(-(lo+1-a)//period)
        assert a+j*period >= hi and row["lifts_inside"] == 0
        assert row["valid_tried_lifts"] == []
        print(f"raw CRT tuples={prod(MODULI)} x={x}: k={expected}, verified exact list, no completion lift")

    # Synthetic two-row control for the maximal k spoiled initial lifts.
    assert all(n % 2 == 1 and n % 3 == 2 and n % 7 == 4 for n in (11,53,95))
    assert (11-2) % 9 == 0 and (53-4) % 49 == 0
    assert (95-2) % 9 == 3 and (95-4) % 49 == 42
    print("two-spoiled-lift control passes (11, 53, 95)")


if __name__ == "__main__":
    main()
