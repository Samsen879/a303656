#!/usr/bin/env python3
"""Replay from here: python3 -I -B -S code/short_axis.py"""
from collections import defaultdict
from decimal import Decimal as DD,localcontext
from fractions import Fraction as F
from itertools import product
from math import prod,lcm,gcd,isqrt,log,exp,sqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fac,divisors,inflation,fk


def cube_up(n):
    lo=0;hi=n
    while hi-lo>1:
        m=(lo+hi)//2
        if m**3<n:lo=m
        else:hi=m
    return hi


def effective():
    groups=defaultdict(list)
    axes=defaultdict(list)
    far=0
    for p in fk.inert_primes(7,400000):
        x=Cell(*fk.periods(p))
        g=min(x.h,x.g)
        H=x.H
        e=F(1)
        if x.h*x.g>=300**3:
            m=cube_up((x.h*x.g)**2)
            assert (m-1)**3<(x.h*x.g)**2<=m**3
            e=min(e,F(41*H,20*(m-1))+F(4*H,p))
            far+=1
            assert (e-F(4*H,p))**3<=F(2051,1000)**3*F(H,g*g)
        groups[x.D].append((p,H,g,e))
        axes[g].append(p)
    n=0
    for D,items in groups.items():
        w=F(0)
        for p,H,g,e in items:
            a=F(p%37,37)
            w+=a*F(D,H)
            assert p%(2*D)==1
            assert a/H<=w/D
        assert len(items)<=2*D
        assert sum(D/p for p,*_ in items)<=(1+log(2*D))/2
        T=sum((p%37)/37*(D/H)*sqrt(H/p) for p,H,g,e in items)
        assert T*T<=float(w)*(1+log(2*D))/2+1e-12
        n+=1
    assert all(len(v)<=6*g for g,v in axes.items())
    print('cells, nonzero triangle threshold, short axes',n,far,len(axes))


def tilt():
    n=0
    for P in [(3,5,7),(7,11,13)]:
        c={p:F(50+p%5,50) for p in P}
        def W(t):
            return prod((c[p]**j for p,j in fac(t).items()),start=F(1))
        for e in (1,2,3):
            for g in (0,1,2,5):
                m=prod(P)**e
                def term(t,u):
                    R=lcm(t,u)
                    return W(t)*W(u)*inflation(t)**g*inflation(u)**g*F(inflation(R),R)
                all_terms=sum(term(a,b) for a,b in product(divisors(m),repeat=2))
                local=prod(sum(term(a,b) for a,b in product(divisors(p**e),repeat=2)) for p in P)
                assert all_terms==local
                n+=len(divisors(m))**2
    print('weighted Euler',n)


def scales():
    with localcontext() as c:
        c.prec=72;c.Emax=999999999;c.Emin=-999999999
        for L in map(DD,[10**6,2*10**6,10**7]):
            V=L+L.ln()-10000
            # U=sqrt(n V/2), a=log(rU), n=exp(L).
            b=(L+(V/2).ln())/2
            worst=10000000
            for j in range(25,401):
                r=DD(j)/100
                a=b+r.ln()
                C=DD(5).sqrt()/2
                assert C-1/(8*r)<=(r+1/r)/2
                assert a>L/2 and V<L*DD('1.01')
                assert (a/V-DD('.5'))/r>1000/L
                assert (a/V-DD('.5'))/r-1000/L>DD(100)/L
                assert (r+1/r)/2-50*r/L>=DD('.99')
                assert (a/10-1)*50/L>2
                assert (2*a-V)>9995
                worst=min(worst,L*(r/2+a/(V*r)-50*r/L-C+1/(8*r)))
            print('L, grid min excess in U/L',str(L),format(worst,'.4f'))
    for a in (1000,5000,10000):
        assert 100000*2**(2*(a//10))<2**a//a
    assert min(j/100/2+5/(8*(j/100)) for j in range(25,401))>1.118
if __name__=='__main__':
    effective();tilt();scales()
