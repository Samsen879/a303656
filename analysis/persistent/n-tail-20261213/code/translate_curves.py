# python3 -I -B -S code/translate_curves.py
"""Incidence, degree sum, local labels and exponent checks for translation-stable rows."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import isqrt,lcm,prod
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac
C=Counter(); rng=Random(775)
def shift(P,u):
    return P[0]*9**u,P[1]*25**u
def enlarged(T,u):
    return {shift(z,j) for j in range(u) for z in T}
def translated(B,u):
    return [{shift(z,j) for z in B} for j in range(u)]
def check(S,u,b=1):
    T=enlarged(S,u);N=len(T);U=enlarged(T,u)
    assert U==enlarged(S,2*u-1) and len(U)<=2*N
    # The original curve y=x^b+1 is irreducible, and so are its translates.
    R={z for z in T if z[1]==z[0]**b+1}
    m=len(R);Y=translated(R,u);k=Counter(z for B in Y for z in B)
    overlap=sum(len(v&w) for v,w in combinations(Y,2))
    assert all(len(v&w)<=b*b for v,w in combinations(Y,2))
    s=sum(a*a for a in k.values())
    assert (u*m)**2<=len(U)*s
    assert s==u*m+2*overlap<=u*m+(u*b)**2
    if m>=4*b*isqrt(N)+4*b:
        assert u*m<=4*N
        C["rich"]+=1
    C["boxes"]+=1; C["overlap"]+=overlap
    C["expand"]+=len(U)>N
for b in (1,2,3,5):
    for u in (1,2,3,5,7,11,17):
        for r in (1,5,20,100,401):
            S={(j,j**b+1) for j in range(1,r+1)}
            # Add chain overlaps, gaps and one real curve intersection.
            if b==1:
                x=Fraction(-24,16)
                S.add((x,x+1))
            for j in range(10):
                z=rng.choice(tuple(sorted(S)))
                S.add(shift(z,rng.randrange(3*u)))
            check(S,u,b)
for p in fk.primes_upto(3000):
    if p<=5 or p%4!=3:continue
    d=lcm(*fk.periods(p))
    if max(fac(d),default=1)>5:continue
    G={(pow(9,j,p),pow(25,j,p)) for j in range(d)}
    for u in range(2,7):
        S={(x**v,y**v) for x,y in sorted(G)[:20] for v in (3,5,7)}
        T=enlarged(S,u)
        assert len(enlarged(T,u))<=2*len(T)
        assert all((z[0]%p,z[1]%p) in G for z in T)
        C["local"]+=len(T); C["cycles"]+=1
for _ in range(2000):
    D=rng.randrange(10**6,10**18)
    H=rng.randrange(1,isqrt(D)); U=rng.randrange(H,40*H+1)
    h=rng.randrange(1,10**6)
    N=rng.randrange(8*D,100*D)
    M=1+isqrt(256**2*N**2//D)
    V=N//M
    bmax=4*N//(H*M)
    Dg=[rng.randrange(1,max(2,min(bmax,V)+1)) for j in range(30)]
    Dg=[b for i,b in enumerate(Dg) if sum(Dg[:i+1])<=V and b<=bmax]
    assert sum(Dg)*M<=N and all(b*H*M<=4*N for b in Dg)
    assert 128*(5*h*U)*sum(b*b for b in Dg)<=2*h*D
    C['degree']+=1
    C['nonempty']+=len(Dg)>0
for X in range(1,1001):
    for j in range(1,X.bit_length()+1):
        h=1<<(j-1); n=X//h
        assert n**4*h**2<=X**4
        assert (n**4*h**3)**25<=X**100
        assert (n**3*h*X)**5<=X**20
        C["heights"]+=1
assert 512*4*5*32<=2**19 and 128*5*40*4<=2*256**2
print(dict(C))
