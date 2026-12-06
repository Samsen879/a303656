#!/usr/bin/env python3
"""All-depth 5-adic pruning on the original positive H91 orientation.

R=2 mod 8 throughout. Let A=50Z^2+9, W=100Z^4+36Z^2+5 and
F=11R^2+4AR-16. Native Z=8 mod 25, so W=4 mod 5.
F=(R-2)^2 mod 5. Off R=2 mod 5 the derivative in the square
root D is a unit, so the condition is unobstructed over Z_5.
In the remaining branch write U=(A+11R/2)/5. Then
    11F=25(U^2-W)*4.
The factor 4/11 is a square unit at 5. For U=0 mod 5, U^2-W
is a square unit. For U=+-1 it is a nonsquare unit. For U=+-2
let rho be the unique sqrt(W) with rho=2 mod 5 and select its
sign to match U. The complementary factor U+signed_rho is 4
or 1 mod 5. Hence only even positive depths e of U-signed_rho
with leading digit 1 or 4 allow a square. Equality is allowed
over Z_5, though W lies between (10Z^2+1)^2 and (10Z^2+2)^2
for every positive integer Z, so integer U never equals a root.

For a fixed Z and R=2+8j, the two sign branches have two allowed
classes each at any even e>=2, of modulus 5^(e+2) in j. Their
measure plus regular classes is 4/5+1/25+sum_{e even>=2}4/5^(e+2)
=127/150. For N consecutive j, cap the depth at the least K>=0
with 5^(K+2)>=N. Each retained class differs from its proportional
count by less than 1. The two higher-depth classes each contain
at most one j and their expected surviving mass is at most 2.
The absolute discrepancy is bounded by 7+4*floor(K/2).
This is a candidate-R count for each frozen Z. It does not count
integer norms, witness targets, or any all-prime survival.
"""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from runpy import run_path


def w(z):
    return 100*z**4 + 36*z*z + 5


def a(z):
    return 50*z*z + 9


def square_rhs(z, r):
    return 11*r*r + 4*a(z)*r - 16


def five_read(n):
    assert n
    e = 0
    while n % 5 == 0:
        e += 1
        n //= 5
    return e, n % 5


def hensel_root(value, exponent):
    assert exponent >= 1 and value % 5 == 4
    root, modulus = 2, 5
    for _ in range(1, exponent):
        carry = ((value-root*root)//modulus) % 5
        root += modulus * (carry*pow(2*root, -1, 5) % 5)
        modulus *= 5
        assert (root*root-value) % modulus == 0
    return root


def count_class(lo, hi, r_class, modulus):
    j_class = (r_class-2)*pow(8, -1, modulus) % modulus
    return (hi-j_class)//modulus - (lo-1-j_class)//modulus


def interval_count(z, lo, hi):
    """Return lower and upper local survivor counts on lo<=j<=hi."""
    assert lo <= hi and w(z) % 5 == 4
    count = hi-lo+1
    k = 0
    while 5**(k+2) < count:
        k += 1
    u_to_r = lambda u, m: (10*u-2*a(z))*pow(11, -1, m) % m
    low = sum(count_class(lo,hi,r,5) for r in (0,1,3,4))
    low += count_class(lo,hi,u_to_r(0,25),25)
    rho = hensel_root(w(z),k+1)
    for e in range(2,k+1,2):
        m = 5**(e+2)
        for sign in (-1,1):
            for digit in (1,4):
                low += count_class(lo,hi,u_to_r(sign*rho+5**e*digit,m),m)
    tail_modulus = 5**(k+2)
    high = low + sum(count_class(lo,hi,u_to_r(sign*rho,tail_modulus),tail_modulus)
                     for sign in (-1,1))
    assert high-low <= 2
    return low,high,k


def check_source(name, expected):
    path = Path(__file__).with_name(name + '.py')
    assert sha256(path.read_bytes()).hexdigest() == expected
    return run_path(str(path), run_name=name)


def main():
    s = check_source('h91_first_joint_odd_veto',
                     'd7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c')
    ori = check_source('h91_oriented_relative_norm',
                       '92bc80750b7d8bee8c41e09ce315580c2d151b0a594e786d504e1c9590e65975')
    s['frozen_controls']()
    e,step,pell = s['E'],s['S'],s['pell']
    assert pell(step,25) == (1,0) and pell(e,25)[1] == 8
    z = 8
    rho = hensel_root(w(z),2)
    assert rho == 22
    assert (10*rho-2*a(z))*pow(11,-1,125) % 125 == 107
    assert (-10*rho-2*a(z))*pow(11,-1,125) % 125 == 67
    assert [((a(z)+18*r)%25)//5 for r in (2,7,12,17,22)] == [4,2,0,3,1]

    for t,r,residue,read in ((0,2,1950,(2,3)),(0,10,1319,(0,4)),
                             (0,42,375,(3,3)),(0,442,1875,(4,3)),
                             (2,442,625,(4,1))):
        z = pell(e+step*t,3125)[1]
        got = square_rhs(z,r) % 3125
        assert r % 8 == 2 and got == residue and five_read(got) == read
        print('literal t, R, F mod 3125, depth and unit:',t,r,got,read)

    assert ori['recover'](w,12,10,538)[2] == (1390,383)
    assert Fraction(4,5)+Fraction(1,25)+Fraction(4,625)/(1-Fraction(1,25)) == Fraction(127,150)
    for z,lo,hi in ((12,0,449),(2933,0,1499),(2758,37,487)):
        low,high,k = interval_count(z,lo,hi)
        brute = sum(d%2 == 0 and unit in (1,4)
                    for d,unit in (five_read(square_rhs(z,2+8*j))
                                   for j in range(lo,hi+1)))
        assert low <= brute <= high
        assert abs(brute-Fraction(127*(hi-lo+1),150)) <= 7+4*(k//2)
        print('finite j interval, low/exact/high:',(lo,hi),(low,brute,high))


if __name__ == '__main__':
    main()
