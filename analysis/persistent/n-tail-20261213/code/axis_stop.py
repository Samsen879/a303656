#!/usr/bin/env python3
"""Here: python3 -I -B -S code/axis_stop.py"""
from fractions import Fraction as F
from math import isqrt,gcd,lcm
from pathlib import Path
import sys
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,delta
from rms_window import G,I,log,exp,up,lift

def moment():
    Q=fk.primes_upto(4350)[1:]
    A=G
    for q in Q:
        r=isqrt(isqrt(q*G**4))+1
        assert (r-1)**4<=q*G**4<r**4
        b=(1-delta(q))**(-1)
        A+=up(A*(r-G)*b.numerator,(q*G-r)*b.denominator)
    assert log(I(A,A))<F('6.697')
    assert 2*I(A,A)/exp(16)<F('.00019')
    print('odd primes, log upper product, final',len(Q),log(I(A,A)),2*I(A,A)/exp(16))

def exact(st):
    for p in fk.inert_primes(5,500):
        h,g=fk.periods(p);u=gcd(h,g)
        for c in fk.CLASSES:
            E=fk.fibre(p,c,0)
            for a,b in E:
                x=2*a+c[0];y=2*b+c[1]
                assert x%(h//u)==y%(g//u)==0
                assert pow(9,x,p)==pow(25,y,p)
                st['line points']+=1
                st['nontrivial']+=u<max(h,g)
            st['lines']+=bool(E)
    # Two possible ratios for a two-layer flow, mixed in a single transition.
    for lam0,lam1,eta in [(F(3,2),F(2048),F(1,6)),(F(2048),F(2048),F(1,2**22))]:
        for i in range(16):
            for j in range(16):
                W=i/lam0+j/lam1
                assert F(3,2)*W*W<=4*eta*(i+j)**2
                st['mixed']+=1

def constants():
    assert F(2,4350)+F(1,25000)<F('.001')/2
    assert F(1,25000)<F('.001')/4
    assert F(2,4350)+F(1,25000)+F(1,6)+F(1,20)+F('.219')/2<F(1,3)
    assert F(2,4*10**9)+F(1,2**22)+F(1,25000)<F('.000241')
    assert log(F('1.1'))>F(1,11)
    assert 2048**2/F('.96')<45*10**5
    assert log(5*10**9)+F(3,2)*log(127)<F(127,2)
    assert 10000*127*F('.02')>1000+11*127
    a=1/exp(14)*(1/(1-1/exp(F('.6')))+1/((1-1/exp(F('.3')))*(1-1/exp(F('.3')))))
    assert a<F('.0000143')
    assert F('.0000143')+F(100,2**298)<F('.000015')
    assert 2*(F('.044')+F('.000015'))<F('.089')
    total=F('.798137')+F('.044')/F('.219')+F('.000015')+F('.089')/256+F('.00019')+F(1,2**90)
    assert total<F('.99961')
    print('R10, final upper',a,lift(total))
if __name__=='__main__':
    assert __debug__
    moment()
    constants()
    st=Counter()
    exact(st)
    print(st)
