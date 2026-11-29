from itertools import product
from math import isqrt, prod

H, M = 634, 1016064
B = M-1

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def powers(b):
    a=[1]
    while a[-1]*b<H:
        a.append(a[-1]*b)
    return a

labels=[x+y for x,y in product(powers(3),powers(5)) if x+y<H]
S=sorted(set(labels))
assert len(labels)==26 and len(S)==25 and labels.count(28)==2
FULL=(1<<len(S))-1

def bits(labels):
    return sum(1<<S.index(h) for h in labels)

def legal(r,p,e):
    r%=p**e
    if not r:
        return True
    v=0
    while r%p==0:
        r//=p
        v+=1
    return (e-v==1 or r%4==1) if p==2 else v%2==0

def row(p,q,a):
    e,n=0,q
    while n%p==0:
        e+=1
        n//=p
    assert prime(p) and (p==2 or p%4==3)
    assert n==1 and e>=2 and 0<=a<q and legal(a-H,p,e)
    return sum(1<<i for i,h in enumerate(S) if not legal(a-h,p,e))

def catalogue(p):
    best={}
    for e in range(2,B.bit_length(),1 if p==2 else 2):
        q=p**e
        if q>B:
            break
        if p==2:
            A={(h+3*(q//4))%q for h in S}
        else:
            m=q//p
            digits={h%m:set() for h in S}
            for h in S+[H]:
                j,r=divmod(h%q,m)
                if r in digits:
                    digits[r].add(j)
            A=set()
            for r,D in digits.items():
                A.update(r+m*j for j in D)
                j=next((j for j in range(p) if j not in D),None)
                if j is not None:
                    A.add(r+m*j)
        for a in sorted(A):
            if legal(a-H,p,e):
                s=row(p,q,a)
                if s:
                    best.setdefault(s,(q,a))
    return [(s,q,a) for s,(q,a) in best.items()
            if all(t==s or t&s!=s or c>q
                   for t,(c,_) in best.items())]

dyads=catalogue(2)+[(0,1,0)]
data=[catalogue(p) for p in range(3,isqrt(B)+1,4) if prime(p)]

def quota(cap,R,weights):
    # Each coordinate is a sum of (integer weight, label mask) layers.
    def score(A):
        return tuple(sum(w*(A&R&C).bit_count() for w,C in layers)
                     for layers in weights)
    N=score(R)
    T={tuple(0 for _ in N):1}
    peak=1
    for options in data:
        costs={}
        for A,q,a in options:
            if q<=cap:
                z=score(A)
                if any(z):
                    costs[z]=min(q,costs.get(z,cap+1))
        U=T.copy()
        for x,m in T.items():
            for y,q in costs.items():
                n=m*q
                if n<=cap:
                    z=tuple(min(t,i+j) for t,i,j in zip(N,x,y))
                    U[z]=min(n,U.get(z,cap+1))
        T=U
        peak=max(peak,len(T))
    return N in T,peak

C=bits((2,82,128,268))
D=bits((8,14,152))
assert not C&D
ternary=(((1,C),),((1,D),),((1,FULL^(C|D)),))
scalar=(((1,FULL),),)
hard=peak=0
for A,q,a in dyads:
    R=FULL^A
    cap=B//q
    if quota(cap,R,scalar)[0]:
        hard+=1
        possible,width=quota(cap,R,ternary)
        assert not possible
        peak=max(peak,width)
assert (len(dyads),hard,peak)==(54,14,123)
print("Ternary",len(dyads),hard,peak)

# Dyadic modulus and residue, odd (prime, modulus, residue) rows, surplus.
bad=[
 (512,386,((3,9,2),(7,49,0)),{14:1,128:-1}),
 (128,2,((3,81,5),(7,49,17)),{14:-1,126:-1,206:1,626:1}),
 (128,2,((3,81,20),(7,49,0)),{2:-1,14:1}),
 (128,2,((3,81,20),(7,49,9)),{126:-1,128:1}),
 (128,2,((3,81,20),(7,49,17)),{2:-1,126:-1,206:1,248:1,626:1}),
 (256,226,((3,9,2),(11,121,16)),{128:-1,368:1}),
 (128,2,((3,81,20),(7,49,46)),{2:-1,32:1,126:-1,368:1}),
 (512,386,((3,9,2),(11,121,43)),{32:1,126:-1,128:-1,626:1}),
]
vectors=[]
for q,a,T,d0 in bad:
    F=row(2,q,a)
    assert (F,q,a) in dyads
    assert len({p for p,z,b in T})==len(T)
    assert all(p!=2 for p,z,b in T)
    assert q*prod(z for p,z,b in T)<=B
    masks=[row(p,z,b) for p,z,b in T]
    d={h:sum((A>>i)&1 for A in masks)-1
       for i,h in enumerate(S) if not ((F>>i)&1)}
    d={h:v for h,v in d.items() if v}
    assert d==d0
    vectors.append(d)

# Coordinates outside the support cannot affect any of the eight tuples.
support=sorted(set().union(*vectors)-{128})
assert len(support)==8
for z in product((0,1),repeat=len(support)):
    x=dict(zip(support,z))
    assert any(0<=sum(x.get(h,0)*v for h,v in d.items())<=sum(d.values())
               for d in vectors)
print("Binary gap",len(vectors),2**len(support))

n,x,y=2776010,540,1576
rows=[(2,256,202),(3,81,59),(7,49,13)]
assert n==H+x*x+y*y and prod(q for p,q,a in rows)==M
mask=0
for p,q,a in rows:
    assert n%q==a
    mask|=row(p,q,a)
assert mask==FULL
print("Witness",H,M,n,x,y)
