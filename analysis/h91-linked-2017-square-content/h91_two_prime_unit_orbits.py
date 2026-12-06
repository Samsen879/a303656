#!/usr/bin/env python3
"""Two-prime positive unit orbits and a new native cofactor obstruction.

A=50Z^2+9. In the original positive chart set X=A+11R/2 and Y=D/2.
Then X^2-11Y^2=25W=A^2+44, X>0, X=A+11 mod 44, Y odd. Write
C=10079*1439. On the specified new cells both inert depths are two,
so C divides X,Y exactly to minimum coordinate depth one at each
prime. These cells all pass the original six rows, and 1439 now has
even depth. The split prime k=1621 has exact depth one.

The real quadratic factors are pi=64 +/- 15sqrt(11), of norm k,
and omega=5 or 6 +/- sqrt(11), each of norm 25. Every solution
with v_k(W)=1 and v_5(W)=0 extracts precisely one of the two pi's
and one of the three omega's. This is elementary at the split primes:
mod k exactly one of the two sqrt(11) evaluations vanishes, and
multiplying by conjugate(pi)/k is integral on that orientation.
At 5 the two valuations sum to two. If one each, divide by 5;
otherwise exactly one of the evaluations at +/-6 mod 25 vanishes
and multiplying by conjugate(6 +/- sqrt(11))/25 is integral.
Thus the remaining factor is x+y sqrt(11) with exact norm
V=W/(k*C^2), both real embeddings positive. Multiplying any such
factor by C*pi*omega gives the candidate orbit before the residue
and height checks.

On the original frozen cells A=9 mod 44, C=5 mod 11, V=5 mod 11
and V=1 mod 8. With omega=5, X=5*x mod 11 and X=y mod 2. Either
other omega flips both the mod-11 sign and the parity, while the
choice of pi sign changes neither. The positive unit lambda=10+
3sqrt(11) also flips both. Consequently every allocation, after
the necessary unit parity choice, requires and suffices to have
  x=4*(-1)^y mod 11.
The norm mod 8 then forces X=0 mod 4 when X is even. This is
exactly X=20 mod 44 as required, with Y odd. The criterion is
unchanged by conjugation or by positive units. Lambda is the
least positive unit greater than one (y=1,2 give no square in
1+11y^2), hence it generates the totally positive unit group.

Once oriented, lambda^2 reduces by moving the positive quotient
z/sqrt(25W) into [lambda^-1,lambda). This yields X<=10sqrt(A^2+44).
Since X is integral and A>=440, X<=10A, giving exactly the old
height restriction 11R<=18A, and X>A gives R>0. No mod-10 filter
is used. The six allocations are in distinct unit orbits since
their split valuations differ; with D sign identified at most two
of them can yield the same R. Code replays all six distinct actual
integer witnesses at nonfrozen Z=1008 with k=1621 and C=1, using
a supplied exact cofactor norm. This is a construction conditional
on a cofactor representation on the original frozen cells.

For the new odd native branch, archived r=90227 has v_r(V)=1.
Since 11 is nonsquare mod r, an integral x^2-11y^2 has even r-depth
when nonzero, excluding all six allocations and the whole height.
The matched even branch preserves the previous seven rows and
k while v_r(V)=2; it supplies a genuine local primitive norm
after dividing r^2, with no global certificate. Both are certified
arithmetic subprogressions of the literal E+St. There is no scan
for more primes and no new tenth witness.
"""
from hashlib import sha256
from pathlib import Path
from runpy import run_path


P,Q,k,r = 10079,1439,1621,90227
C = P*Q
a,B = 1175107921,36516630239
PI = ((64,15),(64,-15))
OMEGA = ((5,0),(6,1),(6,-1))


def pin(name, expected):
    path = Path(__file__).with_name(name+'.py')
    assert sha256(path.read_bytes()).hexdigest() == expected
    return run_path(str(path),run_name=name)


def mul(z,w):
    x,y = z
    u,v = w
    return x*u+11*y*v,x*v+y*u


def norm(z):
    x,y = z
    return x*x-11*y*y


