"""Here: python3 -I -B -S code/scalar.py"""
from fractions import Fraction as F
from math import isqrt,prod,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path('../../wave4/tools').resolve()))
import fibrekit as fk

def ceil4(x):
    # Return the least m with x <= m^4, for a positive rational x.
    t=isqrt(isqrt(int(x)))
    return t+(t**4<x)

def roots(x,scale=2**120):
    return F(ceil4(x*scale**4),scale)

def two_neg(x,scale=2**120):
    # rigorous upper bound for 2**(-x).
    a,b=x.numerator,x.denominator
    q,r=divmod(a,b)
    l=0;u=scale
    y=scale**b
    while u-l>1:
        m=(l+u)//2
        if m**b<<r>=y:u=m
        else:l=m
    return F(u,scale*2**q)

def factors():
    primes=fk.primes_upto(31)
    s=prod(1+F(175,81*p) for p in primes[1:])
    v=prod(1-F(13,14*p) for p in primes)
    assert s<8 and v<F(18,100)
    assert 31*13**48<14**48
    assert 30**5*2**42<3**42
    assert F(24,125)*F(5,16)>F(5,84)
    diff=F(5,78)-F(5,84)
    assert F(5,78)-768*diff < -3
    assert F(41,16*8)+F(3,32)<F(3,2)
    assert F(7,26)*F(16,21)+F(31,78)*2==1
    d=F(5,84)-F(3,4*96)
    assert d==F(139,2688)
    g=F(97,100)
    z=F(785,784)**4*two_neg(d)
    assert z<g
    print('Euler small, large and ratio upward x1e12',*(ceil(x*10**12) for x in (s,v,z)))
    print('J, bound x2^100 up, smaller than 2^(-e)')
    for j,e in ((768,13),(896,19),(1024,25),(1280,37),(2048,74)):
        t=F(18,100)*(1+F(j,16))
        a=20*roots(2**16*8*t**15)
        price=a*two_neg(d*j)/(1-g)
        print(j,ceil(price*2**100),e)
        assert price*2**e<1
    assert 10**15<2**37*(2*10**14-max(199999990193755,199999998261572,199999997910436,199999992414366))
def local():
    # Formal powers, not primes. Test the two exponents in (890) after
    # raising to the common multiple 336 of 16, 3 and 84.
    trials=[0,0,0]
    for j in (768,896,1024,1280,2048):
        X=1<<j
        for e in (1,2,4,7,8,12,15,16,18,22,23,24,25,30,32,33,41,48,50,52,58,64,70,90,96):
            for f in (1,5,10,14,18,20,23,24,25,26,31,35,40,47,50,55,64,76,80,88,92,98):
                if e+f>=100:continue
                C=2**(j*e//100)-1
                u=2**(j*f//100)-1
                M=(X//(C*u)|1)*C*u
                if M>=X:M-=2*C*u
                assert X//2<M<X
                P=C*C*u
                D=M//C
                Z=max(C**441,P**168)
                assert (8**336*P**224)*X**20<=Z*M**112
                trials[0]+=1
                if C**125>X**24:
                    assert C**336*X**20<=Z
                    trials[1]+=1
                if 400*P*P>M:
                    assert (2*C)**336*X**20<=Z*3**336
                    trials[2]+=1
                assert P<=C*M and D%u==0
    print('formal, zero, nonzero',*trials)
if __name__=='__main__':
    factors()
    local()
