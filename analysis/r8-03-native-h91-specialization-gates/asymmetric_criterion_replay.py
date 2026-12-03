#!/usr/bin/env python3
"""Exact source arithmetic for the all-parameter quartic criterion.

Infinite field/factor correspondence and the five-class equivalence are
proved in ASYMMETRIC_QUARTIC_CRITERION.md; these are not inferred from samples.
"""
from fractions import Fraction as Q


# B0=Q[u]/(u^4+356u^3+49286u^2+356u+1), coefficients in increasing order.
MOD = (1, 356, 49286, 356)


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def scale(a, c):
    return tuple(c*x for x in a)


def mul(a, b):
    c = [Q(0)]*7
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    for d in range(6, 3, -1):
        for j, m in enumerate(MOD):
            c[d-4+j] -= c[d]*m
    return tuple(c[:4])


one = (Q(1), Q(0), Q(0), Q(0))
u = (Q(0), Q(1), Q(0), Q(0))
uinv = tuple(map(Q, (-356, -49286, -356, -1)))
assert mul(u, uinv) == one
s = scale(add(add(u, uinv), scale(one, 178)), Q(1, 40))
assert mul(s, s) == scale(one, -11)
assert mul(u, u) == (Q(0), Q(0), Q(1), Q(0))


def poly_mul(a, b, p):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] = (out[i+j]+x*y) % p
    return out


def G(z):
    return z**8+356*z**6+49286*z**4+356*z*z+1


p, z, a = 37, 17, 9
assert all(p % d for d in range(2, 7))
assert 11**2 % p == 10 and 14**2 % p == 11
assert G(z) % p == 0
assert (8*z**7+2136*z**5+197144*z**3+712*z) % p != 0
alpha = z*pow(a, -1, p) % p
assert alpha == 6

# Genuine negative coefficient class: cubic has a simple residue root,
# but that root misses every one of the five necessary B0 squareclasses.
b = 31
beta = b*pow(a, -1, p) % p
assert beta == 24
R = [(-alpha*alpha) % p, (-4*beta) % p, 0, 1]
assert R == [1, 15, 0, 1]
assert poly_mul([2, 1], [19, -2, 1], p) == R
assert pow(2, 18, p) == 36
roots = [r for r in range(p) if (r**3-4*beta*r-alpha*alpha) % p == 0]
assert roots == [35] and (3*35**2-4*beta) % p != 0
ures = z*z % p
classes = [11, 110, 11*ures, 110*ures, ures]
assert all(pow(35*pow(c % p, -1, p) % p, 18, p) == 36 for c in classes)
assert 35*pow(11, -1, p) % p == 20
print('PASS: actual 37-adic class (a,b,z)=(9,31,17), sole cubic root35 fails all five classes')

# Positive control in the actual residue algebra only: not a global norm.
b, v, sqrt11 = 26, 2, 14
beta = b*pow(a, -1, p) % p
r = 11*v*v % p
assert (r**3-4*beta*r-alpha*alpha) % p == 0
assert r*pow(11, -1, p) % p == v*v % p
w = z*pow(22*a*v % p, -1, p) % p
centre = 11*v*v*pow(2, -1, p) % p
gp = [(centre+sqrt11*w) % p, sqrt11*v % p, 1]
gm = [(centre-sqrt11*w) % p, -sqrt11*v % p, 1]
assert (gp, gm) == ([34, 28, 1], [10, 9, 1])
assert poly_mul(gp, gm, p) == [7, 31, 0, 0, 1]
assert beta == 7
print('PASS: residue-only positive (a,b,v)=(9,26,2), exact conjugate quadratic norm')
print('PASS: exact quartic-field identity sqrt(-11)=(u+u^-1+178)/40')
print('SCOPE: full criterion proved in note; no global (a,b) norm or original integer witness supplied')
