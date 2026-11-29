from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, prod

MOD, N, X = 13, 32843, 2**15
PS = (443, 1847, 2939, 3407, 4967)
PREFIX = ((315,35),(11,11),(23,23),(29,29))

def orbit(base, step, p):
    a = pow(base, step, p)
    out, t = [1], a
    while t != 1:
        out.append(t)
        t = t*a % p
    return out

def row(p):
    assert p%4 == 3 and all(p%d for d in range(2,isqrt(p)+1))
    A, B = orbit(3,16,p), orbit(5,144,p)
    a, b = len(A), len(B)
    assert a%MOD == 0
    assert all(gcd(a,x)==gcd(b,y)==1 for x,y in PREFIX)
    return A, {x:v for v,x in enumerate(B)}, (a,b), (gcd(a,MOD),gcd(b,MOD))

data = {p:row(p) for p in PS}

def table(p,n):
    A,B,(a,b),(g,h) = data[p]
    cells = [0]*(g*h)
    for u,x in enumerate(A):
        v = B.get((n-x)%p)
        if v is not None:
            cells[(u%g)*h+v%h] += 1
    return [F(g*h*cells[(s%g)*h+(t%h)],a*b)
            for s in range(MOD) for t in range(MOD)]

def avg(values):
    return sum(values)/F(MOD**2)

def products(n, primes):
    factors = [[1+F(1,p)-h for h in table(p,n)] for p in primes]
    independent = prod(map(avg,factors))
    exact = avg(prod(z) for z in zip(*factors))
    return exact, exact-independent

for p,q in combinations(PS,2):
    a,b = data[p][2]
    c,d = data[q][2]
    assert gcd(a,c) == gcd(gcd(a,MOD),gcd(c,MOD))
    assert gcd(b,d) == gcd(gcd(b,MOD),gcd(d,MOD))

print("orders", [data[p][2] for p in PS])
for k, expected in ((2,85053582),(3,128011466),(5,169444235)):
    exact, gain = products(N, PS[:k])
    u = (gain*10**15).__floor__()
    assert u == expected and F(u,10**15) < gain < F(u+1,10**15)
    print(k, "gain interval", u, u+1)
    if k == 2:
        assert gain == F(3539,41609064289)
        print("pair exact and gain", exact, gain)

targets = range(X+((11-X-1)%216)+1, 2*X+1, 216)
assert len(targets) == 152 and N in targets
p,q = PS[:2]
cov = [products(n,(p,q))[1] for n in targets]
signs = sum(x>0 for x in cov), sum(x<0 for x in cov), sum(x==0 for x in cov)
assert signs == (81,71,0)
print("pair gain signs", *signs)
bad = next((n,c) for n,c in zip(targets,cov) if c<0)
assert bad == (33059,-F(1485,41609064289))
print("first negative", *bad)

def direct_center(prime):
    A,B,_,(g,h) = data[prime]
    As = A[::g]
    Bs = [x for x,v in B.items() if v%h==0]
    raw = Counter((x+y)%prime for x in As for y in Bs)
    hits = [F(raw[n%prime],len(As)*len(Bs)) for n in targets]
    assert hits == [table(prime,n)[0] for n in targets]
    return [F(1,prime)-value for value in hits]

gp,gq = direct_center(p),direct_center(q)
cross = 2*sum(x*y for x,y in zip(gp,gq))/len(targets)
lhs = sum((x+y)**2 for x,y in zip(gp,gq))/len(targets)
assert lhs == (sum(x*x for x in gp)+sum(y*y for y in gq))/len(targets)+cross
assert cross == F(182285,1192024445629)
print("centered real-window cross", cross)
