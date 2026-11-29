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

def ledger(cap,R,weights):
    def score(A):
        return tuple(sum(w*(A&R&C).bit_count() for w,C in layers)
                     for layers in weights)
    target=score(R)
    T={tuple(0 for _ in target):1}
    peak,attempts,admitted=1,0,0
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
                attempts+=1
                n=m*q
                if n<=cap:
                    admitted+=1
                    z=tuple(min(t,i+j) for t,i,j in zip(target,x,y))
                    U[z]=min(n,U.get(z,cap+1))
        T=U
        peak=max(peak,len(T))
    return target,T,peak,attempts,admitted

UNIT=(2,4,10,26,32,34,82,86,106,128,152,248,626)
DOUBLE=(6,126)
weights=(((1,bits(UNIT)),(2,bits(DOUBLE))),)
assert len(UNIT)+2*len(DOUBLE)==17
scalar=(((1,FULL),),)
C=bits((2,82,128,268))
D=bits((8,14,152))
ternary=(((1,C),),((1,D),),((1,FULL^(C|D)),))

new,old=[0,0,0],[0,0,0]
margins=[]
hard=0
for A,q,a in dyads:
    R=FULL^A
    cap=B//q
    z,T,p,k,l=ledger(cap,R,weights)
    assert z not in T
    margins.append(max(t[0] for t in T)-z[0])
    new=[max(new[0],p),new[1]+k,new[2]+l]
    z,T,p,k,l=ledger(cap,R,scalar)
    old=[max(old[0],p),old[1]+k,old[2]+l]
    if z in T:
        hard+=1
        z,T,p,k,l=ledger(cap,R,ternary)
        assert z not in T
        old=[max(old[0],p),old[1]+k,old[2]+l]

assert (len(dyads),len(data),hard)==(54,87,14)
assert new==[14,15656,4381] and old==[123,63046,9293]
hist=sorted((v,margins.count(v)) for v in set(margins))
assert hist==[(-4,1),(-3,4),(-2,27),(-1,22)]
print("Ledger stats",len(dyads),len(data),hard,new,old)
print("Margins",hist)

def surplus(q,a,T):
    A=row(2,q,a)
    assert (A,q,a) in dyads
    assert len({p for p,z,b in T})==len(T)
    assert all(p!=2 for p,z,b in T)
    assert q*prod(z for p,z,b in T)<=B
    masks=[row(p,z,b) for p,z,b in T]
    return {h:sum((V>>i)&1 for V in masks)-1 for i,h in enumerate(S)
            if not ((A>>i)&1)}

d=surplus(64,26,((3,81,20),(7,49,12)))
assert {h:z for h,z in d.items() if z}=={6:-1,10:-1,26:1,152:1}
ww={h:1 for h in UNIT}|{h:2 for h in DOUBLE}
assert sum(ww.get(h,0)*z for h,z in d.items())==-1
print("Repair",64*81*49,"reducing w6 gives equality")

# Multiplier, dyadic modulus and residue, odd (prime, modulus, residue).
dual=[
    (15,512,386,((3,9,2),(7,49,0))),
    (1,128,2,((3,81,5),(7,49,17))),
    (11,128,2,((3,81,20),(7,49,9))),
    (4,16,14,((3,9,3),(7,49,0),(11,121,16))),
    (4,16,12,((3,9,4),(7,49,17),(11,121,15))),
    (1,64,26,((3,81,20),(7,49,12))),
    (1,128,94,((3,81,31),(7,49,46))),
    (1,128,74,((3,81,32),(7,49,9))),
    (2,64,26,((3,81,20),(7,49,17))),
    (3,64,26,((3,81,20),(11,121,17))),
    (9,128,2,((3,81,5),(7,49,0))),
    (7,128,2,((3,81,59),(7,49,0))),
    (3,128,2,((3,81,32),(7,49,0))),
    (3,64,34,((3,81,59),(11,121,16))),
    (1,16,4,((3,9,4),(7,49,12),(11,121,43))),
]
z={h:0 for h in S}
for k,q,a,rows in dual:
    assert k>0
    for h,v in surplus(q,a,rows).items():
        z[h]-=k*v
assert sum(k for k,q,a,rows in dual)==66
assert max(z.values())==4
print("Weight lower-bound certificate",len(dual),66,4)

n,x,y=2776010,540,1576
rows=[(2,256,202),(3,81,59),(7,49,13)]
assert n==H+x*x+y*y and prod(q for p,q,a in rows)==M
mask=0
for p,q,a in rows:
    assert n%q==a
    mask|=row(p,q,a)
assert mask==FULL
print("Witness",H,M,n,x,y)
