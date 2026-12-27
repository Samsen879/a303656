#!/usr/bin/env python3
"""Here: python3 -I -B -S code/markers.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,divisors,fk,fac,inflation,strip
from batch import histories

def square(d):return product(range(d),repeat=2)
def res(x,d):return x[0]%d,x[1]%d
def top(m):return max(fac(m),default=1)
def rank(m,S):return sum(q>=S for q in fac(m))

def conditional(values,d,e):
    assert d%e==0
    P=Counter()
    for x,a in values.items():P[res(x,e)]+=a
    return Counter({x:F(v*e*e,d*d) for x,v in P.items() if v})

def trial(group,c,mode,S,stat):
    # A full period on both axes. Actual initial targets never vary with a fibre.
    cells={p:Cell(*fk.periods(p)) for p in group if top(Cell(*fk.periods(p)).D)>=S}
    N=lcm(*(x.D for x in cells.values()))
    T=max(len(divisors(x.D)) for x in cells.values())
    R=max(rank(x.D,S) for x in cells.values())
    eta={};events={};candidates=defaultdict(list)
    for p,x in cells.items():
        z=0 if mode==0 or (mode==2 and p%3==1) else (3**c[0]+5**c[1])%p
        pts=set(fk.fibre(p,c,z))
        fire={(i,j) for i,j in square(x.D) if (i%x.h,j%x.g) in pts}
        events[0,p]=(x.D,fire,[p])
        for d in divisors(x.D):
            eta[p,d]=conditional(Counter(fire),x.D,d)
            assert all(w*x.H<=d for w in eta[p,d].values())
            for q in fac(x.D):
                if q>=S and q>top(d):
                    candidates[q,d].append(p)
    b0=max([F(1,10000)]+[sum(F(d,cells[p].H) for p in ps)
                  for (q,d),ps in candidates.items() if not rank(d,S)])
    assert b0<=1
    b=[b0]+[F(1,300) if mode==0 else F(1,80)]*R
    # Form the markers directly on the smaller tori.
    for (q,d),ps in candidates.items():
        k=rank(d,S)
        vals=Counter()
        for p in ps:vals.update(eta[p,d])
        if not k:
            assert max(vals.values(),default=0)<=b[0];continue
        fire={x for x,v in vals.items() if v>b[k]}
        events[q,d]=(d,fire,ps)
        stat['markers']+=1
        if fire:stat['active']+=1
    masks={};reduced={}
    terms=defaultdict(list);hit=defaultdict(list)
    use=Counter()
    for (s,u),(m,fire,ps) in events.items():
        q=top(m);r=strip(m,q);k=rank(m,S)
        if m not in masks:
            children=[e for e in divisors(r) if rank(e,S)]
            masks[m]={x for x in square(r)
                      if all(res(x,e) not in events[q,e][1] for e in children)}
        good={x for x in fire if res(x,r) in masks[m]}
        if s and len(good)<len(fire):stat['nested removals']+=1
        if not s and len(good)<len(fire):stat['initial removals']+=1
        reduced[s,u]=m,good
        hit[q,k].append((r,conditional(Counter(good),m,r)))
        for p in ps:
            use[p,k]+=1
            vals=Counter({x:w for x,w in eta[p,r].items() if x in masks[m]})
            terms[q,k].append((p,r,vals))
            for e in divisors(r):
                assert conditional(eta[p,r],r,e)==eta[p,e]
    assert max(use.values())<=T*T
    # Literal state-by-state implication, including points of overlap.
    for x in square(N):
        if any(res(x,m) in fire for (s,u),(m,fire,ps) in events.items() if not s):
            assert any(res(x,m) in good for m,good in reduced.values())
            stat['covered']+=1
    total=sum(eta[p,1][0,0] for p in cells)
    costs=Counter()
    for (q,k),ls in terms.items():
        base=prod(u**j for u,j in fac(N).items() if u<q)
        dist=histories(base)
        # Test every possible previous lcm L dividing the ambient low period.
        for L in divisors(base):
            cond=defaultdict(Counter)
            for p,r,a in ls:
                e=gcd(L,r)
                cond[e].update(conditional(a,r,e))
            for e,vals in cond.items():
                assert max(vals.values(),default=0)<=T*T*b[rank(e,S)]
                stat['conditional groups']+=1
        for x,dens in dist.items():
            sub=sum(v[res(x,r)] for r,v in hit[q,k])
            v=sum(vals[res(x,r)] for p,r,vals in ls)/b[k]
            assert sub<=v
            for t in range(2,6):
                costs[k,t]+=dens*v**t/(base*base)
    for (k,t),y in costs.items():
        assert y<=(T**(t+2)*max(b[:k])/b[k])**(t-1)*T**3*total/b[k]
        stat['moments']+=1
    stat['panels']+=1

def main():
    stat=Counter()
    for group in ((31,43,71,211),(31,43,71,127,211,631,883),(31,331)):
        for c in fk.CLASSES:
            for mode in range(3):
                for S in (3,5):
                    trial(group,c,mode,S,stat)
    print(stat)
    assert stat['nested removals'] and stat['initial removals']

if __name__=='__main__':
    assert __debug__
    main()
