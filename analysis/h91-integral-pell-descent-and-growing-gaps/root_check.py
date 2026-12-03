"""Independent fixed-trajectory cutoff, Pell descent, and growing-band audit."""
from fractions import Fraction as F
from math import gcd, isqrt
from runpy import run_path
d=run_path('h91_first_joint_odd_veto.py')
g=run_path('h91_oriented_relative_norm.py')
E,S=d['E'],d['S']
d['frozen_controls']()
assert d['pell'](E,88)==d['pell'](S,88)==(1,0)
assert d['pell'](E,5)[1]==3 and d['pell'](S,5)==(1,0)
A=9
assert (199*(A+11))%44==(A+11)%44 and 660%44==0
assert 199*199-11*60*60==1 and 10*10-11*3*3==1
assert 10*A%11!=A%11

def gap_params(a,k,m,h,slope):
    assert k*k==a*(11*a+200)
    # Allowed b is 2 mod m; Z is 0 mod 88.
    assert k*k*88*88%(4*k)==0
    divisor=gcd((11*a+100)*m,4*k)
    assert (2*(11*a+100)+18*a-2*k)%divisor==h%divisor
    assert 0<h<=divisor
    # Lower bound h(2P-h) minus upper bound on (100*b-18*a)^2+16*k^2.
    x2=2*h*k*k-(100*slope)**2
    x1=-2*h*(11*a+100)*slope-2*100*slope*18*a
    x0=2*h*18*a-h*h-(18*a)**2-16*k*k
    assert x2>0 and 176*x2+x1>0 and x2*88**2+x1*88+x0>0
    return x2,x1,x0
assert tuple(5*x for x in gap_params(8,48,8,8,F(19,10)))==(3820,-302176,-276800)
assert gap_params(40,160,8,40,F(14))==(88000,-2620800,-872000)
assert gap_params(40,160,32,200,F(30))==(1240000,-10800000,-680000)
for Z in (88,176,264,616,811*88):
    A=50*Z*Z+9
    M=A*A+44
    threshold=isqrt(100*M)
    assert 10*A==threshold and 400*M<(20*A+1)**2
    top=900*Z*Z//11+10
    assert top%8==2 and 11*top<=18*A<11*(top+8)
    test=40*Z*Z+10
    assert test<=top
    x,y=2*Z+3,6*Z-1
    assert x*x+y*y==test and test%5==0
    assert gcd(x,y)==(5 if Z%5==1 else 1)
Z,R,D=12,10,538
A=50*Z*Z+9
M=A*A+44
u0,v0=A+11*R//2,D//2
assert u0*u0-11*v0*v0==M
def transform(u,v,s):
    return 199*u+s*660*v, s*60*u+199*v
for s in (-1,1):
    u,v=u0,v0
    for _ in range(7):
        u,v=transform(u,v,s)
        assert u%44==(A+11)%44 and v%2
    while u*u>100*M:
        w,z=transform(u,v,-1 if v>0 else 1)
        assert 0<w<u and w*w-11*z*z==M
        u,v=w,z
    assert (u,v)==(u0,v0)
assert 11*5770**2+4*A*5770-16==532605604
assert 23078**2<532605604<23079**2
_,_,z=g['recover'](d['W'],12,10,538)
assert sorted(map(abs,z))==[383,1390]
print('PASS: exact cutoff, both seven-step orientations, three polynomial gap bounds and native gcd controls')
