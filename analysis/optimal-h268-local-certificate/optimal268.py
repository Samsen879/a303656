from itertools import product
from math import isqrt, prod
from fractions import Fraction

H=268
labels={}
for c,d in product(range(6),range(4)):
    h=3**c+5**d
    if h<=H:
        labels.setdefault(h,[]).append((c,d))
S=sorted(set(labels)-{H})
assert len(S)==21 and sum(len(labels[h]) for h in S)==22
assert {h:v for h,v in labels.items() if len(v)>1}=={28:[(1,2),(3,0)]}
assert labels[H]==[(5,2)]
FULL=(1<<len(S))-1

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def legal(r,p,e):
    r%=p**e
    if not r:
        return True
    v=0
    while r%p==0:
        r//=p
        v+=1
    return (e-v==1 or r%4==1) if p==2 else v%2==0

def mask(p,e,a):
    return sum(1<<j for j,h in enumerate(S) if not legal(a-h,p,e))

def witness(n,x,y,rows):
    assert n==H+x*x+y*y and n>H
    assert len({p for p,e,a in rows})==len(rows)
    cover=0
    for p,e,a in rows:
        assert prime(p) and (p==2 or p%4==3)
        assert n%p**e==a and legal(a-H,p,e)
        cover|=mask(p,e,a)
    assert cover==FULL
    return prod(p**e for p,e,a in rows)

old=[(2,4,0),(3,4,20),(7,2,0),(11,2,17)]
new=[(2,6,48),(3,2,2),(7,2,0),(11,2,17)]
OLD=witness(3106208,36,1762,old)
NEW=witness(544880,54,736,new)
assert (OLD,NEW,Fraction(OLD,NEW))==(7683984,3415104,Fraction(9,4))
frozen=[old[i] for i in (0,2,3)]
assert [h for h in S if all(legal(a-h,p,e) for p,e,a in frozen)]==[
    8,32,86,128,134,152,206]
weak=frozen+[(3,2,2)]
assert [h for h in S if all(legal(a-h,p,e) for p,e,a in weak)]==[128]
assert all(legal(a-128,2,5) for a in (0,16))
assert legal(48-H,2,6) and not legal(48-128,2,6)
print("Old, new, saving",OLD,NEW,Fraction(OLD,NEW))

def catalogue(p,cap):
    best={}
    e=2
    while p**e<=cap:
        q=p**e
        if p==2:
            candidates={(h+3*(q//4))%q for h in S}
        else:
            m=q//p
            digits={h%m:set() for h in S}
            for h in S+[H]:
                digit,prefix=divmod(h%q,m)
                if prefix in digits:
                    digits[prefix].add(digit)
            candidates=set()
            for prefix,D in digits.items():
                candidates.update(prefix+m*j for j in D)
                j=next((j for j in range(p) if j not in D),None)
                if j is not None:
                    candidates.add(prefix+m*j)
        for a in candidates:
            if legal(a-H,p,e):
                t=mask(p,e,a)
                if t:
                    best.setdefault(t,q)
        e+=1 if p==2 else 2
    return [(s,q) for s,q in best.items()
            if not any(t!=s and t&s==s and c<=q
                       for t,c in best.items())]

# Literal checks that every useful row is dominated by the catalogue.
for p,e in ((2,7),(3,4),(7,2),(11,2)):
    A=catalogue(p,p**e)
    for a in range(p**e):
        if legal(a-H,p,e):
            t=mask(p,e,a)
            assert not t or any(t&s==t for s,q in A)

def cutoff(cap):
    T={0:1}
    P=[2]+[p for p in range(3,isqrt(cap)+1,4) if prime(p)]
    for p in P:
        A=catalogue(p,cap)
        U=T.copy()
        if A:
            bound=cap//min(q for s,q in A)
            for s,m in T.items():
                if m>bound:
                    continue
                for t,q in A:
                    n=m*q
                    if n<=cap and n<U.get(s|t,cap+1):
                        U[s|t]=n
        T=U
    return P,T

P,T=cutoff(NEW-1)
assert (len(P),P[-1],len(T))==(147,1847,12546)
assert FULL not in T
near=sorted((next(h for j,h in enumerate(S) if not(s>>j&1)),m)
            for s,m in T.items() if s.bit_count()==20)
assert near==[(6,28224),(126,69696),(128,853776)]
print("Strict cutoff",len(P),P[-1],len(T),near)

factors={
    4:[(2,2),(776551,1)],
    152:[(2,3),(3,1),(129419,1)],
    6:[(2,1),(11,1),(271,1),(521,1)],
    128:[(2,5),(3,3),(5,1),(719,1)],
    126:[(2,1),(7,1),(19,1),(11677,1)],
}
forced={}
n0=3106208
for h,f in factors.items():
    assert h in S and all(prime(p) for p,v in f)
    assert prod(p**v for p,v in f)==n0-h
    options=[]
    for p,v in f:
        d=v+2 if p==2 else v+1
        if p==2 or p%4==3:
            if p**d<=OLD and not legal(n0-h,p,d):
                options.append((p,d))
    forced[h]=options
assert forced=={4:[(2,4)],152:[(3,2)],6:[(11,2),(271,2)],
                128:[(3,4),(719,2)],126:[(7,2),(19,2)]}
assert 16*9*271**2>OLD
assert 16*9*121*719**2>OLD
assert 16*81*121*19**2>OLD
assert 16*81*121*49==OLD
print("Fixed old target",n0,"minimum modulus",OLD)
