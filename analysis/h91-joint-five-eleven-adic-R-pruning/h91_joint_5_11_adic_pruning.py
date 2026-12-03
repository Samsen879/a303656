#!/usr/bin/env python3
"""Exact 5/11-adic candidate-R counts for the frozen positive H91 chart.

For fixed Z put A=50Z^2+9, W=100Z^4+36Z^2+5, F(R)=11R^2+4AR-16,
R=2+8j. The original Pell residues give Z=8 mod 25 and 0 mod 11.

Since F(r)-F(s)=(r-s)(11(r+s)+4A) and 11 does not divide A,
F induces a bijection modulo every 11^b. F(R) is an 11-adic square
iff zero or its depth e is even and its leading unit is a square.
There are five R classes modulo 11^(e+1) at each e=0,2,4,...,
so the local measure is (5/11)/(1-1/121)=11/24. The tail e>L is
one class modulo 11^(L+1). The 11-adic root is 9 mod 11 and 53 mod
121 on the frozen orbit. Its lift and all square shells are read
by the unit derivative 4A modulo 11.

For the 5-adic component, F(R)=(R-2)^2 mod 5. At R=2 mod 5,
put U=(A+11R/2)/5. Then 11F=100(U^2-W), with W=4 mod 5.
U=0 mod 5 passes, U=+-1 fails. At U=+-2 select the square root
rho of W matching U mod 5. The other factor is a square unit,
so the even depth e>=2 shells admit two unit digits per sign.
After depth K the two tail classes have modulus 5^(K+2). Hence
the 5-adic passing measure is 4/5+1/25+sum_{e even>=2}4/5^(e+2)
=127/150. The variable j= (R-2)/8 keeps all moduli unchanged.

At each fixed Z match the actual residue classes by ordinary CRT.
Every pair gives one disjoint class of product modulus, so the
joint expected count is 1397*N/3600 on N consecutive j. For the
least K,L>=0 with 5^(K+2),11^(L+1)>=N respectively, cut at depth
K and L. The 5-table has 5+4*floor(K/2) retained disjoint classes,
the 11-table has 5*(1+floor(L/2)). Every CRT class contributes
less than one unit of count error. Omitted tails at 5 and 11
contain at most 2 and 1 positions respectively and at most the
same total expected mass. This gives an absolute discrepancy at
most the product of table sizes plus 3. At 11 alone it is the
11-table size plus 1. The code also counts the clipped CRT tables
exactly and returns an interval of width at most 3 for the true
joint count. No independence over t or norm-witness claim is made.
"""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from runpy import run_path


def a(z):
    return 50*z*z + 9


def w(z):
    return 100*z**4 + 36*z*z + 5


def f(z, r):
    return 11*r*r + 4*a(z)*r - 16


def depth_limit(p, offset, size):
    depth, modulus = 0, p**offset
    while modulus < size:
        depth += 1
        modulus *= p
    return depth, modulus


def root5(z, depth):
    value = w(z)
    assert value % 5 == 4 and depth >= 1
    r, modulus = 2, 5
    for _ in range(1, depth):
        digit = (value-r*r)//modulus * pow(2*r, -1, 5) % 5
        r += digit*modulus
        modulus *= 5
    assert (r*r-value) % modulus == 0
    return r


