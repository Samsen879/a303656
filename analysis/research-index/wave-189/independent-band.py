from fractions import Fraction as F
from math import isqrt,lcm,prod

D,B=3,9
P=lcm(*range(1,B+1))
allowed=[j for j in range(P) if j%3!=0 and j%7 not in (0,3)]
def K(j,U):
    return 1+(F(1,2) if j%3 else -1)+(0 if U<7 else (F(2,5) if j%7 not in (0,3) else -1))
def mean(x):
    return F(sum(x),P)
def mean_avoid(x):
    return F(sum(x[j] for j in allowed),len(allowed))
GD,GB=K(1,D),K(1,B)
bd=[K(j,B) for j in range(P)]
for d in range(1,B+1):
    for r in range(d):
        h=[j%d==r for j in range(P)]
        assert mean(k*v for k,v in zip(bd,h))==mean_avoid(h)
a=[K(j,D)/GD for j in range(P)]
h=[v-w/GB for v,w in zip(a,bd)]
assert mean_avoid(h)==0
g=1/GD-1/GB
assert mean(v*v for v in h)==mean(u*v for u,v in zip(a,h))==g
print('full residue basis through denominator 9, including prime powers and non-inert denominators; relaxed optimum',g)

X=5**2880
s,t=3**1000+5**224,3**2008+5**296
M,D=1512,140
x,Y=3*X//5+5,M*8192+17
ps=[p for p in range(7,D+1,4) if M%p and all(p%d for d in range(2,isqrt(p)+1))]
g={p:F(len({s%p,t%p}),p) for p in ps}
w={p:g[p]/(1-g[p]) for p in ps}
ds=[(1,())]
for p in ps:
    ds.extend((d*p,fs+(p,)) for d,fs in ds[:] if d*p<=D)
G=sum(prod(w[p] for p in fs) for d,fs in ds)
R=11**2*19**2
def good(n):
    return not (n-s)%11 and (n-s)%121 and not (n-t)%19 and (n-t)%361
for r,expected in ((287,-19555040),(1043,-20201522)):
    lo,hi=(x-r)//M,(x+Y-r)//M
    residues=[j for j in range(R) if good(r+M*j)]
    assert len(residues)==180
    ns=[r+M*j for j in range(lo+1,hi+1) if good(r+M*j)]
    assert len(ns)==34==sum((hi-j)//R-(lo-j)//R for j in residues)
    mixed=sum(prod(-1 if ((n-s)%p==0 or (n-t)%p==0) else w[p] for p in fs)
              for d,fs in ds for n in ns)/G
    ref=-F(len(residues)*(hi-lo),R)/G
    assert int(mixed*10**6)==expected and int(ref*10**6)==-20540687
    print(r%216,len(ns),len(residues),int(mixed*10**6),int(ref*10**6))
