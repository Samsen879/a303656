from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod

def inert(a, b):
    return [p for p in range(a+1, b+1) if p % 4 == 3
            and all(p % j for j in range(2, isqrt(p)+1))]

P = (7, 11)
V = 1 + sum(F(1, p-1) for p in P)
lam = {1: F(1), **{p: -F(p, p-1)/V for p in P}}
rho = {}
for a, u in lam.items():
    for b, v in lam.items():
        r = lcm(a, b)
        rho[r] = rho.get(r, 0) + u*v

def W(n):
    return sum(z for r, z in rho.items() if n % r == 0)

X, D, E = 362274, 490, 2994
Q = 77
units = [u for u in range(Q) if gcd(u, Q) == 1]
Ds, Es = inert(D, 2*D), inert(E, 2*E)
for h in (6, 42):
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

    local = []
    for k in range(Q):
        avg = sum(W(u*k-h) for u in units)/len(units)
        check = F(0)
        for r, value in rho.items():
            r0 = gcd(r, h)
            r1 = r//r0
            if k % r0 == 0 and gcd(k, r1) == 1:
                check += value/prod(p-1 for p in P if r1 % p == 0)
        assert avg == check
        local.append(avg)
    ratio = V**2*sum(W(k)*local[k] for k in range(Q))/Q
    assert ratio == V**2*sum(W(k)*W(k+h) for k in range(Q))/Q
    print(h, len(direct), total, local[1], local[7], ratio)

for p in (3,7,11,19):
    H=lambda k:1-p*int(k%p==0)
    for h in range(p):
        for k in range(p):
            assert F(sum(H(u*k-h) for u in range(1,p)),p-1)==H(k)*F(p*int(h==0)-1,p-1)
    assert F(p,p-1)/(1-F(1,(p-1)**2))==F(p-1,p-2)
assert F(6,5)*F(67,72)>1
print("exact local factors and strict asymptotic sign controls passed")
