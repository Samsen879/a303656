#!/usr/bin/env python3
"""Here: python3 -I -B -S code/star.py"""
from collections import Counter,defaultdict
from itertools import product
from fractions import Fraction as F
from math import prod,comb,gcd,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac

# Variables are (axis, prime).  These panels have square-free orders.
def panel(config,c,z,stats):
    W=defaultdict(lambda:1);events={};owners=defaultdict(set);m={}
    for p,A,S,k in config:
        h,g=fk.periods(p)
        H,f=(h,g) if not A else (g,h)
        assert H>=f and all(v==1 for v in fac(H*f//gcd(H,f)).values())
        T=tuple((a,q) for a,n in enumerate((h,g)) for q in fac(n))
        U=tuple(x for x in T if x[0]==A and x[1]>=S)
        assert U
        key=(A,S)
        for x in U:
            if key not in owners[x]:W[x]+=k-1;owners[x].add(key)
        m[key]=k
        Fp=fk.fibre(p,c,(3**c[0]+5**c[1])%p if z else 0)
        bad={tuple((a,b)[j]%q for j,q in T) for a,b in Fp}
        events[p]=(T,U,key,H,f,bad)
    order=sorted(set(x for T,*_ in events.values() for x in T))
    columns=[x for x in order for _ in range(W[x])]
    assert len(columns)<11
    D=prod(q for a,q in columns)
    # At a first overflow choose m entries of a single bin. Count all possible
    # increasing active and weakly increasing passive index assignments.
    bound={}
    for x in owners:
        for key in owners[x]:
            pool=[p for p,(T,U,G,*_) in events.items() if G==key and x in U]
            for w in product(pool,repeat=m[key]):
                reads=Counter(y for p in w for y in events[p][0])
                acts=set(y for p in w for y in events[p][1])
                nums=prod(comb(W[y] if y in acts else W[y]+k-1,k) for y,k in reads.items())
                los=[];his=[];coarse=1
                for p in w:
                    T,U,_,H,f,_=events[p]
                    hi=prod(q for a,q in U);lo=H//hi
                    los.append(lo);his.append(hi)
                    coarse*=prod(W[y] for y in T)
                assert nums<=coarse
                bound[x,key,w]=F(nums,lcm(*los)*prod(his))
                if len(set(w))>1:stats['mixed words']+=1
    freq=Counter()
    start=tuple(0 for x in order)
    coord={x:i for i,x in enumerate(order)}
    pos={x:columns.index(x) for x in order}
    Tslot={p:tuple((pos[x],coord[x]) for x in T) for p,(T,*_) in events.items()}
    Uslot={p:set(coord[x] for x in U) for p,(_,U,*_) in events.items()}
    for vals in product(*(range(q) for a,q in columns)):
        # branch over *all* choices including simultaneous exhaustion
        witness=set()
        def visit(idx,path):
            for p,(T,U,G,H,f,bad) in events.items():
                if tuple(vals[i+idx[j]] for i,j in Tslot[p]) not in bad:continue
                nex=tuple(k+(j in Uslot[p]) for j,k in enumerate(idx))
                full=[x for x in U if nex[coord[x]]>=W[x]]
                if not full:
                    visit(nex,path+(p,));continue
                for x in full:
                    ok=False
                    for key in owners[x]:
                        w=tuple(t for t in path+(p,) if x in events[t][1] and events[t][2]==key)
                        k=m[key]
                        if len(w)>=k:
                            witness.add((x,key,w[:k]));ok=True
                    assert ok
        visit(start,())
        stats['overflows']+=bool(witness)
        freq.update(witness)
    assert set(freq)<=set(bound)
    assert all(F(freq[tag],D)<=v for tag,v in bound.items())
    stats['tables']+=D
    stats['word bounds']+=len(bound)
    stats['word positives']+=len(freq)
    stats['equalities']+=sum(v==F(freq[tag],D)>0 for tag,v in bound.items())

if __name__=='__main__':
    assert __debug__
    stats=Counter()
    for c,z in product(fk.CLASSES,(0,1)):
        panel([(7,1,3,2),(11,0,5,2),(31,0,3,2)],c,z,stats)
        panel([(7,0,3,3),(11,1,5,2),(31,0,3,3)],c,z,stats)
    print(stats)
