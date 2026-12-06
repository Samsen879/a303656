#!/usr/bin/env python3
"""Replay fixed Pell controls using only the Python standard library."""
from math import gcd, isqrt, lcm

IDENTITY = (1, 0, 0, 1)
T = (4, 3, 5, 4)
M = 3_220_058_340
K = 66_121_740
J = 59288076534762297582931349846929228398660
L = 87498386351475678814467185135799323913540
# shift, p, discriminant, residue of j modulo (p-1)/2, depth-one unit
ROWS = (
    (2, 133499, 15, 37817, 28610),
    (6, 819899, -13, 399523, 520133),
    (10, 940019, -33, 469872, 10329),
)


def check(condition, label):
    if not condition:
        raise ValueError(label)


def prime_divisors(n):
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            yield d
            while n % d == 0:
                n //= d
        if d * d > n:
            break
    if n > 1:
        yield n


def multiply(a, b, m):
    return tuple(
        sum(a[2 * i + k] * b[2 * k + j] for k in range(2)) % m
        for i in range(2) for j in range(2)
    )


def matrix_power(j, m):
    result, base = IDENTITY, T
    while j:
        if j % 2:
            result = multiply(result, base, m)
        j //= 2
        base = multiply(base, base, m)
    return result


def residual(j, s, m):
    a, b, _, _ = matrix_power(j, m)
    return (70 * (a + b) ** 2 + 4 - s) % m


def square_root(a, p):
    r = pow(a % p, (p + 1) // 4, p)
    check((r * r - a) % p == 0, ("square", a, p))
    return r


def lift_square_root(a, r, p):
    return r + p * ((a - r * r) // p * pow(2 * r, -1, p) % p)


def check_class(s, p):
    check(list(prime_divisors(p)) == [p] and p > 13, ("prime", p))
    check(
        (p % 24, p % 5, p % 7, p % 11, p % 13)
        == (11, 4, 2 if s == 2 else 3, 3, 2), ("class", p)
    )
    for q in set(prime_divisors(K)) - {2, 3, 5, 7, 11, 13}:
        check(p % q not in (0, 1), ("avoid", p, q))


def exact_order(x, order, p):
    check(pow(x, order, p) == 1, ("order bound", p))
    for q in prime_divisors(order):
        check(pow(x, order // q, p) != 1, ("minimality", p, q))


def main():
    check(M == 60 * 9 * 211 * 479 * 59, "M")
    check(matrix_power(K, M) == IDENTITY, "K")
    for q in prime_divisors(K):
        check(matrix_power(K // q, M) != IDENTITY, ("M order", q))
    check(0 < J < L and J % K == 0, "native index range")
    check(matrix_power(J, M) == matrix_power(L, M) == IDENTITY, "native return")
    check(L == lcm(K, *(p * (p - 1) for _, p, _, _, _ in ROWS)), "L")
    for s, p, disc, a, unit in ROWS:
        check_class(s, p)
        h = (p - 1) // 2
        check(gcd(p * h, K) == 1 and J % h == a and J % p == 0, p)
        root15 = square_root(15, p)
        lam = 4 + root15
        beta = (((s - 18) // 2 + square_root(disc, p)) * pow(7, -1, p)) % p
        exact_order(lam, 2 * h, p)
        check(pow(lam, 2 * a + 1, p) == beta, ("phase", p))
        lam2 = 4 + lift_square_root(15, root15, p)
        check(pow(lam2, 2 * h, p * p) != 1, ("w=1", p))
        check(residual(J, s, p * p) == p * unit, ("exact depth", p))
        check(matrix_power(L, p * p) == IDENTITY, ("hold depth", p))
        for t, depth in ((1, 1), (p, 2), (p * p, 3)):
            modulus = p ** (depth + 1)
            diff = residual(J + K * h * t, s, modulus) - residual(J, s, modulus)
            check(diff % p ** depth == 0 and diff % modulus != 0, ("slope", p, t))
        print(f"s={s:2d} p={p} h={h} phase={a} depth=1 unit={unit}")

    p = 6225299
    lam = (4 + square_root(15, p)) % p
    order = 366194
    exact_order(lam, order, p)
    for s, disc, value in ((6, -13, 2169982), (10, -33, 4069964)):
        check_class(s, p)
        beta = ((s - 18) // 2 + square_root(disc, p)) * pow(7, -1, p) % p
        check(pow(beta, (p - 1) // 2, p) == p - 1, ("nonsquare", s))
        ratio = beta * pow(lam, -1, p) % p
        check(pow(ratio, order // 2, p) == value and value != 1, ("orbit miss", s))
    print(f"p={p} passes the residue class and misses both original roots for s=6,10")

    for s, d, z in ((2, 2, 6), (6, 17, 2), (10, 1, 8)):
        check(74 - s == d * z * z, ("squarefree control", s))
        check((210 * d * z) ** 2 == 15 * d * (74 - 4) * (74 - 32) * (74 - s), s)
    print(f"M={M} ord_M(T)={K} J={J} L={L}")
    print("PASS: exact native controls")


if __name__ == "__main__":
    main()

