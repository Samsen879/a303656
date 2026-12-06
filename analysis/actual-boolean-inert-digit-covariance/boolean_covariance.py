from collections import Counter, defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, prod

Q, m = 216*65*7, 8*5*7*13
assert 3*Q == 81*m

def reduce_ap(a):
    remove = [(p,j) for p,j in ((5,1),(7,2),(13,1)) if a%p == 0]
    scale = prod(p**j for p,j in remove)
    modulus = m//prod(p for p,j in remove)
    v = a*pow(scale,-1,modulus)%modulus
    assert gcd(v,modulus) == 1 and v%4 == 1
    factor = F(2*m,scale*modulus)*(F(8,7) if modulus%7 == 0 else 1)
    return scale,modulus,v,factor

for a in range(1,m,4):
    assert reduce_ap(a)[3] == 2*(F(1,7) if a%7 == 0 else F(8,7))

ds = (17,35,53)
roots = [pow(5,d,81) for d in ds]
assert roots == [11,38,65]
bs = list(range(11,Q,216))
assert len(bs) == 455 and set(Counter(b%7 for b in bs).values()) == {65}
assert pow(3,12,m) == 1
inv = pow(81,-1,m)
profile = []
for b in bs:
    rhos = []
    for d in ds:
        s = [(pow(3,c,m)+pow(5,d,m))%m for c in range(0,12,2)]
        assert Counter(t%7 for t in s) == Counter({0:2,4:2,5:2})
        s2 = [(t-pow(5,d,m)+pow(5,d+54,m))%m for t in s]
        us = [(b-t)*inv%m for t in s]
        us2 = [(b-t)*inv%m for t in s2]
        assert all(u%8 == 5 for u in us+us2)
        fs = [reduce_ap(u)[3] for u in us]
        assert fs == [reduce_ap(u)[3] for u in us2]
        rhos.append(sum(fs)/(len(us)*324))
    assert len(set(rhos)) == 1
    profile.append(rhos[0])
C = sum(x*x for x in profile)/len(bs)
assert sum(profile)/len(bs) == F(1,162) and C == F(151,3857868)
assert set(profile) == {F(17,3402),F(4,567)}
print("coarse profile / K, mean / K, cross / K^2",
      sorted(set(profile)),sum(profile)/len(bs),-C)

# Complete finite dyadic window on a different actual slice.
X,b = 2**20,122
ns = list(range(b+216*((X-b)//216+1),2*X+1,216))
norm = bytearray(2*X+1)
for x in range(isqrt(2*X)+1):
    for y in range(isqrt(2*X-x*x)+1):
        norm[x*x+y*y] = 1

for u in range(1,50000,4):
    scale,modulus,v,_ = reduce_ap(u%m)
    assert bool(norm[u]) == bool(u%scale == 0 and norm[u//scale])
    if u%scale == 0:
        assert (u//scale)%modulus == v

def powers(p):
    x = 1
    while x < 2*X:
        yield x
        x *= p

tags = [x+y for x in powers(3) for y in powers(5) if x+y <= 2*X]
assert len(tags) == 137 and tags.count(28) == 2
assert b%27 == 14
groups = [(a,[s for s in tags if s%81 == a]) for a in (14,41,68)]
vs = []
for a,ls in groups:
    v = [0]*len(ns)
    for k,n in enumerate(ns):
        for s in ls:
            if n < s:
                continue
            h = n-s
            check = norm[h//81] if h%81 == 0 else 0
            assert norm[h] == check
            v[k] += check
        assert n%81 == a or v[k] == 0
    vs.append(v)

def proj(v,ns,q):
    count,total = Counter(n%q for n in ns),defaultdict(int)
    for n,w in zip(ns,v):
        total[n%q] += w
    return [F(total[n%q],count[n%q]) for n in ns]

def cov_control(vs,ns):
    def sub(x,y):
        return [a-b for a,b in zip(x,y)]
    def dot(x,y):
        return F(sum(a*b for a,b in zip(x,y)),len(ns))
    coarse = [proj(v,ns,Q) for v in vs]
    fine = [proj(v,ns,3*Q) for v in vs]
    cross = []
    for i,j in ((0,1),(0,2),(1,2)):
        assert dot(vs[i],vs[j]) == 0
        assert dot(sub(vs[i],fine[i]),sub(vs[j],fine[j])) == 0
        c = dot(sub(vs[i],coarse[i]),sub(vs[j],coarse[j]))
        assert c == -dot(coarse[i],coarse[j])
        assert c == dot(sub(fine[i],coarse[i]),sub(fine[j],coarse[j]))
        cross.append(c)
    return cross

cross = cov_control(vs,ns)
assert cross == [F(-5156,53405),F(-1527,106810),F(-50209,267025)]
print("complete slice: J, tag counts, hits, cross",
      len(ns),[len(ls) for a,ls in groups],[sum(v) for v in vs],cross)

# Three selected targets in one real dyadic window on the original slice.
X = 3**80
tags = [X+5**d for d in ds]
us = [next(u for u in range((11-s)*inv%m,len(norm),m) if u and norm[u])
      for s in tags]
targets = [s+81*u for s,u in zip(tags,us)]
assert all(X < n <= 2*X and n%Q == 11 for n in targets)
assert [n%81 for n in targets] == roots

def bit(h):
    if h < 0 or h%81:
        return 0
    u = h//81
    return int(any(isqrt(u-x*x)**2 == u-x*x for x in range(isqrt(u)+1)))

vs = [[bit(n-s) for n in targets] for s in tags]
assert vs == [[int(i==j) for j in range(3)] for i in range(3)]
assert cov_control(vs,targets) == [F(-1,9)]*3
print("original-family fixture: scaled residuals, coarse/fine cross",
      us,cov_control(vs,targets),[0]*3)
