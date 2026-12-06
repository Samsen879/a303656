from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod

X,J,Z = 2**41,432*49,2**24
qs = (103,127,163)
row0 = (67,79,139)
s,t,N = 3**5+5**5,3**11+5**3,3554971066300
Q,D,B,h = prod(qs),J//4,N%J,(t-s)//4

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def sign(v):
    return (v>0)-(v<0)

ps = [p for p in range(40,290) if p%12==7 and prime(p)
      and gcd(p,J*h*Q)==1]
rows = [row for row in combinations(ps,3) if X<2*prod(row)*Q<=4*X]
assert all(prime(q) and q%12==7 for q in qs) and gcd(Q,J*h)==1
assert all((3*v)**6>=X and v**6<=3**6*X for v in (*ps,*qs))
assert max(s,t)<X<N<=2*X and N%216==4 and (N-s)%16==(N-t)%16==4
assert all((N-v)%7 or (N-v)%49==0 for v in (s,t))

def divs(fs):
    return [prod(v for v,j in zip(fs,mask) if j)
            for mask in product((0,1),repeat=len(fs))]

def support(row,z):
    fs = (*row,*qs)
    ds = [d for d in divs(fs) if d<=z]
    return [(a,b) for a in ds for b in ds if lcm(a,b)==prod(fs)]

A0 = prod(row0)
zc = A0*row0[-1]
limit = max(row0[-1],max(Z//a for row in rows for a,b in support(row,Z)))
small = [p for p in range(11,limit+1,4) if prime(p) and h%p]

@lru_cache(None)
def V(y,d):
    if y<1:
        return F(0)
    vals = {1:F(1)}
    for p in small:
        if d%p:
            for a,w in tuple(vals.items()):
                if a*p<=y:
                    vals[a*p] = w*F(2,p-2)
    return sum(vals.values())

def coeff(row,z):
    def lam(d):
        return prod(F(-p,p-2) for p in (*row,*qs) if d%p==0)*V(z//d,d)
    return sum(lam(a)*lam(b) for a,b in support(row,z))

def count(L,U,s,t):
    hits,raw,weighted = [],F(0),F(0)
    cells = (U-B)//J-(L-B)//J
    for row in rows:
        A = prod(row)
        m = A*Q
        root = s+A*((t-s)*pow(A,-1,Q)%Q)
        obs = [n for n in range(root+m*((L-root)//m+1),U+1,m) if n%J==B]
        v0 = ((B-s)//4)*pow(A,-1,D)%D
        phase = F((((t-s)//4)*pow(A,-1,Q)-v0)*pow(D,-1,Q)%Q,Q)
        a,b = [(F(v-s,4*A)-v0)/(D*Q) for v in (L,U)]
        assert (b-phase)//1-(a-phase)//1==len(obs)
        err = len(obs)-F(cells,m)
        hits.extend((*row,n) for n in obs)
        raw += err
        weighted += coeff(row,Z)*err
    return hits,sign(raw),sign(weighted)

a,b = count(X,2*X,s,t),count(X,2*X,t,s)
assert a==([(*row0,N)],1,1) and b==([],-1,-1)
assert count(X,N,s,t)[0]==[(*row0,N)] and count(N,2*X,s,t)[0]==[]
print(B,len(rows),a,b)

m0 = A0*Q
edge = min(max(d,m0//d) for d in divs((*row0,*qs)))
for z in (edge-1,edge,Z):
    print(z,len(support(row0,z)),sign(coeff(row0,z)))
assert len(support(row0,max(m0//p for p in (*row0,*qs))))==602
assert (A0,Q) in support(row0,zc) and zc<m0
assert V(row0[-1],1)-V(row0[-1],A0)==sum(F(2,p-2) for p in row0)
print("three exclusions",zc,V(row0[-1],1)-V(row0[-1],A0))

pairs = {(y,z) for x,y,z in rows}
long = {y*z:(y,z) for y,z in pairs}
short = {x for x,y,z in rows}
assert len(long)==len(pairs)
T = row0[0]*A0
for c in (T-1,T):
    assert [(x,y,z) for x,y,z in rows if x*x*y*z<=c]==[
        (x,y,z) for x,y,z in rows if x<=isqrt(c//(y*z))]
inv = [pow(x,-1,Q) for x in short]
E = sum(c*c for c in Counter((a-b)%Q for a in inv for b in inv).values())
assert E==sum((a-b-c+d)%Q==0 for a,b,c,d in product(inv,repeat=4))
print("short energy",sorted(short),E,"long addresses",len(long))

for d in sorted(set(divs(qs))-{1,Q}):
    c = Counter(A%d for A in long)
    b = Counter(x%d for x in short)
    j = Q//d
    assert all(j*pow(prod(row),-1,Q)%Q==j*pow(prod(row),-1,d) for row in rows)
    print(d,max(c.values()),max(b.values()))

