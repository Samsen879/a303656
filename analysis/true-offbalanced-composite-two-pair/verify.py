from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, lcm, prod

X,J,Z = 2**38,432*49,2**22
q,w,r,p0 = 43,67,2503,37879
s,t = 3**3+5**7,3**23+5**11
N = 470642562220
Q,D,B,h = q*w,J//4,N%J,(t-s)//4

def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))

def sign(x):
    return (x>0)-(x<0)

assert all(prime(a) and a%12==7 and gcd(a,J*h)==1 for a in (q,w,r,p0))
assert all(X**7<=a**50<=X**8 for a in (q,w))
assert X**7<=r**25<=X**8 and q<w<r
assert N%216==4 and (N-s)%16==(N-t)%16==4 and max(s,t)<X<N<=2*X
assert all((N-u)%7 or (N-u)%49==0 for u in (s,t))
P = X//(r*Q)
ps = [p for p in range(P-240,P+241) if p%12==7 and prime(p)
      and X**39<=p**100<=X**41 and gcd(p,J*h)==1
      and X<2*p*r*Q and p*r*Q<=2*X]
assert r<min(ps)

def support(p,z):
    ds = [prod(a for a,i in zip((p,r,q,w),mask) if i)
          for mask in product((0,1),repeat=4)]
    return [(a,b) for a in ds for b in ds if a<=z and b<=z and lcm(a,b)==p*r*Q]

limit = max(Z//a for p in ps for a,b in support(p,Z))
good = [a for a in range(11,limit+1,4) if prime(a) and h%a]

@lru_cache(None)
def V(y,d):
    vals = {1:F(1)}
    for a in good:
        if d%a:
            for b,v in tuple(vals.items()):
                if a*b<=y:
                    vals[a*b] = v*F(2,a-2)
    return sum(vals.values()) if y>=1 else F(0)

def coeff(p,z):
    def lam(d):
        return prod(F(-a,a-2) for a in (p,r,q,w) if d%a==0)*V(z//d,d)
    return sum(lam(a)*lam(b) for a,b in support(p,z))

def count(L,U,s,t):
    hits,raw,weighted = [],F(0),F(0)
    cells = (U-B)//J-(L-B)//J
    for p in ps:
        m = p*r*Q
        root = s+p*r*((t-s)*pow(p*r,-1,Q)%Q)
        obs = [n for n in range(root+m*((L-root)//m+1),U+1,m) if n%J==B]
        v0 = ((B-s)//4)*pow(r*p,-1,D)%D
        y = F((((t-s)//4)*pow(r*p,-1,Q)-v0)*pow(D,-1,Q)%Q,Q)
        a,b = [(F(z-s,4*r*p)-v0)/(D*Q) for z in (L,U)]
        assert (b-y)//1-(a-y)//1==len(obs)
        err = len(obs)-F(cells,m)
        raw += err
        weighted += coeff(p,Z)*err
        hits.extend((p,n) for n in obs)
    return hits,sign(raw),sign(weighted)

a,b = count(X,2*X,s,t),count(X,2*X,t,s)
assert a==([(p0,N)],1,1) and b==([],-1,-1)
assert count(X,N,s,t)[0]==[(p0,N)] and count(N,2*X,s,t)[0]==[]
print(len(ps),B,a,b)
edge = p0*q
assert not support(p0,edge-1)
assert len(support(p0,edge))==2 and len(support(p0,Z))==4
for z in (edge-1,edge,Z):
    print(z,len(support(p0,z)),sign(coeff(p0,z)))
assert (p0,q*w*r) in support(p0,p0*p0)
print("p-square",p0*p0,F(2,p0-2))

def hist(d,a,b):
    return Counter((a*pow(x,-1,d)+b*x)%d for x in range(1,d) if gcd(x,d)==1)

a0 = h*pow(r*D,-1,Q)%Q
for n2 in (2,1+q,1+w,1+Q):
    a,b = a0*(1-pow(n2,-1,Q))%Q,1-n2
    d = gcd(a,Q)
    assert d==gcd(n2-1,Q)
    H,Hq,Hw = hist(Q,a,b),hist(q,a,b),hist(w,a,b)
    assert all(H[j]==Hq[j%q]*Hw[j%w] for j in range(Q))
    print("CRT",n2,d,len(Hq),len(Hw))

