"""Independent arithmetic paths for the Wave 167 checks."""
import ast
from collections import Counter,defaultdict
from fractions import Fraction
from itertools import product
from math import gcd,isqrt,prod
from pathlib import Path
from runpy import run_path
ROOT=Path(__file__).resolve().parent
def src(pr):
    return ROOT/f"sources/{pr}/verify.py"
def literals(pr,names):
    return {x.targets[0].id:ast.literal_eval(x.value) for x in ast.parse(src(pr).read_text()).body
            if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name)
            and x.targets[0].id in names}

# Construct all CRT addresses with idempotents and enumerate ordinary
# numerator/denominator convergents, not remainders with signed bases.
z=literals(1792,{"known","F","rows"})
f,rr,known=(z[k] for k in ("F","rows","known"))
P=prod(known)
T=3**34884
b,c=T*3**11305,3**11305
R=((b*b+c*c)//306)**2+((b*b-c*c)//208)**2
C1=((13*(T+1))**2+(4*(T-1))**2)//(104**2+26**2)
C2=((13*(T-1))**2+(4*(T+1))**2)//(32**2+8**2)
C=C1*C2//P
assert C*P==C1*C2 and C%2 and gcd(C,P)==1
h=185**2
v=isqrt(2*b**4+25)
d=isqrt(v*v-h*R)
lo,hi=(v-d+h-1)//h,(v+d)//h
groups={p:{a*pow(b,-1,p)%p for a,b in product(row,repeat=2)} for p,row in zip(f,rr)}
groups[96]={1,37*pow(49,-1,96)%96,49*pow(37,-1,96)%96}
mods=(96,1181,5501,956353,5301533)
M=prod(mods)
idem=[(M//p)*pow(M//p,-1,p) for p in mods]
rs={sum(u*v for u,v in zip(a,idem))%M for a in product(*(groups[p] for p in mods))}
assert len(rs)==3888 and gcd(C,M)==1

def short(r):
    x,y=r,M
    n0,n1,b0,b1=0,1,1,0
    while y:
        k,z=divmod(x,y)
        x,y=y,z
        n0,n1=n1,k*n1+n0
        b0,b1=b1,k*b1+b0
        a=r*b1-M*n1
        if a>b1 and 2*a*b1<M:
            yield a,b1

counts=[0]*7
near=set()
for signs in product((-1,0,1),repeat=4):
    n=prod(p for p,t in zip(known,signs) if t==1)
    d=prod(p for p,t in zip(known,signs) if t==-1)
    scale=n*pow(d,-1,M)%M
    check=[(p,d*pow(n,-1,p)%p) for p in (73,29,53)]
    for r in rs:
        for a,b in short(r*scale%M):
            counts[0]+=1
            if gcd(a,b)!=1 or gcd(a*b,M*P)!=1: continue
            counts[1]+=1
            if not (a*d<5*b*n and b*n<5*a*d): continue
            counts[2]+=1
            for i,(p,s) in enumerate(check,3):
                if not b%p or a*s*pow(b,-1,p)%p not in groups[p]: break
                counts[i]+=1
            else:
                if lo*a*d<=hi*b*n and lo*b*n<=hi*a*d:
                    counts[6]+=1
                    near.add((a,b,n,d))
assert counts==[2394466,1229064,37444,3073,610,55,55]
assert len(near)==55 and all((gcd(a,C),gcd(b,C))==(1,1) for a,b,_,_ in near)
assert min(near,key=lambda z:z[0]*z[1])==(410967526195,171154999,2956614893,385829)
print("independent full convergent scan",counts,"55 separate gcd pairs")

# Independently check the residue contracts and 20-parameter native controls.
def primes(n):
    f=bytearray(b"\1")*(n+1)
    f[:2]=b"\0\0"
    for p in range(2,isqrt(n)+1):
        if f[p]:
            f[p*p::p]=b"\0"*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if f[p]]
for H in (27,81,243,729):
    for slice0 in (71,179):
        A,B=(2*H,2*H) if slice0==71 else (4*H,8*H)
        s=H*H+(5**8 if slice0==71 else 1)
        r4=(1,0,H%4,1) if slice0==71 else (1,0,2,0)
        r27=(1,0,0,0) if slice0==71 else (1,2,-8,4)
        l,j,x,y=[next(u for u in range(108) if (u-a)%4==(u-b)%27==0) for a,b in zip(r4,r27)]
        assert (l*x+j*y-A//2)%108==0
        a=l*l+j*j+x*x+y*y
        assert (s+a*a+B*B)%216==slice0 and gcd(a,B)==1
        assert (a-A)%4==(a+A)%4==1 and (a-A)%3 and (a+A)%3

p0=primes(250000)
def kappa(n):
    for p in p0:
        if p*p>n: break
        while n%p==0:
            if p%4==3: return False
            n//=p
    return n%4!=3

for r,j,y0,want in ((71,108,81,16),(179,56,4,20)):
    H=27
    A,B=(2*H,2*H) if r==71 else (4*H,8*H)
    s=H*H+(5**8 if r==71 else 1)
    good=[]
    for k in range(20):
        y=y0+108*k
        x=A//2-j*y
        a=x*x+y*y+1+j*j
        if kappa(a-A) and kappa(a+A):
            good.append(a)
            assert (s+a*a+B*B)%216==r
    assert len(set(good))==want
    for M in (1512,216*11):
        neg=[a+(-2*a)%M for a in good]
        assert len(set(neg))==want
        assert all(gcd(v,B)==1 and gcd(v-A,v+A)==1 and
                   (v-A)%4==(v+A)%4==3 and (a*a-v*v)%M==0
                   for a,v in zip(good,neg))
print("direction CRT and genuine positive/negative finite controls 16,20")

# Generate each sqrt continued fraction by algebraic inversion of a
# complete quotient; obtain its norm without the published Q recurrence.
C=(3**540+5**270+7986363-3**113-5**200)//(441*39929)
def convergents(D):
    root=isqrt(D)
    A,B=0,1
    p0,p1,q0,q1=0,1,1,0
    for i in range(1024):
        a=(root+A)//B
        p0,p1,q0,q1=p1,a*p1+p0,q1,a*q1+q0
        v=p1*p1-D*q1*q1
        yield i,p1,q1,v
        A=a*B-A
        B=(D-A*A)//B

# Use disjoint odd primes in the independent prefilter. A true match
# has a square product, checked by isqrt of Q*R directly.
aux=(41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107)
def sig(n):
    out=[]
    for p in aux:
        x,k=n,0
        while x%p==0:
            k^=1
            x//=p
        out.append(2*k+(pow(x%p,(p-1)//2,p)!=1))
    return tuple(out)

buckets=defaultdict(list)
matches=Counter()
vertices=Counter()
hits=0
for M in (1,441,39929,441*39929):
    for i,p,q,v in convergents(M*C):
        Q=abs(v)
        assert gcd(Q,C)==1 and isqrt(Q)**2!=Q
        tag=sig(Q)
        for H,j,x,y,w in buckets[tag]:
            N=Q*abs(w)
            if isqrt(N)**2!=N: continue
            assert M==441*H and p*y==21*x*q and v*w>0
            g=gcd(Q,abs(w))
            X=p*isqrt(abs(w)//g)
            Y=x*isqrt(Q//g)
            assert {gcd(X-Y,C),gcd(X+Y,C)}=={1,C}
            matches[H,M]+=1
            vertices[H,j]+=1
            vertices[M,i]+=1
            hits+=1
        buckets[tag].append((M,i,p,q,v))
assert hits==511 and matches=={(1,441):265,(39929,441*39929):246}
assert len(vertices)==1022 and max(vertices.values())==1

print("511 unordered scaling pairs use 1022 distinct row addresses; independent square-product check")


# Rebuild both 832-bit fixtures independently of the published matcher.
a=3*2**414+666
M=39929
w=isqrt(M*a*a)+1
while (w-2*a)%25 or (w+2*a)%1597:
    w+=1
d,rem=divmod(w*w-M*a*a,M-4)
C=a*a+d
assert rem==0 and C.bit_length()==832 and gcd(C,d)==1
assert (isqrt(C),isqrt(M*C))==(a,w)
assert (C-a*a,M*C-w*w)==(d,4*d)
p,q=gcd(w-2*a,C),gcd(w+2*a,C)
assert sorted((p.bit_length(),q.bit_length()))==[413,419] and p*q==C and gcd(p,q)==1

lo=3*2**414
a=lo+((-pow(42,-1,445)-lo)%445)
a+=445*(a%2)
d,r=divmod(42*a+1,445)
C=a*a+d
b=21*a+1
assert r==0 and C.bit_length()==832 and gcd(C,d)==1
assert C-a*a==d and b*b-441*C==4*d and isqrt(441*C)==b-1
h=b*pow(2*a,-1,C)%C
assert (h*h+1)%C==0
# Integer Euclidean descent from an independently oriented modular root.
u,v=C,min(h,C-h)
while v*v>C:
    u,v=v,u%v
w=isqrt(C-v*v)
assert v*v+w*w==C and gcd(v,w)==1
print("independent 413/419 factor and 832-bit Cornacchia positive controls")

