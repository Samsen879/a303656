# R9-01: a reusable finite values-and-two-derivatives certificate

## Purpose and direction of implication

This proposition certifies exclusions for a rational **relation between the
two original circle phases**.  It is applicable to arbitrarily high-degree
maps and to nonlinear composition words.  It does not assert that every pair
of original independent circle divisors obeys an accepted relation.

Acceptance proves that the specified relation has no original mother-axis
lift.  Rejection means only that this local certificate did not prove the
exclusion.  A rejected finite-field point or an anchor derivative equal to
zero is not a rational, integer, or same-mother counterexample.

The full receiver U, D=13, A,S, the original ordered products, four inverse
divisions, both physical endpoint pairs, 13 direction, J=f[34]/f[36], and
exact e*k=N are unchanged.  The proposition excludes the true ordered-
product coupling before those further necessary gates can be satisfied.

## 1. Hypotheses

Keep the actual original seed

    Z_*=L_*+iT_*, W_*=M_*+iV_*,
    M_*^2-L_*^2=52A,
    V_*^2-T_*^2=52S.

Let l be an odd prime congruent to3 modulo4.  Require good reduction of the
seed norms, l not dividing sigma*Omega.  Let Psi(z) be a rational map with
rational coefficients, preserving the unit circle, such that

    Psi(1), Psi(-1) are each in {1,-1}.

Require that it have no pole on the real unit circle.  The specified
families of words below satisfy this automatically.

For the local certificate, require a primitive homogeneous half-angle chart
(A(s,t),B(s,t)) for Psi, with coefficients integral at l and no common zero
on P^1(F_l).  The negative source is

    theta=((t^2-s^2)+2ist)/(s^2+t^2),

and the positive phase is

    Psi(theta)=((A^2-B^2)+2iAB)/(A^2+B^2).

Remove common polynomial factors before invoking this condition.  A common
factor of a nonreduced chart can create a spurious zero after clearing
denominators.  Normalize away common coefficient l-content as well.

Because l is inert, neither s^2+t^2 nor A^2+B^2 vanishes at a projective
F_l point: a sum of two squares is zero only when both coordinates are
zero.  Thus this chart has nonzero denominator at every source residue.

For a globally coprime real homogeneous chart, A^2+B^2 is also strictly
positive on real projective points.  In particular no artificial real
root is introduced by clearing denominators.

## 2. The finite certificate

Let S_l={z in F_(l^2): N(z)=1}; it has l+1 elements and is parametrized
bijectively by P^1(F_l).  Define the logarithmic angular derivatives

    kappa_Psi(epsilon)=epsilon*Psi'(epsilon)/Psi(epsilon),
    epsilon in {1,-1}.

They are rational and integral at l under the stated good-reduction
conditions.  For unit-circle maps these are the real angular derivatives;
the algebraic expression defines their reductions without numerical angles.

The acceptance checks are:

1. For every z in S_l except1,-1,

       Re(W_*Psi(z))^2-Re(Z_*z)^2-52A !=0 mod l.

2. At the positive source anchor,

       L_*T_*-M_*V_* kappa_Psi(1) !=0 mod l.

3. At the negative source anchor,

       M_*V_* kappa_Psi(-1)-L_*T_* !=0 mod l.

There are exactly l+1 zero/nonzero checks: l-1 ordinary source values and
two anchor derivative checks.  They use the actual complete seed residues,
not a short receiver tag or an arbitrary isomorphic circle.

## 3. Why acceptance proves the original coupling exclusion

Write

    D0=s^2+t^2, D=A^2+B^2,
    ell=L_*(t^2-s^2)-2T_*st,
    m=M_*(A^2-B^2)-2V_*AB.

After choosing a primitive l-integral chart, the cleared exact numerator is

    H=m^2 D0^2-ell^2 D^2-52A D0^2 D^2.

The two anchor assumptions imply that H vanishes at (0:1) and (1:0), hence
H is divisible by st as a polynomial over the l-integral coefficient ring.
Let Q=H/(st).  Dividing by an additional nonzero constant4 is harmless when
convenient; the proof does not depend on a normalization convention.

At a nonanchor source residue, all the denominator factors and st are
units.  Therefore Q is zero if and only if the actual rational coupling
residual in check1 is zero.

At the first anchor use x=s/t.  The negative source angle has derivative2
with respect to x at0, so the derivative of its real coordinate squared is
-4L_*T_*.  Regardless of whether Psi(1)=+1 or-1, the positive coordinate
squared has derivative -4M_*V_*kappa_Psi(1).  Therefore the derivative of
the true residual is

    4[L_*T_*-M_*V_* kappa_Psi(1)].

At infinity use y=t/s.  The negative source angle has derivative-2 there;
the residual derivative is

    4[M_*V_* kappa_Psi(-1)-L_*T_*].

