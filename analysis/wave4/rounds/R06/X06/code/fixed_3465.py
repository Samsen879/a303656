"""Fixed calibration using packed exact cyclic convolution of native fibres."""
from fractions import Fraction
from itertools import product
from math import gcd, lcm


def factor(n):
    result = []
    d = 2
    while d*d <= n:
        e = 0
        while n % d == 0:
            n //= d
            e += 1
        if e:
            result.append((d, e))
        d += 1
    if n > 1:
        result.append((n, 1))
    return result


def orbit(base, p):
    values = [1]
    v = base % p
    while v != 1:
        values.append(v)
        v = v*base % p
    return values


def packed(values, scale, p):
    digits = bytearray(4*p)
    for v in values:
        digits[4*(scale*v % p)] = 1
    return int.from_bytes(digits, "little")


def fibre_max(a, b, p):
    # Carry-free ordinary convolution; fold x^p=1 for addition modulo p.
    coefficients = (a*b).to_bytes(8*p, "little")
    def count(i):
        at = 4*i
        return int.from_bytes(coefficients[at:at+4], "little")
    return max(count(i)+count(i+p) for i in range(p))


n = 3465
g = gcd(9**n-1, 25**n-1)
assert g == 67432891366981272208804931905977154764648501356852250248
factors = factor(g)
rebuilt = 1
for p, e in factors:
    rebuilt *= p**e
assert rebuilt == g and len(factors) == 24
inert = [p for p, _ in factors if p > 3 and p % 4 == 3]
assert len(inert) == 18
print("gcd", g, "factors", factors)
totals = [Fraction(0) for _ in range(4)]
largest = 0
for p in inert:
    u, v = orbit(9, p), orbit(25, p)
    h, k = len(u), len(v)
    assert n % h == n % k == 0
    largest = max(largest, lcm(h, k))
    maxima = [fibre_max(packed(u, 3**c, p), packed(v, 5**d, p), p)
              for c,d in product((0,1), repeat=2)]
    print(p, h, k, maxima)
    for i, maximum in enumerate(maxima):
        totals[i] += Fraction(maximum, h*k)
assert largest == 3465
expected = (Fraction(169402,266805), Fraction(2133958,2401245),
            Fraction(1652,1815), Fraction(1774706,2401245))
assert tuple(totals) == expected and max(totals) < 1
print("00,01,10,11:", *(str(x) for x in totals), "largest native lcm:", largest)
