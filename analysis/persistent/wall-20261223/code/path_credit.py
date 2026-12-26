#!/usr/bin/env python3
"""Replay in wall-20261223: python3 -I -B -S code/path_credit.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial, gcd, lcm, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from trees import PRIMES, SIZES, SUP, raw, fk

stats=Counter()
cases=[
    (F(1,3),F(4,3),F(1,3),5,F(1),F(406,1000)),
    (F(1,3),F(7,6),F(31,100),200,F(1),F(406,1000)),
    (F(1,4),F(3,2),F(0),4,F(2,3),F(29,100)),
    (F(1,3),F(6,5),F(31,100),25,F(1),F(406,1000)),
]


def exp_bounds(t,m=30):
    s=sum(t**k/factorial(k) for k in range(m))
    return s,s+t**m/factorial(m)/(1-t/(m+1))


def constants():
    for d,k,u,C,t,L in cases:
        eps=d/(1-d)-1/(4*k*(1-d)**2)-(k-1)*u*u
        assert eps>0 and exp_bounds(L)[0]>1/(1-d)
        assert max(F(),L-C*eps)**2 <= t*eps
        assert 1/(2*(1-d))<=C
        print("parameters",d,k,u,"credit floor",eps,"first",k/(1-d))
        for j in range(601):
            x=F(j,600)
            for r in (0,F(1,3),1):
                a=min(u,x)*r
                b=max(F(),(x-d)/(1-d))
                g=k*x*x-(k-1)*a*a-b
                if x<=d:
                    assert t*g>=x*x
                else:
                    assert g>=eps
                stats["local"]+=1
    for j in (20,25,30,35,40,45,49):
        d=F(j,100)
        k=2*(1-d)
        eps=d/(1-d)-1/(4*k*(1-d)**2)
        assert 8*d*(1-d)**2>1 and eps>0 and k/(1-d)==2
    assert exp_bounds(F(11,5))[0]>9
    assert exp_bounds(F(18,5))[1]<37
    assert exp_bounds(F(7))[0]>1000
    assert F(11,36)*F(1007,1000)+F(37**2,1000*(37**2-1))<F(31,100)


def direct():
    for c in fk.CLASSES:
        for mode in range(4):
            Z=[]
            for p in PRIMES:
                counts=fk.fibre_counts(p,c)
                Z.append((counts.index(max(counts)),(3**c[0]+5**c[1])%p,
                          0,1+p//2)[mode])
            masks,_,_=raw(c,Z)
            for d,k,u,C,t,L in cases:
                for order in ((0,1,2),(1,2,0),(2,0,1)):
                    # Remove a singleton-support row that takes the union over u.
                    selected=(1<<len(PRIMES))-1
                    for i in order:
                        singles=[j for j,h in enumerate(SUP) if h==1<<i]
                        assert len(singles)<=1
                        if singles:
                            j=singles[0]
                            if (not u or F(len(fk.fibre(PRIMES[j],c,Z[j])),
                                                  prod(fk.periods(PRIMES[j])))>u):
                                selected^=1<<j
                    old=0
                    live={(-1,-1,-1):(F(1),F())}
                    lost=bound=paid=F()
                    for i in order:
                        group=[j for j,s in enumerate(SUP)
                               if selected>>j&1 and s>>i&1 and not s&~(old|(1<<i))]
                        allbits=sum(1<<j for j in group)
                        empty=sum(1<<j for j in group if SUP[j]==1<<i)
                        vals={}
                        after={}
                        m=SIZES[i]
                        for v in product(*(range(SIZES[h]) if old>>h&1 else [-1]
                                           for h in range(3))):
                            children=[v[:i]+(l,)+v[i+1:] for l in range(m)]
                            hits=[masks[tuple(max(0,w) for w in s)] for s in children]
                            a=F(sum(bool(w&empty) for w in hits),m)
                            x=F(sum(bool(w&allbits) for w in hits),m)
                            assert a<=x and a<=u
                            vals[v]={j:F(sum(w>>j&1 for w in hits),m) for j in group}
                            if v not in live:
                                continue
                            pr,score=live[v]
                            b=max(F(),(x-d)/(1-d))
                            y=k*x*x-(k-1)*a*a
                            g=y-b
                            assert g>=0
                            paid+=pr*y
                            if score+g>=1:
                                lost+=pr
                            else:
                                lost+=pr*b
                                for state,mask in zip(children,hits):
                                    if not mask&allbits:
                                        after[state]=(pr/(m*(1-min(d,x))),score+g)
                            stats["true live"]+=1
                        for j,l in product(group,repeat=2):
                            s=((SUP[j]|SUP[l])&old).bit_count()
                            factor=k/(1-d)**s if s else F(1)
                            bound+=factor*sum(row[j]*row[l] for row in vals.values())/len(vals)
                            stats["true terms"]+=1
                        live=after
                        assert lost+sum((r[0] for r in live.values()),F())==1
                        old|=1<<i
                    assert all(not masks[v]&selected for v in live)
                    assert lost<=paid<=bound
                    stats["true trees"]+=1


def stress():
    for d,k,u,C,t,L in cases:
        # A two-valued state replaces groups of identical good children.
        # This is a kernel check only, not a purported model panel.
        live=[(F(1),F(),0)]
        lost=paid=F()
        for i in range(16):
            new=[]
            for prior,credit,h in live:
                x=F((3,6,10,11,5,4,8,3)[(i+h)%8],12)
                a=min(F(1,6),u)
                b=max(F(),(x-d)/(1-d))
                y=k*x*x-(k-1)*a*a
                assert y>=b
                paid+=prior*y
                value=credit+y-b
                if value>=1:
                    lost+=prior
                    stats["stopped"]+=1
                    continue
                lost+=prior*b
                for j in range(2):
                    new.append((prior*(1-b)/2,value,j))
                stats["continued"]+=1
            live=new
            assert lost+sum((r[0] for r in live),F())==1
        assert lost<=paid and stats["stopped"]


def windows():
    periods=[]
    for p in fk.inert_primes(7,1<<18):
        h,g=fk.periods(p)
        D=lcm(h,g)
        fac=fk.factorize(D)
        if len(fac)==1:
            assert D==max(h,g) and pow(9,D,p)==1
            periods.append((p,D,next(iter(fac))))
    peak=F()
    for r in range(5,18):
        X=1<<r
        counts=Counter()
        partial=Counter()
        for p,D,q in periods:
            if X<p<=2*X:
                counts[D]+=1
                if q>=37:
                    partial[q]+=F(1,D)
        for D,c in counts.items():
            assert c*D<=X
            # log 9 < 2.2; log 2 > .69.
            assert 69*r*c<=220*D
            stats["powers"]+=1
        peak=max([peak]+list(partial.values()))
    print("native prime powers",len(periods),"max row sum q>=37",peak)
    assert exp_bounds(F(69,100))[1]<2


if __name__=="__main__":
    constants()
    stress()
    direct()
    windows()
    print(dict(stats),"PASS")
