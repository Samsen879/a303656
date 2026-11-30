from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, lcm, prod

X,J,Z = 2**28,432*49,2**17
q,w,p0,r0 = 103,127,67,163
s,t,N = 3**3+5,3**11+5**9,497167636
Q,D,B,h = q*w,J//4,N%J,(t-s)//4

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def good(p):
    return p%12==7 and prime(p) and gcd(p,J*h*Q)==1

def sign(v):
    return (v>0)-(v<0)

P = [p for p in range(64,152) if good(p)]
R = [r for r in range(103,164) if good(r)]
pairs = [(p,r) for p in P for r in R if p<r and X<2*p*r*Q<=4*X]
assert all(prime(a) and a%12==7 and 64<=a<=192 for a in [q,w,*P,*R])
assert gcd(Q,J*h)==1 and N%216==4 and (N-s)%16==(N-t)%16==4
assert max(s,t)<X<N<=2*X
assert all((N-v)%7 or (N-v)%49==0 for v in (s,t))

def divisors(p,r):
    return [prod(v for v,i in zip((p,r,q,w),mask) if i)
            for mask in product((0,1),repeat=4)]

def support(p,r,z):
    ds = divisors(p,r)
    return [(a,b) for a in ds for b in ds if a<=z and b<=z and lcm(a,b)==p*r*Q]

limit = max(r0,max(Z//a for p,r in pairs for a,b in support(p,r,Z)))
primes = [a for a in range(11,limit+1,4) if prime(a) and h%a]

@lru_cache(None)
def V(y,d):
    vals = {1:F(1)}
    for a in primes:
        if d%a:
            for b,v in tuple(vals.items()):
                if a*b<=y:
                    vals[a*b] = v*F(2,a-2)
    return sum(vals.values()) if y>=1 else F(0)

def coeff(p,r,z):
    def lam(d):
        return prod(F(-a,a-2) for a in (p,r,q,w) if d%a==0)*V(z//d,d)
    return sum(lam(a)*lam(b) for a,b in support(p,r,z))

def count(L,U,s,t):
    hits,raw,weighted = [],F(0),F(0)
    cells = (U-B)//J-(L-B)//J
    for p,r in pairs:
        a,m = p*r,p*r*Q
        root = s+a*((t-s)*pow(a,-1,Q)%Q)
        obs = [n for n in range(root+m*((L-root)//m+1),U+1,m) if n%J==B]
        v0 = ((B-s)//4)*pow(a,-1,D)%D
        y = F((((t-s)//4)*pow(a,-1,Q)-v0)*pow(D,-1,Q)%Q,Q)
        lo,hi = [(F(z-s,4*a)-v0)/(D*Q) for z in (L,U)]
        assert (hi-y)//1-(lo-y)//1==len(obs)
        err = len(obs)-F(cells,m)
        hits.extend((p,r,n) for n in obs)
        raw += err
        weighted += coeff(p,r,Z)*err
    return hits,sign(raw),sign(weighted)

a,b = count(X,2*X,s,t),count(X,2*X,t,s)
assert a==([(p0,r0,N)],1,1) and b==([],-1,-1)
assert count(X,N,s,t)[0]==[(p0,r0,N)] and count(N,2*X,s,t)[0]==[]
print(B,len(pairs),a,b)

edge = min(max(d,p0*r0*Q//d) for d in divisors(p0,r0))
for z in (edge-1,edge,Z):
    print(z,len(support(p0,r0,z)),sign(coeff(p0,r0,z)))
assert V(r0,1)-V(r0,p0*r0)==F(2,p0-2)+F(2,r0-2)
print("coupled correction",p0*r0*r0,V(r0,1)-V(r0,p0*r0))
T = p0*p0*r0
assert [(p,r) for p,r in pairs if p*p*r<=T] == [
    (p,r) for p,r in pairs if p<=isqrt(T//r)]
for axis in (P,R):
    inv = [pow(x,-1,Q) for x in axis]
    energy = sum(v*v for v in Counter((a-b)%Q for a in inv for b in inv).values())
    assert energy==sum((a-b-c+d)%Q==0 for a,b,c,d in product(inv,repeat=4))
    print("energy",axis,energy)

