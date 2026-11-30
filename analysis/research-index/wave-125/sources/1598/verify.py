from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod

P, q = (11,19), 216
m = prod(P)

def orbit(a,b):
    seen, x = {}, 1%b
    while x not in seen:
        seen[x] = len(seen)
        x = x*a%b
    return list(seen)[seen[x]:]

def norm(b):
    sq = Counter(x*x%b for x in range(b))
    h = Counter()
    for x,y in product(sq,repeat=2):
        h[(x+y)%b] += sq[x]*sq[y]
    return h

def bit(t):
    return prod(1+F(1,p) if t%p==0 else 1-F(1,p*(p-1)) for p in P)

N, K = norm(q), {p:norm(p) for p in P}
u,v = orbit(3,q*m), orbit(5,q*m)
energy = prod(1+F(1,p*p*(p-1)) for p in P)-1
assert energy == F(7709,7862580)
for r in (71,179):
    counts = Counter()
    for a,b in product(u,v):
        s = a+b
        w = N[(r-s)%q]
        if w:
            assert all(s%p for p in P)
            counts[s%m] += w
    total = sum(counts.values())
    assert F(total,q*len(u)*len(v))==F(5,6)
    R = [sum(F(w,total)*prod(F(K[p][(t-s)%p],p) for p in P)
             for s,w in counts.items()) for t in range(m)]
    for z in product((False,True),repeat=2):
        I = [t for t in range(m) if tuple(t%p==0 for p in P)==z]
        assert sum(R[t] for t in I)/len(I)==bit(I[0])
    rest = sum((x-bit(t))**2 for t,x in enumerate(R))/m
    assert rest==F(104697589,238825867500)
    assert sum((x-1)**2 for x in R)/m==energy+rest

X, r = F(65537,2), 71
W = [r+q*j for j in range((X-r)//q+1,(2*X-r)//q+1)]
assert len(W)==152
assert [sum(n%d==0 for n in W) for d in (11,19,209)]==[14,8,1]
assert sum(bit(n)-1 for n in W)/len(W)==F(739,5718240)

def powers(a):
    x = 1
    while x<=2*X:
        yield x
        x *= a

labels = [a+b for a,b in product(powers(3),powers(5)) if a+b<=2*X]
R = isqrt(int(2*X))
r2 = Counter(x*x+y*y for x,y in product(range(-R,R+1),repeat=2))
raw = [sum(r2[n-s] for s in labels) for n in W]
assert (len(labels),sum(raw),raw.count(0))==(76,28600,0)
assert sum(y*bit(n) for n,y in zip(W,raw))==F(17955980,627)
