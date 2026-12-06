#!/usr/bin/env python3
"""Short exact cyclotomic replay of the origin-preserving finite zero theorem."""
from functools import lru_cache
from math import gcd


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def divmod_monic(a, b):
    a = trim(a[:])
    out = [0] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and a != [0]:
        j, c = len(a) - len(b), a[-1]
        out[j] = c
        for k, q in enumerate(b):
            a[j + k] -= c * q
        trim(a)
    return trim(out), a


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


@lru_cache(None)
def cyclotomic(n):
    a = [-1] + [0] * (n - 1) + [1]
    for d in divisors(n)[:-1]:
        a, rem = divmod_monic(a, list(cyclotomic(d)))
        assert rem == [0]
    return tuple(a)


def residue_polynomial(b, d, L, start=0):
    a = [0] * d
    x = pow(b, start, d)
    for _ in range(L):
        a[x] += 1
        x = x * b % d
    return a


def zero(a, d):
    return divmod_monic(a, list(cyclotomic(d)))[1] == [0]


def eventual(b, d):
    e, n = 0, d
    while n % b == 0:
        e, n = e + 1, n // b
    x, k = b % n, 1
    while x != 1 % n:
        x, k = x * b % n, k + 1
    return e, k


def mobius(n):
    count, p = 0, 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            count += 1
            if n % p == 0:
                return 0
            while n % p == 0:
                n //= p
        p += 1
    return (-1) ** (count + (n > 1))


def ramanujan(d, n):
    return sum(t * mobius(d // t) for t in divisors(gcd(d, n)))


def main():
    cases = [(3, 1, 4), (5, 1, 4), (3, 4, 8), (5, 8, 8),
             (5, 9, 12), (3, 25, 40), (3, 9, 12), (5, 25, 12),
             (3, 225, 42), (5, 225, 42), (3, 56, 24), (5, 56, 24),
             (5, 216, 36)]
    count = 0
    for b, d, bound in cases:
        e, k = eventual(b, d)
        stationary_zero = zero(residue_polynomial(b, d, k, e), d)
        zeros = []
        for L in range(1, bound + 1):
            direct = zero(residue_polynomial(b, d, L), d)
            predicted = d % b != 0 and L % k == 0 and stationary_zero
            assert direct == predicted, (b, d, L, direct, predicted)
            if direct:
                zeros.append(L)
            count += 1
        print('axis', b, 'modulus', d, 'preperiod', e, 'period', k,
              'stationary_zero', stationary_zero, 'finite_zeros', zeros)

    pair_count = 0
    for d in (15, 24, 30, 45, 60, 75, 225):
        for ell, m in ((1, 1), (2, 3), (3, 2), (4, 5)):
            a = [0] * d
            for u in range(ell):
                for v in range(m):
                    a[(pow(3, u, d) + pow(5, v, d)) % d] += 1
            primitive_zero = zero(a, d)
            assert not primitive_zero  # both origin axes, or H_24 live
            nz = [(x, c) for x, c in enumerate(a) if c]
            primitive_numerator = sum(cx * cy * ramanujan(d, x - y)
                                      for x, cx in nz for y, cy in nz)
            phi = sum(gcd(h, d) == 1 for h in range(d))
            assert primitive_numerator >= phi
            pair_count += 1
    print('PASS:', count, 'finite-axis divisions;', pair_count,
          'mixed integer-norm lower-bound controls')


if __name__ == '__main__':
    main()
