from math import gcd, isqrt

q, k = 205031, 505
U, V = 1440276711961887148, 109237978373232374
assert all(q % d for d in range(2, isqrt(q) + 1))
for b in (9, 5**18):
    assert pow(b, k, q) == 1
    assert all(pow(b, k//r, q) != 1 for r in (5, 101))
assert (U % k, V % k, gcd(U*V, k*k)) == (473, 144, 1)

row = {pow(5, 4 + 18*v, q): v for v in range(k)}
hits = pairs = 0
for u in range(k):
    v = row.get((1 - pow(9, u, q)) % q)
    if v is not None:
        pairs += 1
        hits += ((U+k-1-u)//k) * ((V+k-1-v)//k)
assert pairs == 2
assert k*k*hits - 2*U*V == -407808462429136635904

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import prod

panel=(5,7)
anchors={11:F(2,3),13:F(5,7)}
subset=[s for k in range(3) for s in combinations(panel,k)]
W={s: prod(F(1,q-1) if q in s else F(q-2,q-1) for q in panel) for s in subset}
D=prod(F(q-1,q) for q in panel)
delta={2:F(1,6),11:F(1,3),30:-F(1,6),35:-F(1,3)}
assert sum(delta.values())==0
@cache
def energy(d):
    v=Counter()
    for n,w in delta.items(): v[n%d]+=w
    return sum(x*x for x in v.values())
@cache
def prim(d):
    return d*energy(d)-sum(prim(k) for k in range(1,d) if d%k==0)
lhs=sum(x*F(p,(p-1)**2)*sum(W[s]*energy(p*prod(s)) for s in subset) for p,x in anchors.items())
term=D*sum(F(1,prod((q-1)**2 for q in s))*sum(x*prim(p*prod(s))/(p-1)**2 for p,x in anchors.items()) for s in subset)
low=D*sum(F(prim(prod(s)),prod((q-1)**2 for q in s))*sum(x/(p-1)**2 for p,x in anchors.items()) for s in subset)
assert low==sum(x/(p-1)**2*sum(W[s]*energy(prod(s)) for s in subset) for p,x in anchors.items())
assert 0<low<lhs and lhs==term+low
print("native finite residue and exact primitive/panel-only identities verified")
