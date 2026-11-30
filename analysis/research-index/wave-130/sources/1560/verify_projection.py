from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod

def norm(m):
    squares = Counter(x*x % m for x in range(m))
    counts = Counter()
    for x,y in product(squares, repeat=2):
        counts[(x+y) % m] += squares[x]*squares[y]
    return [F(counts[t], m) for t in range(m)]

v = norm(49)
assert (v[0], v[1], v[7]) == (1, F(8,7), 0)
for a in (6,7,8):
    assert all(x == 2 for t,x in enumerate(norm(2**a))
               if t%8 in (1,2,5) or t%64 in (4,8))
for a in (3,4,5):
    assert all(x == F(4,3) for t,x in enumerate(norm(3**a))
               if t%3 or t%27 in (9,18))
assert sum(x**-2 for x in norm(125))/125 == F(54881,41616)

n = 566731091
P = (7,19,31,11,71)
def label(p,u,v):
    return (pow(3,2*u,p) + pow(5,5+18*v,p)) % p

rows = P + (127,)
live = [(u,v) for u,v in product(range(315),range(35))
        if all(label(p,u,v) != n%p for p in rows)]
hits = Counter(label(43,u,v) for u,v in live)
den = 315*35*prod(F(p-1,p) for p in rows)
s = len(live)/den
ext = [(len(live)-hits[t])/den*F(43,42) for t in range(43)]
assert sum(ext)/43 == s and ext[n%43] != s
assert (len(live), s, ext[n%43]) == (
    9326, F(272417789809,225042300000),
    F(11397439209013,9451776600000))

primes = [p for p in range(7,35802,4)
          if all(p%d for d in range(2,isqrt(p)+1))]
assert len(primes) == 1913
assert prod(F(p,p-1) for p in primes if p not in P) < F(7,4)
