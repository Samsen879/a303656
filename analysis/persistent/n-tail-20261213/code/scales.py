#!/usr/bin/env python3
"""Here: python3 -I -B code/scales.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import prod
from pathlib import Path
from random import Random
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from union_barrier import fk,panel,root_down


def smooth(q):
    v=[p for p in fk.primes_upto(q) if p>2]
    return prod(F(p,p-1) for p in v)*(1+sum(F(p.bit_length(),2*(p-1)) for p in v))


def deterministic(a,starts):
    # Nested events: position i first occurs from level starts[i].
    N=[sum(v<=j for v in starts) for j in range(len(a))]
    assert N[0]
    W=[F(2**j,n) for j,n in enumerate(N)]
    co=[sum(W[v:]) for v in starts]
    T=sum(F(4**j,n) for j,n in enumerate(N))
    assert sum(c*c for c in co)<3*T
    assert sum(c*c for c in co)==sum((3*4**j-2*2**j)*F(1,n) for j,n in enumerate(N))
    assert sum(a[i]*c for i,c in enumerate(co))==sum(
        W[j]*sum(b for b,v in zip(a,starts) if v<=j)
        for j in range(len(W)))
    # Rescale charges to attain all the lower constraints.
    fac=max(F(2**j,8)/sum(b for b,v in zip(a,starts) if v<=j) for j in range(len(W)))
    assert sum((fac*b)**2 for b in a)>=T/192


def walk(l,c,mode):
    digits,hit,supp,tail,mass=panel(l,c)
    dims=(3,3,l,3,3,l)
    # Include nonsymmetric, interleaved coordinates and the whole product.
    masks=(1,1+8,1+8+4,1+8+4+32,63)
    ntest=len(masks)
    idx=[[i for i in range(6) if T>>i&1] for T in masks]
    scale=[prod(dims[i] for i in I) for I in idx]
    seenQ=[Counter() for T in masks]
    nus=Counter()
    stats=Counter()
    W=F(0)
    # Each density comparison is made against a separate reference process.
    def go(rows,seen,P,Q,rat,price):
        nonlocal W
        if seen==63:
            assert len(rows)==1
            x=digits[rows[0]]
            W+=P
            stats['leaves']+=1
            for j,I in enumerate(idx):
                y=tuple(x[i] for i in I)
                seenQ[j][y]+=Q[j]
                if not P:continue
                assert P<=rat[j]*Q[j]
                stats['positive']+=1
                # An event measurable on the selected coordinates.
                if (sum(y)+mode)%3:
                    for r in (0,1,2):
                        if price[j]<=r:nus[j,r]+=P
            return
        pending=[i for i in range(6) if not seen>>i&1 and (i%3!=1 or seen>>(i-1)&1)]
        z=sum((i+1)*(digits[rows[0]][i]+2) for i in range(6) if seen>>i&1)
        r=(mode+z)%len(pending)
        k=1+(mode*3+z//2)%len(pending)
        selected=(pending[r:]+pending[:r])[:k]
        delta=(F(1,7),F(1,4),F(1,2),F(3,8))[(mode+z)%4]
        extra=sum(1<<i for i in selected)
        new=seen+extra
        done=sum(1<<i for i,v in enumerate(supp) if v&~seen and not v&~new)
        used=0
        for i,m in enumerate(supp):
            if done>>i&1:used|=m&extra
        groups=defaultdict(list)
        for a in rows:
            groups[tuple(digits[a][i] for i in selected)].append(a)
        ids=list(groups)
        n=len(ids)
        bad=[bool(hit[groups[u][0]]&done) for u in ids]
        alpha=F(sum(bad),n)
        beta=max(0,alpha-delta)/(1-delta)
        b=alpha**2/(4*delta*(1-delta))
        t=root_down(b)
        if t*t!=b:t+=F(1,2**64)
        K=[(beta/alpha if e else (1-beta)/(1-alpha))/n for e in bad]
        assert sum(K)==1
        qr=[[None]*ntest for u in ids]
        rat2=rat.copy()
        price2=price.copy()
        for j,T in enumerate(masks):
            loc=[i for i,m in enumerate(selected) if T>>m&1]
            h=prod(dims[selected[a]] for a in loc)
            def key(u):return tuple(u[i] for i in loc)
            proj=Counter()
            for u,w in zip(ids,K):proj[key(u)]+=w
            if used&T:
                rat2[j]/=1-min(alpha,delta)
                price2[j]+=t
            else: assert all(w*h==1 for w in proj.values())
            for a,(u,w) in enumerate(zip(ids,K)):
                v=proj[key(u)]
                if v:
                    q=w/(h*v)
                else:
                    q=F(1,n)
                    stats['null lifted']+=1
                if 1<h<n:stats['mixed']+=1
                qr[a][j]=Q[j]*q
            assert sum(row[j] for row in qr)==Q[j]
        for i,u in enumerate(ids):
            go(groups[u],new,P*K[i],qr[i],rat2,price2)
    go(list(range(len(digits))),0,F(1),[F(1)]*ntest,[F(1)]*ntest,[F(0)]*ntest)
    assert W==1
    for j,I in enumerate(idx):
        h=scale[j]
        assert len(seenQ[j])==h
        assert set(seenQ[j].values())=={F(1,h)}
        mu=F(sum((sum(y)+mode)%3!=0 for y in seenQ[j]),h)
        for r in (0,1,2):assert nus[j,r]<=4**r*mu
    return stats


def main():
    for Q,j,x in [(1,7,2),(3,7,3),(4597,10,51)]:
        b=smooth(Q)
        print('Q, bound floor x10^6',Q,int(10**6*b))
        assert b<x and b+21<=2**(j-2)
    assert F(239,250)-F(1,128)>F(47,50)
    assert F(192*11,250)*F(50,47)<9
    assert F(1,9)-F(1,128)>F(1,10)
    assert 2**64>4*10619070**2
    r=Random(615210)
    for m in range(1,46):
        for t in range(5):
            a=[F(r.randrange(1,100),r.randrange(1,20)) for i in range(m)]
            starts=[0]+[r.randrange(m) for i in range(1,m)]
            r.shuffle(starts)
            deterministic(a,starts)
    stats=Counter()
    for l in (5,7):
        for c in ((1,0),(0,0)):
            for mode in (0,3,5,7):
                stats+=walk(l,c,mode)
    print('225 weighted inequalities, 16 trees, 5 projections each',dict(stats))
    assert stats['mixed'] and stats['null lifted']


if __name__=='__main__':
    assert __debug__
    main()
