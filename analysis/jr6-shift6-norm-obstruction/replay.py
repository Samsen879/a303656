#!/usr/bin/env python3
"""Fixed arithmetic controls for the shift-6 norm obstruction."""
from math import isqrt, lcm, prod

T = (4, 3, 5, 4)
I = (1, 0, 0, 1)
ROWS = (
    # Prime, full order, prime divisors of order, known hit index, unit
    (23, 24, (2, 3), 4, 15),
    (59, 58, (2, 29), 8, 8),
    (67, 33, (3, 11), 3, 43),
    (107, 54, (2, 3), 8, 99),
    (139, 140, (2, 5, 7), 11, 3),
    (479, 239, (239,), 10, 445),
)


def check(test, label):
    if not test:
        raise ValueError(label)


def is_prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p) + 1))


def multiply(A, B, m):
    a, b, c, d = A
    e, f, g, h = B
    return tuple(x % m for x in (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h))


def power(j, m):
    A, B = I, T
    while j:
        if j % 2:
            A = multiply(A, B, m)
        B = multiply(B, B, m)
        j //= 2
    return A


def state(j, m):
    a, b, c, d = power(j, m)
    return (a+b) % m, (c+d) % m


def residual(j, s, m):
    u, _ = state(j, m)
    return (70*u*u+4-s) % m


def main():
    check(power(4, 8) == I, "period of u modulo 8")
    check([state(j, 8)[0] for j in range(4)] == [1, 7, 7, 1], "u mod 8")
    check(power(16, 64) == I, "period for shift 10 mod 256")
    check(residual(8, 10, 256) == 192, "shift-10 parity")
    check(residual(10550, 2, 211**2) == 211*92, "known shift-2 depth")
    check(power(106*211, 211**2) == (211**2-1,0,0,211**2-1), "shift-2 period")

    for p, order, factors, j, digit in ROWS:
        check(is_prime(p) and p % 4 == 3, ("inert prime", p))
        check(power(order, p) == I, ("full order bound", p))
        check(all(power(order // q, p) != I for q in factors), ("minimum order", p))
        check(residual(j, 6, p*p) == digit*p and digit % p, ("depth one", p))

    M = prod(p for p, _, _, _, _ in ROWS)
    k = lcm(*(order for _, order, _, _, _ in ROWS))
    J, L = 3770114400360, 12891358917360
    check(M == 647722139473 and k == 576381960, "family base")
    check(k % 16 == 8 and k % 53 != 0, "compatible full order")
    check(0 < J < L and J % k == L % k == 0, "native return divisibility")
    check(power(J, M) == power(L, M) == I, "both full returns")
    check(J % 16 == 8 and L % 16 == 0, "dyadic phase")
    check(J % 106 == 56 and J % 211 == 0, "211 phase")
    check(L % (106*211) == 0, "211 depth preservation")
    check(residual(J, 2, 211**2) == 211*92, "same-return shift 2")
    check(residual(J, 10, 256) == 192, "same-return shift 10")
    for p, _, _, _, _ in ROWS:
        check(residual(J, 6, p) == 68 % p != 0, ("blocked shift 6 seed", p))
    print(f"M={M} exact order={k}; J={J}, L={L}")
    print("shift 2: exact depth one at 211; shift 10: odd inert depth by parity")
    print("shift 6: six actual seeds blocked")

    C = 256*M
    w = residual(J, 6, 4*C) // 4
    x, y = 98453765199897, 38863328368384
    check(w % 256 == 25**2 % 256 and w % M == 17, "local native data")
    check((x*x+y*y) % C == w, "same-modulus square-sum control")
    print(f"shift-6 normalized residual agrees with {x}^2+{y}^2 mod {C}")

    for p, a, b, digit in ((59,34,50,8), (107,28,35,99)):
        u, v = state(8, p)
        check(a*a % p == 35 % p and b*b % p == (-273) % p, ("split roots", p))
        check((1+u*a) % p == (13+v*b) % p == 0, ("marked prime ideals", p))
        check((1-u*a) % p != 0 and (13-v*b) % p != 0, ("other ideals units", p))
        check(residual(8, 6, p*p) == digit*p, ("exact depth", p))
    check(power(8, 496) == I and power(4, 496) != I, "positive-control full order")
    check(68 == 2**2+8**2, "initial sum-of-squares control")
    check((-6+1) % 7 != 0 and (-6-1) % 7 == 0 and 36+13 == 7**2, "Eisenstein data")
    print("native norm check: at J=8, both fields mark exactly one ideal at each of 59 and 107")
    print("PASS")


if __name__ == "__main__":
    main()