The omitted cleared-denominator factors are units by the chart assumption.
Thus checks2 and3 are precisely the nonvanishing of the anchor values of Q,
up to units.  They cannot be replaced by evaluating H at the anchors: H
vanishes there for structural reasons.

Acceptance consequently proves that Q has no projective F_l root.  Any
rational projective root of Q could be written with coprime integer source
coordinates and reduced modulo l, a contradiction.  Thus the exact
rational coupling H=0 has only the two rational source anchors.

For the actual mother problem, theta=1 reproduces the original negative
seed below L0; theta=-1 has T<0.  This remains true even if Psi sends one
of those anchors to the opposite positive seed sign.  Neither source is
in the original physical mother set.  Hence the specified graph admits
no original integer four-root lift for either J branch.

This is a specialization proof at the exact actual input.  It is not an
inference from generic function-field behavior or from a finite search for
rational points.

## 4. Word generators with automatic good reduction

Two useful generators are

    P_n(z)=z^n, n a nonzero integer,
    F_(a:b)(z)=(b z+a)/(a z+b), (a:b) in P^1(Q).

For F use coprime integers a,b and require

    a^2-b^2 !=0 mod l.

This condition allows b=0 (the inversion map), but excludes degenerate
circle maps at parameter+1 or-1.  It also ensures that the true real map
has no pole on the real unit circle.  The canonical half-angle updates are

    F_(a:b): (A,B) -> ((b+a)A,(b-a)B),

and, for positive n,

    P_n: A_new+iB_new=(A+iB)^n.

For negative n change the sign of B after the positive |n| power.  Since
2 and b+a,b-a are units modulo l, these updates preserve the property that
A,B have no simultaneous zero.  A simultaneous zero after a power would
force both A+iB and A-iB to be zero, hence A=B=0.  This is an exact
good-reduction proof; no high-degree resultant or coefficient expansion is
needed for these words.

The logarithmic derivatives at the two anchors are

    P_n: kappa(1)=kappa(-1)=n,
    F_(a:b): kappa(1)=(b-a)/(b+a),
               kappa(-1)=(b+a)/(b-a).

An optional sign generator z -> -z has both derivatives1 and exchanges
the two anchor signs.  It can be included using the same proposition.

## 5. Finite signatures compose exactly

A sufficient local signature of Psi consists of

    its function f:S_l -> S_l,
    its two anchor signs f(1),f(-1),
    its two kappa values in F_l.

The anchor signs are already contained in f but are useful to store
explicitly.  For an outer map G and inner map F,

    f_(G o F)(z)=f_G(f_F(z)),
    kappa_(G o F)(epsilon)
       =kappa_F(epsilon)*kappa_G(f_F(epsilon)).

This is the chain rule.  Because every intermediate anchor value is+1 or-1,
the two stored derivatives suffice; derivatives at the other l-1 points
are not needed for this certificate.  The state space is finite even when
the degree and word length are unbounded.

Every word must be supplied or independently authenticated, and its
generator conditions checked.  An arbitrary unverified signature is not
a proof.  But once its signature has been composed from valid generators,
the acceptance test above certifies the entire rational graph without
expanding its potentially enormous numerator polynomial.

For P_n, the function on S_l depends on n modulo l+1, whereas its two
derivatives depend on n modulo l.  This recovers the exact exponent period
l(l+1), including the crucial endpoint information.  At l=11, the actual
receiver gives the previously certified period132 and the all-source
families n=2 mod132 after the appropriate F parameter.

## 6. What a failed signature means

The first failed check should be returned explicitly: either a nonanchor
norm-one source z where the actual coupling residue vanishes, or an anchor
whose divided quotient derivative vanishes.  This identifies why that
particular finite certificate cannot prove the graph exclusion.

It does not prove that a rational or integer point exists.  In particular
the reflection source conj(Z_*)/Z_* used in the exponent-panel boundary is
a finite-field witness to failure of the method; its global real
reflection reverses T and is outside the physical mother set.  No
same-mother counterexample is claimed.

Conversely, an accepted signature excludes every nonanchor rational
coupling source on the specified graph.  Both anchor sources miss the
original mother domain, so it excludes every candidate retaining the
original integer-divisor, target, stock, and physical-window conditions,
including nonprimitive targets and either exact stock branch.  No finite computation or local square is
substituted for an original mother-axis positive witness.

## 7. A physically feasible noncommuting word, independently expanded

Consider the actual word

    Psi=F_(1/2) o P_3 o F_(1103/1000) o P_2.

It is not merely a single outer F applied to theta^6.  Write
alpha=-103/2103 and y for the half-angle of theta^2.  The output half-angle
of this word is

    (1/3)*(3alpha*y-alpha^3*y^3)/(1-3alpha^2*y^2).

A single F after theta^6 would have half-angle

    beta*(3y-y^3)/(1-3y^2).

