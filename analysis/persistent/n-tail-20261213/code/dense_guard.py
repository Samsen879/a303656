#!/usr/bin/env python3
"""Here: python3 -I -B -S code/dense_guard.py"""
from pathlib import Path
from fractions import Fraction as F
from math import prod
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac
from rms_window import log,exp,lift
from dense_path import prefix
def gap(st):
    # Replace e^K by the small integer t. Exact multiplicative tests.
    for p in fk.inert_primes(5,100000):
        M=(p-1)//2
        P=sorted(fac(M).items())
        for t in (2,3,5,11):
            L=1
            for q,a in P:
                if q>t*t*L:
                    assert all(l<=L for l in fac(L))
                    assert q>L*t*t and M%(q*L)==0
                    assert prefix(M,t*t)==L
                    st['gap']+=1
                    st['repeated first gap']+=a>1
                    break
                L*=q**a
            else:
                assert prefix(M,t**3)==M
                st['dense']+=1
def constants():
    b=10**8-2
    assert F('.93')*b>34*log(b+1)
    assert (b+1)+2*(b+2)+20-4*b < -F('.9')*b
    assert b+1+8*(b+2)-8*b*log(4)<-b
    assert F('.001')*b>log(b)
    assert 100*log(b)<F(b,2)
    assert F(1,128)+F(1,128**2)<F(1,100)
    assert F(1,2**22)+F(1,25*10**6)+2*F(1,10**8)<F(1,10**6)
    assert 2*log(130)+log(2*10**8)<128
    assert log(10**11)+F(7,2)*log(127)<F(127,2)
    assert 2048**2*F(130,127)**2/F('.96')<5*10**7
    assert F(1,2**22)*2048**2*4>F(3,2)
    assert F(1,6)+F(2,4*10**9)+F(1,25000)<F('.167')
    assert F('.798137')+F('.044')/F('.219')+F('.000015')*F(17,15)+F('.089')/256+F('.00019')+F(1,2**90)<F('.99961')
    assert 2*log(2)<F('1.4')
    assert log(1000*9)*2<30
    assert 10**14*2**310<14*(b-1)**14
    # Even at the first angular window, powers of W can absorb the tightening.
    d=1024
    assert log(10**45)+16*log(2)+16*d<2**20
    assert log(100*d*d)+log(2)<F(d,2)
    assert log(4*d)+2*log(2)<F(d,8)
if __name__=='__main__':
    assert __debug__
    constants()
    s=Counter()
    gap(s)
    print(s)
