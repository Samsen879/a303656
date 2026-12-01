from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt

X = 5**2880
s, t = 3**1000 + 5**224, 3**2000 + 5**296
M, D = 1512, 1900
P, Q = (11, 19), (31, 43)
assert all((t-s) % p for p in P+Q)
primes = [u for u in range(7, D+1, 4) if gcd(u, M) == 1
          and all(u % v for v in range(2, isqrt(u)+1))]
g = {p: F(1 + (s % p != t % p), p) for p in primes}
data = {1: (1, F(1), F(1))}
for p in primes:
    for d, (mu, w, v) in list(data.items()):
        if d*p <= D:
            data[d*p] = (-mu, w*g[p]/(1-g[p]), v/(1-g[p]))

def G(U, k):
    return sum(w for d, (_, w, _) in data.items() if d <= U and gcd(d,k)==1)

norm = G(D,1)
def poly(U,k):
    return {d: mu*v*G(U//d,k*d)/norm for d,(mu,_,v) in data.items()
            if d <= U and gcd(d,k)==1}

base = poly(D,1)
tests = {}
for p,q in product(P,Q):
    test = poly(D//(p*q),p*q)
    for d,w in poly(D//q,p*q).items():
        test[d] = test.get(d,0)-w
    tests[p,q] = test

def value(poly,m):
    return sum(w for d,w in poly.items() if m%d==0)

for r in (287,1043):
    x, Y = 3*X//5+5, 50000*M
    j0, j1 = (x-r)//M, (x+Y-r)//M
    hits = {}
    for (p,q), test in tests.items():
        def root(u,v):
            a = (s-r)*pow(M,-1,u)%u
            b = (t-r)*pow(M,-1,v)%v
            return a+u*((b-a)*pow(u,-1,v)%v)

        def count(u,v):
            a, m = root(u,v), u*v
            return (j1-a)//m-(j0-a)//m

        a, m = root(p,q), p*q
        observed = 0
        for j in range(a+m*((j0-a)//m+1), j1+1, m):
            n = r+M*j
            if (n-s)%(p*p)==0 or (n-t)%(q*q)==0:
                continue
            observed += 1
            hits.setdefault(j,[]).append(value(test,(n-s)*(n-t)))
        assert observed == count(p,q)-count(p*p,q)-count(p,q*q)+count(p*p,q*q)

    mixed = square = diagonal = marked_mass = 0
    for j, parts in hits.items():
        n = r+M*j
        u, v = value(base,(n-s)*(n-t)), sum(parts)
        mixed += u*v
        square += v*v
        diagonal += sum(w*w for w in parts)
        marked_mass += u*u
    assert square > diagonal and 0 < mixed*mixed <= square*marked_mass
    print(r%216, len(hits),
          *(int(v*10**6) for v in (mixed,square,diagonal,marked_mass)))
