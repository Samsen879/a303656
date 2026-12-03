#!/usr/bin/env python3
"""All-prime square test and exact inert-content reduction on frozen H91.

A=50Z^2+9, W=100Z^4+36Z^2+5, F(R)=11R^2+4AR-16, C=11R+2A.
The fixed positive chart requires R=2 mod 8 with 0<R<=Rmax and D^2=F(R).
The identity C^2-11F(R)=100W is exact. At p not dividing 110 set
x=C/10. As R=2+8j varies, j->x is affine with unit slope over Z_p.
The question is whether x^2-W belongs to 11 times the squares.

Write W=p^e*w, epsilon=(11/p), and chi for the Legendre character.
For e=2h+1, v_p(x)<=h passes iff epsilon=1 and every other x fails.
For e=2h, outside p^h Z_p one again passes iff epsilon=1. Inside it
put X=x/p^h. Off X^2=w mod p the test is chi(X^2-w)=epsilon. At
the two possible roots, the derivative 2X is a unit. Check even
positive depth and leading character epsilon for X^2-w, or actual
zero. The root ball's conditional passing measure is 1/(2(p+1)).
The identity sum_{X mod p} chi(X^2-w)=-1 follows by counting the
p-1 factorizations (X-Y)(X+Y)=w. These give the formulas in mass().

An interval error for this rule follows directly from the same shells.
Odd e has a single rejected class if epsilon=1, otherwise no passes.
For even e set b=1+chi(w) and c=(p-b-epsilon)/2. The outside count is
at most one complement of a class. The unit shells use c classes
modulo p^(h+1). Truncate root depths at J with p^(h+J+1)>=N for
an interval of N consecutive j. There are b*(p-1)/2 classes at each
even positive depth <=J. The b tail classes contain at most b
positions, and their expected mass is also at most b. The discrepancy
is <= 1+c+b*(p-1)//2*floor(J/2)+b. If b=0 there is no tail.

Exceptional primes on the frozen line: at 2 write R=2s with s=1 mod 4;
F/4=11s^2+2As-4=1 mod 8, so every admissible R passes. At 5 the
known 127/150 rule applies (Z=8 mod 25); at 11 the unit-slope
bijection for F gives 11/24 (Z=0 mod 11). The full earlier tests are
untouched. In particular W is prime to 110.

For p|W, p not dividing 110, A^2=-44 mod p, so (11/p)=(-1/p).
Thus a zero local passing measure occurs exactly when p=3 mod 4
and v_p(W) is odd. Existence of a possibly different local R at
every prime is equivalent to the two-square criterion for W, hence
by the pinned positive-orientation theorem to a bounded integer R,D.
This does not give an actual all-prime certificate for any new t.

For p=3 mod 4 dividing W the nonresidue condition gives
v_p(W)=2 min(v_p(C),v_p(D)) in every integral solution. Select any
finite set of such p with exact even depths 2h_p and B=prod p^h_p.
Then an exact reduced chart uses c=C/B, d=D/B with c^2-11d^2=100W/B^2,
B*c=2A+22 mod 88, and 2A<B*c<=11Rmax+2A. Each such integer solution
recovers R=(B*c-2A)/11, D=B*d. In particular no orientation flip or
enlargement of the positive exponent height is needed.
"""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from runpy import run_path


def character(a, p):
    v = pow(a%p,(p-1)//2,p)
    return -1 if v == p-1 else v


def mass(p, e, w):
    assert p not in (2,5,11) and w%p
    epsilon = character(11,p)
    h = e//2
    if e%2:
        return int(epsilon == 1) * (1-Fraction(1,p**(h+1)))
    b = 1+character(w,p)
    inner = Fraction(p-epsilon,2*p)-Fraction(b,2*(p+1))
    return int(epsilon == 1)*(1-Fraction(1,p**h))+inner/p**h


def read(n, p):
    assert n
    e = 0
    while n%p == 0:
        e += 1
        n //= p
    return e,n%p


def f(z,r):
    return 11*r*r+4*(50*z*z+9)*r-16


def fixture(name, digest):
    path = Path(__file__).with_name(name + '.py')
    assert sha256(path.read_bytes()).hexdigest() == digest
    return run_path(str(path),run_name=name)


def abstract_controls():
    # The two characters of 11 and of w, odd/even zero/nonzero depth.
    for p in (3,7):
        modulus = p**5
        square_residues = {11*y*y%modulus for y in range(modulus)}
        nonsquare = next(a for a in range(2,p) if character(a,p) == -1)
        for e in range(4):
            for w in (1,nonsquare):
                hit = boundary = 0
                for x in range(modulus):
                    value = (x*x-p**e*w)%modulus
                    hit += value in square_residues
                    boundary += value == 0
                assert hit-boundary <= mass(p,e,w)*modulus <= hit
    assert mass(3,0,2) == Fraction(2,3)


def main():
    abstract_controls()
    s = fixture('h91_first_joint_odd_veto',
                'd7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c')
    ori = fixture('h91_oriented_relative_norm',
                  '92bc80750b7d8bee8c41e09ce315580c2d151b0a594e786d504e1c9590e65975')
    s['frozen_controls']()
    E,S,pell,w = s['E'],s['S'],s['pell'],s['W']
    assert pell(S,2200) == (1,0)
    z = pell(E,2200)[1]
    assert z%88 == 0 and z%25 == 8 and w(z)%11 == 5
    for t,v5 in ((0,(4,3)),(2,(4,1))):
        z = pell(E+S*t,3125*11)[1]
        assert read(f(z,442)%3125,5) == v5 and f(z,442)%11 == 1
        print('prior literal control t, R, 5-read, 11-read:',t,442,v5,(0,1))
    assert ori['recover'](w,12,10,538)[2] == (1390,383)

    p,base_period = 10079,5039
    assert s['prime'](p) and p%4 == 3 and character(11,p) == -1
    odd_t,even_t = 3043,6982058
    assert (even_t-odd_t)%base_period == 0
    for t,e,unit in ((odd_t,1,4026),(even_t,2,9756)):
        lock = base_period*p**e
        assert pell(S*lock,p**(e+1)) == (1,0)
        assert s['read'](t,p,e+1) == p**e*unit
        print('literal t, period, W depth and unit, R passing measure:',
              t,lock,(e,unit),mass(p,e,unit))

    z = pell(E+S*even_t,p**4)[1]
    A = 50*z*z+9
    rho = 968
    assert rho*rho%p == 9756
    common_r = (-2*A)*pow(11,-1,p)%p
    common_r += p*((2-common_r)*pow(p,-1,8)%8)
    assert common_r == 7610
    # Count first normalized digits by character sum, including zero contacts.
    epsilon, b = character(11,p),1+character(9756,p)
    c = (p-b-epsilon)//2
    assert (c,b,c+b) == (5039,2,5041)
    for r, expected_c, expected_f in ((54756738,0,(2,8434)),
                                      (63626258,10*p*rho,(3,3503))):
        assert r%(8*p) == common_r and (11*r+2*A)%p**2 == expected_c%p**2
        assert read(f(z,r)%p**4,p) == expected_f
        assert character(expected_f[1],p) == (1 if expected_f[0] == 2 else -1)
        print('normalized literal control R, F depth and unit:',r,expected_f)


if __name__ == '__main__':
    main()
