#!/usr/bin/env python3
"""Standard-library replay of the whole-phase gap and fixed-X completion."""

from fractions import Fraction as F
from math import gcd, isqrt

K = 1621*2017
TAU = (63496,19137)


def native_thresholds():
    a,b = TAU
    assert a*a-11*b*b == K and gcd(a,11*b) == 1 and gcd(5,K) == 1
    B, lo, hi = 8, F(3,25), F(31,250)
    assert (1-11*F(1,16))/22 < lo*lo < hi*hi
    assert (1-B*hi)/4 == F(1,500)
    assert 28*(hi-lo)/4 == F(7,250)
    assert 500**2 * 88 * 2**179 * K < 2**1200
    assert F(1,4)+hi/2000 < F(13,50)
    assert (1+11*F(13,50)**2)/(1-11*F(13,50)**2) < 9
    assert (F(3,11)+F(1,40))**2 < F(1,11)
    assert F(11*11,44*44) == F(1,16)
    assert 4+F(144,16)<F(144,11)


def cap_and_next(A,m,J,X0,Y0,X,sign):
    """Return the conditional cone cap and next strictly higher ordinate."""
    a,b = TAU
    D = (44*A+isqrt(m)-1)//isqrt(m)
    n,d = D*D*(X-A),11*(X+A)
    j = isqrt(n//d)
    j += j*j*d != n
    s = F(j,D)
    cap = ((X-A)+11*(X+A)*s*s)/(22*s)
    z = (X-X0)//J
    r = z*pow(a,-1,11*b)%(11*b)
    v = (z-a*r)//(11*b)
    YX = Y0+J*(b*r+a*v)
    root2 = F(X*X-A*A-44,11)
    assert root2 < cap*cap < root2+F(m,11)
    y = isqrt(root2.numerator//root2.denominator)
    step = J*K
    yn = sign*YX+step*((y-sign*YX)//step+1)
    assert (X*X-11*yn*yn-A*A-44)%m == 0 and cap < yn
    hit = F(y*y)==root2 and (y-sign*YX)%step == 0
    return hit,yn


def matched_nonfrozen():
    # Same true positive as the earlier signed-factor replay.
    Z = 404641512
    A = 50*Z*Z+9
    M = A*A+44
    X0,Y0 = 14193815121543561700,-3495993995253725755
    x,y = 100147004191479521,-30194223541819868
    a,b = TAU
    assert (5*(a*x+11*b*y),5*(b*x+a*y)) == (X0,Y0)
    assert X0*X0-11*Y0*Y0 == M and X0%44 == 20 and Y0%2 == 1
    m = 5*2017
    J = 88*m
    assert 500**2*J*K < A
    # Exact rational inner angular points inside the universal gap.
    w = F(isqrt((J*2**120)//A),2**60)
    assert F(J,A)*F(999,1000)**2 < w*w <= F(J,A)
    assert F(121,1000)*F(999,1000) > F(3,25)
    assert F(123,1000)<F(31,250)
    vals = []
    for k in (121,122,123):
        t = F(1,4)+k*w/4000
        vals.append((1+11*t*t)/(1-11*t*t))
    left,center,right = vals
    middle = isqrt(M*center.numerator**2//center.denominator**2)
    X = X0+J*((middle-X0+J//2)//J)
    assert X == 44208392633432041980 and left*left*M<X*X<right*right*M
    assert X%44 == 20 and A<X<=10*A and (X-X0)%J==0
    R = 2*((X-A)//11)
    assert R == 6549391813045406322 and R%8==2
    r = 11*R*R+4*A*R-16
    assert isqrt(r)**2 != r
    assert [cap_and_next(A,m,J,X0,Y0,X0,s)[0] for s in (1,-1)] == [False,True]
    neg = [cap_and_next(A,m,J,X0,Y0,X,s) for s in (1,-1)]
    assert neg == [(False,13098784830110131165),(False,13098785909193935355)]
    print('nonfrozen true X, gap X, two strict upper ordinates:',X0,X,neg)


if __name__=='__main__':
    native_thresholds()
    matched_nonfrozen()
