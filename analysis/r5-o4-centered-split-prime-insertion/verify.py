from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt

X, H, v, W = 10**8, 215444, 29, 216
P = [p for p in range(2, isqrt(2*X+24)+1)
     if all(p % d for d in range(2, isqrt(p)+1))]

@lru_cache(None)
def factor(n):
    out = {}
    for p in P:
        if p*p > n:
            break
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    if n > 1:
        out[n] = 1
    return out

@lru_cache(None)
def h(n, cutoff):
    weight = F(1)
    for p, j in factor(n).items():
        if p % 4 == 3 and j % 2:
            return F(0)
        if p % 4 == 1:
            weight *= j + 1
            if p <= cutoff:
                weight *= F(p-2, 2*p-1)
    return weight

def phase_range(lo, hi, a):
    return range(lo+1+(a-lo-1)%W, hi+1, W)

def prime(p):
    return p > 1 and all(p % q for q in P if q*q <= p)

for p in (5, 13, 17, 37):
    hist = [0]*p
    for x in range(p):
        for y in range(p):
            hist[(x*x+y*y)%p] += 1
    total = sum(hist[k]*hist[(k+24)%p] for k in range(p))
    assert total == p*(p*p-1)
    i = sum(p*hist[t%p] for t in (-24,24))
    j = sum(hist[t%p] for t in (-24,24))
    assert F(i,total) == F(2,p+1) and F(j,total) == F(2,p*(p+1))
    assert F(2*i-j,total) == F(2*(2*p-1),p*(p+1))

for alpha,Z,expected in ((73,97406569,182),(181,94989637,179)):
    direct, first, second = [defaultdict(F) for _ in range(3)]
    S, count = F(0), 0
    for m in phase_range(Z, Z+H, alpha):
        U = h(m,v)*h(m+24,v)
        S += U
        if not U:
            continue
        count += 1
        rebuilt = 1
        assert gcd(m,m+24) == 1
        for s in (0,24):
            a,b = m+s,m+24-s
            assert gcd(a,6) == 1
            for p,j in factor(a).items():
                if p % 4 == 1:
                    rebuilt *= p*p**(j-1)
                    if p > v:
                        key = (s,p)
                        direct[key] += U
                        first[key] += h(a//p,v)*h(b,v)
                        if j >= 2:
                            second[key] += h(a//p**2,v)*h(b,v)
                else:
                    assert p % 4 == 3 and j % 2 == 0
                    rebuilt *= p**j
        assert rebuilt == m*(m+24)
    assert count == expected
    assert all(direct[k] == 2*first[k]-second.get(k,0) for k in direct)
    assert (H-1)**3 < X**2 < H**3
    for s in (0,24):
        switched = F(0)
        for a in range(1,(Z+H+s)//H+1):
            if gcd(a,W) > 1 or not h(a,v):
                continue
            address = (alpha+s)*pow(a,-1,W) % W
            lo,hi = max(H-1,(Z+s)//a),(Z+H+s)//a
            for p in phase_range(lo,hi,address):
                assert Z < a*p-s <= Z+H
                if p % 4 == 1 and prime(p):
                    switched += h(a,v)*h(a*p+24-2*s,v)
        direct_far = sum(w for (t,p),w in direct.items() if t==s and p>=H)
        first_far = sum(w for (t,p),w in first.items() if t==s and p>=H)
        assert direct_far == 2*first_far == 2*switched > 0
        print(alpha,s,switched)
    print("phase",alpha,"Boolean",count,"weight",S,"square strips",len(second))

for m,alpha,(u,w,x,y),j in ((15625,73,(35,120,68,105),6),
                            (218125,181,(125,450,257,390),4)):
    assert m%W == alpha and u*u+w*w == m and x*x+y*y == m+24
    assert (x+u)*(x-u)-(y+w)*(w-y) == 24
    assert factor(m)[5] == j and h(m+24,3)>0
    assert h(m,3) == 2*h(m//5,3)-h(m//25,3)
