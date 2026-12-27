#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/prefix_load.py"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from math import gcd, lcm, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cover import fk
from shared import divs

stats = Counter()


@lru_cache(None)
def sizes(p):
    h,g = fk.periods(p)
    D=lcm(h,g)
    fac=fk.factorize(D)
    q=max(fac)
    return h,g,q,D//q**fac[q]


@lru_cache(None)
def table(p,c,d):
    """Full output counts at all named low states, all target choices."""
    h,g,q,r=sizes(p)
    assert r%d==0
    a,b=gcd(h,d),gcd(g,d)
    L=h*g//(a*b)
    counts=[[Counter() for _ in range(b)] for _ in range(a)]
    for i in range(h):
        x=pow(3,2*i+c[0],p)
        for j in range(g):
            z=(x+pow(5,2*j+c[1],p))%p
            counts[i%a][j%b][z]+=1
    assert all(sum(hh.values())==L for row in counts for hh in row)
    stats["tables"]+=1
    stats["cells"]+=a*b
    return a,b,L,counts


def state(p,c,d,x,y):
    a,b,L,data=table(p,c,d)
    return data[x%a][y%b],L


def ok(c,d,x,y,Y):
    return gcd(d,2*x+c[0],2*y+c[1])<=Y


def budget(panel,c,Y,m):
    assert len({sizes(p)[2] for p in panel})==1
    pre={1}
    for _ in range(m-1):
        pre|={lcm(T,sizes(p)[3]) for T in pre for p in panel}
    high=F(0)
    for T in pre:
        for x,y in product(range(T),repeat=2):
            total=F(0)
            for p in panel:
                d=gcd(T,sizes(p)[3])
                if ok(c,d,x,y,Y):
                    hh,L=state(p,c,d,x,y)
                    total+=F(max(hh.values()),L)
            high=max(high,total)
            stats["prefix states"]+=1
    return high,len(pre)


def brute():
    panel=(11,31,151)
    M=lcm(*(sizes(p)[3] for p in panel))
    assert M==3
    for c in fk.CLASSES:
        scale=625
        rows=[]
        for p in panel:
            r=sizes(p)[3]
            work=[]
            for z in range(p):
                pts=fk.fibre(p,c,z)
                row=[]
                for x,y in product(range(M),repeat=2):
                    hh,L=state(p,c,r,x,y)
                    h,g,_,_=sizes(p)
                    assert hh[z]==sum(1 for i,j in pts if
                        (i-x)%gcd(r,h)==(j-y)%gcd(r,g)==0)
                    assert scale%L==0
                    row.append(hh[z]*(scale//L))
                work.append(tuple(row))
            rows.append(work)
        for Y in (1,3):
            rho,pre=budget(panel,c,Y,3)
            active=[tuple(ok(c,sizes(p)[3],x,y,Y) for x,y in
                          product(range(M),repeat=2)) for p in panel]
            limit=9*(scale*rho)**3
            peak=0
            for a,b,e in product(*rows):
                val=sum((a[i]*active[0][i]+b[i]*active[1][i]+e[i]*active[2][i])**3
                        for i in range(M*M))
                peak=max(peak,val)
                stats["triples"]+=1
            assert peak<=limit
            print("q=5",c,"Y",Y,"rho",rho,"largest third moment",F(peak,9*scale**3))


def partial():
    panel=(103,239,443)
    r=[sizes(p)[3] for p in panel]
    M=lcm(*r)
    assert M==273 and prod(r)==M
    cells=list(product(range(M),repeat=2))
    for c in fk.CLASSES:
        Y=1
        rho,pre=budget(panel,c,Y,3)
        assert pre==7
        chosen=[]
        for p,d in zip(panel,r):
            hh,_=state(p,c,d,0,1)
            chosen.append(max(hh,key=hh.get))
        t=[0]*(M*M)
        for p,d,z in zip(panel,r,chosen):
            h,g,q,_=sizes(p)
            for idx,(x,y) in enumerate(cells):
                if ok(c,d,x,y,Y):
                    hh,L=state(p,c,d,x,y)
                    assert q==17 and 289%L==0
                    t[idx]+=hh[z]*(289//L)
        moment=F(1)
        for j in (1,2,3):
            val=F(sum(u**j for u in t),M*M*289**j)
            assert val<=rho*moment
            moment=val
        stats["partial grid"]+=len(t)
        print("q=17",c,"rho",rho,"targets",chosen,"third moment",moment)


def first(c,mode,Y):
    panel=(7,11,31,43,71,211)
    targets={p:0 if mode==0 else (pow(3,2*mode+c[0],p)+
                         pow(5,2*mode*mode+c[1],p))%p for p in panel}
    def hit(p,a,b):
        return (pow(3,2*a+c[0],p)+pow(5,2*b+c[1],p))%p==targets[p]
    paid=regular=singular=all_cost=all_bad=F(0)
    # The distribution carries both successes and failures and keeps sampling.
    # State = (x,y, hit before?, exceptional low block seen?).
    mass={(0,0,False,False):F(1)}
    T=1
    for q in (3,5,7):
        rows=[p for p in panel if sizes(p)[2]==q]
        delta=F(1,4)
        nxt=defaultdict(F)
        for (x,y,fell,old),prob in mass.items():
            if not prob:
                continue
            bad=any(not ok(c,sizes(p)[3],x,y,Y) for p in rows)
            children=[(i,j,any(hit(p,i,j) for p in rows)) for i in range(x,T*q,T)
                      for j in range(y,T*q,T)]
            N=sum(int(h) for _,_,h in children)
            pay=max(F(0),F(N,q*q)-delta)/(1-delta)
            all_cost+=prob*pay
            if bad:
                all_bad+=prob
            if not fell:
                paid+=prob*pay
                if bad:
                    singular+=prob*pay
                else:
                    regular+=prob*pay
            for i,j,h in children:
                likelihood=pay/N if h else (1-pay)/(q*q-N)
                assert likelihood*q*q<=F(4,3)
                nxt[i,j,fell or h,old or bad]+=prob*likelihood
        T*=q
        mass=nxt
        assert sum(mass.values())==1
    failure=sum((prob for (_,_,fail,_),prob in mass.items() if fail),F(0))
    ever=sum((prob for (_,_,_,bad),prob in mass.items() if bad),F(0))
    assert regular+singular==paid==failure<=all_cost and singular<=ever<=all_bad
    assert paid<=regular+ever
    bound=sum((F(4,3)**len(fk.factorize(d))/d**2 for d in divs(15) if d>Y),F(0))
    assert ever<=bound
    stats["first"]+=1
    stats["strict stop"]+=int(paid<all_cost)
    stats["strict bad"]+=int(ever<all_bad)
    stats["positive exceptional"]+=int(singular>0)
    return (all_cost-paid,paid,all_cost,singular,ever,c,mode,Y)


def constants():
    assert F(4,3)**2<2
    assert 4**5 < (11**3) and 11+4+2<20
    assert 4*F(1,4)==1 and F(4,3)**3<F(8,3)
    for a in (1000,10000,10**8):
        eps=F(1,a)
        gamma=eps**4/6
        m=12/gamma
        assert m.denominator==1 and 1-m*gamma/3==-3
        assert 3*gamma==eps**4/2
        assert eps>=2*gamma
        assert F(".9771")**2/F(".99")+2*5000**6*F("1e-35")+F("2e-5")<F(".965")


if __name__=="__main__":
    constants()
    brute()
    partial()
    print("largest stop saving",max(first(c,k,Y) for c in fk.CLASSES
                                      for k in range(4) for Y in (1,3)))
    print(dict(stats),"PASS")
