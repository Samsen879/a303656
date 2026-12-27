#!/usr/bin/env python3
"""From this directory: python3 -I -B -S code/polynomial_window.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil, gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rms_window import log

def powers():
    # Boundary polynomials vanish at the true power pair.
    c=Counter()
    for d in range(1,101):
        for k in range(1,4*d+1):
            u=round(k*.6826061944859854)
            if abs(k*.6826061944859854-u)*4*d>1.01:continue
            if not u or gcd(k,u)>1:continue
            if 25**((4*d)*u-1)<=9**((4*d)*k)<=25**((4*d)*u+1):break
        else:raise ArithmeticError(d)
        for L in (1,2,7,14,55):
            a=9**L;b=25**L
            # polynomials X^k*C-Y^u*B or X^d-a^d
            assert k<=4*d and 1<=u<=k
            if k<=d:
                B=a**k;C=b**u;x=F(B,C)
                assert C*x==B and F(1,2*(B+C))<x<2*(B+C)
                c['large weight side']+=1
            else:
                assert a**d>=a>5**L
                c['single vertex']+=1
    # All small degree compositions. Concentrate the height on one factor.
    for j in range(1,6):
        for E in product(range(1,8),repeat=j):
            r=sum(E);h=13
            assert sum(e**3 for e in E)+h*max(E)**3<=r**3*(h+1)
            c['compositions']+=1
    # Product bound for F34, including the case k>d.
    assert (16*30)*log(10)+1010<17*55*log(10)
    assert 10**30*log(2)*log(2)>4 and 10**30*log(2)*log(2)/4>10**28
    print(c)

def window():
    c=Counter()
    for L in (10**10,10**12,10**22,10**50,10**80,10**200):
        R=L**10;M=R**9;d=L**95;I=L**215
        assert d>3*M and 2+2*L*(1+L**64)<d
        assert 48*log(L)>1010+16*log(2)+2
        assert 2*(I//4)+d+2*R+2<=I and R+I//5<=I//4
        assert 600*R**6*(d+2*R)*L<I//5
        assert I//10>=2**20*R**14 and I*(8*R**4)**2<=(I//10)**2
        assert F(I,80*R)**3>I**2 and F(I,80*R)>4*R**4
        assert R+I//40<I//8
        assert log(256)+645*log(L)<700*log(L)
        c['windows']+=1
    print(c)

def index():
    # l/s <= 16884*v/lambda, X0 < L^(17/41) / 10^32
    assert 4*16884<10**48 and 3*17<2*41
    assert (201**2*192)**24*(2*10**61)**17<10**(72*17)
    assert 72*17<32*41
    for s in (1,2,9,78,320,10**6):
        for r in (1,2,3,4,11,189):
            lam=F(4*s,r);v=max(1,F(s,lam))
            D=ceil(200*v);l=ceil(20*v*D)
            assert v<=4*s/lam and D<l<=21*v*D
            assert D<=201*v and l*100<=11*D*D
            assert F(l,s)<=16884*v/lam
    print('arc rounding',36)

if __name__=='__main__':
    powers()
    window()
    index()
