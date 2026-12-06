from fractions import Fraction as F
from math import gcd, isqrt, lcm

def inert(a, b):
    return [p for p in range(a+1, b+1) if p % 4 == 3
            and all(p % j for j in range(2, isqrt(p)+1))]

X, D, E = 362274, 490, 2994
Ds, Es = inert(D, 2*D), inert(E, 2*E)
P = (7, 11)
V = 1 + sum(F(1, p-1) for p in P)
lam = {1: F(1), **{p: -F(p, p-1)/V for p in P}}
support = {lcm(a, b) for a in lam for b in lam}

def W(n):
    return sum(w for d, w in lam.items() if n % d == 0)**2

for h in (154, 97174):
    direct, switched = set(), set()
    for d in Ds:
        for e in Es:
            n0, de = d*((-h*pow(d, -1, e)) % e), d*e
            for j in range((X-n0)//de+1, (2*X-n0)//de+1):
                direct.add((d, e, n0+j*de))
            for k in range((X+h)//e+1, (2*X+h)//e+1):
                if (e*k-h) % d == 0:
                    switched.add((d, e, k))
    assert direct == {(d, e, e*k-h) for d, e, k in switched}
    total = sum(W(n)*W(n+h) for d, e, n in direct)
    assert total == sum(W(e*k-h)*W(k) for d, e, k in switched)
    empty = tuple(d for d in Ds if h % d == 0)
    assert all(d not in empty for d, e, k in switched)
    d, e, k = min(row for row in switched if row[2] % 77 == 0)
    moduli = [4*d*(r//gcd(r,h)) for r in support
              if k % gcd(r,h) == 0 and gcd(k,r//gcd(r,h)) == 1]
    assert moduli == [4*d]*4
    print(h, len(switched), total, empty, (d,e,k), moduli[0], len(moduli))

