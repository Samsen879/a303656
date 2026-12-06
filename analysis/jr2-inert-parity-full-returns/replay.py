#!/usr/bin/env python3
"""Exact native and norm controls for the shift-2 return theorem."""
from math import gcd, isqrt

T = (4, 3, 5, 4)
I = (1, 0, 0, 1)


def check(condition, label):
    if not condition:
        raise ValueError(label)


def multiply(A, B, modulus):
    a, b, c, d = A
    e, f, g, h = B
    return tuple(x % modulus for x in (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h))


def power(j, modulus):
    A, B = I, T
    while j:
        if j % 2:
            A = multiply(A, B, modulus)
        B = multiply(B, B, modulus)
        j //= 2
    return A


def residual(j, modulus):
    a, b, _, _ = power(j, modulus)
    return (70 * (a + b)**2 + 2) % modulus


def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p) + 1))


def main():
    check(power(4, 8) == I, "period at 8")
    check([sum(power(j, 8)[:2]) % 8 for j in range(4)] == [1, 7, 7, 1], "u mod 8")
    check(power(3, 27)[:2] == (1, 0), "u period at 27")
    check([residual(j, 27) for j in range(3)] == [18, 3, 18], "exact depth at 3")
    check(power(2, 2) == I and power(10, 5) == I, "base orders in the infinite family")

    for c, rows in (
        (-94, ((1, 5, 2), (1, 490, 179), (1, 423788702, 45015515))),
        (-34, ((3, 1, 0), (1, 85, 64), (1, 3453460, 1236053))),
    ):
        x, d = c, 7
        for a, (e, r, s) in enumerate(rows, 1):
            check(gcd(r, s) == 1 and abs(x + d) == 3**e * (r*r+s*s), (c, a))
            print(f"trace={c}/7 a={a} absolute numerator={abs(x+d)}")
            x, d = x**3 - 3*x*d**2, d**3

    M = 496
    check(power(8, M) == I and power(4, M) != I, "full order modulo 496")
    for p in (3, 11, 647, 3119):
        check(prime(p) and p % 4 == 3, ("inert prime", p))
    check(power(10, 11) == I and power(5, 11) != I and power(2, 11) != I, "order at 11")
    check(
        power(648, 647) == I and power(324, 647) != I and power(216, 647) != I,
        "exact order at 647",
    )
    hits = [j % 81 for j in range(40, 40 + 120*27, 120) if residual(j, 647) == 0]
    check(hits == [46], "one adverse 3-adic class")
    for j in (40, 2800):
        check(j % 120 == 40 and power(j, M) == I, ("same native progression", j))
        check(residual(j, 9) == 3 and residual(j, 11) != 0, ("seed and 11 exclusion", j))
    check(residual(40, 647) != 0, "647 avoided")
    unit = residual(40, 3119**2)
    check(unit % 3119 == 0 and unit != 0, "3119 exact depth one")
    adverse = residual(2800, 647**2)
    check(adverse % 647 == 0 and adverse != 0, "647 exact depth one in bad cell")
    print(f"M={M} order=8 J=40 new p=3119 unit={unit//3119}")
    print(f"M={M} order=8 J=2800 adverse p=647 unit={adverse//647} j mod 81=46")
    check(power(9, 27) == I and power(3, 27) != I, "27 full order")
    check(power(106, 211) == (210, 0, 0, 210), "211 scalar order bound")
    check(power(106*211, 211**2) == (211**2-1, 0, 0, 211**2-1), "211 scalar period")
    check(residual(10550, 211**2) == 92*211, "211 uniform seed")
    j = 2070
    check(power(j, 27) == I and residual(j, 27) == 18, "full return with even seed at 3")
    check(residual(j, 11) != 0, "11 excluded at 2070")
    for p, digit in ((211, 156), (223, 42)):
        check(prime(p) and p % 4 == 3 and residual(j, p*p) == digit*p, ("211 seed branch", p))
    print("M=27 order=9 J=2070 exact units (211,223)=(156,42)")
    print("PASS")


if __name__ == "__main__":
    main()

