# python3 -I -B -S code/local_layers.py
"""A single dual functional and repeated non-binomial covers of its leading layer."""
from math import comb
from collections import Counter
from itertools import product
from random import Random
C=Counter();R=Random(760)
def vp(x,p):
    a=0
    while a<12 and x%p==0:a+=1;x//=p
    return a
def sample(T,e,w):
    p=337; n=3*T+1
    # Two shifted lines with independent depths, each column vanishes to its depth.
    data=[]
    for j,r in enumerate((e,w)):
        for a in range(n):
            x=a+2+j*n
            y=x+1+3*j+p**r*R.randrange(1,p)
            data.append((x,y,j,r,(-1)**a*comb(n-1,a)*p**(e-r)))
    extr=[(x,x+t) for x,t in product(range(211,219),range(1,10))]
    b=[z[-1] for z in data];d=3*T-1
    times=[0]*len(extr)
    while True:
        m=e-min(vp(a,p) for a in b)
        if m<=0:break
        Mod=p**e
        for i in range(d+1):
            for j in range(d-i+1):
                assert not sum(a*pow(z[0],i,Mod)*pow(z[1],j,Mod) for a,z in zip(b,data))%Mod
                C["integral"]+=1
        ids={j for a,(x,y,j,r,_) in zip(b,data) if vp(a,p)==e-m}
        if len(ids)>1:C["two"]+=1
        for j in sorted(ids):
            f=lambda P:P[1]-P[0]-1-3*j
            L=data+extr
            bad={(-f(z)//p)%p for z in L if f(z)%p==0}
            t=next(s for s in range(p) if s not in bad)
            def lift(z):
                q=f(z)+p*t
                assert vp(q,p)==int(f(z)%p==0)
                return q
            b=[a*lift(z) for z,a in zip(data,b)];d-=1
            for k,z in enumerate(extr):
                times[k]+=vp(lift(z),p)
            C["steps"]+=1
        assert e-min(vp(a,p) for a in b)<m
    assert d>=0
    for k,(x,y) in enumerate(extr):
        assert times[k]=={1:e,4:w}.get(y-x,0)
        C["external"]+=1
    for j,z in enumerate(data):assert vp(b[j],p)==e
    C["rows"]+=len(data)
for T in (4,6,9):
    for e in (1,2,4):
        for w in range(1,e+1):
            sample(T,e,w)
print(dict(C))
