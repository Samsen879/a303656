"""Independent native phase, weight, and complete three-lift CRT checks."""
from fractions import Fraction
from itertools import product
from math import gcd,isqrt,prod
from pathlib import Path
from runpy import run_path

ROOT=Path(__file__).resolve().parent


def split_support(n):
    n=abs(n)
    p=2
    while p*p<=n:
        if n%p==0:
            if p%4==3:
                return False
            while n%p==0: n//=p
        p+=1
    return n%4!=3


for c,c2,d,d2 in product((8,16,24),(32,40),(8,224),(80,296)):
    s,t=3**c+5**d,3**c2+5**d2
    assert (s-t)%864==0 and (s-t)%81!=0
    assert all((r-s-1-y*y)%216==0 for r,y in ((71,54),(179,0)))
s,t=6562,3814697324674
H=(t-s)//4
l,j=193,216000
for r,y0,first in ((71,54,1412476744237228727),(179,0,1554500888515656467)):
    C=(H-j*y0)//216
    # Solve for y' first, then translate the lattice origin so x' is in [0,j).
    yp=C*pow(j,-1,l)%l
    xp=(C-j*yp)//l
    k0=-(xp//j)
    values=[]
    for k in range(k0+25,k0+31):
        x,y=216*(xp+j*k),y0+216*(yp-l*k)
        u,v=x+l,y+j
        U,V=x-l,y-j
        a,b=u*u+v*v,U*U+V*V
        n=s+a
        assert a-b==t-s and n%216==r and b>0
        if split_support(gcd(u,v)) and split_support(gcd(U,V)):
            values.append(n)
    assert len(values)==len(set(values))==4 and values[0]==first
print("independent two-line representations and native odd-depth phase table")


for p,val in product((5,7,11,13,17),(1,2,3)):
    h=p**val
    arr=[((216*u+1)%p**2,(216*u+1-h)%p**2) for u in range(p*p)]
    # Corrected joint support: a zero exponent also excludes the prime
    # once it is present in the other coordinate.
    loc={(a,b):sum((x%p==0)==bool(a) and (y%p==0)==bool(b)
                   and (not a or x!=0) and (not b or y!=0) for x,y in arr)
         for a,b in ((1,0),(0,1),(1,1))}
    assert loc=={(1,0):0,(0,1):0,(1,1):p-1-(val==1)}

N=50000
r2=[0]*(N+1)
for a in range(isqrt(N)+1):
    for b in range(isqrt(N-a*a)+1):
        r2[a*a+b*b]+=(2 if a else 1)*(2 if b else 1)
bad=set()
for p in range(3,N+1,4):
    if all(p%d for d in range(2,isqrt(p)+1)):
        bad.update(range(p,N+1,p))
for r,want in ((71,(45,27013120)),(179,(36,18049536))):
    hits=[(r+216*u-82,r+216*u-6562) for u in range(100,220)]
    hits=[(a,b) for a,b in hits if a not in bad and b not in bad]
    assert (len(hits),sum((r2[a]*r2[b]//16)**4 for a,b in hits))==want
print("corrected collision table across 15 cases; native fourth moments")


# Use the fixed shared-panel base from the frozen verifier, with an
# independent sqrt(10) modular implementation and direct W residues.
src=run_path(str(ROOT/"sources/1801/verify.py"))
A,B=src["EA"],src["B"]


def mul(x,y,q):
    a,b=x
    c,d=y
    return (a*c+10*b*d)%q,(a*d+b*c)%q


def pell(e,q):
    z=(1,0)
    base=(39480499,12484830)
    for bit in bin(e)[2:]:
        z=mul(z,z,q)
        if bit=="1":
            z=mul(z,base,q)
    return z


def W(z):
    return 100*z**4+36*z*z+5


P=(9661,115933,4493)
ns=(4831,9661,1123)
roots=[]
for p,n in zip(P,ns):
    x=pell(A,p)
    step=pell(B,p)
    arr=[]
    for i in range(n):
        if W(x[1]*pow(5,-1,p)%p)%p==0:
            arr.append(i)
        x=mul(x,step,p)
    assert pell(2*B*n,p)==(1,0) and pell(2*B,p)!=(1,0)
    roots.append(arr)
assert roots==[[1064,1313,3813,4062],[8349,9545],[531,791]]
H=prod(ns)
M=H*P[1]
idem=[(H//n)*pow(H//n,-1,n) for n in ns]


def read(v,p):
    q=p*p
    return W(pell(A+B*v,q)[1]*pow(5,-1,q)%q)%q


total=0
for address in product(*roots):
    v=sum(a*b for a,b in zip(address,idem))%H
    at=[read(v,p) for p in P]
    plus=[read(v+H,p) for p in P]
    assert all(x%p==y%p==0 for x,y,p in zip(at,plus,P))
    data=[(p,x//p,(y-x)//p%p) for p,x,y in zip(P,at,plus)]
    assert data[0][1]>0 and data[0][2]==0 and data[1][2]!=0
    assert data[2][1:]==(2463,0)
    for p in P:
        assert pell(2*B*H,p*p)[0]%p==1
    p,c,s=data[1]
    total+=sum((c+j*s)%p!=0 for j in range(p))
assert total==1854912 and M==6076394334140869
assert Fraction(total,M)==Fraction(192,628961218729)
assert all(pell(B*M,p*p)==(1,0) for p in P)
for v,out in ((12858596468,(6075,12158,2463)),
              (12858596468+41729*H,(6075,0,2463)),
              (6590114592245148165125737,(6075,12158,2463))):
    assert tuple(read(v,p)//p for p in P)==out
assert read(v,65267)==27111*65267
print("direct-Z exact CRT count",total,"modulo",M,"and matched inert obstruction")

