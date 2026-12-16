#!/usr/bin/env python3
"""Here: python3 -I -B -S code/index_sum.py"""
import sys
from pathlib import Path
from math import lcm
from collections import Counter
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac
from rms_window import log

def bounds():
    for e in (F('.00001'),F('.0006')):
        assert F('.68')-F('1.1')*e>F(2,3)+4*e
        assert 1+F('3.5')*e+1+F('2.2')*e<2+12*e
        assert 1+F('1.1')*e>1+e+e/40
        assert F('.01')*(F('.68')+e)<F('.007')
        assert F(4,3)+16*e+F('.007')+F('.016') < F('1.366')
        assert 10*log(10**12)<10**10*e/4
    t=F('.00000003')
    l=F('.499999')
    u=F('.5000021')
    assert 2*l+t-1<F('-.0000018')
    assert F('1.366')+F('.13')-l+t-1<F('-.003')
    assert 2*u+t-1-F('.000006')<F('-.0000017')
    assert 2*u+t-1-l/F(48000)<F('-.000006')
    assert 1/u>F('1.99999') and F('1.00000001')/l<F('2.00001')
    assert F('.13')>F('.251')*u
    assert F('.006')+F(1,400)+F('.0001')-F('.01')<F('-.0013')
    assert F('.3')**2/F('1.1')*F('.99')>F('.21')**2
    assert F('.001')*F('.19')>F('.00018')
    L=10**8-1
    assert 400*log(2)+log(L+3)<F(L,2)+log(F('.0001')*F('.19'))
    assert log(10**6)+log(L)<F(L,2)
    assert log(2)*(F(1,10**9)+F(5,2*L))<t

def small():
    byf=Counter();bym=Counter();stats=Counter()
    for p in fk.inert_primes(5,50000):
        h,g=fk.periods(p)
        f,H=sorted((h,g))
        D=lcm(h,g);m=(p-1)//H
        assert (p-1)%D==0 and D<=H*H
        byf[f]+=1
        J=1<<len(fac(D))
        K=1<<sum(q!=2 for q in fac(p-1))
        assert J<=K
        bym[(H.bit_length(),m.bit_length(),J,K)]+=1
        stats['labels']+=1;stats['square side']+=f*f<=H
        for N in [pow(2,H.bit_length()-1)]:assert N<=H<2*N
    assert all(c<=6*t for t,c in byf.items())
    groups={}
    for (a,b,j,k),c in bym.items():
        s,n,r=groups.get((a,b),(0,0,0))
        groups[a,b]=s+c*j,n+c,r+c*k**400
    for s,n,r in groups.values():
        assert s**400<=n**399*r
    stats['moments']=len(groups)
    print(stats)
if __name__=='__main__':
    assert __debug__
    bounds();small()
