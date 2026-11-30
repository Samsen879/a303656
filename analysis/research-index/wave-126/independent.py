"""Independent weighted tensor, actual divisor-sum, and endpoint controls."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, prod
from functools import lru_cache

P=(11,19,31)
q,r=216,71
m=prod(P)
S=[s for k in range(4) for s in combinations(P,k)]

def powers_final(base,mod):
    seen={}
    x=1%mod
    while x not in seen:
        seen[x]=len(seen)
        x=x*base%mod
    return tuple(seen)[seen[x]:]

old=Counter((x*x+y*y)%q for x in range(q) for y in range(q))
u,v=(powers_final(b,q*m) for b in (3,5))
W=Counter()
for x,y in product(u,v):
    w=old[(r-x-y)%q]
    if w:
        assert all((x+y)%p for p in P)
        W[(x+y)%m]+=w
Z=sum(W.values())
assert F(Z,q*len(u)*len(v))==F(5,6)
a={p:1-F(1,p*(p-1)) for p in P}
b={p:1+F(1,p) for p in P}
def bit(t):
    return prod(a[p] if t%p else b[p] for p in P)

# On each tensor axis apply the within-bit centering map to the joint
# label-count tensor, then divide by its Gaussian norm scaling.
tables={}
for s in S:
    d=prod(s)
    vals=[F(0)]*d
    stride=[prod(s[i+1:]) for i in range(len(s))]
    for t,w in W.items():
        vals[sum((t%p)*k for p,k in zip(s,stride))]+=F(w,Z)
    for p,k in zip(s,stride):
        for first in range(0,d,p*k):
            for j in range(first,first+k):
                line=range(j,j+p*k,k)
                mean=sum(vals[i] for i in line)/(p-1)
                vals[j]=F(0)
                for i in line[1:]:
                    vals[i]=(mean-vals[i])/a[p]
    tables[s]=(vals,stride)

def f(s,t):
    vals,stride=tables[s]
    return vals[sum((t%p)*k for p,k in zip(s,stride))]

def G(t,k):
    return bit(t)*sum(f(s,t) for s in S if len(s)<=k)

energies=[sum(sum(v*v for v in tables[s][0])/prod(s) for s in S if len(s)==k)
          for k in range(4)]
tick=lambda x: x*10**12//1
assert list(map(tick,energies))==[1000000000000,787334541,9686709,31358]
X=F(65537,2)
window=range(r+q*((X-r)//q+1),int(2*X)+1,q)
assert len(window)==152
for k,first,second in [(1,542290510,1165914328),(2,823689694,1731923380)]:
    A=F(sum(G(t,k) for t in window),len(window))
    B=F(sum(G(t,k)**2 for t in window),len(window))
    Haar=F(sum(G(t,k)**2 for t in range(m)),m)
    assert tick(A-1)==first and tick(B-Haar)==second
print("1600 independent centered tensor: all degree energies and actual moment ticks")

# The bit coordinates not in S expand with exact divisor support.
def short_proxy(n,D,k=1):
    val=F(0)
    for s in S:
        if len(s)>k:
            continue
        active=prod(a[p] if n%p else b[p] for p in s)*f(s,n)
        unselected=tuple(p for p in P if p not in s)
        for mask in range(1<<len(unselected)):
            t=tuple(p for i,p in enumerate(unselected) if mask>>i&1)
            d=prod(t)
            if d<=D and n%d==0:
                val += active*prod(F(1,p-1) if p in t else a[p] for p in unselected)
    return val

@lru_cache(None)
def r2(n):
    if n<=0:
        return int(n==0)
    ans=0
    for d in range(1,isqrt(n)+1):
        if n%d==0:
            pairs=(d,) if d*d==n else (d,n//d)
            ans+=sum(1 if j%4==1 else -1 for j in pairs if j%2)
    return 4*ans

X=16384
natives=range(r+q*((X-r)//q+1),2*X+1,q)
labels=[3**c+5**d for c in range(11) for d in range(8) if 3**c+5**d<=2*X]
assert (len(natives),len(labels))==(76,69)
actual={n:sum(r2(n-s) for s in labels) for n in natives}
fixed=51010462800000
for d,expected in ((1,682460930946816000),(11,688973155085966400),
                   (31,691150248277286400),(6479,691150248277286400)):
    assert fixed*sum(actual[n]*short_proxy(n,d) for n in natives)==expected
    print("1604 independent divisor-sum cross numerator",d,expected)

# The geometric area comparison is on each signed lattice coset.
# Negative upper radius squared is empty; zero includes the origin iff
# its address fits the coset. Check lower and upper zero separately.
def disk(radius_sq,x0,y0,modulus):
    if radius_sq<0:
        return 0
    R=isqrt(radius_sq.__floor__())
    return sum(x*x+y*y<=radius_sq and x%modulus==x0 and y%modulus==y0
               for x in range(-R,R+1) for y in range(-R,R+1))
for a0,b0 in product(range(3),repeat=2):
    expected=int(a0==b0==0)
    assert disk(F(-1,2),a0,b0,3)==0
    assert disk(F(0),a0,b0,3)==expected
    assert disk(F(1,2),a0,b0,3)-disk(F(0),a0,b0,3)==0
    assert disk(F(0),a0,b0,3)-disk(F(-1,2),a0,b0,3)==expected
assert r2(0)==1 and r2(-1)==0
assert 4*F(100,81)<5
# Explicit label period constants with ln(3)<9/8, ln(5)<13/8,
# and C=ln(X)>3/2. Rounding, boundary and period budgets.
l3,l5,C=F(9,8),F(13,8),F(3,2)
assert l3+l5+l3*l5/C<4
assert 4*(l3+l5)+4*l3*l5/C<16
assert 4*max(l3,l5)<7
assert 20+7<32
print("1604 empty/zero-radius controls and rectangle constants")
