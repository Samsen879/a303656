# python3 -I -B -S code/curve_batches.py
"""Newton edges and heavy labels, Pluecker coordinates, full-row batches."""
from collections import Counter,defaultdict
from itertools import product
from random import Random
from math import gcd,lcm,isqrt
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac
from hankel_box import det
C=Counter();R=Random(754)
def vp(z,p,N=8):
    i=0
    while i<N and z%p==0:i+=1;z//=p
    return i
def hull(A):
    def turn(a,b,c):
        return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    def part(B):
        P=[]
        for a in B:
            while len(P)>1 and turn(P[-2],P[-1],a)<=0:P.pop()
            P.append(a)
        return P[:-1]
    return part(sorted(A))+part(sorted(A,reverse=True))
def edges(F):
    V=hull(F)
    q=Counter()
    for (x,y),(a,b) in zip(V,V[1:]+V[:1]):
        i,j=x-a,y-b;l=gcd(i,j)
        if (i,j)<(0,0):i,j=-i,-j
        q[i//l,j//l]+=l
    r=max(i+j for i,j in F)
    assert sum(a*max(map(abs,v)) for v,a in q.items())<=4*r
    assert len(V)**3<=13**3*r*r
    return V,q
def mon(b):return [(t,k-t) for k in range(b+1) for t in range(k+1)]
def wedge():
    for b in range(1,6):
        L=mon(b)
        for _ in range(14):
            F={k:R.randrange(-9,10) for k in L if R.randrange(3)}
            F={k:v for k,v in F.items() if v};F[0,b]=R.randrange(1,5);F[1,0]=3
            V,E=edges(F)
            for v in V:
                A=[[F.get((i+v[0]-a,j+v[1]-c),0) for a,c in L] for i,j in L]
                assert abs(det(A))==abs(F[v])**len(L)
                C["vertex"]+=1
def character(X,v,M):
    return pow(X[0],v[0],M)*pow(X[1],v[1],M)%M
def multiply(F,G):
    H=Counter()
    for (i,j),a in F.items():
        for (u,v),c in G.items():H[i+u,j+v]+=a*c
    return {k:v for k,v in H.items() if v}
def contacts():
    for p in fk.primes_upto(2000):
        if p<=5 or p%4!=3:continue
        d=lcm(*fk.periods(p))
        if any(q>5 for q in fac(d)):continue
        M=p**4
        th=[tuple(pow(x,j*p**3,M) for x in (9,25)) for j in range(d)]
        assert all(pow(a,d,M)==1 for x in th for a in x)
        for v in [(1,0),(0,1),(1,1),(1,-1),(2,-1),(1,-2),(3,-1)]:
            r=max(map(abs,v));g=defaultdict(list)
            for i,x in enumerate(th):g[character(x,v,M)].append(i)
            l=len(g)
            assert all(len(idx)==d//l for idx in g.values())
            for j in range(3):
                F={(0,0):1}
                for z in R.sample(sorted(g),min(l,1+j)):
                    F=multiply(F,{tuple(max(k,0) for k in v):1,tuple(max(-k,0) for k in v):-z})
                b=max(sum(t) for t in F)
                # Same residue component, various depths of the other vertices.
                for t in [None,1,2,3]:
                    H=Counter(F)
                    if t:H[0,b]+=p**t
                    H={k:w for k,w in H.items() if w}
                    V,E=edges(H)
                    depth=[vp(sum(c*character(x,w,M) for w,c in H.items()),p,4) for x in th]
                    limit=max(vp(H[w],p,4) for w in V)
                    for tau in range(1,5):
                        matched={i for i,a in enumerate(depth) if a>=tau}
                        heavy=[z for z,idx in g.items() if len(matched.intersection(idx))>2*b*r]
                        if tau>limit:
                            assert len(heavy)<=E[v]
                            C["heavy"]+=len(heavy)
                            C["depth"]+=1
                        elif heavy and not E[v]:C["vertex_needed"]+=1
                    C["components"]+=1
def batches():
    # Rows on the curve (z,z^b), use exponents i+b*j=0,...,b*M-1.
    for p in (7,11,19,31):
        d=lcm(*fk.periods(p))
        for b in range(1,5):
            for M in (4,6,9):
                for t in (1,2):
                    rows=[pow(9,(i%d)*p**(t-1),p**t)+p**t*(i+2) for i in range(b*M)]
                    assert len(set(rows))==b*M
                    L=[(i%b,i//b) for i in range(len(rows))]
                    H=[[z**u*(z**b)**v for u,v in L] for z in rows]
                    z=det(H)
                    assert z
                    actual=len(set(y%p**t for y in rows))
                    assert actual<=d and vp(z,p,t*len(H))>=t*(len(H)-actual)
                    C["rank"]+=1;C["gain"]+=actual<len(H)
def vanish_vertex():
    # A model curve whose horizontal edge appears only after reduction.
    for p in (43,67,79,163):
        H={(1,1):-1,(2,1):1,(0,0):p,(4,1):p,(0,5):p}
        V,E=edges(H)
        assert not E[1,0] and min(vp(H[k],p) for k in V)==1
        ys={pow(a,2,p) for a in range(1,p)}
        assert len(ys)>10
        assert all(sum(c*character((1,y),w,p) for w,c in H.items())%p==0 for y in ys)
        C["vertex_needed"]+=1
wedge();contacts();batches();vanish_vertex()
print(dict(C))
