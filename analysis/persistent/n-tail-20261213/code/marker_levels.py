#!/usr/bin/env python3
"""Here: python3 -I -B -S code/marker_levels.py ; add search to regenerate the prime"""
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk

def exponent(R,l):
    u=R-l
    return 6*(2*u*R+u*u)

def levels():
    n=0
    for R in range(1,1001):
        assert exponent(R,0)==18*R*R and exponent(R,R)==0
        t=R+1
        assert t*t+t+2-6*t*(t-1)<=-2*t
        for l in range(1,R+1):
            a=exponent(R,l-1);b=exponent(R,l)
            assert (t-1)*a-t*b==6*(2*R*R+R-(R-l)**2)>=6*t*(t-1)
            n+=1
    print('rank transitions',n)

def certificate(i,j):
    D=3**i*5**j;p=2*D+1
    assert p%4==3 and D*D>p
    for a in (9,25):
        if pow(a,D,p)!=1 or any(gcd(pow(a,D//q,p)-1,p)>1 for q in (3,5)):
            return False
    return True

def search():
    sieve=fk.primes_upto(3000);n=0
    for i in range(540,1140):
        for j in range(1,19):
            d=3**i*5**j
            if d<((i+1)*(j+1))**72 or any((2*d+1)%l==0 for l in sieve):continue
            n+=1
            if certificate(i,j):
                print('search',n,i,j)
                return i,j
    raise AssertionError

def actual():
    i,j=619,1
    D=3**i*5**j;p=2*D+1
    assert certificate(i,j) and pow(-3,D,p)==1
    Z=(i+1)*(j+1)
    assert Z**exponent(2,0)<=D
    yes=[k for k in range(1,i+1) if 3**k*Z**exponent(2,1)>D]
    m=min(yes)
    assert yes==list(range(m,i+1))
    assert 2*3**m>Z**2 and 3**m>4
    print('true panel',D.bit_length(),Z,(Z**72).bit_length(),m,len(yes))

if __name__=='__main__':
    assert __debug__
    levels();actual()
    if len(sys.argv)>1:
        assert sys.argv[1]=='search'
        assert search()==(619,1)
