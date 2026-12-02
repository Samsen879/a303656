from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import isqrt, lcm, prod

B8 = (1, 2, 2, 0, 1, 2, 0, 0)

def profile(r, primes):
    m = prod(primes)
    T = lcm(2, *(p-1 for p in primes))
    H = [0]*m
    for c, d in product(range(T), repeat=2):
        h8 = (3 if c % 2 else 1) + (5 if d % 2 else 1)
        w = B8[(r-h8) % 8] * (1 if (r-(-1)**d) % 3 == 0 else 4)
        H[(pow(3, c, m)+pow(5, d, m)) % m] += w
    return [
        F(sum(H[s]*prod(p+1-p*((n-s) % p == 0) for p in primes)
              for s in range(m)), 3*T*T*m)
        for n in range(m)
    ]

X = 4096
norms = {a*a+b*b for a in range(isqrt(2*X)+1)
         for b in range(isqrt(2*X-a*a)+1)}
shifts = [3**c+5**d for c, d in product(range(X.bit_length()), repeat=2)
          if 2*(3**c+5**d) <= X]

for r in (10, 14):
    p, q, j = (profile(r, S) for S in ((7,), (11,), (7, 11)))
    mu = F(13, 12)
    assert sum(j)/77 == mu
    assert [sum(j[i::7])/11 for i in range(7)] == p
    assert [sum(j[i::11])/7 for i in range(11)] == q
    def energy(v):
        return sum((x-mu)**2 for x in v)/len(v)
    mixed = sum((j[i]-p[i % 7]-q[i % 11]+mu)**2 for i in range(77))/77
    assert energy(j) == energy(p) + energy(q) + mixed
    print(r, energy(p), energy(q), mixed, energy(j))

    groups = defaultdict(list)
    for n in range(X, 2*X+1):
        if n % 24 == r:
            groups[n % 7].append(sum(n-h in norms for h in shifts))
    vals = [x for g in groups.values() for x in g]
    avg = F(sum(vals), len(vals))
    raw = sum((x-avg)**2 for x in vals)/len(vals)
    proj = sum(len(g)*(F(sum(g), len(g))-avg)**2
               for g in groups.values())/len(vals)
    res = sum((x-F(sum(g), len(g)))**2
              for g in groups.values() for x in g)/len(vals)
    assert raw == proj+res and proj > 0
    print(len(vals), raw, proj, res)
