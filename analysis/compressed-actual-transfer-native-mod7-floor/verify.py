from collections import Counter
from fractions import Fraction as F
from math import isqrt

s, j = 1209, 427
C, U, w = 2**(s-1), 2**j, 3*2**364
power = 2**s
log_D, log_Q = 10*2**257, 2*w*w
bound = (F(18480+160000*U*(1+2*s)+25000*w*U, C)
         + F(50000*(5+2*j), U))
assert bound*2**400 < F(9, 10)
assert power//32 > log_D+600
assert power//2 > 2*log_Q+507
assert power > 3*log_Q+506
assert power > log_Q+100
assert F(9, 10)*F(1, 2**400)+F(3, 2**500) < F(1, 2**400)
print("stop", s, j)

def orbit(a, q):
    seen = {}
    x = 1
    while x not in seen:
        seen[x] = len(seen)
        x = x*a % q
    return list(seen)[seen[x]:]

def profile(q, residues):
    sq = Counter(x*x % q for x in range(q))
    ker = Counter()
    for a in sq:
        for b in sq:
            ker[(a+b) % q] += sq[a]*sq[b]
    tags = Counter((a+b) % q for a in orbit(3,q) for b in orbit(5,q))
    return [F(sum(z*ker[(r-v) % q] for v,z in tags.items()),
              q*sum(tags.values())) for r in residues]

X = 16384
R = isqrt(2*X)
norm = Counter(a*a+b*b for a in range(-R,R+1) for b in range(-R,R+1)
               if a*a+b*b <= 2*X)
tags = [3**c+5**d for c in range(11) for d in range(8)
        if 3**c+5**d <= 2*X]
for r in (71, 179):
    h, = profile(216, [r])
    A = [r+216*i for i in range(7)]
    H = dict(zip(A, profile(1512, A)))
    nz = sum(H[n] for n in A if n%7)/6
    z, = [H[n] for n in A if n%7 == 0]
    g = {n:H[n]-(nz if n%7 else z) for n in A}
    assert (h, z, nz) == (F(5,6), F(113,126), F(311,378))
    assert sum((v-h)**2 for v in H.values())/7 == F(29,11907)
    assert sum(v*v for v in g.values())/7 == F(1,567)

    I = range(r+216*((X-r)//216+1), 2*X+1, 216)
    V = {n:sum(norm[n-t] for t in tags) for n in I}
    assert min(V.values()) > 0
    W = [n for n in I if n%7]
    G = [g[n%1512] for n in W]
    G = [v-sum(G)/len(G) for v in G]
    assert sum(G) == 0
    cross = sum(V[n]*v for n,v in zip(W,G))
    energy = sum(v*v for v in G)
    assert cross > 0 and energy > 0
    print(r,len(I),len(tags),sum(v*v for v in V.values()),cross,energy)