def root11(z, depth):
    inverse = pow(4*a(z), -1, 11)
    r, modulus = 16*inverse % 11, 11
    for _ in range(1, depth):
        digit = (-f(z,r)//modulus) * inverse % 11
        r += digit*modulus
        modulus *= 11
    assert f(z,r) % modulus == 0
    return r


def classes5(z, depth):
    rho = root5(z,depth+1)

    def convert(u, m):
        return (10*u-2*a(z))*pow(11,-1,m) % m, m

    known = [(r,5) for r in (0,1,3,4)] + [convert(0,25)]
    for e in range(2,depth+1,2):
        known.extend(convert(sign*rho+5**e*d,5**(e+2))
                     for sign in (-1,1) for d in (1,4))
    unseen = [convert(sign*rho,5**(depth+2)) for sign in (-1,1)]
    return known, unseen


def classes11(z, depth):
    inverse = pow(4*a(z),-1,11)
    rho = root11(z,depth+1)
    known = []
    for e in range(0,depth+1,2):
        m = 11**(e+1)
        known.extend(((rho+11**e*d*inverse)%m,m) for d in (1,3,4,5,9))
    return known, [(rho,11**(depth+1))]


def count_class(lo, hi, row):
    r,m = row
    j = (r-2)*pow(8,-1,m) % m
    return (hi-j)//m - (lo-1-j)//m


def merge(left, right):
    r,m = left
    s,n = right
    return r+m*((s-r)*pow(m,-1,n) % n), m*n


def count_joint(z, lo, hi):
    assert lo <= hi
    size = hi-lo+1
    k,_ = depth_limit(5,2,size)
    ell,_ = depth_limit(11,1,size)
    pass5,tail5 = classes5(z,k)
    pass11,tail11 = classes11(z,ell)
    low = sum(count_class(lo,hi,merge(c,d)) for c in pass5 for d in pass11)
    extra = sum(count_class(lo,hi,merge(c,d)) for c in tail5 for d in pass11+tail11)
    extra += sum(count_class(lo,hi,merge(c,d)) for c in pass5 for d in tail11)
    assert 0 <= extra <= 3
    return low,low+extra,len(pass5)*len(pass11)+3


def read(n, p):
    assert n
    depth = 0
    while n % p == 0:
        n //= p
        depth += 1
    return depth,n%p


def locally_square(n, p):
    e,d = read(n,p)
    return e%2 == 0 and pow(d,(p-1)//2,p) == 1


def source(name, expected):
    path = Path(__file__).with_name(name + '.py')
    assert sha256(path.read_bytes()).hexdigest() == expected
    return run_path(str(path),run_name=name)


def main():
    s = source('h91_first_joint_odd_veto',
               'd7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c')
    ori = source('h91_oriented_relative_norm',
                 '92bc80750b7d8bee8c41e09ce315580c2d151b0a594e786d504e1c9590e65975')
    s['frozen_controls']()
    e,step,pell = s['E'],s['S'],s['pell']
    assert pell(step,275) == (1,0)
    z_at_e = pell(e,275)[1]
    assert z_at_e % 25 == 8 and z_at_e % 11 == 0
    assert root11(z_at_e,2) == 53
    assert ori['recover'](w,12,10,538)[2] == (1390,383)
    assert Fraction(127,150)*Fraction(11,24) == Fraction(1397,3600)

    for t,r,v5,v11 in ((0,442,(4,3),(0,1)),(2,442,(4,1),(0,1)),
                       (0,130,(0,4),(1,10)),(0,658,(0,1),(3,10)),
                       (0,1626,(0,1),(2,2)),(0,2594,(0,4),(2,4))):
        z = pell(e+step*t,5**5*11**4)[1]
        q = f(z,r)
        assert r%8 == 2 and read(q%5**5,5) == v5 and read(q%11**4,11) == v11
        print('literal t, R, reads at 5 and 11:',t,r,v5,v11)

    for t,lo,hi in ((0,0,449),(2,37,487),(0,201,1700)):
        q5,q11 = 5**8,11**8
        z = pell(e+step*t,q5*q11)[1]
        low,high,error = count_joint(z,lo,hi)
        exact = 0
        for j in range(lo,hi+1):
            q = f(z,2+8*j)
            assert q%q5 and q%q11
            exact += locally_square(q,5) and locally_square(q,11)
        assert low <= exact <= high
        assert abs(exact-Fraction((hi-lo+1)*1397,3600)) <= error
        print('literal t, j interval, low/exact/high:',t,(lo,hi),(low,exact,high))


if __name__ == '__main__':
    main()
