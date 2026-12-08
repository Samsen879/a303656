"""Replay the one-gap exclusion without scanning targets."""

from collections import defaultdict
from itertools import combinations, product
from math import isqrt, prod

LOWER, UPPER = 24114532, 43046722
EXCEPTIONAL = (7, 11, 23, 547, 3851)


def prime_factors(n):
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            yield divisor
            while n % divisor == 0:
                n //= divisor
        divisor += 1
    if n > 1:
        yield n


def buckets(grid, p):
    groups = defaultdict(set)
    for s in grid:
        groups[s % p].add(s)
    return tuple(groups.values())


def replay():
    assert 3**16 + 1 == UPPER and 5**11 + 1 > UPPER
    labels = defaultdict(list)
    for c, d in product(range(16), range(11)):
        labels[3**c + 5**d].append((c, d))
    assert max(labels) == LOWER and len(labels) == 175
    assert {s: cd for s, cd in labels.items() if len(cd) > 1} == {
        28: [(1, 2), (3, 0)]
    }
    exceptional = tuple(sorted({
        p for h in range(1, 15) for p in prime_factors(3**h - 1)
        if p > 3 and p % 4 == 3
    }))
    assert exceptional == EXCEPTIONAL

    for parity in (0, 1):
        columns = tuple(range(parity, 11, 2))
        grid = {3**c + 5**d for c in range(1, 16) for d in columns}
        groups = [buckets(grid, p) for p in exceptional]
        maxima = [max(map(len, group)) for group in groups]
        assert maxima == ([16, 12, 6, 2, 3], [14, 9, 7, 3, 2])[parity]
        assert max(maxima[3:]) <= len(columns)
        excess = []
        for k in range(4):
            worst = max(
                max(len(set().union(*chosen)) for chosen in product(*panel))
                - k * len(columns)
                for panel in combinations(groups[:3], k)
            )
            excess.append(worst)
        cap = 12 * len(columns) + max(excess)
        assert len(grid) == (89, 75)[parity] and cap < len(grid)
        print(f"parity={parity} shifts={len(grid)} maxima={maxima} "
              f"excess_by_exception_count={excess} cap_12={cap}")

    smallest = tuple(p for p in range(7, 104, 4)
                     if all(p % d for d in range(2, isqrt(p) + 1)))
    assert len(smallest) == 13
    modulus = prod(smallest)
    assert modulus == 399602080723446974527 and modulus > UPPER - LOWER
    print(f"minimum distinct-prime product={modulus} gap width={UPPER - LOWER}")


if __name__ == "__main__":
    replay()
