from collections import Counter
from fractions import Fraction as F
from itertools import product

p, q, m = 17, 41, 697
cp, cq = F(16,17), F(40,41)
rho = F(243,250)

def row(e,j):
    h = Counter((pow(3,u,m)+pow(5,v,m))%m
                for u,v in product(range(e,16,2),range(j,80,10)))
    a,b = Counter(),Counter()
    for t,n in h.items():
        a[t%p] += n
        b[t%q] += n
    return [64+a[t%p]+b[t%q]+h[t] for t in range(m)]

def single(p):
    c = F(p-1,p)
    return 1/c + F(1,p)/(1+c)**2

for e, winner, tick in ((0,6,1018562433540),(1,9,1015480753664)):
    rows = [row(e,j) for j in range(10)]
    peak,j = max((sum(F(64,t)**2 for t in r)/m/(cp*cq)**2,j)
                 for j,r in enumerate(rows))
    assert (j,peak*10**12//1)==(winner,tick)
    assert peak < rho**3*single(p)*single(q)

    mins = list(map(min,zip(*rows)))
    assert Counter(mins)=={64:41,67:328,68:328}
    ratio = sum(F(64,t) for t in mins)/m
    assert ratio==F(18419,19363) and ratio**2 < rho**3

assert 1/rho**3 > F(108893,100000)

seed = (7,19,31,11,71)
assert all(pow(3,630,p)==pow(3,1260,p) for p in seed)
assert [(pow(3,c,97)+5)%97 for c in (630,1260)] == [55,80]
assert [next(k for k in range(1,81) if pow(a,k,697)==1) for a in (3,5)] == [16,80]
