from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, lcm, prod

X,J,B,Z = 2**23,432,220,298464
s,t = 3**3+5**3,3**3+5**7
C,S = (43,631,19,31),(7,11,23,47)
m,h = prod(C),(t-s)//4
d,e = 43*631,43*19*31
assert X<m<=2*X and lcm(d,e)==m and 11*max(d,e)<Z<12*min(d,e)
assert B%216==4 and (B-s)%16==(B-t)%16==4

isp = bytearray(b"\1")*(Z+1)
isp[:2] = b"\0\0"
for p in range(2,isqrt(Z)+1):
    if isp[p]:
        isp[p*p:Z+1:p] = b"\0"* ((Z-p*p)//p+1)
good = [p for p in range(7,Z+1,4) if isp[p] and gcd(p,J*h)==1]
assert set(C+S)<=set(good) and all(p%12==7 for p in C)

def enum(i,n,v):
    yield n,v
    for j in range(i,len(good)):
        p = good[j]
        if n*p>Z:
            break
        yield from enum(j+1,n*p,v*F(2,p-2))

def sumq(xs):
    a = list(xs)
    while len(a)>1:
        a = [a[i]+a[i+1] for i in range(0,len(a)-1,2)] + (
            a[-1:] if len(a)%2 else [])
    return a[0] if a else F(0)

g = list(enum(0,1,F(1)))
V = sumq(w for _,w in g)
def divs(ps):
    return [prod(p for p,b in zip(ps,row) if b)
            for row in product((0,1),repeat=len(ps))]
def mu(v):
    return (-1)**sum(v%p==0 for p in C+S)
def pref(v):
    return prod(F(p,p-2) for p in C+S if v%p==0)

@lru_cache(None)
def A(d,u):
    v = d*u
    if v>Z:
        return F(0)
    return pref(v)*sumq(w for n,w in g if n<=Z//v and gcd(n,v)==1)/V

R = divs(S)
D = {a:{r:sum(mu(u)*A(a,u) for u in R if r%u==0) for r in R}
     for a in (d,e)}
for a in (d,e):
    for r in R:
        assert D[a][r] == pref(a)/V*{
            1:1+F(2,5)+F(2,9), 7:F(2,9), 11:F(2,5), 77:-1
        }[gcd(r,77)]

def prob(r,ps):
    return prod(F(2,p) if r%p==0 else 1-F(2,p) for p in ps)

layers = [sum(prob(r,S)*D[d][r]*D[e][r] for r in R
              if sum(r%p==0 for p in S)==j) for j in range(5)]
Q = sum(prob(r,(7,11))*D[d][r]*D[e][r] for r in divs((7,11)))
literal = sum(F(2**sum(c%p==0 for p in S),c)*mu(u)*mu(v)*A(d,u)*A(e,v)
              for c in R for u in R for v in R if lcm(u,v)==c)
assert sum(layers)==Q==literal
assert sum(layers[:2])/Q==F(5845173,6076301)
print("windows",Z//d,Z//e,"through-one",sum(layers[:2])/Q)

targets = range(B+J*((X-B)//J+1),2*X+1,J)
for aux in ((),(7,),(11,),(7,11)):
    ps = C+aux
    M = prod(ps)
    lam = {v:mu(v)*A(v,1) for v in divs(ps) if v<=Z}
    W = sum(lam[x]*lam[y] for x in lam for y in lam if lcm(x,y)==M)
    hits = {}
    for n in targets:
        row = tuple(0 if (n-s)%p==0 else 1 if (n-t)%p==0 else -1
                    for p in ps)
        if -1 not in row:
            hits.setdefault(row,[]).append(n)
    for row in product((0,1),repeat=len(ps)):
        a,period = B,J
        for p,b in zip(ps,row):
            a += period*(((s,t)[b]-a)*pow(period,-1,p)%p)
            period *= p
        assert len(hits.get(row,()))==(2*X-a)//period-(X-a)//period
    assert hits==({(1,1,0,0):[9737500]} if not aux else {})
    pure = -F(2*(1<<len(aux))*len(targets),M)*W
    print("actual",prod(aux),W*10**7//1,pure*10**7//1,hits)

