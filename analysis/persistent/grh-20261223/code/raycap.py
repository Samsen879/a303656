"""Here: python3 -I -B -S code/raycap.py"""
from collections import defaultdict,Counter
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from capped import panels,fibre,fk,invI,ds

@lru_cache(None)
def D(p):return lcm(*fk.periods(p))
@lru_cache(None)
def h(p,l):
    a=1
    while D(p)%(a*l)==0:a*=l
    return a

def local(p,l,u,v):
    b=h(p,l)
    return pow(9,u*(D(p)//b),p)==pow(25,v*(D(p)//b),p)

@lru_cache(None)
def cylinder(p,l,t):
    if t==1:return (0,0)
    good=lambda x,y:pow(9,x*D(p)//t,p)==pow(25,y*D(p)//t,p)
    # Representative chosen by which coordinate is a unit.
    r=[(1,j) for j in range(t) if good(1,j)]
    r+=[(k,1) for k in range(0,t,l) if good(k,1)]
    assert len(r)==1
    return r[0]

@lru_cache(None)
def masks(l,m,ps):
    counts=Counter()
    for g in (t for t in ds(m)):
        t=m//g
        wt=1 if t==1 else t-t//l
        # Every constraint is a cylinder, represented by (length,ray).
        children=defaultdict(int)
        for i,p in enumerate(ps):
            u=h(p,l)//gcd(h(p,l),g)
            children[(u,cylinder(p,l,u))]|=1<<i
        children[(1,(0,0))]|=0
        size={z:((t+t//l) if z[0]==1 else t//z[0]) for z in children}
        for z in sorted(children):
            e,(a,b)=z
            if e==1:continue
            parent=max(k for k in children if k[0]<e and (a%k[0],b%k[0])==k[1])
            size[parent]-=t//e
            children[z]|=children[parent]
        for z,n in size.items():
            assert n>=0
            if n:counts[children[z]]+=wt*n
    assert sum(counts.values())==m*m
    if m<200:
        direct=Counter()
        for i,j in product(range(m),repeat=2):
            direct[sum(int(local(p,l,i,j))<<k for k,p in enumerate(ps))]+=1
        assert direct==counts
    return counts

def largest(distribution,l,m):
    assert sum(distribution.values())==m*m
    if not l:return sum(v*w for v,w in distribution.items())/(m*m)
    b=m*m*invI(l);left=b;val=0
    for v,k in sorted(distribution.items(),reverse=True):
        t=min(left,k);left-=t;val+=v*t
        if left==0:break
    assert left==0
    return val/b

def robust(ps,w,full=1):
    ps=tuple(ps);q=fk.top_prime(ps[0])
    assert all(fk.top_prime(p)==q for p in ps)
    L=lcm(*map(D,ps))*full
    mods=tuple((l,l**a) for l,a in sorted(fk.factorize(L).items()))
    assert mods[-1][0]==q
    @lru_cache(None)
    def calc(i,M):
        if i==len(mods):return max([F()]+[w[k] for k in range(len(ps)) if M>>k&1])
        l,m=mods[i];a=Counter()
        for mask,n in masks(l,m,ps).items():a[calc(i+1,M&mask)]+=n
        return largest(a,l if l<q else 0,m)
    return calc(0,(1<<len(ps))-1)

def fwd(ij,kind):
    P={(0,0):F(1)};u=1
    for q,ps in panels.items():
        if q==7:return P
        m={3:9,5:5}[q]
        rows={p:fibre(p,ij,(kind+2*i)%4) for i,p in enumerate(ps)}
        out={}
        for (a,b),wt in P.items():
            vals={(a+u*i,b+u*j):any(((a+u*i)%d,(b+u*j)%d) in G
                   for G,d,*z in rows.values()) for i,j in product(range(m),repeat=2)}
            y=F(sum(vals.values()),m*m)
            for pt,bad in vals.items():
                if y<=F(1,4):v=0 if bad else 1/(1-y)
                else:v=(4*y-1)/(3*y) if bad else F(4,3)
                if v:out[pt]=wt*v/(m*m)
        assert sum(out.values())==1
        P=out;u*=m

def tables():
    ps=tuple(panels[7])
    cases=strict=unequal=0;best=F()
    for ij in product(range(2),repeat=2):
        hit=Counter()
        for i,p in enumerate(ps):
            G,d,*_=fibre(p,ij,0)
            if not G:continue
            if len(set(fk.periods(p)))==2:unequal+=1
            for x,y in G:
                for a in range(x,315,d):
                    for b in range(y,315,d):
                        k=(a%45,b%45,a%7,b%7)
                        hit[k]|=1<<i
        hist=Counter((a,b,mask) for (a,b,i,j),mask in hit.items())
        past=[fwd(ij,u) for u in range(4)]
        for kind in range(7):
            u=[F(1) if kind==0 else F((kind*(i+1)+i*i+3)%9,8) for i,p in enumerate(ps)]
            w=[x if fibre(p,ij,0)[0] else F() for p,x in zip(ps,u)]
            cost=robust(ps,w)
            assert robust(ps,w,3*5*7)==cost
            tot=sum(x/(invI(D(p)//7)*D(p)) for x,p in zip(w,ps))
            assert cost<=tot
            if cost<tot:strict+=1
            best=max(best,tot-cost)
            vals=defaultdict(F)
            for (a,b,mask),n in hist.items():
                vals[a,b]+=n*max(u[i] for i in range(len(ps)) if mask>>i&1)/49
            # Reconstruct the upper-tail operator without ray compression.
            nodes=Counter()
            for i,j in product(range(9),repeat=2):
                rows=Counter(vals[i+9*a,j+9*b] for a,b in product(range(5),repeat=2))
                nodes[largest(rows,5,5)]+=1
            assert largest(nodes,3,9)==cost
            for P in past:
                assert sum(P.get(k,F())*x for k,x in vals.items())<=cost
                cases+=1
    print('adaptive comparisons',cases,'unequal nonempty',unequal,
          'strict vs sum',strict,'largest gain',best)
    assert best and strict and unequal

def projected():
    # Local laws used in the product upper bound for suffix projections.
    count=terms=0
    for p in (3,5,7,11,31,37,179):
        for a in range(1,10):
            l=p**a
            tail=[1]+[1/(invI(p)*p**(2*j)) for j in range(1,a+1)]+[0]
            z={p**i:tail[i]-tail[i+1] for i in range(a+1)}
            assert sum(z.values())==1 and min(z.values())>0
            assert sum(x*n for x,n in z.items())==1+(1-F(1,l))/(p*invI(p))
            count+=1
    for r in (9,15,45,75,105,189,225):
        q=7 if r%7 else 11
        D0=r*q
        for ds0 in (1,2,5,11,37):
            t=[x for x in range(1,D0//ds0+1) if gcd(x,D0)==1]
            for e in ds(r):
                F0=max(Counter(x%e for x in t).values(),default=0)
                assert F0<=1+F(D0,ds0*e)
                if e==1:assert F0==len(t)
                terms+=1
    print('prime power laws',count,'interval maxima',terms)

if __name__=='__main__':
    projected();tables()