def construct(A,W,content,cofactor,pi,omega):
    M = A*A+44
    assert A >= 440 and M == 25*W and norm(cofactor)*k*content**2 == W
    x,y = mul(mul(mul(cofactor,pi),omega),(content,0))
    assert x > 0 and norm((x,y)) == M
    if (x-A)%44 != 11 or y%2 != 1:
        x,y = mul((x,y),(10,3))
    assert (x-A)%44 == 11 and y%2 == 1
    while x*x > 100*M:
        previous = x
        x,y = mul((x,y),(199,-60 if y>0 else 60))
        assert 0 < x < previous and norm((x,y)) == M
        assert (x-A)%44 == 11 and y%2 == 1
    R,D = 2*((x-A)//11),2*y
    assert R>0 and R%8 == 2 and 11*R <= 18*A
    assert D*D == 11*R*R+4*A*R-16 and (11*R+2*A)**2 <= 10000*W
    return R,D


def positive_controls(src,ori):
    assert src['prime'](k) and all(norm(z) == k for z in PI)
    assert all(norm(z) == 25 for z in OMEGA)
    z = 1008
    A,W = 50*z*z+9,src['W'](z)
    cofactor = (363830,79019)
    assert norm(cofactor) == 63688242929 and W == k*norm(cofactor)
    result = [construct(A,W,1,cofactor,pi,omega) for omega in OMEGA for pi in PI]
    assert result == [(5534482,-38231050),(71910442,267386150),
                      (51417754,198822502),(1141114,15691162),
                      (9359090,53529482),(2742050,-25296778)]
    assert ori['recover'](src['W'],1008,9359090,53529482)[2] == (7113370,7255247)
    print('nonfrozen exact cofactor and six bounded (R,D):',cofactor,result)


def native_cell(src,phase,period):
    # Each residue after the first two is an affine pullback in u.
    cell = (0,1)
    for b,m in ((0,P),(596,Q*Q),((-a)*pow(B,-1,761),761),
                ((43494-a)*pow(B,-1,811*k),811*k),
                ((phase-a)*pow(B,-1,period),period)):
        cell = src['join'](cell,(b%m,m))
    return a+B*cell[0],B*cell[1]


def native_controls(src):
    E,S,pell = (src[f] for f in ('E','S','pell'))
    assert C == 14503681 and C%11 == 5
    assert pell(S,2200) == (1,0)
    x = pell(E,2200)[1]
    assert x%88 == 0 and x%25 == 8
    assert src['W'](x)*pow(k*C*C,-1,88)%88 == 49
    assert src['row'](66587,13*197) == [1725] and 1725%197 == 149
    assert all(src['prime'](p) and pow(11,(p-1)//2,p) == p-1 for p in (P,Q,r))
    assert src['join']((6982058,5039*P),(205,719)) == (a,B)
    d = 197*229
    odd = 130488821
    even = src['child'](r,odd%d,d,1)
    assert odd%d == 22025 and even == 1184869857 and odd%d == even%d
    previous = (P,Q,k,161263,1523,3547,13003,66587)
    for phase,e,t_exact,T_exact,unit in (
      (odd,1,767614310432095860928562190232390994260,
       3103533795195778929287928163878875899541,80476),
      (even,2,64631324164245514393583497656027420890866667,
       280022543739129545452861894442299335787885807,79139)):
        t,T = native_cell(src,phase,d*r**e)
        assert (t,T) == (t_exact,T_exact)
        assert tuple(src['v_unit'](t,p)[0] for p in previous) == (2,2,1,0,0,0,0,0)
        assert src['v_unit'](t,r) == (e,unit)
        assert t%197 == 158 and T%197 == 0  # 66587 is a unit by projection.
        for p,j in zip(previous+(r,),(3,3,2,1,1,1,1,1,e+1)):
            if p != 66587:
                assert pell(S*T,p**j) == (1,0)
        leading = src['read'](t,r,e+1)//r**e*pow(k*C*C,-1,r)%r
        assert leading
        if e == 2:
            assert leading == 9687 and 31748**2%r == leading
        print('native t, period, cofactor depth and leading r digit:',t,T,(e,leading))


def main():
    src = pin('h91_first_joint_odd_veto',
              'd7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c')
    ori = pin('h91_oriented_relative_norm',
              '92bc80750b7d8bee8c41e09ce315580c2d151b0a594e786d504e1c9590e65975')
    src['frozen_controls']()
    assert ori['recover'](src['W'],12,10,538)[2] == (1390,383)
    for t,read5 in ((0,1875),(2,625)):
        z = src['pell'](src['E']+src['S']*t,11*3125)[1]
        F = 11*442**2+4*(50*z*z+9)*442-16
        assert F%3125 == read5 and F%11 == 1
    assert src['v_unit'](1175107921,1439) == (1,394)
    positive_controls(src,ori)
    native_controls(src)


if __name__ == '__main__':
    main()
