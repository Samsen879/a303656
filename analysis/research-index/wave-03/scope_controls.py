"""Independently check the finite arithmetic behind the new scope changes."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, prod


def powers(base, modulus):
    return {pow(base, exponent, modulus) for exponent in range(modulus)}


def shared_label_distribution(modulus):
    x = powers(9, modulus)
    y = powers(25, modulus)
    return Counter((3*a + 5*b) % modulus for a, b in product(x, y))


c = shared_label_distribution(7)
rho = Fraction(sum(v*v for v in c.values()), sum(c.values())**2)
assert rho == Fraction(5, 27)
assert (1-7*rho)/49 == -Fraction(8, 1323)
assert (7*rho-1)/(24*49) == Fraction(1, 3969)
print("792: rho_7, normalized kernel moment and Boolean coefficient verified")


def conductor_energy(primes):
    d = prod(primes)
    c = shared_label_distribution(d)
    total = sum(c.values())

    def ramanujan(h):
        return prod(p-1 if h % p == 0 else -1 for p in primes)

    return Fraction(sum(c[a]*c[b]*ramanujan(a-b) for a,b in product(c, repeat=2)), total**2)


e7, e19, mixed = [conductor_energy(primes) for primes in ((7,), (19,), (7,19))]
assert (e7, e19, mixed) == (Fraction(8,27), Fraction(50,729), Fraction(2734,2187))
assert mixed/(e7*e19) == Fraction(12303,200)
print("794: shared-label mixed energy and 12303/200 ratio verified")


def root_polynomial(s0, root, normalized):
    # Check four coefficients by exhaustive substitution in F5[t]/(t^4).
    def multiply(a, b):
        return [sum(a[i]*b[j-i] for i in range(j+1)) % 5 for j in range(4)]

    A = [1+s0*s0, 2*s0, 1, 0]
    picks = []
    for rest in product(range(5), repeat=3):
        z = [root, *rest]
        zz = multiply(z, z)
        value = multiply(A, [(0 if normalized else zz[i])-z[i] for i in range(4)])
        value = [(a + 4*b + (3 if normalized and i == 0 else 0)) % 5
                 for i, (a,b) in enumerate(zip(value,z))]
        if not any(value):
            picks.append(tuple(z))
    answer, = picks
    return answer


rows = []
for s in range(5):
    for k in range(5):
        if (k*4 + k*(k-1)*(1+s*s)) % 5 != 0:
            continue
        z, = [z for z in range(5) if (3 + (3-s*s)*z) % 5 == 0] if k == 0 else [k]
        f = root_polynomial(s,z,k == 0)
        rows.append((s,k,z,*f[2:]))
assert rows == [(0,0,4,3,0),(0,2,2,4,0),(1,0,1,4,2),(1,4,4,4,0),
                (2,0,3,0,2),(3,0,3,0,3),(4,0,1,4,3),(4,4,4,4,0)]
a = Fraction(19,75)
child = (1+3*a)/6
assert child == Fraction(22,75)
assert a + Fraction(37,100)-child == Fraction(33,100)
assert a + Fraction(37,100)-child < Fraction(1,3)
assert 6*a == 1-Fraction(9,25)+3*child
nu = 20186395111860173428050//2-16
j = (19*nu + 74)//75 + 5
L = (nu-4+3*j)//6
assert 6*j - Fraction(16*nu,25) - 3*L >= Fraction(49,2)
assert 5**24 > 15
print("793: eight phase coefficients, cubic clipping and 33/100 exponent verified")

B = 1820**2
modulus = 47**3 * 223**2
assert gcd(B, modulus) == 1
assert Fraction(1,96)*Fraction(223,448) == Fraction(223,43008)
for numerator, at223, obstruction in ((3728355639,11869,37),(915167631,31848,23)):
    assert numerator % (47**3) == 90305*B % (47**3)
    assert numerator % (223**2) == at223*B % (223**2)
    assert 0 < numerator < 1800*B < numerator + modulus
    assert numerator - modulus < 0 and pow(obstruction,29,59) == 58
print("791: both numerator classes, joint local density and nonsquare controls verified")
