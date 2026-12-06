from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod

X,J,Z = 2**49,432*49,2**32
qs,U = (103,127,163),307
Q,D = prod(qs),J//4
s,t,N = 3**3+5**3,3**25+5**17,973018912656604
B,h = N%J,(t-s)//4
hit = (43,67,151)

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def sign(v):
    return (v>0)-(v<0)

ps = [p for p in range(43,U) if p%12==7 and prime(p)
      and gcd(p,J*h*Q*U)==1]
rows = [row for row in combinations(ps,3) if X<2*prod(row)*U*Q<=4*X]
assert len(rows)==31 and gcd(U*Q,J*h)==1
assert all(prime(p) and p%12==7 and (3*p)**7>=X and p**7<=3**7*X
           for p in (*ps,*qs,U))
assert max(s,t)<X<N<=2*X and N%216==4 and (N-s)%16==(N-t)%16==4
assert all((N-v)%7 or (N-v)%49==0 for v in (s,t)) and (N-t)%U

def divs(fs):
    return [prod(v for v,b in zip(fs,mask) if b)
            for mask in product((0,1),repeat=len(fs))]

def support(row,z):
    fs = (*row,U,*qs)
    ds = [d for d in divs(fs) if d<=z]
    return [(a,b) for a in ds for b in ds if lcm(a,b)==prod(fs)]

a0 = prod(hit)
zc = max(U*Q,a0*max(hit))
cap = max(zc//a0,max(Z//a for row in rows for a,b in support(row,Z)))
values = {1:F(1)}
for p in range(11,cap+1,4):
    if prime(p) and h%p:
        for a,w in tuple(values.items()):
            if a*p<=cap:
                values[a*p] = w*F(2,p-2)
ds = sorted(values)

@lru_cache(None)
def V(y,d):
    return sum((values[a] for a in ds[:bisect_right(ds,y)] if gcd(a,d)==1),F(0))

@lru_cache(None)
def coeff(row,z):
    def lam(d):
        return prod(F(-p,p-2) for p in (*row,U,*qs) if d%p==0)*V(z//d,d)
    # Omit the common positive V_h(z)^2 denominator.
    return sum(lam(a)*lam(b) for a,b in support(row,z))

def count(L,H,s,t):
    hits,raw,weighted = [],F(0),F(0)
    cells = (H-B)//J-(L-B)//J
    for row in rows:
        c = prod(row)*U
        m = c*Q
        g = s+c*((t-s)*pow(c,-1,Q)%Q)
        obs = [n for n in range(g+m*((L-g)//m+1),H+1,m) if n%J==B]
        v0 = ((B-s)//4)*pow(c,-1,D)%D
        y = F((((t-s)//4)*pow(c,-1,Q)-v0)*pow(D,-1,Q)%Q,Q)
        lo,hi = [(F(z-s,4*c)-v0)/(D*Q) for z in (L,H)]
        assert (hi-y)//1-(lo-y)//1==len(obs)
        err = len(obs)-F(cells,m)
        raw += err
        weighted += coeff(row,Z)*err
        hits.extend((*row,n) for n in obs)
    return hits,sign(raw),sign(weighted)

a,b = count(X,2*X,s,t),count(X,2*X,t,s)
assert a==([(*hit,N)],1,1) and b==([],-1,-1)
assert count(X,N,s,t)[0]==[(*hit,N)] and count(N,2*X,s,t)[0]==[]
print(B,len(rows),a,b)

m0 = a0*U*Q
edge = min(max(d,m0//d) for d in divs((*hit,U,*qs)))
for z in (edge-1,edge,Z):
    print(z,len(support(hit,z)),sign(coeff(hit,z)))
assert len(support(hit,m0//min((*hit,U,*qs))))==1932
assert (a0,U*Q) in support(hit,zc)
Y = zc//a0
alt = sum(prod((-F(2,p-2))**i for p,i in zip(hit,ids))
          *V(Y//prod(p**i for p,i in zip(hit,ids)),1)
          for ids in product(range(4),repeat=3))
assert alt==V(Y,a0) and alt<V(Y,1)
print("exclusion",zc,V(Y,1)-alt)

yz = {(y,z) for x,y,z in rows}
addr = {y*z:(y,z) for y,z in yz}
assert len(addr)==len(yz)
T = hit[0]*a0
for c in (T-1,T):
    assert [(x,y,z) for x,y,z in rows if x*x*y*z<=c]==[
        (x,y,z) for x,y,z in rows if x<=isqrt(c//(y*z))]
short = {x for x,y,z in rows}
inv = [pow(x,-1,Q) for x in short]
energy = sum(v*v for v in Counter((a-b)%Q for a in inv for b in inv).values())
assert energy==sum((a-b-c+d)%Q==0 for a,b,c,d in product(inv,repeat=4))
print("energy",sorted(short),energy,len(addr))

base = h*pow(U*D,-1,Q)%Q
for d in sorted(set(divs(qs))-{1,Q}):
    j = Q//d
    assert all(j*base*pow(prod(row),-1,Q)%Q ==
               j*(base*pow(prod(row),-1,d)%d) for row in rows)
    print(d,max(Counter(A%d for A in addr).values()))

