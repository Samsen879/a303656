"""Direct winner scans, residue constants and representation counts."""
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, lcm, prod

P=(7,19,31,11,71)
M=216*prod(P)
assert M==695533608

def order(a,m):
    b=1
    for j in range(1,m):
        b=b*a%m
        if b==1: return j
    raise AssertionError((a,m))

assert [order(9,p) for p in P]==[3,9,15,5,35]
assert [order(pow(5,18,p),p) for p in P]==[1,1,1,5,5]
assert 1575-(525+175+105+315+315)==140
for e in (1,3):
    j=8*3**e*prod(P)
    g=(j//4)*prod(Fraction(p-1,p) for p in (3,*P))
    R=16*4*3**(e-1)*prod(p+1 for p in P)
    kap=Fraction(R,4*j)
    euler=prod(Fraction(p*p,p*p-1) for p in (2,3,*P))
    assert 6*g*kap*kap*euler/j==kap==Fraction(2949120,3220063)
for m in (8,3,27,7,19,31,11,71,43,127,271):
    hist=[0]*m
    for x,y in product(range(m),repeat=2):
        hist[(x*x+y*y)%m]+=1
    for u in range(m):
        if gcd(u,m)==1:
            want=(16 if u%4==1 else 0) if m==8 else (
                4*m//3 if m in (3,27) else m+1)
            assert hist[u]==want
print("Gaussian diagonal",kap,"and exact prime-power norm rows")

def eligible(s,c,d):
    h=s-pow(3,c,8)-pow(5,d,8)
    x=s-pow(5,d,27)
    return h%4==1 and (x%3!=0 or x%27 in (9,18))

def live(c,d,u,v,addresses,primes=P):
    return all((pow(3,c+2*u,p)+pow(5,d+18*v,p)-a)%p
               for p,a in zip(primes,addresses))

def winner(slice_number):
    eligible_phases=[(c,d) for c,d in product(range(2),range(18))
                     if eligible(slice_number,c,d)]
    scores=[sum(live(c,d,u,v,(3,)*5) for u,v in product(range(315),range(5)))
            for c,d in eligible_phases]
    i=max(range(len(scores)),key=scores.__getitem__)
    return eligible_phases[i],scores[i]

def factor(n):
    b=2
    f=1
    while b*b<=n:
        n,r=div_or_original(n,b)
        if b%4==3 and r%2: return 0
        if b%4==1: f*=r+1
        b=3 if b==2 else b+2
    if n%4==3: return 0
    return 2*f if n%4==1 and n>1 else f

def div_or_original(n,p):
    e=0
    while n%p==0:
        n//=p
        e+=1
    return n,e

def coordinate_count(n):
    # Each nonzero-positive ordered pair gives four representations;
    # axes, counted at both ends, give half a unit each.
    twice=0
    native=[]
    for x in range(isqrt(n)+1):
        y=isqrt(n-x*x)
        if y*y==n-x*x:
            twice+=2 if x and y else 1
            if x<=y: native.append((x,y))
    assert twice%2==0
    return twice//2,native

samples=((11,1262264699,(0,5),[12,4,4,2]),
         (71,991779407,(0,8),[4,0,0,0]),
         (179,1339546211,(0,8),[2,4,0,8]))
extra=(43,127,271)
for sn,n,phase,wanted in samples:
    assert M<n<=2*M and n%216==sn and all(n%p==3 for p in P)
    assert winner(sn)==(phase,1341)
    weights=[]
    labels=[]
    for c,d in product(range(1,32),repeat=2):
        a,b=3**c,5**d
        if a*a<M or 4*max(a,b)>M or (c%2,d%18)!=phase: continue
        r=n-a-b
        if not all(r%p for p in P): continue
        f=factor(r)
        g,coords=coordinate_count(r)
        assert f==g
        assert r%4==1 and div_or_original(r,3)[1]==(2 if sn==11 else 0)
        weights.append(f)
        labels.append((c,d))
        if sn==71 and (c,d)==(10,8):
            assert r==991329733 and (1313,31458) in coords
        if sn==71 and (c,d)==(12,8):
            assert r==990857341 and div_or_original(r,13291)[1]==1
            assert all(r%p for p in extra)
    assert weights==wanted
    # A single live pair in the expanded joint period certifies nonempty live support.
    uc=lcm(*(order(9,p) for p in (*P,*extra)))
    vd=lcm(*(order(pow(5,18,p),p) for p in (*P,*extra)))
    c,d=phase
    addresses=tuple(n%p for p in (*P,*extra))
    found=next((u,v) for u,v in product(range(min(uc,315)),range(min(vd,5)))
               if live(c,d,u,v,addresses,(*P,*extra)))
    print(sn,n,phase,labels,weights,sum(weights),sum(w*w for w in weights),"refinement",found)
