# python3 -I -B -S code/free_values.py
"""p-integral jet kernels, their projected local ideals, and grouped ranks."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from puncture import vp,jet,elim
from fractions import Fraction as Q
from collections import Counter
from math import comb,log
from random import Random
R=Random(778);C=Counter()
def row(w,i):
    return jet(w,i,0,0)
def rows(T,i):
    return [jet(z,i,*a) for z,ders in T for a in ders]
def betas(T,G,p,e,i):
    # Block-eliminate a p-saturated row basis first, keep transformed bottom rows.
    U=[row(w,i) for w in G]
    E=rows(T,i)
    for j,v in enumerate(E):
        m=min(vp(x,p) for x in v)
        E[j]=[x*Q(p)**(-m) for x in v]
    assert elim(E,p,U) is not None
    return [min([e]+[vp(x,p) for x in w]) for w in U],elim(U,p,cap=e)
def contact(w,z,p,e):
    a,b=w[:2];x,y,t=z
    return min(e,vp(x-a*t,p),vp(y-b*t,p))
def check(T,G,p,e,b):
    assert elim([row(w,b) for w in G],p)==0
    r=sum(len(d) for z,d in T)
    a,_=betas(T,G,p,e,r)
    for w,s in zip(G,a):
        first=max(contact(w,z,p,e) for z,d in T)
        last=min(e,sum(len(d)*contact(w,z,p,e) for z,d in T))
        assert first<=s<=last
        C["thick"]+=s>first; C["strict"]+=s<last
        C["free"]+=s==0; C["partial"]+=0<s<e
        C["contacts"]+=1
    for i in [r+b,r+b+1]:
        c,t=betas(T,G,p,e,i)
        assert c==a and t==sum(c)
        C["local"]+=1
    C["tables"]+=1
D=[[(0,0)],[(0,0),(1,0)],[(0,0),(1,0),(0,1)],[(0,0),(1,0),(2,0)]]
for p in (3,5,7,11,13):
    G=[(1,1,1),(2,1,1),(1,2,1),(2,2,1)]
    for e in [1,2,4]:
        for j in range(12):
            T=[((1+p,1,1),D[j%4]),((1+p*p,1+(j%3)*p**3,1),D[(j//3)%2])]
            if j%3==0:T.append(((2,1,1),D[1]))
            if j%3==1:T.append(((1,0,0),D[0]))
            if j%3==2:T.append(((1,1,p),D[0]))
            check(T,G,p,e,2)
for p in (7,11,19,31,43):
    d=next(k for k in range(1,p) if pow(9,k,p)==pow(25,k,p)==1)
    G=[(pow(9,j,p),pow(25,j,p),1) for j in range(d)]
    b=next(i for i in range(d+1) if elim([row(w,i) for w in G],p)==0)
    for l in range(1,4):
        T=[((9,25,1),D[l]),((1+p,1,1),D[0])]
        check(T,G,p,1,b)
        C["group"]+=d
# Check the width of blocks needed to force a plateau and the absorption margins.
for k in (10**8,10**9,10**10,10**12):
    assert 6*(33*log(2)+20*log(k)+.01*k)<.061*k
    assert 12*log(10)+8*log(k)<.001*k
    assert .061*k+6*log(k)<.99*k
    assert (.061+.71)*k+log(18)<.99*k
    assert 2*(log(3)+log(k)) + .88*k<.89*k
    C["exponents"]+=5
for i in range(1000):
    m=R.randrange(1,50)
    walk=sorted([R.randrange(0,m+1) for _ in range(m+2)],reverse=True)
    assert any(a==b for a,b in zip(walk,walk[1:]))
    C["plateaux"]+=1
print(dict(C))
