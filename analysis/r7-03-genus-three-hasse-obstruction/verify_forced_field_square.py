#!/usr/bin/env python3
"""Exact independent checks for the R7-03 quartic ideal descent.

No CAS, point search, factor database, or elliptic-curve implementation.
The all-quantifier proof is in FORCED_FIELD_SQUARE.md; this replay checks its arithmetic
identities and exact controls, not merely finite numerical evidence.
"""
from fractions import Fraction as F
from math import gcd, isqrt

def add(x,y): return x[0]+y[0],x[1]+y[1]
def mul(x,y): return x[0]*y[0]-11*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def norm(x): return x[0]*x[0]+11*x[1]*x[1]
def div(x,y):
    z=mul(x,(y[0],-y[1])); return z[0]/F(norm(y)),z[1]/F(norm(y))
def qsquare(x):
    x=F(x)
    return x>=0 and isqrt(x.numerator)**2==x.numerator and isqrt(x.denominator)**2==x.denominator
def quartic(m): return 3036*m**4-6160*m*m+3125
def eta_f(a,b): return 1518*a*a-1540*b*b,5*b*b

eta=(-22,5)
assert norm(eta)==759==3*11*23
assert F(1,4)+F(11,16)==F(15,16)<1
for u in range(4):
    for v in range(4):
        # omega^2=omega-3
        assert ((u*u-3*v*v)%4,(2*u*v+v*v)%4)!=(3,0)

# Polynomial identities: independent coefficient arithmetic, no CAS.
def pmul(a,b):
    z=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):z[i+j]+=x*y
    return z
Q=[2245,-4400,2156]
lhs=pmul(Q,Q)
for i,x in enumerate([3125,0,-6160,0,3036]):lhs[i]-=x
assert lhs==[1100*x for x in pmul([-1,3,-3,1],[-4579,4223])]
assert 3036*11**4==44450076 and 6160*11**2==745360

def lift(m,w):
    A=10*(m*m+1); B=45-44*m*m; D=11*A*A+B*B
    X=(220*A*m*m+B*m*w)/D
    Y=(20*B*m*m-A*m*w)/D
    assert A*X+B*Y==20*m*m
    assert B*X-11*A*Y==m*w
    assert X*X+11*Y*Y==m*m
    return X,Y,(X+m)/22

for a,b,n,p,q in ((1,1,1,1,0),(4579,4223,158778401,4401,-3560)):
    assert gcd(a,b)==gcd(p,q)==1
    assert a%2==b%2==n%2==p%2==1 and q%8==0
    assert a%3 and b%3 and a%5 and b%11 and b%23 and p%11
    assert n*n==3036*a**4-6160*a*a*b*b+3125*b**4
    ff=eta_f(a,b)
    beta=(45*b*b-44*a*a,10*(b*b-a*a))
    assert norm(ff)==759*n*n and div(ff,eta)==beta
    assert mul((p,q),(p,q))==beta and norm((p,q))==n
    assert p*q==5*(b*b-a*a)
    assert a*a==p*p-9*p*q-11*q*q
    assert b*b==p*p-F(44,5)*p*q-11*q*q
    for sign in (-1,1):
        m=F(a,b); w=F(sign*n,b*b)
        assert w*w==quartic(m)
        X,Y,gate=lift(m,w)
        assert not qsquare(gate)

assert lift(F(1),F(1))[2]==F(1,11)
assert lift(F(1),F(-1))[2]==F(400,4401)
assert 4579==19*241 and 4223==41*103
for p in (19,241,41):
    assert pow(-11%p,(p-1)//2,p)==p-1

# Negative controls: the nearby m=2 is not a point; changing the
# 3036 coefficient destroys the norm identity at the real control.
assert not qsquare(quartic(F(2)))
a,b=4579,4223
assert norm(eta_f(a,b))!=759*(3037*a**4-6160*a*a*b*b+3125*b**4)
print('PASS: Euclidean bound, unit-sign exclusion, coefficient identities.')
print('PASS: two genuine quartic controls, both w signs, forced H squares.')
print('PASS: all four original rational-square gates fail at these controls.')
print('PASS: nontrivial control fails the independent H-norm gate.')
print('PASS: negative controls reject a nonpoint and a perturbed coefficient.')
