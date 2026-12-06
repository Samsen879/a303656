#!/usr/bin/env python3
"""Integer descent and excluded growing bands for the oriented H91 norm.

Run with python3 -uB h91_integral_norm_descent.py beside the two pinned files.

For A=50Z^2+9 put M=A^2+44=25W. For admissible R,D put u=A+11R/2,
v=D/2. The conic is u^2-11v^2=M, u>0, u=A+11 mod 44, and v odd.
Conversely these conic conditions recover R=2(u-A)/11>0 and D=2v.
The orientation here is always the previous positive A+2sqrt(-11).
The totally positive unit lambda=10+3sqrt(11) changes u mod 11 to -u
and makes v even. Its square acts by (199u+660v,60u+199v), preserving
u mod 44 and odd v. For z=u+sqrt(11)v, the old height is equivalent
to lambda^-1 <= z/sqrt(M) <= lambda. If outside this interval, multiply
by lambda^(-2) for v positive or by lambda^2 for v negative. This strictly
decreases u, since it decreases |log(z/sqrt(M))|. All operations are exact.
The target cutoff in this interval is u <= 10sqrt(M). For A>=440,
10A <= 10sqrt(M) < 10A+1/2, hence u <= 10A is exact. Literal Z is a
positive multiple of 88, so the last R=2 mod 8 within 11R<=18A is
Rmax=900Z^2/11+10. The next admissible R exceeds 18A/11.

To prune at R=aZ^2+b, let k^2=a(11a+200), P=k^2 Z^2+(11a+100)b+18a,
T=100b-18a. Completion yields P^2-k^2 D^2=T^2+16k^2 exactly. In our
bands P>0. If D is integral, |D|=2 mod 4 and H=P-k|D| is positive,
at most P, and H=P-2k mod 4k. Let h be the least positive residue of
P-2k mod 4k. Then h<=P and H(2P-H)>=h(2P-h). Thus the condition
T^2+16k^2 < h(2P-h) excludes an integral D. If h>P, exclusion is direct.

The coefficient pairs (a,k)=(8,48),(40,160) have k divisible by 4,
so h is read from b alone. For b=2+8i the h tables in i order are
(40,8,168,136,104,72) and (200,40,520,360). The code proves the
uniform bands by bounding |b|<=cZ, using their minimum h (or the
chosen residue's h), and checking a rational quadratic inequality
and its monotonicity for all Z>=88. The excluded R all lie within
the actual height cutoff. The bands do not decide other R.
"""
from fractions import Fraction
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path


def load_pinned(name, digest):
    path = Path(__file__).with_name(name + '.py')
    assert sha256(path.read_bytes()).hexdigest() == digest
    return run_path(str(path), run_name=name)


def norm_data(z, r):
    a = 50*z*z + 9
    return a, 11*r*r + 4*a*r - 16


def unit_step(u, v, direction):
    return 199*u + direction*660*v, direction*60*u + 199*v


def descend(a, r, d):
    assert r > 0 and r % 8 == 2 and d % 4 == 2
    u, v = a + 11*(r//2), d//2
    m = a*a + 44
    assert u*u - 11*v*v == m
    while u*u > 100*m:
        previous = u
        u, v = unit_step(u, v, -1 if v > 0 else 1)
        assert 0 < u < previous
        assert u*u - 11*v*v == m
        assert (u-a) % 44 == 11 and v % 2 == 1
    r, d = 2*((u-a)//11), 2*v
    assert r > 0 and (11*r+2*a)**2 <= 400*m
    return r, d


def gap_residue(a, k, b):
    return ((11*a+100)*b + 18*a - 2*k - 1) % (4*k) + 1


def prove_band(a, k, h, c):
    assert k*k == a*(11*a+200) and k % 4 == 0
    # Lower bound on h(2P-h) minus upper bound on T^2+16k^2.
    q2 = 2*h*k*k - 10000*c*c
    q1 = -2*h*(11*a+100)*c - 3600*a*c
    q0 = h*(36*a-h) - (18*a)**2 - 16*k*k
    assert q2 > 0 and 176*q2+q1 > 0
    assert q2*88**2 + q1*88 + q0 > 0
    # P>=h and, for z>=88, 0<R<=Rmax.
    assert k*k*88 - (11*a+100)*c > 0
    assert 88*(k*k*88 - (11*a+100)*c) + 18*a >= h
    assert 88*a > c and 88*(900-11*a) > 11*c


def check_gap(z, a, k, b):
    r = a*z*z+b
    assert r > 0 and r % 8 == 2
    aa, q = norm_data(z,r)
    p = k*k*z*z+(11*a+100)*b+18*a
    s = (100*b-18*a)**2+16*k*k
    h = gap_residue(a,k,b)
    assert p*p-k*k*q == s
    assert h <= p and s < h*(2*p-h)
    assert aa >= 440 and 11*r <= 18*aa
    assert isqrt(q)**2 != q
    return r, q


def main():
    src = load_pinned('h91_first_joint_odd_veto',
                      'd7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c')
    oriented = load_pinned('h91_oriented_relative_norm',
                           '92bc80750b7d8bee8c41e09ce315580c2d151b0a594e786d504e1c9590e65975')
    src['frozen_controls']()
    assert src['pell'](src['S'],88) == (1,0)
    assert src['pell'](src['E'],88) == (1,0)
    assert src['pell'](src['S'],5) == (1,0)
    assert src['pell'](src['E'],5)[1] == 3
    assert src['E'] > 0 and src['S'] > 0

    for a,k,table,c in ((8,48,(40,8,168,136,104,72),Fraction(19,10)),
                        (40,160,(200,40,520,360),Fraction(14))):
        assert tuple(gap_residue(a,k,2+8*i) for i in range(len(table))) == table
        assert (11*a+100)*8*len(table) % (4*k) == 0
        prove_band(a,k,min(table),c)
        print('square-lead band',a,k,'width',c,'h residues',table)
    prove_band(40,160,200,Fraction(30))
    assert all(gap_residue(40,160,2+32*i) == 200 for i in (0,1))

    # Same small integer Z, with 5 dividing R in both positive and negative controls.
    z,r,d = 12,10,538
    a,_ = norm_data(z,r)
    x,y,g = oriented['recover'](src['W'],z,r,d)
    assert x == (-81,26) and y == (1,3) and g == (1390,383)
    ur,vr = a+11*(r//2),d//2
    for direction in (-1,1):
        u,v = ur,vr
        for _ in range(7):
            u,v = unit_step(u,v,direction)
        assert u*u > 100*(a*a+44)
        assert descend(a,2*((u-a)//11),2*v) == (r,d)
    assert (10*ur+33*vr) % 11 == -a % 11 and (3*ur+10*vr) % 2 == 0
    neg,q = check_gap(z,40,160,10)
    assert neg == 5770 and neg % 5 == 0
    print('same-Z controls',z,'positive',r,d,g,'excluded',neg,q)

    # Materializable ordinary Pell control, not a literal E+St point.
    _, z = src['GAMMA']
    check_gap(z,8,48,2)
    check_gap(z,40,160,10)
    check_gap(z,40,160,130)
    print('one actual unfolded Pell step',z,'passes the gap checks')


if __name__ == '__main__':
    main()
