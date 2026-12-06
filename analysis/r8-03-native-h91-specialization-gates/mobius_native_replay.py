#!/usr/bin/env python3
"""Exact new native-family identities and every E0-place over 37.

Pure stdlib. The only imported data are the literal frozen exponent constants
from specialization_replay.py. Polynomial identities and residue arithmetic
are implemented independently here. The c=11/12 native function-field
family is uniformly excluded at31; no arithmetic integer nonnorm is inferred.
"""
from fractions import Fraction as Q
from pathlib import Path
import runpy


def trim(a):
    a = list(a)
    while len(a) > 1 and not a[-1]:
        a.pop()
    return tuple(a)


def add(a, b):
    out = [0]*max(len(a), len(b))
    for i, x in enumerate(a):
        out[i] += x
    for i, x in enumerate(b):
        out[i] += x
    return trim(out)


def scale(a, c):
    return trim([x*c for x in a])


def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return trim(out)


def power(a, n):
    out = (1,)
    for _ in range(n):
        out = mul(out, a)
    return out


def sub(a, b):
    return add(a, scale(b, -1))


# Q[T] check, independently of the parent's Q[s,rho] quotient replay.
c = Q(11, 12)
T = (0, 1)
U, V = (c, 1), (1, c)  # rho=U/V
P, Qpoly = add(power(U, 2), power(V, 2)), mul(U, V)
assert P == add(scale((1, 0, 1), 1+c*c), scale(T, 4*c))
assert Qpoly == add(scale((1, 0, 1), c), scale(T, 1+c*c))
Dnum = sub(scale(Qpoly, 1+c*c), scale(P, c))
assert Dnum == scale(T, (1-c*c)**2)
Jnum = sub(power(P, 3), scale(mul(P, power(Qpoly, 2)), 2))
den = mul(Dnum, Jnum)
an = mul(sub(P, scale(Qpoly, 2*c)), power(Qpoly, 3))
bn = mul(Qpoly, sub(mul(sub(P, scale(Qpoly, 2*c)),
                         sub(power(P, 2), power(Qpoly, 2))),
                     scale(Jnum, 1-c*c)))
assert add(mul(an, power(U, 4)), mul(bn, power(V, 4))) == mul(mul(mul(T, U), power(V, 3)), den)
assert add(mul(an, power(U, 4)), mul(add(bn, (1,)), power(V, 4))) != mul(mul(mul(T, U), power(V, 3)), den)
assert Q(12, 11)**3 < 2 < 39480499
print('PASS: exact Q[T] trace, denominator and both conjugate interpolation identities')
print('PASS: altered b numerator rejected; native signs a>0>b follow from T>rho^3')

data = runpy.run_path(str(Path(__file__).with_name('specialization_replay.py')))
E, S, t0, T0 = (data[x] for x in ('E', 'S', 't0', 'T0'))
p = 37
for rt10 in (11, 26):
    gamma = (39480499+12484830*rt10) % p
    assert pow(gamma, E, p) == pow(gamma, S, p) == 1
    assert pow(gamma, E+S*t0, p) == pow(gamma, S*T0, p) == 1
cm = 11*pow(12, -1, p) % p
sm, dm = 2, (1-2*cm+cm*cm) % p
am = (sm-2*cm)*pow(dm*(sm**3-2*sm) % p, -1, p) % p
bm = (am*(sm*sm-1)-(1-cm*cm)*pow(dm, -1, p)) % p
assert (cm, sm, dm, am, bm) == (4, 2, 9, 6, 32)
print('PASS: entire literal frozen cell has T=1 mod37; (c,s,Delta,a,b)=(4,2,9,6,32)')


def modpoly(a):
    return trim([x % p for x in a])


G = (1, 0, 356, 0, 49286, 0, 356, 0, 1)
Gp = tuple(i*x for i, x in enumerate(G))[1:]
factors = [(-13, 1), (-17, 1), (-20, 1), (-24, 1), (6, 0, 1), (31, 0, 1)]
product = (1,)
for fac in factors:
    product = mul(product, fac)
assert modpoly(product) == modpoly(G)
squares = {x*x % p for x in range(1, p)}
assert 6 not in squares and 31 not in squares
M = (1, 356, 49286, 356, 1)
product = (1,)
for u in (30, 21, 6, 31):
    product = mul(product, (-u, 1))
assert modpoly(product) == modpoly(M)
assert 11**2 % p == 10 and 14**2 % p == 11
print('PASS: exact G factorization; E0 has eight degree-one and four degree-two places over37')


