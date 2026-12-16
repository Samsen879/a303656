#!/usr/bin/env python3
"""Here: python3 -I -B -S code/window_bands.py"""
from fractions import Fraction as F
from math import comb,isqrt
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rms_window import log

def boxes():
    c=Counter()
    for B in (1,2,3,5,8,13,16,19,32,128):
        for s in range(1,B+1):
            for i in range(s+1):
                assert comb(B,i)*comb(B,s-i)<=B**s
                c['hasse']+=1
            assert comb(B+2,2)*B**(3+s)<=(2*B)**(5+s)
    for n in (1,2,7,10,121,10**4,10**84):
        t=F(1,n)
        for i in range(1,101):
            u=800*n*i+F(3*i,i+1)
            s=int((1-t/32)*u)
            assert (1-t/30)*u<=s and s+1<=(1-t/34)*u
            assert s*(s+1)<=(1-t/20)*u*u
            assert (2+t/5)**2<=4+t
            assert (1-t/30)*(2+t/5)>=2+t/10
            c['rounding']+=1
        for B in (1,100,10**35):
            for Y in (1,2,100,10**35):
                H=1000*n*(1+F(B,Y))*log(2*B)
                bound=10000*n*B*(1+F(B,Y))*log(2*B)
                assert 6*B*(log(18*B*B)+2*H)<bound*2
                if B>=n:assert H+3*B*log(2)<bound*B*t/5
                c['sylvester']+=1
    print(c)

def tiers():
    c=Counter()
    for n in (1,2,7,100):
        t=F(1,n)
        for a in (32,50,100,300,999):
            L=1<<a
            J=L//(10**6*n*(a+1))
            X=F(1)
            for k in range(80):
                B=isqrt(int(J*X))
                if X>=F(J,4004**2*n*n):break
                assert B<=L and L>10**4*n*B*(1+B/X)*log(2*B)
                assert 2000*n*X<=B
                X=F(B,2000*n)
                c['steps']+=1
            else:raise AssertionError()
            assert X>=F(J,4004**2*n*n)
            c['last']+=1
    print(c)

if __name__=='__main__':
    boxes()
    tiers()
