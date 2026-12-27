"""Reconstruct and check two X130 certificates with the standard library."""
from itertools import combinations
from math import isqrt, prod

CELLS = tuple((c, d) for d in (0, 18) for c in (4, 6))
SHIFTS = tuple(3**c + 5**d for c, d in CELLS)
DIFFERENCES = tuple(b - a for a, b in combinations(SHIFTS, 2))
COLLISION_PRIMES = (7, 19, 31, 79, 4463, 5167, 55888087)


def prime(p):
    return p >= 2 and all(p % k for k in range(2, isqrt(p) + 1))


def extend(value, modulus, residue, q):
    return value + modulus * ((residue - value) * pow(modulus, -1, q) % q), modulus * q


def verify_collision_palette():
    for difference in DIFFERENCES:
        remaining = difference
        # Remove certified collision primes and 3, then check every other factor.
        for p in (3, *COLLISION_PRIMES):
            assert prime(p) and p % 4 == 3
            while remaining % p == 0:
                remaining //= p
        for d in range(2, isqrt(remaining) + 1):
            if d * d > remaining:
                break
            if remaining % d == 0:
                assert d % 4 != 3
                while remaining % d == 0:
                    remaining //= d
        assert remaining % 4 != 3


def verify_case(x, y, end, witnesses, expected):
    a = SHIFTS[0] + x*x
    assert a == SHIFTS[end] + y*y and a >= 2 * max(SHIFTS)
    assert a % 108 == 91
    value, modulus = 0, 18
    palette = set(COLLISION_PRIMES)
    palette.update(p for p in range(7, 1001, 4) if prime(p))
    for p in sorted(palette):
        forbidden = [s for s in SHIFTS if p <= 1000 or
                     sum((s - v) % p == 0 for v in SHIFTS) > 1]
        r = next(r for r in range(p) if all((r*r + a - s) % p for s in forbidden))
        value, modulus = extend(value, modulus, r, p)
    for j, p, r in witnesses:
        assert p > 1000 and p % 4 == 3 and prime(p)
        assert all(d % p for d in DIFFERENCES)
        assert (r*r + a - SHIFTS[j]) % p == 0
        assert (r*r + a - SHIFTS[j]) % (p*p) != 0
        value, modulus = extend(value, modulus, r, p*p)
    assert 0 <= value < modulus
    n = a + value*value
    residuals = [n - s for s in SHIFTS]
    assert all(n <= 2*r and r < n and r % 108 == 9 for r in residuals)
    assert residuals[0] == value*value + x*x
    assert residuals[end] == value*value + y*y
    for p in palette:
        if p <= 1000:
            assert all(r % p for r in residuals)
        assert sum(r % p == 0 for r in residuals) <= 1
    for j, p, _ in witnesses:
        assert residuals[j] % p == 0 and residuals[j] % (p*p) != 0
        k = a - SHIFTS[j]
        assert isqrt(k)**2 < k < (isqrt(k) + 1)**2

    scores = []
    for edges in (((0, 2), (1, 3)), ((0, 1), (2, 3))):
        left = [int(i in (0, end)) for i, _ in edges]
        right = [int(j in (0, end)) for _, j in edges]
        scores.append(2*sum(map(prod, zip(left, right))) - sum(left)*sum(right))
    assert tuple(scores) == expected
    print(f"sign numerators={scores}, t={value}, n={n}")


if __name__ == "__main__":
    verify_collision_palette()
    verify_case(167669949, 167658573, 3, ((1, 1019, 109), (2, 1031, 122)), (-1, -1))
    verify_case(317891438805, 317891438799, 2, ((1, 1019, 181), (3, 1087, 87)), (1, 0))