Equality of their linear Taylor coefficients forces beta=alpha/3;
equality of their cubic coefficients then forces alpha^3=alpha.  The
actual alpha is neither0 nor+/-1.  Thus these are different rational
maps.  The same calculation covers an inverse sixth power by absorbing
the sign into beta.

The positive half-angle chart of the genuine word can be constructed
without any unknown divisor:

    A1=2103(t^2-s^2), B1=-206st,
    A=3(A1^3-3A1B1^2),
    B=3A1^2B1-B1^3.

It has degree6 and coefficient content1.  Direct polynomial composition
and expansion of the original coupling produce a degree28 numerator;
after removing exactly4st the degree26 quotient has the following values
at the twelve projective source points modulo11:

    [9,5,3,6,3,7,10,9,2,9,6,2].

All are nonzero.  The replay also checks no projective roots modulo23
or43, but modulus11 alone suffices for the proof.  This independent
polynomial implementation imports neither the parent's jet-state engine
nor any R8 core.  With the jet receipt supplied it compares every value
after the exact denominator-unit scaling, including both anchors.

There is an actual physical real crossing.  At native half-angles

    x=-487/1000 and x=-61/125

the original coupling residual has signs + and -, respectively.  The
two endpoint points have T,M,V positive and strictly satisfy both
original endpoint pairs.  The total positive argument variation is
bounded by

    (2 * 2 * (2103/103) * 3 * 3)/1000
       =18927/25750 <1<pi/2.

The factors are the source-angle derivative bound, the first power,
the maximum angular derivative of F_(1103/1000), the second power,
and the maximum angular derivative of F_(1/2).  The composite argument
is monotone.  Since both endpoint W values lie in the first quadrant,
the whole short W arc remains there.  The negative-circle arc remains
in its strict original windows by its already established monotonicity.
The intermediate-value theorem yields a positive real four-root
intersection with the correct ordered products and literal t window.
The finite certificate excludes every nonanchor rational coupling source.
The two anchors miss the original mother domain.  No real point
is being counted as an integer original-axis witness.

For comparison, the same word with final F_(259/200) has actual quotient
roots0,6,9,infinity modulo11, while it has none modulo23 or43.  This
provides an explicit anchor-derivative and ordinary-value boundary
control for the reusable gate.  It is not a same-mother positive point.

## 8. Accepted signatures give further unbounded word families

The word P_(1+132k) has the identity signature at11: its values on the
12-element norm-one group are unchanged, and its two derivatives are1
modulo11.  Therefore precomposing the accepted noncommuting word above
with P_(1+132k) preserves the entire certificate for every k>=0.

The resulting rational map has degree

    6(1+132k)=6+792k,

and has no rational source in the original mother domain satisfying the
true coupling.  This
is not a classification by degree alone: every one of these degrees is
divisible by3, whereas a single graph F_c(theta^n) with3 dividing n has
the unavoidable reflection root modulo11 described in the other note.
The noncommuting word changes the actual finite-field map, and the
values-and-two-derivatives certificate detects that change.

In fact the entire first-power residue class is available.  Replace the
initial P_2 directly by P_s with

    s=2+132k, k>=0.

Its signature is the same as that of P_2, so the resulting words all have
the accepted signature.  Their degrees are3s=6+396k.  Write their fixed
outer map as

    G=F_(1/2) o P_3 o F_(1103/1000).

This is a continuous covering of the real unit circle of topological
degree-3.  Its preimage of the positive W quadrant has three disjoint
proper arc components.  Any argument interval longer than2pi contains a
full lift of at least one of these components: a cut in one full turn
can split at most one of the three components, leaving another whole.

Along the already certified original source arc x in(-8/15,-1/2), the
phase theta^s sweeps an argument interval of length s*delta.  Since
delta>1/20 and2pi<13/2, every s>=130 has s*delta>2pi.  All k>=1 in the
displayed residue class have s>=134.  One full positive-W quadrant
preimage component therefore lies strictly within that original
physical negative arc.  The coupling residual at its two W-axis
endpoints has opposite signs T^2+52S and -L^2-52A.  This gives a real
positive original-product crossing in the literal physical windows.

Together with the direct degree6 bracket for k=0, every word of degree

    6+396k, k>=0,

is physically feasible over the reals and excluded for every rational
source in the original mother domain by the finite signature.  This is a second unbounded-degree,
physically feasible nonlinear family.  Every displayed degree is
divisible by3, so the mod11 obstruction cannot be explained by replacing
the word with a single F after a power of the same degree.  No real
crossing is a full integer stock witness.

Replay:

    python verify_word_polynomial_audit.py --inputs PATH_TO_FIXED_INPUTS --output-dir output

Optionally add --jet-certificate PATH_TO_PARENT_JET_RECEIPT to perform
the independent, value-by-value comparison of the two algorithms.
