#!/usr/bin/env python3
"""Replay in wall-20261223: python3 -I -B -S code/inflation.py"""
from fractions import Fraction as F
from math import prod

def exact_at(value,last,disc):
    # A tiny, strictly positive initial delta chosen by specifying I_0.
    base=1+F(1,10**80)
    v=value/base
    factors=[]
    while v>F(3,2):
        factors.append(F(4,3))
        v*=F(3,4)
    factors.append(v)
    assert all(1<t<2 for t in factors) and prod(factors)*base==value
    gates=[1-1/y for y in factors]+[last]
    if last<F(1,2):
        gates.append(F(1,2))
    survival=F(1)
    inflation=base
    charge=F()
    rounded=F()
    before=F()
    # Upper rounding envelope with q >= 10**60.
    for j,d in enumerate(gates):
        a=d*2
        k=1/(4*d*(1-d))
        saving=F()
        if j==len(factors):
            assert d==last and inflation==value
            saving=disc
        c=k*inflation*survival
        charge+=c*a*a
        rounded+=c*(1-saving)*(a+F(2,10**60))**2
        before+=c*(a+F(2,10**60))**2
        survival*=1-a
        inflation/=1-d
    assert charge==base and survival==0
    assert rounded*base+F(1,10**60)<1<before
    return len(gates),1-rounded


def first(r,bits):
    m=2**r
    l=2**(bits*r)
    a=F(m,l)
    d=a/2
    factor=1+F(100*r,2**(30*r))
    root=a*a/(4*d*(1-d))
    rest=(1-a+F(1,l))/(1-d)
    assert root==a/(2-a)
    assert root+rest==1+F(1,l)/(1-d)
    c=F(1,10**12)
    after=(1-c)*root+factor*rest+F(1,2**(10*r))
    assert after<1 and (1-after)>a*c/3
    # With a single line the first-order correction goes the other way.
    tiny=F(1,l)
    assert (1-c)*tiny/(2-tiny)+1/(1-tiny/2)>1


def sizes():
    r=2**128
    # Logarithmic checks, without allocating the formal Q or X.
    t=r//1024
    assert 8*2**64*r**3<r**4
    assert (5*r**4).bit_length()+3*t+10<r//64
    assert (16*t).bit_length()+r//4<r//3
    assert 2*r+t<21*r//10 and (5**3<2*4**3)
    assert 24*r+100*r+8-r*r*(2**32)//2<-10*r
    # In (HT2), 2*T*2^(-r/2) after the prime weights and phi conversion.
    assert (16*t).bit_length()<r//6


if __name__=="__main__":
    checks=[]
    for v in map(F,("1001/1000","5/4","3/2","2","81/40","5","100","1024")):
        for last in map(F,("1/100","1/5","1/4","1/2")):
            checks.append(exact_at(v,last,F(1,10**12)))
    print("interior",len(checks),"longest",max(k for k,x in checks),
          "minimum gap",float(min(x for k,x in checks)))
    for r in (64,128,256,1024):
        for bits in (4,5,6,7,8):
            first(r,bits)
    sizes()
    print("first 20, layers and sizes PASS")
