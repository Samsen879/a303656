#!/usr/bin/env python3
"""Here: python3 -I -B -S code/postmix.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm,prod
from pathlib import Path
from resource import setrlimit,RLIMIT_AS
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk

# Slots a mod 3, b mod 3, next a and b mod 3, a,b mod 7, a,b mod 5.
base=(3,3,3,3,7,7,5,5)
V=((0,1,4,5),(0,1,2,3,4,5))
ps=(7,43,19,883,11,71)
support={7:(0,1),43:V[0],19:(0,1,2,3),883:V[1],11:(6,7),71:(4,6,7)}
panels=((7,43),(19,883))
def tables(c):
    ans={}
    for p in ps:
        h,g=fk.periods(p)
        supp=support[p]
        assert h*g==prod(base[i] for i in supp)
        out=lambda i,j:(pow(3,c[0]+2*i,p)+pow(5,c[1]+2*j,p))%p
        cnt=Counter(out(i,j) for i in range(h) for j in range(g))
        z=min(cnt,key=lambda x:(-cnt[x],x))
        if c==(0,0):assert z!=0
        rows=set()
        for i,j in product(range(h),range(g)):
            key=i%3,j%3,i//3%3,j//3%3,i%7,j%7,i%5,j%5
            if out(i,j)==z:rows.add(tuple(key[a] for a in supp))
        assert len(rows)==cnt[z]
        ans[p]=rows
    return ans

def check(c,mode):
    tabs=tables(c)
    state=[-1]*8
    # Complete point as a list of indices, grouped by node. The final
    # unobserved digits have factor 1 under all stopped measures.
    dist=[Counter() for j in range(2)]
    count=Counter()
    budget=F(0)
    losses=[F(0),F(0)]
    markers=[F(0),F(0)]
    union=F(0)
    flag=[[F(0)]*2 for j in range(2)]
    choices=[set(),set()]
    D=315**2
    def tail(i,j,history,weight,ref,ell,prior):
        nonlocal budget,union
        batch=history[i]
        pos=tuple(sorted(batch))
        size=prod(base[a] for a in batch)
        hits=[]
        old=set(t for sub in history[:i] for t in sub)
        after=old|set(batch)
        now=[p for p in ps if set(support[p])<=after and not set(support[p])<=old]
        marker=tuple(m for m in range(2) if 2*m+1 in batch)
        avail=[m for m in range(2) if 2*m+1 not in old]
        total=0
        for pt in product(*(range(base[a]) for a in pos)):
            for a,b in zip(pos,pt):state[a]=b
            bad=tuple(p for p in now if tuple(state[t] for t in support[p]) in tabs[p])
            total+=bool(bad)
            hits.append((pt,bad))
        alpha=F(total,size)
        delta=F(1,2 if i%2 else 5)
        beta=max(F(0),alpha-delta)/(1-delta)
        r1=beta/alpha if alpha else F(0)
        r0=(1-beta)/(1-alpha) if alpha<1 else F(0)
        marg=[]
        restrictions=[]
        for v in V:
            idx=tuple(b for b,a in enumerate(pos) if a in v)
            n=size//prod(base[pos[b]] for b in idx)
            cnt=Counter()
            for pt,bad in hits:
                cnt[tuple(pt[b] for b in idx)]+=bool(bad)
            m={t:(a*r1+(n-a)*r0)/n for t,a in cnt.items()}
            assert sum(m.values())==len(m)
            restrictions.append(idx);marg.append(m)
        node_m=D//prod(base[t] for t in old)
        budget+=node_m*weight*beta
        distinct=False
        for m in marker:
            choices[m].add(ell[m])
            assert weight==ref[m]*ell[m]
            if ell[m]<=F(5,4):
                distinct=True
                markers[m]+=weight*node_m*(1-beta)
        if distinct:union+=node_m*weight
        for pt,bad in hits:
            for a,b in zip(pos,pt):state[a]=b
            r=r1 if bad else r0
            newref=list(ref)
            newell=list(ell)
            for m in avail:
                if m in marker:
                    ids=tuple(a for a in V[m] if a not in after)
                    if ell[m]<=F(5,4) and set(panels[m]).isdisjoint(bad):
                        losses[m]+=weight*node_m/size
                    for t in product(*(range(base[a]) for a in ids)):
                        for a,b in zip(ids,t):state[a]=b
                        key=tuple(state[a] for a in V[m])
                        dist[m][key]+=ref[m]*node_m/(size*prod(base[a] for a in ids))
                    for a in ids:state[a]=-1
                else:
                    sel=tuple(pt[b] for b in restrictions[m])
                    a=marg[m][sel]
                    alt=r/a if a else F(1)
                    count['zero']+=not a
                    count['mixed']+=a!=1 and a!=r and a!=0
                    count['unseen']+=a==1 and r!=1
                    newref[m]*=alt
                    newell[m]*=a
                    assert weight*r==newref[m]*newell[m]
            if i+1<len(history):
                tail(i+1,j,history,weight*r,newref,newell,prior)
            else:
                count['leaves']+=1
                count['P']+=node_m*weight*r/size
        for a in pos:state[a]=-1
    # A first read used to decide both future batches and coalescence.
    for a in range(3):
        state[0]=a
        pattern=(a+mode)%4
        if pattern==0:history=[(0,),(6,7,4),(5,),(1,),(2,3)]
        if pattern==1:history=[(0,),(6,7),(4,),(1,2,3,5)]
        if pattern==2:history=[(0,),(4,6,7),(1,),(2,3)]
        if pattern==3:history=[(0,),(5,6,7),(1,4),(2,3)]
        tail(1,a,history,F(1),[F(1)]*2,[F(1)]*2,())
    assert count['P']==D
    for m in range(2):
        n=prod(base[a] for a in V[m])
        assert len(dist[m])==n and set(dist[m].values())=={F(D,n)}
        assert markers[m]<=2*losses[m]
    assert budget>=union-sum(markers)
    return [int(count[k]) for k in ('leaves','zero','mixed','unseen')]+[len(x) for x in choices]

if __name__=='__main__':
    assert __debug__
    setrlimit(RLIMIT_AS,(256<<20,256<<20))
    res=[]
    for c in product((0,1),repeat=2):
        for m in (0,1):
            row=check(c,m);res.append(row)
            print(c,m,*row)
    sums=tuple(map(sum,zip(*res)))
    assert min(sums)>0
    print('total',*sums)
