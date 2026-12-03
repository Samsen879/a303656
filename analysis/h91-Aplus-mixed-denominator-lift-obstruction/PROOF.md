# H91 A+: the exact joint lift and a mixed-denominator exclusion

Retain the original reciprocal A+ fiber and the four genus-three
covers from [#3284](https://github.com/Samsen879/a303656/pull/3284).
We give an exact reformulation of the two remaining lift tests,
and a new necessary condition for every denominator coprime to 55.
This does not decide the whole A+ branch or the original integer
cofactor problem.

## The joint rational lift

Put s=sqrt(-11), k=3036, U=(k,-k), D(X)=X^2-6160X+9487500,
r=d*q^2, X=r^2 and W^2=D(X), as in the four covers. At an
ordinary point write

    Q=(X,rW)-U, h=(W-r)/(X-k), e=h^2-1, M=h+r*e.

The secant through (X,rW) and -U has slope 1+rh. The elliptic
addition law gives x(Q)=k*h^2 and y(Q)=-k*h*M. In particular
D(x(Q))=k*M^2. In the notation of #3284, C=abs(M), tau=1/C
and xi=(1-44e-10e*s)/C. The two rational lift conditions hold
exactly when there are rational u,v,ell satisfying

    5u^2-44uv-55v^2=5,
    u^2+11v^2=ell^2,
    uv=-5e.

Indeed the first and third give (u+v*s)^2=1-44e-10e*s.
Its rational norm is M^2, so the positive norm of its square
root is C. The second equation then says that C is a rational
square, and division by its square root supplies a norm-one
square root of xi. Conversely a norm-one square root of xi
multiplied by sqrt(C) gives u+v*s. The exceptional parameters
of the original maps stay excluded.

The first two equations homogenize to a genus-one complete
intersection of two quadrics; the pencil determinant is a
nonzero constant times t(t^2-69) in the affine chart, with
the fourth simple zero at infinity. The last equation ties uv
to the exact translated point rather than declaring every
point on the genus-one curve an original fiber solution.

## A lift obstruction missed by the genus-three congruences

Write q=m/n reduced. If n is odd, the radicand D(d^2 q^4)
is 12 or 13 modulo 16, impossible. Thus n is even. Assume
gcd(n,55)=1. If 11 divides d, D(X) has 11-adic valuation one;
if 5 divides d, v_5(X)=2+4v_5(m) gives v_5(D(X))=3 or 5.
Both contradict squareness, so d=1.

Set S=n^4 abs(W), L=m^4-3080 n^4 and R_±=(S±L)/2.
These two positive integers have product 275*n^8.
The difference L is a unit at each prime of n, so all of
that prime's exponent lies on one side. Write

    n=n_- n_+, gcd(n_-,n_+)=1,
    R_-=r_- n_-^8, R_+=r_+ n_+^8, r_- r_+=275.

As in the odd-denominator argument, 11|r_+ gives m^4 equal
to the negative of a nonzero square mod 11, and r_+=5 gives
valuation one at 5. Thus r_+ is 1 or 25. If n_+ were even,
then m^4≡-3 mod 8. Hence n_- is even, and mod 16 forces
r_+=1. The surviving equation is

    m^4=n_+^8+3080*n_-^4*n_+^4-275*n_-^8.

It is negative when n_+=1 and n_-≥2.

The lift now excludes further mixed prime assignments.
The original secant equations give

    M=-[(X+k)W+r(88X-90k)]/(X-k)^2,
    (X+k)^2D(X)-X(88X-90k)^2
       =(X-k)^2*((X-880)^2+8713100).

The positive identity fixes sign(M)=-sign(W). For any p|n_+,
the R_+ factor assignment gives W/X=-sign(W) modulo p.
The same secant equations reduce C=abs(M) to -1 modulo p.
Since the actual lift requires C=ell^2, every such p is
1 modulo 4. This applies to arbitrary denominator height in
the stated branch. At 31 the earlier quartic residue test
would pass (-275=8^4 mod 31) but the actual lift fails.

A matched test n_-=2, n_+=31*89 has the correct local fourth
roots at both denominator primes and 5,11. The exact two lift
tests fail at 31 and pass at 89, where -1 and 1100 are both
squares. Specifically (2+Trace(xi))/e^2 is
2200/[C(C-1+44e)] and reduces to 1100 at those primes.
The same integer right side is not a square, so none of
these local controls is a global or frozen witness.

The mixed case with every plus-side prime 1 mod 4, and the
cases where 5 or 11 divides n, remain open.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B verify.py | cmp ROOT_REPLAY.txt -
