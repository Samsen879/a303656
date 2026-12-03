#!/usr/bin/env python3
"""Exact c=85/86 native interpolation and complete local controls at31,37.

Only these two requested primes are considered. This is not a global norm
or a tenth original positive. Uses stdlib plus the literal frozen constants.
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


def sub(a, b):
    return add(a, scale(b, -1))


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


# Independent universal polynomial replay for this specified new c.
c, T = Q(85, 86), (0, 1)
U, V = (c, 1), (1, c)
P, Qp = add(power(U, 2), power(V, 2)), mul(U, V)
assert P == add(scale((1, 0, 1), 1+c*c), scale(T, 4*c))
assert Qp == add(scale((1, 0, 1), c), scale(T, 1+c*c))
Dn = sub(scale(Qp, 1+c*c), scale(P, c))
assert Dn == scale(T, (1-c*c)**2)
Jn = sub(power(P, 3), scale(mul(P, power(Qp, 2)), 2))
den = mul(Dn, Jn)
an = mul(sub(P, scale(Qp, 2*c)), power(Qp, 3))
bn = mul(Qp, sub(mul(sub(P, scale(Qp, 2*c)), sub(power(P, 2), power(Qp, 2))), scale(Jn, 1-c*c)))
assert add(mul(an, power(U, 4)), mul(bn, power(V, 4))) == mul(mul(mul(T, U), power(V, 3)), den)
assert add(mul(an, power(U, 4)), mul(add(bn, (1,)), power(V, 4))) != mul(mul(mul(T, U), power(V, 3)), den)
assert Q(86, 85)**3 < 2
assert 1/(2*(1-c)) == 43
print('PASS: c85/86 universal Q[T] interpolation, unchanged source normalization, a>0>b')

data = runpy.run_path(str(Path(__file__).with_name('specialization_replay.py')))
E, S = data['E'], data['S']
M = (1, 356, 49286, 356, 1)


class Algebra:
    """(Z/p^e)[u]/M, with explicit unit inverses by linear algebra."""
    def __init__(self, p, e=1):
        self.p, self.m = p, p**e
        self.one = (1, 0, 0, 0)
        self.u = (0, 1, 0, 0)
    def reduce(self, a):
        out = [x % self.m for x in a]+[0]*max(0, 4-len(a))
        for d in range(len(out)-1, 3, -1):
            lead = out[d]
            for j in range(4):
                out[d-4+j] = (out[d-4+j]-lead*M[j]) % self.m
        return tuple(out[:4])
    def add(self, a, b):
        return self.reduce(add(a, b))
    def sub(self, a, b):
        return self.reduce(sub(a, b))
    def scale(self, a, c0):
        return self.reduce(scale(a, c0))
    def mul(self, a, b):
        return self.reduce(mul(a, b))
    def power(self, a, n):
        out = self.one
        for _ in range(n):
            out = self.mul(out, a)
        return out
    def inv(self, a):
        basis = [tuple(int(i==j) for i in range(4)) for j in range(4)]
        cols = [self.mul(a, b) for b in basis]
        mat = [[cols[j][i] for j in range(4)]+[int(i==0)] for i in range(4)]
        for j in range(4):
            h = next(h for h in range(j, 4) if mat[h][j] % self.p)
            mat[j], mat[h] = mat[h], mat[j]
            pivot = pow(mat[j][j], -1, self.m)
            mat[j] = [v*pivot % self.m for v in mat[j]]
            for h in range(4):
                if h != j:
                    mult = mat[h][j]
                    mat[h] = [(x-mult*y) % self.m for x, y in zip(mat[h], mat[j])]
        out = tuple(mat[i][-1] for i in range(4))
        assert self.mul(a, out) == self.one
        return out
    def div(self, a, b):
        return self.mul(a, self.inv(b))


controls = {31: ((0, 15, 12, 11), (21, 9, 12, 12), (14, 17)),
            37: ((25, 29, 25, -1), (3, 32, 28, 32), (11, 26))}
for p, (q, w, roots10) in controls.items():
    for rt10 in roots10:
        assert rt10*rt10 % p == 10
        gamma = (39480499+12484830*rt10) % p
        assert pow(gamma, E, p) == pow(gamma, S, p) == 1
    cm = 85*pow(86, -1, p) % p
    dm = (1-2*cm+cm*cm) % p
    aa = (2-2*cm)*pow(4*dm % p, -1, p) % p
    bb = (3*aa-(1-cm*cm)*pow(dm, -1, p)) % p
    assert (aa, bb) == (43 % p, -42 % p)
    A = Algebra(p)
    q, w = A.reduce(q), A.reduce(w)
    beta = bb*pow(aa, -1, p) % p
    rq = A.sub(A.sub(A.power(q, 3), A.scale(q, 4*beta)), A.scale(A.u, pow(aa, -2, p)))
    assert rq == (0, 0, 0, 0)
    assert q == A.scale(A.mul(A.u, A.power(w, 2)), 11)
    derivative = A.sub(A.scale(A.power(q, 2), 3), A.scale(A.one, 4*beta))
    inverse = A.inv(derivative)
    A.inv(w)
    print('PASS: p%d complete B0 residue certificate R(q)=0, q=11u*w^2; derivative inverse=%s' % (p, inverse))
    # Every frozen member has X=1 modulo p^2 because T=1 modulo p and Tbar=T^-1.
    # Thus a=43,b=-42 modulo p^2, and both equations lift in the whole algebra.
    B = Algebra(p, 2)
    beta = -42*pow(43, -1, B.m) % B.m
    rq = B.sub(B.sub(B.power(q, 3), B.scale(q, 4*beta)), B.scale(B.u, pow(43, -2, B.m)))
    derivative = B.sub(B.scale(B.power(q, 2), 3), B.scale(B.one, 4*beta))
    q1 = B.sub(q, B.div(rq, derivative))
    error = B.sub(B.scale(B.mul(B.u, B.power(w, 2)), 11), q1)
    w1 = B.sub(w, B.div(error, B.scale(B.mul(B.u, w), 22)))
    assert B.sub(B.sub(B.power(q1, 3), B.scale(q1, 4*beta)), B.scale(B.u, pow(43, -2, B.m))) == (0, 0, 0, 0)
    assert q1 == B.scale(B.mul(B.u, B.power(w1, 2)), 11)
    print('PASS: complete-algebra Newton/Hensel lift modulo%d for the entire frozen family' % (p*p))

# Separate place decomposition and the irreducible degree-two component at31.
p = 31
assert tuple(x % p for x in mul(mul((-3, 1), (-21, 1)), (1, 8, 1))) == tuple(x % p for x in M)
assert pow(29, 15, p) == 30
q31, w31 = controls[31][:2]
for u, qv, wv, derivative in ((3, 16, 15, 7), (21, 1, 12, 17)):
    assert sum(x*u**i for i, x in enumerate(q31)) % p == qv
    assert sum(x*u**i for i, x in enumerate(w31)) % p == wv
    assert (3*qv*qv+14) % p == derivative
assert (q31[0]-q31[2]+8*q31[3]) % p == 14
assert (q31[1]-8*q31[2]+q31[3]) % p == 23
assert (w31[0]-w31[2]+8*w31[3]) % p == 12
assert (w31[1]-8*w31[2]+w31[3]) % p == 18
assert (12**2-18**2) % p == 6 and (2*12*18-8*18**2) % p == 10
assert (7**2-8*7*24+24**2) % p == 25
print('PASS: all31 places: u3/u21/irreducible quadratic, q residues16/1/(14+23u), square roots15/12/(12+18u)')
print('SCOPE: c85/86 is a concrete native family passing complete local controls at31 and37; global fixed-member norm UNKNOWN')
print('SCOPE: generic-X uniform positive is excluded by exact specialization to Phi(T); no integer norm or nonnorm inferred')
