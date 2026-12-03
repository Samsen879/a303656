# A factor-free denominator-growth gate for fixed nonlinear circle words

## 1. Statement and relation to the original mother quantifiers

Keep the complete frozen receiver, D=13, original A,S, both physical
endpoint pairs, original inverse divisions, both stock branches J=f[34]
and J=f[36], and exact e*k=N.  Write the reconstructed anchors as

    Z_*=L_*+iT_*, W_*=M_*+iV_*, |W_*|^2=Omega.

For an original integer negative-circle source Z, its relative phase
theta=Z/Z_* is a rational norm-one number.  The theorem below excludes a
specified positive phase word Psi(theta) whenever its denominator is too
large for Psi(theta)W_* to have integer coordinates.  This necessary
integer condition precedes all four inverse divisions and the stock
test, so the original mother predicate is retained without modification.
The theorem does not assert that every positive-circle integer point is
an original axis, and it does not cover an arbitrary unknown positive
phase outside the stated graph.

For the actual fixed coefficient c=1103/1000, the new conclusion is:

> For every integer n with |n|>=63067 and every rational norm-one theta,
> the graph Z=theta Z_*, W=F_c(theta^n)W_* has no original mother-axis
> point in either stock branch.  Nonunit theta fails positive-circle
> integrality; all four unit theta fail the original L window.

This includes the exponents divisible by66 that are blind for the fixed
11,23,43 nonanchor-root panel.  It does **not** assert that rational
coupling roots disappear in those blind classes.  The obstruction here
is the integer denominator of the positive-circle output.  The bound is
an explicit sufficient threshold, not the optimal onset for the mother
domain, and requires no factorization or non-power result for R.

## 2. Primitive norm-one phases and exact powers

Put theta=(X+iY)/h, where h>0, X,Y are integers,

    X^2+Y^2=h^2, gcd(X,Y,h)=1.

The denominator h is odd: if it were even, reduction modulo4 would make
both X and Y even.  If h=1 the phase is one of1,-1,i,-i.  If h>1 then
h>=5: h is odd and h=3 is impossible by reduction modulo3.

For every nonzero integer n, the primitive denominator of theta^n is
exactly h^|n|.  To prove this, take any prime p dividing h.  It is odd,
and both X and Y are nonzero modulo p, since otherwise primitivity
fails.  In the ring F_p[i], with w=X+iY,

    w^2=2Xw,
    w^m=(2X)^(m-1)w  for m>=1.

Its real and imaginary coordinates are nonzero modulo p.  Therefore
no prime dividing h cancels from either coordinate of the integer
Gaussian power w^m over h^m.  Negative powers conjugate w^m and have
the same denominator.  This proof does not require listing any prime
divisors of h.  The unit case h=1 satisfies the same equality.

## 3. A fixed Möbius coefficient bounds all cancellation

Use a reduced projective rational coefficient c=(a:b), gcd(a,b)=1,
with a^2!=b^2, and define

    F_(a:b)(z)=(bz+a)/(az+b).

The cases a=0 and b=0 give the identity and inversion.  The excluded
parameters a=+/-b would be constant maps and are outside this theorem.
For an arbitrary primitive phase z=(X+iY)/H put

    s=a^2+b^2, t=2ab, d=b^2-a^2,
    K=sH+tX, P=sX+tH, Q=dY.

Direct multiplication gives

    F_(a:b)(z)=(P+iQ)/K,
    P^2+Q^2=K^2,
    K>=(|a|-|b|)^2 H>0.

Let G=gcd(K,P,Q), so the reduced phase denominator is D=K/G.  The
following three identities retain precisely the information that a
bound depending on H would lose:

    sK-tP=d^2 H,
    sP-tK=d^2 X,
    dQ=d^2 Y.

Thus G divides d^2H,d^2X,d^2Y.  Since gcd(H,X,Y)=1, Bezout's identity
implies the exact divisibility

    G divides d^2=(a^2-b^2)^2.

Consequently, with B_c=(|a|+|b|)^2,

    H/B_c <= D <= B_c H.

The lower bound follows by dividing the lower bound for K by d^2;
the upper bound follows from G>=1 and K<=B_c H.  In particular,

    denominator(F_c(theta^n)) >= h^|n|/B_c.

The square on d cannot generally be removed.  For the actual parameter
a=1103,b=1000, take

    h=a^2+b^2=2216609,
    X=-2ab=-2206000,
    Y=b^2-a^2=-216609.

This is a primitive phase and F_c(theta)=i.  Here P=0 and K=Q=d^2,
so G=d^2 exactly.  The replay checks the actual resulting W=iW_* is
integral, but it also checks the source Z is not integral and the W
coordinates are not both positive.  This is a sharp algebraic
cancellation control, not an original-axis witness.

## 4. The actual integer upper bound and the exact exponent threshold

For any rational norm-one phase phi with W=phi W_* integral,

    phi=W*conjugate(W_*)/Omega.

Both Gaussian numerator coordinates are divisible by gcd(M_*,V_*).
The primitive phase denominator D is odd, hence

    D divides oddpart(Omega/gcd(M_*,V_*)).

