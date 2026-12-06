from fractions import Fraction as F
from math import isqrt, lcm

def primes(a, b):
    return [p for p in range(a + 1, b + 1) if p % 4 == 3
            and all(p % d for d in range(2, isqrt(p) + 1))]

K, R, D, E = 121, 11, 490, 2994
X = K * E
P, Ds, Es = primes(0, R), primes(D, 2*D), primes(E, 2*E)
assert P[0] * P[1] > R
V = 1 + sum(F(1, p-1) for p in P)
lam = {1: F(1), **{p: -F(p, p-1)/V for p in P}}

def W(k):
    a = sum(w for d, w in lam.items() if k % d == 0)
    b = (1 + sum(F(1-p if k % p == 0 else 1, p-1) for p in P))/V
    assert a == b
    return a*a

for h in (6, 12):
    crt, switched = set(), set()
    for d in Ds:
        for e in Es:
            n0, de = d*((-h*pow(d, -1, e)) % e), d*e
            for j in range((X-n0)//de + 1, (2*X-n0)//de + 1):
                crt.add((d, e, n0+j*de))
            for k in range((X+h)//e + 1, (2*X+h)//e + 1):
                if (e*k-h) % d == 0:
                    switched.add((d, e, e*k-h))
    assert crt == switched
    endpoint = X if h == 6 else 2*X
    assert ((499, 3019, endpoint) in switched) == (h == 12)
    lo, hi = (X+h)//3019, (2*X+h)//3019
    total = sum(W(k) for k in range(lo+1, hi+1))
    assert total == sum(u*v*(hi//lcm(a,b)-lo//lcm(a,b))
                        for a,u in lam.items() for b,v in lam.items())
    print(h, len(switched), sum(W((n+h)//e) for _,e,n in switched), total)

e = 4831
assert e in Es
assert (2*X+6)//(77*e) - (X+6)//(77*e) == 1
print("lcm", 77, F(X, 77*e))
