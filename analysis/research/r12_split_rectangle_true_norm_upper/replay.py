from fractions import Fraction as F
from math import isqrt

def primes(a, b, r):
    return [p for p in range(a+1, b+1) if p % 4 == r
            and all(p % j for j in range(2, isqrt(p)+1))]

X, D, E = 362274, 490, 2994
Ds, Es = primes(D, 2*D, 1), primes(E, 2*E, 1)
P = (3, 7, 11)                       # R = 11
V = 1 + sum(F(1,p-1) for p in P)

def W(n):
    return (1 - sum(F(p,p-1)/V for p in P if n % p == 0))**2

limit = 2*X + 42
squares = {a*a+b*b for a in range(isqrt(limit)+1)
           for b in range(isqrt(limit-a*a)+1)}
ms = {1}
for p in primes(1, isqrt(2*X), 3):
    for m in list(ms):
        power = p
        while m*power <= isqrt(2*X):
            ms.add(m*power)
            power *= p

for h in (6, 42):
    crt, switched = set(), set()
    for d in Ds:
        for e in Es:
            n0, q = d*((-h*pow(d,-1,e)) % e), d*e
            for j in range((X-n0)//q+1, (2*X-n0)//q+1):
                crt.add((d,e,n0+j*q))
            for k in range((X+h)//e+1, (2*X+h)//e+1):
                if (e*k-h) % d == 0:
                    switched.add((d,e,k))
    assert crt == {(d,e,e*k-h) for d,e,k in switched}
    assert all((k in squares) == (e*k in squares) for d,e,k in switched)
    rows = [e*k-h for d,e,k in switched if k in squares]
    true = sum(n in squares for n in rows)
    rough = sum(n in squares and all(n % (m*m) for m in ms if m > 1)
                for n in rows)
    restored = sum(W(n//(m*m)) for n in rows for m in ms if n % (m*m) == 0)
    assert restored >= true
    print(h, len(switched), len(rows), true, rough,
          sum(W(n) for n in rows), restored)


def v(n,p):
    e=0
    while n%p==0:
        e+=1;n//=p
    return e

def both_even_local(p,w):
    if w==0: return F(p-1,p+1)
    if w==1: return F(p-1,p)
    return F(p-1,p)+F(1,p*p)*both_even_local(p,w-2)

for p in (3,7,11,19):
    for w in range(12):
        c=F(p-1,p+1)*sum((F(1,p**j) for j in range(w+1)),F(0))
        assert both_even_local(p,w)==c
    for w in range(3):
        mod=p**4
        n=sum(z%mod!=0 and (z-p**w)%mod!=0 and v(z,p)%2==v(z-p**w,p)%2==0
              for z in range(mod))
        # Any residue omitted has z=0 or z=h mod p^4.
        assert 0<=both_even_local(p,w)-F(n,mod)<=F(2,mod)
assert (1+F(1,7))/(1-F(1,7*6))==F(48,41)
print('Canonical square restoration, exact inert local factors and real native endpoints PASS.')
