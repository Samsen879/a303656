#!/usr/bin/env python3
"""Here: python3 -I -B -S code/factorial_rows.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial,comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hankel_box import det
from rms_window import log

def trial():
    c=Counter()
    for (k,u),L,(T,U) in product(((1,1),(3,2),(22,15)),(5,8,19),((2,2),(3,2),(3,3),(4,3))):
        a,b=9**k,25**u
        cols=list(product(range(T),range(U)))
        D=5*L*U
        for z in (-7,0,2,5):
            def val(f):
                return det([[f(i+L*j,t)*a**(i*v)*b**(T*U-i*v)*z**(j*v)
                             for i,j in cols] for t,v in cols])
            g=val(comb)
            p=val(lambda x,t:x**t)
            assert p==g*int_prod(factorial(t) for t,v in cols)
            scaled=F(p,D**(T*(T-1)*U//2))
            assert scaled*F(D**(T*(T-1)*U//2),int_prod(factorial(t) for t,v in cols))==g
            c['minor']+=1
            if g:c['nonzero']+=1
    print(c)

def int_prod(xs):
    a=1
    for x in xs:a*=x
    return a

def constants():
    c=Counter()
    for b,h,e,k in product((60,100,300,1000),(1,5,101,10**200),(1,10,10**4,10**15),(1,13,10**5)):
        U=10000*e*b;I=10000*h*U;J=10000*e*k*U;N=I*J;T=N//U
        cost=e*N*log(N)+e*N*T*b+16*N*U*I*e*k+4*N*U*J*h
        assert cost<F(".003")*N*N
        assert log(F(5,10000))+1<log(2)
        c['revised']+=1
    for D in (251, 991,10**10):
        for T in (1,2,3,4,13,47,251):
            s=F(D**(T*(T-1)//2),int_prod(factorial(t) for t in range(T)))
            assert log(s)<T*T*(log(F(D,T))+1)
            c['factorials']+=1
    assert 60**32<10**(4*17) and 59*34<61*33 and 48*34*11==32*17*33
    assert 64*3<60*4
    print(c)
if __name__=='__main__':
    trial()
    constants()
