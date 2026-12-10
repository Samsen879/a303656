"""Replay the capacity certificates and independently enumerate small norms."""

from collections import Counter
from itertools import combinations
from math import isqrt


def is_prime(number):
    return number >= 2 and all(
        number % divisor for divisor in range(2, isqrt(number) + 1)
    )


def capacity(prime, offsets):
    return max(Counter(offset % prime for offset in offsets).values())


def price_demand(bound, palette):
    inert = [p for p in range(3, bound // 3 + 1, 4) if is_prime(p)]
    return min(
        int(p in palette) + int(q in palette)
        for p, q in combinations(inert, 2)
        if p * q <= bound
    )


def direct_norms(residuals):
    squares = [a * a for a in range(isqrt(max(residuals)) + 1)]
    represented = {a + b for a in squares for b in squares}
    return [r for r in residuals if r in represented]


def main():
    palette = (3, 7)
    cases = [
        (87, [(0, 0), (0, 1), (2, 0)], [85, 81, 77], [1, 1, 1], 2),
        (103, [(0, 0), (2, 0), (4, 0)], [101, 93, 21], [1, 1, 2], 3),
    ]
    for target, cells, expected_residuals, expected_demands, expected_cap in cases:
        offsets = [3**c + 5**d for c, d in cells]
        residuals = [target - offset for offset in offsets]
        assert residuals == expected_residuals
        demands = [price_demand(r, palette) for r in residuals]
        cap = sum(capacity(p, offsets) for p in palette)
        assert demands == expected_demands
        assert cap == expected_cap < sum(demands)
        assert all(r > 0 and r % 4 == 1 for r in residuals)
        expected_norms = {87: [85, 81], 103: [101]}
        assert direct_norms(residuals) == expected_norms[target]

    assert 81 == 3**4 and 85 % 3 and 77 % 3
    for k in (1, 2, 32, 64):
        scale = 3 ** (2 * k)
        target = 1 + 102 * scale
        residuals = [target - 3 ** (2 * k + c) - 1 for c in (0, 2, 4)]
        assert residuals == [scale * r for r in (101, 93, 21)]
    print("Pair demands, capacities, direct square sums and scaling checks passed.")


if __name__ == "__main__":
    main()
