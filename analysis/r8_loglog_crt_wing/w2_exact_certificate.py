"""Exact elementary certificate for the W2 inverse-cost envelope.

The analytic tail inequality is proved in the accompanying research message;
this replay verifies every finite/rational constant, and native head orders.
No third-party packages or network calls.
"""
from fractions import Fraction as F
from math import factorial, isqrt, lcm


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def order(a, m):
    z, n = a % m, 1
    while z != 1:
        z, n = z * a % m, n + 1
    return n


def native(p):
    m = p if p % 4 == 3 else p * p
    a = order(9, m)
    b = 1 if p == 5 else order(pow(5, 18, m), m)
    n = lcm(a, b)
    ell = max(q for q in range(2, n + 1) if prime(q) and n % q == 0)
    return a, b, ell


head, harmonic = F(2, 49), F(0)
for n in range(1, 121):
    harmonic += F(1, n)
    ell = n + 1
    if ell >= 5 and prime(ell):
        head += 3 * harmonic / (2 * ell * (ell - 2)) + F(1, ell**3)
assert head < F(27, 50)
assert sum(F(5**j, factorial(j)) for j in range(8)) > 120
tail = F(7, 120) + F(1, 57600)
assert tail == F(3361, 57600) < F(3, 50)
assert head + tail < F(3, 5)
x = F(3, 5)
assert 1 + x + x*x/(2*(1-x/3)) == F(73, 40) < 2
assert sum(F(5**j, factorial(j)) for j in range(9)) > 132
glue_tail = F(7, 132) + F(1, 69696)
glue_bound = F(10769, 9040) / (1 - glue_tail)
assert glue_tail == F(3697, 69696)
assert glue_bound == F(46909764, 37289435) < F(63, 50)
assert native(5) == (10, 1, 5)
assert native(7) == (3, 1, 3)
assert native(13) == (39, 26, 13)
for p in (31, 71, 199):
    a, b, ell = native(p)
    assert ell*ell <= p < 2*ell*ell
    print("new native row", p, a, b, ell)
print("head =", float(head), "< 27/50")
print("head + rational tail =", float(head + tail), "< 3/5")
print("inverse moment < exp(3/5) <= 73/40 < 2: PASS")
print("with #166 prefix B: glue bound =", glue_bound, "< 63/50: PASS")
