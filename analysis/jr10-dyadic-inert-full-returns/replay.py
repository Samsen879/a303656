#!/usr/bin/env python3
"""Exact matrix, norm, and integer controls for the shift-10 proof."""
from math import gcd, isqrt, lcm, prod

T = (4, 3, 5, 4)
I = (1, 0, 0, 1)
NORMS = (
    ((2, 2), (751, 1)),
    ((2, 2), (503, 1), (4583, 1)),
    ((2, 2), (17, 2), (1553, 1), (47399057, 1)),
    ((2, 2), (31, 2), (1469057, 1), (61769567, 1), (20758758751, 1)),
)


def check(condition, label):
    if not condition:
        raise ValueError(label)


def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p) + 1))


def matrix_product(A, B, m):
    a, b, c, d = A
    e, f, g, h = B
    return tuple(x % m for x in (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h))


def matrix_power(j, m):
    A, B = I, T
    while j:
        if j % 2:
            A = matrix_product(A, B, m)
        B = matrix_product(B, B, m)
        j //= 2
    return A


def residue(j, s, m):
    a, b, _, _ = matrix_power(j, m)
    return (70*(a+b)**2 + 4-s) % m


def exact_residual(j):
    u = v = 1
    for _ in range(j):
        u, v = 4*u + 3*v, 5*u + 4*v
    return 70*u*u-6


def check_order(m, order, factors):
    check(matrix_power(order, m) == I, ("return order", m))
    for q in factors:
        check(matrix_power(order // q, m) != I, ("minimal order", m, q))


def main():
    check(matrix_power(16, 64) == I, "period for residual modulo 256")
    check(residue(0, 10, 256) == 64 and residue(8, 10, 256) == 192, "2-adic trigger")

    x, y, d = -32, -6, 7
    for t, factors in enumerate(NORMS, 2):
        n = x*x + 55*y*y
        check(n == prod(p**e for p, e in factors), ("norm factorization", t))
        check(all(prime(p) for p, _ in factors), ("factor primality", t))
        modulus = 2**(t+4)
        check(all(p % modulus != modulus-1 for p, _ in factors), ("prime phase", t))
        print(f"t={t} norm={n} has no prime divisor congruent to -1 mod {modulus}")
        x, y, d = x*x-55*y*y-2*d*d, 2*x*y, d*d

    check_order(496, 8, (2,))
    p = 187623279681391
    factors = ((2,1), (3,4), (5,1), (7,2), (17,1), (31,1),
               (113,1), (163,1), (487,1))
    check(all(prime(q) for q, _ in factors), "p-1 factors")
    check(prod(q**e for q, e in factors) == p-1 and p % 4 == 3, "p-1 and inertness")
    check(pow(3, p-1, p) == 1, "Lucas order bound")
    check(all(gcd(pow(3, (p-1)//q, p)-1, p) == 1 for q, _ in factors), "Lucas witness")
    check(exact_residual(8) == 64*p, "sole inert prime with exact depth one")
    print(f"M=496 order=8 J=8 p={p} depth=1")

    check_order(1905632, 16, (2,))
    r, s = 60243580769454, 193005690942395
    check(exact_residual(16) == 64*(r*r+s*s), "nonzero sum-of-squares return")
    check(matrix_power(1711, 59**2) == (3480,0,0,3480), "59 complete scalar period")
    check(residue(649, 10, 59**2) == 20*59, "59 locked seed")
    j = 180304
    check(j % 16 == j % 59 == 0 and j % 29 == 11, "seeded return index")
    check(prime(107) and 107 % 4 == 3, "107 inertness")
    check(residue(j, 10, 59**2) == 20*59 and residue(j, 10, 107**2) == 37*107, "two odd depths")
    print("M=1905632 order=16 J=16 is a sum-of-squares control")
    print("M=1905632 order=16 J=180304 has depth one at both 59 and 107")

    check(residue(10550, 2, 211**2) == 92*211, "211 locked seed")
    check(matrix_power(106*211, 211**2) == (211**2-1,0,0,211**2-1), "211 scalar period")
    check(residue(4790, 6, 479**2) == 221*479, "479 locked seed")
    check(matrix_power(239*479, 479**2) == I, "479 full period")

    primes = (59, 283, 419, 971)
    bounds = (58, 282, 418, 194)
    check(all(prime(p) and matrix_power(o, p) == I for p, o in zip(primes, bounds)), "family orders")
    M = prod(primes)
    k = lcm(*bounds)
    check_order(M, k, (2,3,11,19,29,47,97))
    J, L = 995938839669955896, 1698035841187069296
    check(matrix_power(J, M) == matrix_power(L, M) == I, "joint full return")
    check(J % 16 == 8 and L % 16 == 0, "joint parity")
    check(residue(J, 2, 211**2) == 92*211, "joint shift 2")
    check(residue(J, 6, 479**2) == 221*479, "joint shift 6")
    check(residue(J, 10, 256) == 192, "joint shift 10 forced odd-depth existence")
    check(all(residue(J, 10, p) == 64 % p != 0 for p in primes), "old shift 10 panel silent")
    check(L % (106*211) == 0 and L % (239*479) == 0, "preserve first two seeds")
    print(f"M={M} order={k} J={J} L={L}")
    print("same-return units: s=2 at 211 -> 92, s=6 at 479 -> 221")
    print("s=10 has parity-forced odd depth beyond all four blocked primes")
    print("PASS")


if __name__ == "__main__":
    main()