Fresh integer reconstruction gives

    gcd(M_*,V_*)=34, v_2(Omega)=3,
    Omega0=oddpart(Omega/34)=Omega/136.

Therefore a necessary condition for integer W on the fixed graph is

    h^|n| <= (|a|+|b|)^2 Omega0.

For c=1103/1000, the replay verifies by exact integer comparisons

    5^63066 <= 2103^2 Omega0 < 5^63067.

Since every nonunit phase has h>=5, all |n|>=63067 are excluded at the
positive-circle integrality gate.  This uses the entire actual Omega,
not its short label or a floating approximation.  The four unit phases
produce negative L coordinates L_*,-L_*,-T_*,T_*.  The replay checks
that each lies outside the original closed interval [L0,L1].

The seed theta=1 remains an actual positive arithmetic control: both
circle outputs are integral, the four positive integer roots have the
correct products and U, the direction holds, J=f[34], tau=3124 and
exact e*k=N pass.  Its original L and literal t windows fail.  This
control prevents an inadvertent claim that all rational coupling
sources or all integer circle points were eliminated.

## 5. Arbitrary fixed words, genuine map degree, and cancellation limits

Consider any finite word in the nondegenerate maps

    P_n(z)=z^n  (nonzero integer n),
    F_(a:b) as above.

Start with degree delta=1 and budget B=1.  Read the word in its actual
order of application:

| Generator | Degree update | Budget update |
| --- | --- | --- |
| P_n | delta <- abs(n) delta | B <- B^abs(n) |
| F_(a:b) | unchanged | B <- (|a|+|b|)^2 B |

If D_w is the primitive denominator of the output at input denominator
h, induction on the word gives the two-sided estimate

    h^delta/B <= D_w <= B h^delta.

The induction remains valid if an intermediate phase becomes a unit.
Its denominator is then1, so the inherited lower bound at that stage
is simply at most1; taking a power preserves the inequality.  One
must not insert a fresh nonunit bound after such a stage.  Negative
powers use the exact absolute-exponent denominator identity above.

The degree delta is the actual degree of the rational map on P^1,
not a degree guessed from an unreduced expression.  A nonconstant
Möbius map has degree1, P_n has degree|n|, and degrees of nonconstant
rational maps multiply under composition.  For completeness, choose
a target value away from the finite exceptional/critical sets.  A
degree-e outer map has e distinct preimages, each with d distinct
preimages under a degree-d inner map, proving the product de.  None
of the allowed generators is constant.

Möbius inverse cancellation is harmless: F_c followed by F_(-c) is
the identity, whose actual degree1 equals1*1; the positive budget
can grow while merely weakening the bound.  P_(-1) twice is another
identity of actual degree1.  P_n followed by P_(-n), for |n|>1, is
z^(-n^2), not an inverse pair.  The exact controls include these
genuine inverse cancellations, negative powers, and an intermediate
unit followed by P_66.  Every stage obeys the bound.

For any such fixed word a necessary condition for integer W is

    h^delta <= B Omega0.

For the physically feasible noncommuting family from the jet note,

    Psi_s=F_(1/2) o P_3 o F_(1103/1000) o P_s,

the actual degree is3|s| and the fixed budget is9*2103^6.  Thus

    h^(3|s|) <= 9*2103^6 Omega0

is necessary.  The replay computes its first coarse universal
excluded positive s as21030 and the first member s=2+132k reaching that
height bound as s=21122, k=160.  The separate finite-state theorem already excludes
every k>=0, and the exact real argument in the companion note makes
every degree6+396k physically feasible over the reals.  This height
calculation supplies an independent obstruction in the tail.

## 6. Fixed repairs and an explicit boundary on adaptive repairs

Suppose a prescribed rational norm-one repair rho of primitive
denominator r is multiplied onto a word output of denominator D_w,
giving final denominator D.  Since the old output is conjugate(rho)
times the new one,

    D_w divides rD, and D>=D_w/r.

Thus the necessary integer condition becomes

    h^delta <= rB Omega0.

The denominator r must be included.  An arbitrary source-dependent
repair cannot be silently charged as a constant: choosing rho to be
the inverse of the word output makes the final phase1, with repair
denominator r=D_w.  The replay verifies this cancellation on an
explicit rational phase and verifies the r-charged bound for a fixed
repair of denominator5.  Neither control is an original mother point.

Likewise, coefficients c allowed to vary without a height bound change
B_c; the displayed universal exponent63067 is for the actual fixed
coefficient1103/1000.  A variable coefficient must retain its own
(|a|+|b|)^2 in the inequality.

## 7. Replay and status

Run with Python3, without -O, from this directory:

    python verify_denominator_growth.py --inputs PATH_TO_FIXED_INPUTS --output-dir output

The script uses only the standard library and the fresh R9 source
loader in verify_nonlinear_sextic.py.  It imports no R8 implementation,
performs no norm factor or divisor search, and prints/writes a JSON
receipt with exact power hashes, all control outcomes, and measured
execution times.  The finite executions verify the constants and
controls; the unrestricted phase, exponent, and word statements are
proved by the algebra above.  Independent referee source_audit has
separately accepted the exact-power and G|d^2 arguments and checked
the four unit phases against the actual original L window.