class Residue:
    """(Z/m)[z]/(z^2-d); degree-one entries use second coordinate zero."""
    def __init__(self, d, m):
        self.d, self.m = d, m
    def const(self, a):
        return (a % self.m, 0)
    def add(self, a, b):
        return tuple((x+y) % self.m for x, y in zip(a, b))
    def neg(self, a):
        return tuple(-x % self.m for x in a)
    def sub(self, a, b):
        return self.add(a, self.neg(b))
    def mul(self, a, b):
        x, y = a
        v, w = b
        return ((x*v+self.d*y*w) % self.m, (x*w+y*v) % self.m)
    def power(self, a, n):
        out = self.const(1)
        for _ in range(n):
            out = self.mul(out, a)
        return out
    def inv(self, a):
        x, y = a
        ni = pow((x*x-self.d*y*y) % self.m, -1, self.m)
        return (x*ni % self.m, -y*ni % self.m)
    def div(self, a, b):
        return self.mul(a, self.inv(b))
    def eval(self, poly, x):
        out = self.const(0)
        for c0 in reversed(poly):
            out = self.add(self.mul(out, x), self.const(c0))
        return out
    def polymul(self, a, b):
        out = [self.const(0)]*(len(a)+len(b)-1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                out[i+j] = self.add(out[i+j], self.mul(x, y))
        return out


# u, selected simple cubic root, square root of q/11, residue degree.
rows = {30: (21, (7, 0), 1, 19), 21: (30, (12, 0), 1, 27),
        6: (32, (0, 12), 2, 29), 31: (5, (0, 12), 2, 29)}
for u, (q, v, degree, derivative) in rows.items():
    assert (q**3-9*q+u) % p == 0
    assert (3*q*q-9) % p == derivative != 0
    Fp = Residue(u, p)
    assert Fp.mul(Fp.const(11), Fp.power(v, 2)) == Fp.const(q)
    print('PASS: u=%d q=%d derivative=%d v=%s residue degree=%d' % (u, q, derivative, v, degree))

# Every completion, and an explicit next Hensel digit for a literal member.
# The infinite Hensel assertion follows from the displayed unit derivatives.
m = p*p
count1 = count2 = 0
for rt10 in (11, 26):
    rt10m = (rt10-(rt10*rt10-10)*pow(2*rt10, -1, m)) % m
    assert rt10m*rt10m % m == 10
    gamma = (39480499+12484830*rt10m) % m
    tm = pow(gamma, E+S*t0, m)
    xm = (tm+pow(tm, -1, m))*pow(2, -1, m) % m
    cm2 = 11*pow(12, -1, m) % m
    sm2 = (2*(1+cm2*cm2)*xm+4*cm2)*pow((2*cm2*xm+1+cm2*cm2) % m, -1, m) % m
    dm2 = (1-cm2*sm2+cm2*cm2) % m
    aa = (sm2-2*cm2)*pow(dm2*(sm2**3-2*sm2) % m, -1, m) % m
    bb = (aa*(sm2*sm2-1)-(1-cm2*cm2)*pow(dm2, -1, m)) % m
    assert (xm, aa, bb) == (1, 6, m-5)
    for z0, u, degree in ((13, 21, 1), (17, 30, 1), (20, 30, 1), (24, 21, 1),
                          (None, 31, 2), (None, 6, 2)):
        Fm = Residue(u, m)
        z = Fm.const(z0) if degree == 1 else (0, 1)
        assert Fm.eval(G, z)[0] % p == Fm.eval(G, z)[1] % p == 0
        z = Fm.sub(z, Fm.div(Fm.eval(G, z), Fm.eval(Gp, z)))
        assert Fm.eval(G, z) == Fm.const(0)
        beta = Fm.const(bb*pow(aa, -1, m))
        alpha2 = Fm.mul(Fm.power(z, 2), Fm.const(pow(aa, -2, m)))
        q = Fm.const(rows[u][0])
        rq = Fm.sub(Fm.sub(Fm.power(q, 3), Fm.mul(Fm.const(4), Fm.mul(beta, q))), alpha2)
        derivative = Fm.sub(Fm.mul(Fm.const(3), Fm.power(q, 2)), Fm.mul(Fm.const(4), beta))
        q = Fm.sub(q, Fm.div(rq, derivative))
        assert Fm.sub(Fm.sub(Fm.power(q, 3), Fm.mul(Fm.const(4), Fm.mul(beta, q))), alpha2) == Fm.const(0)
        vv = rows[u][1]
        residue = Fm.div(q, Fm.const(11))
        vv = Fm.sub(vv, Fm.div(Fm.sub(Fm.power(vv, 2), residue), Fm.mul(Fm.const(2), vv)))
        assert Fm.power(vv, 2) == residue
        sq11 = (14-(14**2-11)*pow(28, -1, m)) % m
        assert sq11*sq11 % m == 11
        lin = Fm.mul(Fm.const(sq11), vv)
        centre = Fm.div(q, Fm.const(2))
        w = Fm.div(z, Fm.mul(Fm.const(22*aa), vv))
        sw = Fm.mul(Fm.const(sq11), w)
        gp = [Fm.add(centre, sw), lin, Fm.const(1)]
        gm = [Fm.sub(centre, sw), Fm.neg(lin), Fm.const(1)]
        target = [beta, Fm.neg(Fm.div(z, Fm.const(aa))), Fm.const(0), Fm.const(0), Fm.const(1)]
        assert Fm.polymul(gp, gm) == target
        count1 += degree == 1
        count2 += degree == 2
assert (count1, count2) == (8, 4)
print('PASS: all12 completions lift z,q,v and the exact quadratic norm identity modulo37^2')

# Uniform two-class reduction in the whole rational coefficient class (6,32).
allroots = {u: [q for q in range(p) if (q**3-9*q+u) % p == 0] for u in rows}
assert allroots == {30: [21], 21: [22, 30], 6: [32], 31: [5]}
assert modpoly(mul((-21, 1), (25, 21, 1))) == (30, 28, 0, 1)
assert (21*21-4*25) % p == 8 and 8 not in squares
assert 30 in squares and 10 in squares
assert 32 not in squares and 11 in squares and 110 % p in squares
assert 22 not in squares and 11*21 % p in squares
assert (3*22*22-9) % p == 0  # Do not call every residue root simple.
q, t = 21, 16
assert t*t % p == q*pow(30, -1, p) % p
cc = pow(6*t, -1, p)
ap, amn = ((-q+sign*2*cc)*pow(11, -1, p) % p for sign in (1, -1))
assert (cc, ap, amn) == (32, 14, 36)
assert ap not in squares and amn in squares
for u, qv in ((30, 21), (21, 30), (6, 32), (31, 5)):
    assert (25+29*u+25*u*u-u**3) % p == qv


def reduce_M(poly):
    out = [x % p for x in poly]
    for degree in range(len(out)-1, 3, -1):
        lead = out[degree]
        for j in range(4):
            out[degree-4+j] = (out[degree-4+j]-lead*M[j]) % p
    return trim(out[:4])


q0, s0 = (25, 29, 25, -1), (3, 32, 28, 32)
assert reduce_M(sub(q0, scale(mul((0, 1), power(s0, 2)), 11))) == (0,)
assert reduce_M(add(sub(power(q0, 3), scale(q0, 9)), (0, 1))) == (0,)
for u, expected in ((30, 17), (21, 18), (6, 12), (31, 12)):
    assert sum(coef*u**i for i, coef in enumerate(s0)) % p == expected
print('PASS: unique possible B0 root; fifth class and 11/110 eliminated, leaving {11u,110u}')
print('PASS: fifth-route signs 14/36 fail; admissible root residue is 25+29u+25u^2-u^3')
print('PASS: full B0 residue algebra has q0=11u*s0^2 and R(q0)=0; s0=3+32u+28u^2+32u^3')
assert all(1621 % d for d in range(2, 41))
assert 64**2-11*15**2 == 1621
assert pow(110, 810, 1621) == 1620
print('PASS: original scalar1621 is a Q(sqrt11) norm but not a Q(sqrt110) norm')

# Later decisive control: same native coefficients, every frozen index,
# but a second place prevents even a global B0 root of the cubic.
p31 = 31
for rt10 in (14, 17):
    assert rt10*rt10 % p31 == 10
    gamma31 = (39480499+12484830*rt10) % p31
    assert pow(gamma31, E, p31) == pow(gamma31, S, p31) == 1
    assert pow(gamma31, E+S*t0, p31) == pow(gamma31, S*T0, p31) == 1
c31 = 11*pow(12, -1, p31) % p31
d31 = (1-2*c31+c31*c31) % p31
a31 = (2-2*c31)*pow(4*d31 % p31, -1, p31) % p31
b31 = (3*a31-(1-c31*c31)*pow(d31, -1, p31)) % p31
assert (a31, b31) == (6, 26)
assert sum(coef*3**i for i, coef in enumerate(M)) % p31 == 0
assert sum(i*coef*3**(i-1) for i, coef in enumerate(M) if i) % p31 == 8
assert (-4*b31*pow(a31, -1, p31) % p31, -3*pow(a31, -2, p31) % p31) == (24, 18)
assert all((q**3+24*q+18) % p31 for q in range(p31))
print('PASS: gamma^E=gamma^S=1 mod31 in both K places; all frozen members have (a,b)=(6,26)')
print('PASS: M simple root3 at31, resolvent Y^3+24Y+18 has no residue root: whole native family excluded')
print('SCOPE: all37-place factor positives coexist with all-index function-field negatives at31; no integer nonnorm inferred')
