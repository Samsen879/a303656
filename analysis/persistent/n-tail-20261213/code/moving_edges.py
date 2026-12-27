# python3 -I -B -S code/moving_edges.py
"""Edges of the convex hull of terms surviving a p-adic threshold."""
from collections import Counter
from random import Random
from math import gcd
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
C=Counter();R=Random(761)
def hull(A):
    if len(A)<=1:return list(A)
    def part(B):
        P=[]
        for a in B:
            while len(P)>=2:
                x,y=P[-2];u,v=P[-1]
                if (u-x)*(a[1]-y)>(v-y)*(a[0]-x):break
                P.pop()
            P.append(a)
        return P[:-1]
    return part(sorted(A))+part(sorted(A,reverse=True))
def edges(V):
    if len(V)<=1:return []
    return list(zip(V,V[1:]+V[:1]))
def distance(u,v):return abs(u[0]-v[0])+abs(u[1]-v[1])
def check(heights):
    V=hull(heights);E=edges(V);cost=0
    for t in range(1,max(heights.values())+2):
        on={v for v,z in heights.items() if z<t}
        P=hull(on);F=edges(P)
        good=[(u,v) for u,v in E if u in on and v in on]
        assert all(e in F for e in good)
        add=sum(distance(*e) for e in F if e not in good)
        bound=sum(distance(*e) for e in E if e not in good)
        assert add<=bound
        cost+=add
        C['hulls']+=1;C['growth']+=bool(add);C["line"]+=len(P)==2
    assert cost<=sum(distance(u,v)*max(heights[u],heights[v]) for u,v in E)
    C["polygons"]+=1
def run():
    for _ in range(500):
        H={(R.randrange(13),R.randrange(10)):R.randrange(0,8) for _ in range(R.randrange(3,40))}
        H[R.choice(list(H))]=0
        check(H)
    for z in product(range(3),repeat=6):
        if min(z)==0:check(dict(zip([(0,0),(0,4),(4,0),(1,1),(2,0),(2,2)],z)))
    # Vary v·order cutoff; after discount every surviving direction fits.
    for p in fk.primes_upto(350):
        if p<=5 or p%4!=3:continue
        A=(9,25)
        V={}
        for u,v in product(range(-5,6),repeat=2):
            if gcd(u,v)!=1:continue
            z=pow(9,u,p)*pow(25,v,p)%p
            f=next(j for j in range(1,p) if pow(z,j,p)==1)
            V[u,v]=f
        for L in (1,2,4,5):
            if min(max(map(abs,k))*v for k,v in V.items())<L:continue
            for _ in range(6):
                W=hull({(R.randrange(6),R.randrange(6)) for _ in range(20)})
                total=0
                for (x,y),(i,j) in edges(W):
                    g=gcd(x-i,y-j);u,v=(x-i)//g,(y-j)//g
                    total+=g*((p-1)//V[u,v])
                assert total*L<=(p-1)*sum(distance(*e) for e in edges(W))
                C["directions"]+=1
run();print(dict(C))
