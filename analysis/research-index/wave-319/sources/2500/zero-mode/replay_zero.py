#!/usr/bin/env python3
"""Exact native zero-mode endpoints, without writing or modifying the slope replay."""
from pathlib import Path
from fractions import Fraction as F
from math import ceil, floor, gcd
from functools import lru_cache
from runpy import run_path

helpers = run_path(str(Path(__file__).resolve().with_name('check_short.py')))
counts = lru_cache(None)(helpers['counts'])
totals = {}


def introot(n,k):
    x = 1 << ((n.bit_length()+k-1)//k)
    while True:
        y = ((k-1)*x+n//x**(k-1))//k
        if y>=x:
            assert x**k<=n<(x+1)**k
            return x
        x=y


@lru_cache(None)
def radius(X,scale):
    lo = introot(X*scale**5,5)
    return F(scale,100*(lo+1)),F(scale,100*lo)


def check_zero(phase,g,L,rows_j,q,X,scale,k,Dplus,Dminus,lo0,hi0,lo1,hi1):
    a,b = rows_j[0][:2]
    A,B = rows_j[1][:2]
    T = a*A//gcd(a,A)
    dlo,dhi = radius(X,scale)
    for v in (a,A):
        assert counts(v%(g*L),phase,g)==(64*g,36,15,48)
    for D in Dplus:
        for E in Dminus:
            geo = F(4,q)*(F(b,a)-F(B,A))+D*F(b,a)+E*F(B,A)
            tl,th = geo+lo0+lo1,geo+hi0+hi1
            j0,j1 = ceil(T*(-dhi-th)),floor(T*(dlo-th))
            assert j0==ceil(T*(-dlo-tl)) and j1==floor(T*(dhi-tl))
            N = j1-j0+1
            assert N>0 and T>100*k and abs(F(N,T)-2*dlo)<F(2,T)
            for theta in (tl,th):
                assert 2*T*abs(theta+F(j0+j1,2*T))<=1
            assert 100*abs(k)*(dhi+F(1,T))<1
            assert 100*abs(k)*(hi1-lo0)<1
            totals[phase] = totals.get(phase,0)+1


if __name__=='__main__':
    srcpath = Path(__file__).resolve().parents[1]/'annex'/'replay_slopes.py'
    src = srcpath.read_text()
    target = '                assert lo1>hi0'
    new = ('                if i == 0:\n'
           '                    check_zero(phase,g,L,rows_j,q,X,scale,hs[0]//L,Dplus,Dminus,lo0,hi0,lo1,hi1)\n'
           +target)
    assert src.count(target)==1
    exec(compile(src.replace(target,new),str(srcpath),'exec'),
         {'__name__':'__main__','__file__':str(srcpath),'check_zero':check_zero})
    assert totals=={73:60,181:60}
    print('60 native exact zero-mode grid/endpoint controls per phase passed')

