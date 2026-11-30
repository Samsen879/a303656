from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt, lcm, prod

B, P = (11, 19), (11, 19, 31)
M, T = prod(P), lcm(42, *(p-1 for p in P))
ds = [prod(p for p, bit in zip(P, bits) if bit)
      for bits in product((0, 1), repeat=3)]
coef = {d: prod(F(-1) if d % p == 0 else F(p+1, p) for p in P)
        for d in ds}
dyad = (1, 2, 2, 0, 1, 2, 0, 0)
bound = prod(1+F(1,p)-F(1,p*p) for p in B)-1

crows = [(pow(3,c,8), pow(3,c,49), pow(3,c,M)) for c in range(T)]
drows = [(pow(5,d,8), pow(5,d,49), pow(5,d,M), (-1)**d)
         for d in range(T)]
for r, t7 in ((10, 8), (14, 4)):
    hist = Counter()
    for (a,b,c), (d,e,f,g) in product(crows, drows):
        x = (t7-b-e) % 49
        w = dyad[(r-a-d) % 8] * (1 if (r-g) % 3 == 0 else 4)
        w *= 7 if x == 0 else 0 if x % 7 == 0 else 8
        hist[(c+f) % M] += w
    m = sum(hist.values())
    bins = {}
    for d in ds:
        bins[d] = Counter()
        for h, w in hist.items():
            bins[d][h % d] += w
    G = [sum(coef[d]*F(bins[d][n % d],m) for d in ds)
         for n in range(M)]
    H = [sum(G[t::31])/(M//31) for t in range(31)]
    assert sum(G)/M == 1 and min(H) > 0
    energy = sum((g-H[n % 31])**2 for n,g in enumerate(G))/M
    ratios = [sum((g/H[t]-1)**2 for g in G[t::31])/(M//31)
              for t in range(31)]
    assert 0 < energy <= bound*sum(h*h for h in H)/31
    assert max(ratios) <= bound
    print(r, energy, max(ratios), bound)

p, Y = 2851, 2800
assert Y < p <= 2*Y and p % 4 == 3
assert all(p % d for d in range(2, isqrt(p)+1))
a,b = (next(k for k in range(1,p) if pow(x,k,p) == 1) for x in (3,5))
assert lcm(a,b)**600 < Y**397
print(p, a, b, lcm(a,b))
