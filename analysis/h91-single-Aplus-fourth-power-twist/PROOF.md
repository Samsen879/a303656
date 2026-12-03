# H91: a single fourth-power twist for the original A+ trace

Use the original reciprocal fiber and the actual H91 norm cofactor
in [#3272](https://github.com/Samsen879/a303656/pull/3272).
Retain the curve E, H=Q(s), s^2=-11, and the necessary A+ trace
class. Write x=a/b^2 in lowest terms, and omega=(1+s)/2.
We work away from the same exceptional parameter points as #3272.
This result concerns the A+ branch only, not the other three
trace branches or arbitrary original integer cofactors.

## One possible twist at every denominator

The A+ rational trace-norm condition forces a=759*A^2 for an
integer A. The second-pole condition of #3272 gives

    beta=(a-3080 b^2)+10 b^2 s = gamma*eta^4

with gamma supported at the five bad rational primes, its ideal
exponents reduced modulo four. Work in the integral basis
1,omega, so beta=(a-3090b^2)+20b^2 omega. In this branch the
twist representatives have the following exact restrictions:

- At inert 2 the exponent is 0 or 1. If b is even then a is odd;
  if a is even then 4 divides a, b is odd and the constant
  coefficient has valuation one.
- At the ramified prime over 11 the exponent is one, since
  11 divides a, not b, and the rational norm of beta has
  valuation one.
- Above each of 3 and 23, the conjugate ideals cannot both divide
  beta because their joint divisibility would force p|a,b.
  The one present has odd exponent since a times the norm of
  beta is square by the E equation and v_p(a) is odd.
- At 5 neither is present if 5 does not divide a. Otherwise
  v_5(a) is even and at least two. Both conjugate components
  have valuation at least one; their difference has valuation
  exactly one. As the norm valuation is even, the reduced
  exponent pair is (1,1), (1,3) or (3,1).

If a rational prime divided both coefficients of eta, both
coefficients of beta would be divisible by its fourth power.
The coefficient 20b^2 then forces p|b, and the other forces p|a,
contradicting primitivity. The finite moduli below accordingly
enforce both this and the native primitivity of a,b. They check
both coefficient equations in the integral basis and a=759*A^2.

|Exponents at 5|Initial|After mod 32|After mod 3|After mod 5|
|---|---:|---:|---:|---:|
|(0,0)|64|4|2|1|
|(1,1)|64|4|0|0|
|(1,3)|64|4|0|0|
|(3,1)|64|4|0|0|

The exact remaining element is gamma=-44+10s=(-54,20) in the
integral basis. If eta^4=f+g omega, the equations become

    A^2=4f-7g, 10b^2=10f-17g, x-3036=-759g/(5b^2).

For eta=u+v omega, expansion also gives
g=v(2u+v)(2u^2+2uv-5v^2).

## Remaining exact fiber test

Put P=(3125,3125), T=(0,0), U=P+T=(3036,-3036), and

    r=(1+x/y)/(x-3036)=x(x-3125)/(y(y-x)).

The equality uses y^2-x^2=x(x-3125)(x-3036). Substitution in the
actual trace formula gives

    A_+ = 4r*gamma*(x-3080-10s)
        = 4*3036*r*(conjugate(eta)^2/b)^2.

Thus the A+ test is precisely that 3036r have one of the rational
squareclasses ±1,±10,±11,±110: the admissible trace divisors in
the original root tower are 1,10,11,110, and a rational is
square in H exactly in class 1 or -11. Once such a trace square
is supplied, (z^2-c+R+Ss)^2=(z^2-c) A_+ in the original root field, by the
exact reciprocal fiber criterion of
[#3258](https://github.com/Samsen879/a303656/pull/3258).
This is an actual square-root implication, not just a norm test.

At good primes the parity of r is the parity of the first-pole
depth: near -P the second expression reads the depth of Q+P,
and near -U the first expression reads minus the depth of Q+U.
The first-order x difference is a local parameter at either
point, since their y coordinates are units at these primes.
At 89 the abscissae agree but the two pole reductions have
opposite signs; the appropriate expression still applies.
At O the valuation of r is twice the formal depth, at T it is
zero, and at a nonzero-abscissa 2-torsion reduction it is minus
the even second-pole depth. All other good valuations vanish.
Hence the equivalent test consists of the two good-prime first
pole square conditions and the bad-prime parities

    v_3(3036r)=v_23(3036r)=0 mod 2,
    v_2(3036r)=v_5(3036r) mod 2.

The sign and 11-parity are unrestricted. These conditions are
on a point satisfying the actual unique twist, not a point merely
passing some finite local tables.

At 7 and 19 the surviving twist forces reduction to ±U. At U
the first-pole test has depth zero. At -U the parity is that of
the single vanishing quartic factor of g. The exact jP+T
controls j=7,17,23,25 give oriented first-pole depths (1,0),
(0,1),(1,1),(0,0) at 7,19; the last fails at 89. They only
verify local compatibility with the twist, not global
membership. The remaining global A+ quartic intersection
and the complete original H91 question are open.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B verify.py | cmp ROOT_REPLAY.txt -
