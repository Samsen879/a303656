#!/usr/bin/env python3
"""Subgroup and two-pole controls for the original H91 discriminant."""

from fractions import Fraction as F
from math import gcd, isqrt

A,B=-6160,9487500
AA,BB=12320,-4400
P=(F(3125),F(3125))
T=(F(0),F(0))
PP=(F(1),F(89))


def add(Q,R,a=A):
    if Q is None:
        return R
    if R is None:
        return Q
    x,y=Q
    u,v=R
    b=B if a==A else BB
    if x==u and y+v==0:
        return None
    k=(3*x*x+2*a*x+b)/(2*y) if x==u else (y-v)/(x-u)
    w=k*k-a-x-u
    return w,k*(x-w)-y


def times(n):
    Q,R=None,P
    while n:
        if n&1:
            Q=add(Q,R)
        n//=2
        if n:
            R=add(R,R)
    return Q


def square(x):
    return (x>=0 and isqrt(x.numerator)**2==x.numerator
            and isqrt(x.denominator)**2==x.denominator)


def local_image():
    fail=((2,2,16),(5,3,9),(10,2,16),(11,2,64),
          (22,2,16),(55,2,64),(110,2,16))
    for d,p,m in fail:
        squares={x*x%m for x in range(m)}
        for u,v in [(u,1) for u in range(m)]+[(1,v) for v in range(0,m,p)]:
            assert (d*u**4+AA*u*u*v*v+(BB//d)*v**4)%m not in squares
    print('seven excluded 2-isogeny squareclass cosets:',fail)


def data(Q):
    x,y=Q
    D=x*x+A*x+B
    assert y*y==x*D and y and D!=x
    R=(x*x-B-89*y)/(D-x)
    S=20*y/D
    c=-R*S/20
    assert R*R-11*S*S==c*c+178*c+1 and 2*R*S==-40*c
    return x,y,D,R,S,c


def check_norms():
    for Q,expect,j in ((times(2),1,2),(times(3),5,1),
                       (add(times(3),T),759,0),(add(times(2),T),3795,3)):
        x,y,D,R,S,c=data(Q)
        traces=((-178-2*c+2*R,40+2*S),(-178-2*c-2*R,40-2*S),
                (2+178*c+2*R,-40*c+2*S),(2+178*c-2*R,-40*c-2*S))
        norms=tuple(u*u+11*v*v for u,v in traces)
        assert norms==(48576*(y+x)**2/(x*(x-3036)**2),
                       50000*(y-x)**2/(x*(x-3125)**2),
                       16*x*x*R*R/D,151800000*R*R/D)
        assert square(x/expect) and [i for i,n in enumerate(norms) if square(n)]==[j]


def bden(Q):
    if Q is None:
        raise ValueError('pole')
    D=Q[0].denominator
    b=isqrt(D)
    assert b*b==D
    return b


def pole_control():
    x,y,D,R,S,c=data(times(2))
    V=(y*y/(x*x),y*(1-B/(x*x)))
    assert c==(89*V[0]-V[1])/(V[0]*(V[0]-1))==F(28262555378,85102651917)
    W=add(V,PP,AA)
    assert W[0]==c*c*V[0]
    d1,d2=bden(W),bden(add(V,T,AA))
    assert d1==19*41*103*241 and d2==4401==27*163
    assert c.denominator==d1*d2 and gcd(d1,d2)==1
    assert pow(-11,9,19)==18 and pow(-11,81,163)==1
    assert V==add(PP,PP,AA)
    assert valuation(W[0],19)==-2 and valuation(V[0],19)==0
    assert valuation(add(V,T,AA)[0],163)==-2
    assert add(V,V,AA)[0].denominator%163==0
    assert 16*BB*BB*(AA*AA-4*BB)%19 and 16*BB*BB*(AA*AA-4*BB)%163
    print('first pole, torsion pole denominators:',d1,d2)
    print('first-digit exclusions on nP: n=2 mod',19*3,'or',163*4)


def valuation(x,p):
    n,d=x.numerator,x.denominator
    assert n
    k=0
    while n%p==0:
        n//=p
        k+=1
    while d%p==0:
        d//=p
        k-=1
    return k


def local_limitation():
    for p,n,e in ((2,8,3),(5,10,1),(11,11,1)):
        x,y=times(n)
        assert valuation(x,p)==-2*e and valuation(-x/y,p)==e
        assert 440%n==0 and (440//n)%p
    print('formal depths of [440]P at 2,5,11: 3,1,1 (unit multiples of small controls)')


if __name__=='__main__':
    local_image()
    check_norms()
    pole_control()
    local_limitation()
