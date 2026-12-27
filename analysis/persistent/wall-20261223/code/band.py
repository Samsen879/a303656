#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/band.py"""
from fractions import Fraction as F

a = F(7,1000)
b = F(1,10**8)
y = F(2349,10**5)
beta = F(453,1000)
lo = F(45299,10**5)
hi = beta
N = 512
S = 10**30


def flo(x):
    return x.numerator//x.denominator


def lnunit(x):
    assert 1<=x<=2
    t = (x-1)/(x+1)
    return 2*sum(t**j/j for j in range(1,65,2))


def lnlo(x):
    v=0
    while x>2:
        x/=2
        v+=1
    return v*lnunit(F(2))+lnunit(x)


def selberg():
    h = flo(N*y/a)
    weights=[0]+[flo(S*lnlo(a/(b*N) if j==1 else F(j,j-1))) for j in range(1,N+1)]
    coeff=[flo(S*b/a)]
    for n in range(1,h+1):
        u = sum(j*weights[j]*coeff[n-j] for j in range(1,min(n,N)+1))
        coeff.append(u//(S*n))
    print("Selberg cumulative lower",N,h,sum(coeff),"/",S,flush=True)
    assert sum(coeff)*1000>992*S
    assert hi+2*y<F(1,2)


def numeric():
    t=F(57,100)
    assert t*(1+t+t*t/2+t**3/6)>1
    small=F(1,200000)
    band=F(46790,10**6),F(47212,10**6)
    assert band[0] < F(499799,10**6)-hi-F(1,10**6)-small-F(1,10**6)
    assert band[1] > F(500201,10**6)-lo
    assert band[0]>2*a and 1-hi-band[1] > F(49,100)
    # sup F(t)/p0 - 1 for t>=.49, from exp(-t/a+2).
    assert F(49,100)/a==70
    assert (F(8,3))**68>10**9*(a/b)**2
    err = F(1,10**9)
    gap=(band[1]-band[0])*t/a*(1+err)
    r=1-hi
    d=1-lo-beta
    v=a/(r-beta)
    # Upper bound on exp(v) by 1+v+v^2/(2(1-v)).
    ex = 1+v+v*v/(2*(1-v))
    big = d*ex/r+d*d*(ex-F(1,2))/(r*beta)
    # Use P8 at q times at most 6 tiny primes.  For each of them
    # the log/phi sum is bounded by 2b in the limit.
    dust = 16*203*64*(b/small)**6*a/b
    left = F(4001,1000)*(1-err-big-gap)-F(3001,992)-dust
    print("large, gap, dust, net (x 10^9, rounded down)",
          [flo(x*10**9) for x in (big,gap,dust,left)])
    print("prime lower coefficient x 1e15", flo(left*b/a*lnlo(hi/lo)*10**15/4))
    assert left>F(1,100)
    assert F(1,100)*b/a*lnlo(hi/lo)/4>F(1,2*10**13)
    assert F(10**5,24999) < F(4001,1000)
    assert F(1,4)+hi+6*b<1


if __name__=="__main__":
    selberg()
    numeric()
