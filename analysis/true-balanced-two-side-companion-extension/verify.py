from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, lcm, prod

X,J,Z = 2**35,432*49,2**24
q,w,u,p0,r0 = 103,127,163,67,139
s,t,N = 3**3+5**15,3**11+5**7,67162556812
Q,D,B,h = q*w,J//4,N%J,(t-s)//4

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def good(p):
    return p%12==7 and prime(p) and gcd(p,J*h*Q*u)==1

def sign(x):
    return (x>0)-(x<0)

P = [p for p in range(64,152) if good(p)]
R = [r for r in range(79,u) if good(r)]
pairs = [(p,r) for p in P for r in R if p<r and X<2*p*r*u*Q<=4*X]
assert all(prime(v) and v%12==7 and 64<=v<=192 for v in [q,w,u,*P,*R])
assert gcd(Q*u,J*h)==1 and N%216==4 and (N-s)%16==(N-t)%16==4
assert max(s,t)<X<N<=2*X and (N-t)%u
assert all((N-v)%7 or (N-v)%49==0 for v in (s,t))

def divs(p,r):
    return [prod(v for v,i in zip((p,r,u,q,w),mask) if i)
            for mask in product((0,1),repeat=5)]

def support(p,r,z):
    ds = divs(p,r)
    return [(a,b) for a in ds for b in ds if a<=z and b<=z
            and lcm(a,b)==p*r*u*Q]

za = max(u*Q,p0*r0*r0)
cap = max(za//(p0*r0),max(Z//a for p,r in pairs for a,b in support(p,r,Z)))
small = [l for l in range(11,cap+1,4) if prime(l) and h%l]

@lru_cache(None)
def V(y,d):
    vals = {1:F(1)}
    for l in small:
        if d%l:
            for a,b in tuple(vals.items()):
                if a*l<=y:
                    vals[a*l] = b*F(2,l-2)
    return sum(vals.values()) if y>=1 else F(0)

def coeff(p,r,z):
    def lam(d):
        return prod(F(-l,l-2) for l in (p,r,u,q,w) if d%l==0)*V(z//d,d)
    return sum(lam(a)*lam(b) for a,b in support(p,r,z))

def count(L,H,s,t):
    hits,raw,weighted = [],F(0),F(0)
    cells = (H-B)//J-(L-B)//J
    for p,r in pairs:
        A,m = p*r*u,p*r*u*Q
        root = s+A*((t-s)*pow(A,-1,Q)%Q)
        obs = [n for n in range(root+m*((L-root)//m+1),H+1,m) if n%J==B]
        v0 = ((B-s)//4)*pow(A,-1,D)%D
        y = F((((t-s)//4)*pow(A,-1,Q)-v0)*pow(D,-1,Q)%Q,Q)
        lo,hi = [(F(z-s,4*A)-v0)/(D*Q) for z in (L,H)]
        assert (hi-y)//1-(lo-y)//1==len(obs)
        err = len(obs)-F(cells,m)
        hits.extend((p,r,n) for n in obs)
        raw += err
        weighted += coeff(p,r,Z)*err
    return hits,sign(raw),sign(weighted)

a,b = count(X,2*X,s,t),count(X,2*X,t,s)
assert a[0]==[(p0,r0,N)] and b[0]==[]
assert count(X,N,s,t)[0]==[(p0,r0,N)] and count(N,2*X,s,t)[0]==[]
print(B,len(pairs),a,b)

m = p0*r0*u*Q
edge = min(max(d,m//d) for d in divs(p0,r0))
for z in (edge-1,edge,Z):
    print(z,len(support(p0,r0,z)),sign(coeff(p0,r0,z)))
assert len(support(p0,r0,max(m//l for l in (p0,r0,u,q,w))))==180
assert (p0*r0,u*Q) in support(p0,r0,za)
y = za//(p0*r0)
alt = sum((-F(2,p0-2))**i*(-F(2,r0-2))**j*V(y//(p0**i*r0**j),1)
          for i in range(y.bit_length()) for j in range(y.bit_length())
          if p0**i*r0**j<=y)
assert alt==V(y,p0*r0) and alt<V(y,1)
print("joint exclusion",za,V(y,1)-alt)

T = p0*p0*r0*u
assert [(p,r) for p,r in pairs if p*p*r*u<=T]==[
    (p,r) for p,r in pairs if p<=isqrt(T//(r*u))]

