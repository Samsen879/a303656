"""Three named controls. No search over target integers."""
from collections import Counter
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
import fibrekit as fk


def slots(shifts, cutoff, demand):
    chosen = []
    for p in fk.primes_upto(23):
        if p <= cutoff or p % 4 != 3:
            continue
        occupancy = Counter(s % p for s in shifts)
        chosen.extend([p] * max(occupancy.values()))
        if len(chosen) >= demand:
            return chosen[:demand]
    raise AssertionError("control exceeds prime endpoint 23")


def main():
    for n, pairs, cutoff, expected_slots, expected_product in [
        (105, ((1, 0), (3, 0)), 3, [7, 11, 19, 23], 7777),
        (35, ((2, 1), (1, 2)), 2, [3, 7, 7], 147),
    ]:
        shifts = [3**c + 5**d for c, d in pairs]
        residuals = [n - s for s in shifts]
        odd_parts = [fk.oddpart(r) for r in residuals]
        assert all(
            e % 2 == 0 for u in odd_parts for p, e in fk.factorize(u).items()
            if p % 4 == 3 and p <= cutoff
        )
        demand = sum(2 if u % 4 == 1 else 1 for u in odd_parts)
        q = slots(shifts, cutoff, demand)
        assert q == expected_slots and prod(odd_parts) == expected_product
        print(f"n={n}, shifts={shifts}, residuals={residuals}, slots={q}, "
              f"product={prod(odd_parts)}, bound={prod(q)}")
    assert pow(5, 2310, 9*49*121) == 1
    assert (499 % 9, (499-2) % 49, (499-4) % 121) == (4, 7, 11)
    print("strip: n=499 (mod 53361), d=0 (mod 2310), all c >= 0")


if __name__ == "__main__":
    main()
