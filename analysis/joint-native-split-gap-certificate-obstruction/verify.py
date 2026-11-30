from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import isqrt, prod

@lru_cache(None)
def orbit(a,m):
    seen = {}
    x = 1 % m
    while x not in seen:
        seen[x] = len(seen)
        x = x*a % m
    return list(seen)[seen[x]:]

norm = {(x*x+y*y)%216 for x,y in product(range(216),repeat=2)}

@lru_cache(None)
def support(m,r=71):
    a,b = orbit(3,216*m), orbit(5,216*m)
    s = set()
    for x in a:
        s.update((x+y)%m for y in b if (r-x-y)%216 in norm)
        if len(s)==m:
            break
    return s

def bound(p,q):
    m = p*q
    T = set(range(m))-support(m)
    if not T:
        return F(0)
    u = F(len(T),m)
    a = Counter(t%p for t in T)
    b = Counter(t%q for t in T)
    va = F(sum(x*x for x in a.values()),p*q*q)-u*u
    vb = F(sum(x*x for x in b.values()),q*p*p)-u*u
    vab = u*(1-u)-va-vb
    return u*u/(p*p*va+q*q*vb+m*m*vab)

ps = [p for p in range(5,160,4)
      if all(p%d for d in range(2,isqrt(p)+1))]
assert {p:sorted(set(range(p))-support(p))
        for p in ps if len(support(p))<p} == {
    5:[0,2,3], 13:[3,5,7,12], 61:[3,27,41,52,60], 109:[0]}

slack = F(3034132321,10**18)
good = [p for p in ps if len(support(p))==p]
edges = set()
for p,q in combinations(good,2):
    z = bound(p,q)
    if z/(1+z)>slack:
        edges.add((p,q))

cover = {41,53,73,97,113}
match = [(17,73),(29,113),(37,97),(41,89),(53,157)]
assert len(edges)==16 and all(cover.intersection(e) for e in edges)
assert all(e in edges for e in match)
assert len({p for e in match for p in e})==10

S = support(17*41)
z = bound(17,41)
assert len(S)==430 and z/(1+z)==F(23763,15584240945)
rows = [0]*17
for t in S:
    rows[t%17] |= 1 << (t%41)
union = [0]*(1<<17)
for a in range(1,1<<17):
    bit = a & -a
    union[a] = union[a-bit] | rows[bit.bit_length()-1]
    assert 41*a.bit_count() <= 17*union[a].bit_count()

blocks = ((17,41),(29,113),(37,73),(53,157))
total = 1-1/prod(1+bound(p,q) for p,q in blocks)
assert total*10**12//1 == 1915971
