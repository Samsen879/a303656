"""Supplementary finite controls for the #3616/#3620 and #3614/#3619 edges."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, lcm

IDENTITY = (1, 0, 0, 1)
T = (4, 3, 5, 4)


def mul(left, right, modulus):
    a, b, c, d = left
    e, f, g, h = right
    return tuple(x % modulus for x in (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h))


def power(exponent, modulus):
    result, base = IDENTITY, T
    while exponent:
        if exponent % 2:
            result = mul(result, base, modulus)
        base = mul(base, base, modulus)
        exponent //= 2
    return result


def residual(index, shift, modulus):
    a, b, _, _ = power(index, modulus)
    return (70*(a+b)**2+4-shift) % modulus


def join(congruences):
    x, m = 0, 1
    for y, n in congruences:
        g = gcd(m, n)
        assert (y-x) % g == 0
        x += m*((y-x)//g*pow(m//g, -1, n//g) % (n//g))
        m = lcm(m, n)
    return x, m


for clock, exponent, pass_seed, blocked_seed in ((29, 4, 283, 59), (47, 2, 59, 283)):
    modulus = 2**10 * clock**exponent
    local_order = 30*29**(exponent-1) if clock == 29 else 48*47
    k = lcm(256, local_order)
    assert power(k, modulus) == IDENTITY
    for p in (2, 3, 5, 29, 47):
        if k % p == 0:
            assert power(k//p, modulus) != IDENTITY
    roots = {p: [j for j in range(h) if residual(j, 10, p) == 0]
             for p, h in ((59, 29), (283, 141))}
    assert roots == {59: [11, 17], 283: [42, 98]}
    assert all(j % clock for j in roots[blocked_seed])
    period, address = (141, 42) if pass_seed == 283 else (29, 11)
    j, step = join(((0,k),(0,16),(56,106),(0,211),(48645,48921),(0,97843),
                    (address,period),(0,pass_seed)))
    digits = []
    for shift, p in ((2,211),(6,97843),(10,pass_seed)):
        v = residual(j, shift, p*p)
        assert v % p == 0 and v != 0 and power(step, p*p) == IDENTITY
        digits.append(v//p)
    assert power(j, modulus) == IDENTITY and residual(j,10,256) == 64
    print("matrix", modulus, k, pass_seed, blocked_seed, j, *digits)

cells = list(product(range(13), repeat=2))
for d in (1, 2, 3, 4, 6, 8, 12, 24):
    means = Counter()
    for c, e in cells:
        if (c*c+e*e) % 13 == 0:
            means[0] += 1
            continue
        bottom_c, bottom_e = d*c % 13, d*e % 13
        mass = 0
        for a,b in cells:
            if (a*bottom_e-b*bottom_c-24) % 13:
                continue
            count = sum((bottom_c+s*f*b+5*(s*bottom_e-f*a)) % 13 == 0
                        for s,f in product((-1,1), repeat=2))
            mass += 13*count-156*(count == 2)-2
        means[Fraction(mass, 2028)] += 1
    assert means == {0:25, Fraction(-5,78):24, Fraction(1,78):120}
print("13-block: 8 fibres, 25 zero / 24 negative / 120 positive; total drift zero")
assert Fraction(2,3) - Fraction(29,128) - Fraction(2,5) == Fraction(77,1920)
assert (Fraction(2,3) - Fraction(29,128))/2 == Fraction(169,768)
