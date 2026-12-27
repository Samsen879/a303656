#!/usr/bin/env python3
"""Replay: python3 -I -B code/trace_tiling.py"""
from collections import defaultdict
from fractions import Fraction as F
from math import gcd,lcm,prod,isqrt
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac

def pack(rows):
    # rows = {period: [one distinct token per prime]}
    byq=defaultdict(list)
    score=F(0)
    for n,ids in rows.items():
        assert n>1
        Q,q=max((p**e,p) for p,e in fac(n).items())
        b=n//Q
        for i in range(len(ids)//b):
            byq[q].append((Q,n,ids[i*b:i*b+b]))
            score+=F(1,Q)
    raw=sum(F(len(v),n) for n,v in rows.items())
    assert score<=raw
    for q,line in sorted(byq.items()):
        if sum(F(1,Q) for Q,n,_ in line)<1: continue
        filled=F(0)
        taken={}
        for Q,n,ids in sorted(line):
            used={k for k in range(Q) if any(k%m==u for m,u in taken)}
            assert F(len(used),Q)==filled
            a=min(k for k in range(Q) if k not in used)
            taken[Q,a]=[(n,a+Q*i,v) for i,v in enumerate(ids)]
            filled+=F(1,Q)
            if filled==1:
                return raw,score,[w for part in taken.values() for w in part]
    return raw,score,[]

def replay(rows):
    raw,score,cells=pack(rows)
    s=len(set().union(*(set(fac(n)) for n in rows)))
    tail=sum(F(1,max(q**e for q,e in fac(n).items())) for n in rows)
    assert raw-score<tail
    if cells:
        assert len(set(p for _,_,p in cells))==len(cells)
        m=lcm(*(n for n,u,p in cells))
        cover=bytearray(m)
        for n,u,p in cells:
            for t in range(u,m,n):cover[t]+=1
        assert min(cover)==max(cover)==1
    else:assert score<s and raw<s+tail
    return cells

def stress():
    rng=Random(127)
    total=extra=miss=0
    moduli=[d for d in range(2,301) if 3**3*5**2*7%d==0]
    for _ in range(250):
        sample=rng.sample(moduli,rng.randrange(1,len(moduli)+1))
        f=rng.randrange(1,16)
        rows={n:[(n,j) for j in range(rng.randrange(n//f+2))] for n in sample}
        cells=replay(rows)
        if not cells: miss+=1
        else:
            total+=1
            if any(len(fac(n))>1 for n,u,p in cells):extra+=1
    assert extra
    print("synthetic",total,extra,miss)

def real():
    selected={}
    for axis,k,rows in (("A",81,{3:[487,59779,572023]}),
                        ("B",3,{3:[19,5167],9:[163,271,4159]})):
        cells=replay(rows)
        table={}
        for n,u,p in cells:
            assert fk.is_inert(p) and all(p%d for d in range(2,isqrt(p)+1))
            h,g=fk.periods(p)
            if axis=="A": assert h//gcd(h,k)==n
            else: assert g//gcd(g,k)==n
            assert p not in selected
            def out(t,h=h,g=g,p=p):
                A,B=(k*t,0) if axis=="A" else (0,k*t)
                return (pow(9,A*pow(2,-1,h)%h,p)+pow(25,B*pow(2,-1,g)%g,p))%p
            z=out(u)
            assert z
            selected[p]=z
            table[p]=out
        for t in range(lcm(*rows)):
            assert sum(fun(t)==selected[p] for p,fun in table.items())==1
        print(axis,[(p,u,n,selected[p]) for n,u,p in cells])
    assert len(selected)==8
    for A in range(1,20):
        for B in range(1,20):
            if all((pow(9,A*pow(2,-1,fk.periods(p)[0]),p)+
                    pow(25,B*pow(2,-1,fk.periods(p)[1]),p))%p!=z for p,z in selected.items()):
                print("outside",A,B)
                return
    raise AssertionError("no outside point")

if __name__=="__main__":
    assert __debug__
    stress()
    real()
