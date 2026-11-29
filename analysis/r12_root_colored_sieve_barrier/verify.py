from fractions import Fraction as F
from math import isqrt, lcm, prod

P = (7, 11, 19)

def check(A, B, shared):
    h = (A**2 + B**0) - (A + B**0)
    d, e = [shared*p for p in P if p != shared]
    D = max(d, e)
    assert min(d, e)**2 > D and lcm(d, e) > D
    assert h % shared != 0

    den = prod(P)
    a = b = cross = 0
    for n in range(den):
        u = n % d == 0
        v = (n+h) % e == 0
        a += u
        b += v
        cross += u*v
    assert (F(a, den), F(b, den), cross) == (F(1, d), F(1, e), 0)

    X, H = 256, 5
    R = isqrt(2*X+h)
    norms = {x*x+y*y for x in range(R+1) for y in range(R+1)}

    def kept(u):
        if u not in norms:
            return False
        m = 1
        for p in range(3, isqrt(u)+1, 4):
            if any(p % q == 0 for q in range(2, isqrt(p)+1)):
                continue
            while u % (p*p) == 0:
                m *= p
                u //= p*p
        return m <= H

    hits = [n for n in range(X+1, 2*X+1) if kept(n) and kept(n+h)]
    assert hits and all(n % d and (n+h) % e for n in hits)
    print((A,B), h, (d,e,D), 1-F(a+b,den), len(hits))

check(3,5,7)
check(7,13,11)

# A separate Gram / reproducing-kernel positive control, exact arithmetic.
# D = {1,7,11,19}; no cross-prime monomial in the allowed support.
g = [F(2,7),F(2,11),F(2,19)]
w = [p/(1-p) for p in g]
V = 1 + sum(w)
weight = lambda bit: prod(p if b else 1-p for b,p in zip(bit,g))
from itertools import product
f = lambda bit: (1 + sum((p-b)/(1-p) for b,p in zip(bit,g)))/V
assert f((0,0,0)) == 1
assert sum(weight(bit)*f(bit)**2 for bit in product((0,1),repeat=3)) == 1/V
print('exact reproducing-kernel equality:',1/V)
