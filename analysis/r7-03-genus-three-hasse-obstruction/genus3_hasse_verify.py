#!/usr/bin/env python3
"""Independent exact local certificate for the genus-three C^(11).

Global emptiness is supplied by the separate T3 proof, not by this script.
No project modules or computer-algebra system are imported.
"""

from math import isqrt
import json

A, B, C = 44450076, -745360, 3125


def f(x):
    return A * x**8 + B * x**4 + C


def vp(n, p):
    assert n != 0
    n = abs(n)
    value = 0
    while n % p == 0:
        value += 1
        n //= p
    return value


def primes_through(n):
    return [p for p in range(2, n + 1)
            if all(p % d for d in range(2, isqrt(p) + 1))]


assert A == 3036 * 11**4 == 2**2 * 3 * 11**5 * 23
assert B == -6160 * 11**2 == -2**4 * 5 * 7 * 11**3
assert C == 5**5
delta = B**2 - 4 * A * C
assert delta == -4400 * 11**4 == -2**4 * 5**2 * 11**5
discriminant = 2**16 * A**3 * C**3 * delta**4
assert discriminant == 2**38 * 3**3 * 5**23 * 11**35 * 23**3

rows = [(3, 1, 1), (5, 1, 1), (7, 1, 3), (11, 0, 1),
        (13, 2, 6), (17, 1, 5), (19, 0, 3), (23, 2, 6),
        (29, 0, 14), (31, 0, 5)]
assert [2] + [p for p, _, _ in rows] == primes_through(36)
assert {2, 3, 5, 11, 23}.issubset({2} | {p for p, _, _ in rows})

lifts = []
for p, q, root in rows:
    value = f(q)
    assert (root * root - value) % p == 0
    assert (2 * root) % p != 0
    modulus = p
    for _ in range(3):
        correction = ((value - root * root) // modulus
                      * pow(2 * root, -1, p)) % p
        root += correction * modulus
        modulus *= p
        assert (root * root - value) % modulus == 0
    lifts.append({"p": p, "q": q, "W_mod_p4": root,
                  "modulus": modulus, "unit_derivative": True})

assert f(1) == 43707841
assert vp(f(1) - 1, 2) == 6 > 2 * vp(2, 2)
assert C == 5 * 25**2
assert isqrt(C)**2 != C
assert isqrt(f(1))**2 != f(1)

# Exact Hasse bound at the threshold; the proof writes its difference
# at p=37+k as k^2+40k+112, so no finite prime search supplies the tail.
assert (37 + 1)**2 - 36 * 37 == 112

print(json.dumps({
    "status": "PASS",
    "curve": "W^2=44450076*q^8-745360*q^4+3125",
    "discriminant_factorization": {2: 38, 3: 3, 5: 23, 11: 35, 23: 3},
    "odd_hensel_lifts": lifts,
    "dyadic_residual_valuation": 6,
    "dyadic_derivative_valuation": 1,
    "uniform_good_prime_tail_starts": 37,
    "everywhere_local_solubility": "certified by the accompanying proof",
    "global_emptiness_dependency": "separate genus-three T3 theorem"
}, indent=2))
