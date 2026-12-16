#!/usr/bin/env python3
"""Here: python3 -I -B -S code/formal_steps.py"""
from collections import Counter,defaultdict
from itertools import combinations,product
from math import gcd,comb,isqrt
from random import Random
rng=Random(7843219)
cnt=Counter()
def plus(v,w):return tuple(x+y for x,y in zip(v,w))
def minus(v,w):return tuple(x-y for x,y in zip(v,w))
def dot(v,w):return sum(x*y for x,y in zip(v,w))
def scale(a,v):return tuple(a*x for x in v)
def det(x,y):return x[0]*y[1]-x[1]*y[0]
def sq(a):return dot(a,a)
def image(c,H):return tuple(dot(c,z) for z in zip(*H))
def ray(a):
    u,v=a;g=gcd(u,v)
    return (u//g,v//g) if u>0 or (u==0 and v>0) else (-u//g,-v//g)
def frame(x,y):
    while True:
        if sq(x)>sq(y):x,y=y,x
        m=(2*dot(x,y)+sq(x))//(2*sq(x))
        if not m:return sq(x)
        y=minus(y,scale(m,x))
def verify(keys,t,E,w):
    n=len(t)
    V={k:image(k,E) for k in keys}
    Y={k:image(v,w) for k,v in V.items()}
    h=[max(a)-min(a) for a in zip(*V.values())];A=list(zip(*E))
    W=sum(x*(abs(y)+abs(z)) for x,(y,z) in zip(h,w))
    assert len(set(V.values()))==len(keys)
    D=[];ls=[];choices=[]
    for i,m in enumerate(t):
        S=defaultdict(list)
        for k in keys:S[k[:2*i]+k[2*i+2:]].append(k)
        U=set()
        for group in S.values():
            assert len(group)>=m+1
            for x,y in combinations(group,2):
                u=minus(Y[x],Y[y])
                assert u!=(0,0)
                U.add(u);U.add(scale(-1,u))
        D.append(U)
        r=frame(image(E[2*i],w),image(E[2*i+1],w))
        ls.append(r)
        assert min(map(sq,U))>=r
        for j,l in enumerate(sorted(map(sq,U)),1):assert j*r<=9*l
        L=[]
        for e,f in combinations(range(len(w)),2):
            if det(A[e][2*i:2*i+2],A[f][2*i:2*i+2]):
                L.append((e,f))
                assert len(U)<=(1+2*h[e])*(1+2*h[f])-1
        choices.append(L)
    def pivot(j,free):
        if j==n:return []
        for a,b in choices[j]:
            if a in free and b in free:
                rest=pivot(j+1,free-{a,b})
                if rest is not None:return [(a,b)]+rest
    pairs=pivot(0,set(range(len(w))))
    assert pairs is not None
    H=[h[a]+h[b] for a,b in pairs]
    assert min(H)>0 and sum(H)<=W
    assert sum(m*isqrt(r)/x for x,r,m in zip(H,ls,t))<=24*W
    for direction in product(range(-5,6),repeat=2):
        gaps=[min(abs(dot(a,direction)) for a in U) for U in D]
        if min(gaps)==0:continue
        P={k:dot(v,direction) for k,v in Y.items()}
        box=keys;lb=min(P.values())
        for i,g in enumerate(gaps):
            top=max(dot(image(image(k[2*i:2*i+2],E[2*i:2*i+2]),w),direction) for k in box)
            box=[k for k in box if dot(image(image(k[2*i:2*i+2],E[2*i:2*i+2]),w),direction)==top]
            lb+=g*t[i]
            assert min(P[k] for k in box)>=lb
        assert max(P.values())-min(P.values())>=dot(t,gaps)
        cnt["projections"]+=1
    cnt["fibres"]+=n
    cnt["cases"]+=1
def main():
    for n in range(1,5):
        for r in range(10):
            m=2*n+r%2
            E=[tuple(int(i==j) for j in range(m)) for i in range(2*n)]
            for _ in range(m*2):
                i,j=rng.sample(range(m),2);a=rng.choice((-1,1))
                E=[tuple(x+a*v[j] if k==i else x for k,x in enumerate(v)) for v in E]
            while True:
                w=[rng.choice([(x,y) for x,y in product(range(-4,5),repeat=2) if x or y]) for j in range(m)]
                g=[image(v,w) for v in E]
                if all(det(u,v) for u,v in zip(g[::2],g[1::2])):break
            t=[1+rng.randrange(1+(i<2)) for i in range(n)]
            F={(0,)*(2*n):1}
            for i,b in enumerate(t):
                for j in range(b):
                    G=Counter()
                    for k,c in F.items():
                        G[k]-=2*c
                        for q in (2*i,2*i+1):
                            G[k[:q]+(k[q]+1,)+k[q+1:]]+=c
                    F=G
            # Multiply by a difference giving cancellation in several fibres.
            x=tuple(rng.choice((-1,0,1)) for _ in range(2*n))
            if any(x):
                G=Counter(F)
                for k,c in F.items():G[plus(k,x)]-=c
                cnt["cancel"]+=sum(c==0 for c in G.values())
                F={k:c for k,c in G.items() if c}
            verify(list(F),t,E,w)
    # A cycle whose gaps within each line are wider than gaps between global values.
    C=[(0,0,0,0),(8,0,0,0),(8,0,6,0),(1,0,6,0),(1,0,12,0),
       (12,0,12,0),(12,0,5,0),(0,0,5,0)]
    verify(C,[1,1],[(1,0,1,0),(0,1,0,1),(1,0,0,0),(0,1,0,0)],[(1,0),(0,1),(1,1),(1,0)])
    print(dict(cnt))
if __name__=="__main__":main()
