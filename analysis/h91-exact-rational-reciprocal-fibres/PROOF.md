# Exact reciprocal-fiber criterion and a denominator-complete H91 exclusion

Use the original H91 norm cofactor and orientation of
[#3208](https://github.com/Samsen879/a303656/pull/3208) and the reciprocal
fiber of [#3253](https://github.com/Samsen879/a303656/pull/3253).
For rational nonzero B=ab, put c=4B in reduced form n/d, d>0.
We prove that every c with d<=4096 gives an irreducible reciprocal
quadratic fiber, independently of the size or sign of n. No
arbitrary integer cofactor or native frozen witness claim follows.

## Exact criterion over the actual root field

Let K=Q(sqrt(10)), L=K(sqrt(11)), z be the root used in #3250,
u=z^2, s=sqrt(-11), H=Q(s), and alpha=u+1/u=-178+40s.
Set N=H(u)(sqrt(10),sqrt(11)) and F=L(z). The root degrees
proved in [#3250](https://github.com/Samsen879/a303656/pull/3250)
give [F:N]=2 with basis 1,z and [N:H(u)]=4 with biquadratic signs.

Comparing cross coefficients of a square in F shows that u-c is
square exactly when one of x1=u-c or x2=1-c/u is square in N.
By the square-root eigenspaces of N over H(u), this is equivalent
to one of x1/delta or x2/delta being square in H(u), for
delta in {1,10,11,110}. Their common norm before dividing by
delta is D=c^2-alpha*c+1, so D must already be square in H.

Given S in H with S^2=D, the exact test is that one of

    (alpha - 2c +/- 2S)/delta, or
    (2 - alpha*c +/- 2S)/delta

is a square in H. Indeed these are trace(x_i/delta) plus twice
one of the two possible norms of a square root. Conversely,
if its square root is R, the identity
(x_i +/- S)^2 = (trace(x_i) +/- 2S)*x_i provides the square root
(x_i +/- S)/(delta*R) of x_i/delta in H(u). Here neither numerator
trace expression can vanish: x_i is not in H for the stated c,
so its quadratic characteristic polynomial cannot have a repeated
root. Multiplying back by sqrt(delta), and also by z for x2,
recovers a root of u-c in F.

## Denominator obstruction and finite arithmetic

For any rational prime p outside {2,5,11}, F embeds in an
unramified extension of Q_p. Construct it by adjoining the
square roots of 10, 11, -11, and the two radicals
-176+40s and -180+40s used to construct z. The two latter
norms are 48576=2^6*3*11*23 and 50000=2^4*5^5, so the usual
unit-root construction applies except possibly at p=3,23.
Choose the s residues 1 and -9 respectively there; both radicals
are then units. At these odd primes unit square roots lie in
unramified extensions by Hensel. As z and z^(-1) are integral
in that construction, u is a unit. If v_p(d)>0, then
v_p(u-c)=-v_p(d), which must be even for a square in an
unramified extension. Hence the squarefree part of d divides 110.

Suppose next that D is square in H and write dS=A+v*s with v>0.
It is an algebraic integer: its square is integral.
The coordinates in the full ring of integers of Q(s) are
integers or two strict halves. Comparing imaginary coefficients
gives Av=-20nd, so strict halves are impossible and A,v are integers.

Put X=c^2+178c+1. The rational norm of D is X^2+17600c^2.
The quadratic

    (X+25000)^2 - (X^2+17600c^2)

has positive leading coefficient and negative discriminant;
X+25000 is positive since X>=1-89^2. Also
sqrt(X^2+17600c^2) = X+22(v/d)^2 if D=S^2.
Thus 11v^2<12500d^2. Eliminating n from Av=-20nd and
A^2-11v^2=n^2+178nd+d^2 yields

    (400d^2-v^2)A^2 + 3560d^2*v*A - 400d^2(11v^2+d^2) = 0.

This is an exact finite quadratic or linear search for each d,
with no numerator bound. The independent code checks integral
roots and then the original signed equation and reduced denominator.
For d<=4096 it examines 203 admissible denominators and
9,638,180 equations; none has an admissible nonzero numerator.

There is a square-norm adverse inside the raw denominator range:
c=-4401/178 gives D=(4401/178+20s)^2, but the original fiber
fails at the odd valuation at 89. The previously published
B=-89/8802 is another square-norm adverse, now with
den(c)=4401. For a positive algebraic control outside the
rational family, c=alpha gives u-c=-1/u=(i/z)^2.

The resulting irreducible quadratic fiber retains the odd
invariant polynomial valuation as in #3253. The finite denominator
range excludes all permitted numerators, not all rational B.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B verify.py | cmp ROOT_REPLAY.txt -
