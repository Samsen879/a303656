#!/usr/bin/env python3
"""Verify the exact H-square seed, group periods and opposite local gates."""
from fractions import Fraction as F
from math import gcd, isqrt

A, B = -6160, 3080**2+1100
P = (3125,3125)
Q0 = (F(63656543676,17833729), F(-2207312561271444,75311837567))


def poly(x):
    return x*(x*x+A*x+B)


def add(P,Q,p):
    if P is None:
        return Q
    if Q is None:
        return P
    x,y = P
    u,v = Q
    if x==u and (y+v)%p==0:
        return None
    if x==u:
        d = (3*x*x+2*A*x+B)*pow(2*y,-1,p)%p
    else:
        d = (v-y)*pow(u-x,-1,p)%p
    w = (d*d-A-x-u)%p
    R = w,(d*(x-w)-y)%p
    assert R[1]**2%p==poly(R[0])%p
    return R


def good(p):
    return 16*B*B*(A*A-4*B) % p != 0


def leg(x,p):
    x = pow(x%p,(p-1)//2,p)
    return -1 if x==p-1 else x


def read(t,p):
    t=F(t)
    return t.numerator*pow(t.denominator,-1,p)%p


assert P[1]**2==poly(P[0]) and Q0[1]**2==poly(Q0[0])
x,y=Q0
D=(x-3080)**2+1100
S=20*y/D
V=(x-3080)*S*S/10-20
R=(20*V-1780*S)/(400-S*S)
c=-R*S/20
assert V*V==400+12320*S*S-11*S**4
assert (R,S,c)==(F(4401,178),F(-386742340,158778401),F(85102651917,28262555378))
assert c>0 and (R*R-11*S*S,2*R*S)==(c*c+178*c+1,-40*c)

for p,expected in ((7,8),(19,18)):
    assert good(p)
    assert p+1+sum(leg(poly(x),p) for x in range(p))==expected
assert gcd(8,18)==2 and P[1]!=0

for p,step,r10,r11,z,ct,delta,sign in (
    (37,14,11,14,13,8,13,-1),
    (1721,434,231,814,217,24,598,1)
):
    assert all(p%d for d in range(2,isqrt(p)+1)) and good(p) and 434%step==0
    Pmod=tuple(read(t,p) for t in P)
    Qmod=tuple(read(t,p) for t in Q0)
    assert Qmod[1]**2%p==poly(Qmod[0])%p
    T=None
    for i in range(1,step+1):
        T=add(T,Pmod,p)
        assert (T is None)==(i==step)
    assert read(D,p) and read(400-S*S,p)
    assert r10*r10%p==10 and r11*r11%p==11
    G=z**8+356*z**6+49286*z**4+356*z*z+1
    Gp=8*z**7+2136*z**5+197144*z**3+712*z
    assert G%p==0 and Gp%p
    assert read(c,p)==ct and (z*z-ct)%p==delta and leg(delta,p)==sign
assert 702**2%1721==598
print("Seed H-square identity, non-torsion and exact periods 14 and 434 verified.")
print("Entire reduced coset: actual fiber square at 1721 and nonsquare at 37.")
