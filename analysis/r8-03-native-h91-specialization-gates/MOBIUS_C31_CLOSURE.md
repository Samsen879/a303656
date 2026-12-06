# The c=11/12 and c=48/49 native function families are closed at31 for every original u

## Exact input and conclusion

Keep the original E,S,t0,T0,C,Q and

\[
n=E+S(t_0+T_0u),\quad u\in\mathbb Z_{\ge0},\quad
T_n=\gamma^n=X_n+Z_n\sqrt{250}.
\]

For c=11/12 define the actual source point and rational coefficients by

\[
\rho_n=(T_n+c)/(cT_n+1),\quad
s_n=\frac{2(1+c^2)X_n+4c}{2cX_n+1+c^2},
\]

\[
D_n=1-cs_n+c^2,\quad J_n=s_n^3-2s_n,
\quad a_n=\frac{s_n-2c}{D_nJ_n},
\quad b_n=a_n(s_n^2-1)-\frac{1-c^2}{D_n}.
\]

These are exactly the rational coefficients of the native map
h_n(U)=a_nU³+b_n/U, with h_n(rho_n)=T_n and the conjugate identity.

**For every original u>=0, the pulled-back cofactor function
Phi(h_n(U)) is not an L(U)/K(U) norm.** This closes the entire c=11/12
native function family, not just its first member. It does **not** prove
that any actual specialized integer V_u is a nonnorm. In fact every
actual V_u is a31-adic unit, as the replay explicitly checks.

The bounded exploratory search stopped as soon as p=31 was found. No
further prime search was performed. The first native index n0 and the
complete original u=0 certificate are in `mobius_u0_cubic_certificate.json`.

## 1. The uniform original-period certificate

An independent 2-by-2 matrix computation with the literal E,S gives

\[
\gamma^E=\gamma^S=1\pmod{31}.
\]

Consequently X_n=1,Z_n=0 modulo31 for every original t and, in particular,
every retained native u. The coefficient formulas have unit denominators
and give

\[
(c,s_n,D_n,J_n,a_n,b_n)=(19,2,14,4,6,26)\pmod{31}.
\]

Let

\[
M(\xi)=\xi^4+356\xi^3+49286\xi^2+356\xi+1,
\quad B_0=\mathbb Q(\xi).
\]

At31, xi0=3 is a simple root: M(3)=0 and M'(3)=8. It therefore defines
an embedding B0 into Q31. The actual resolvent

\[
R_n(Y)=Y^3-4(b_n/a_n)Y-\xi/a_n^2
\]

has the constant reduction

\[
R_n(Y)=Y^3+24Y+18\pmod{31}.
\]

Its values at Y=0,...,30 are

```
18 12 12 24 23 15 6 2 9 2 18 1 19 16 29 2
3 7 20 17 4 18 3 27 3 30 21 13 12 24 24
```

None is zero. A cubic without a residue-field root is irreducible, so
the monic polynomial is irreducible over Q31 and over B0. In particular
R_n has no root in B0 for any original u.

The literal shortest certificate replaces the 31-value table by these
two polynomial identities in F31[Y], with f=Y³+24Y+18:

\[
Y^{31}-Y\equiv9Y^2-11\pmod f,
\]
\[
(-15Y-5)f+(12Y^2+4Y+3)(9Y^2-11)=1.
\]

Thus gcd(f,Y³¹−Y)=1. The replay checks the first by direct long division
and the second coefficient by coefficient. Root supplied this compact
certificate after separately verifying the no-root computation; this
file independently rechecks its literal data.

## 2. Why this excludes the function norm

This argument can use the proved global two-square-class criterion directly:
that criterion requires a q in B0 with R_n(q)=0. Here no such q exists.

There is also a short independent necessary-factor argument. Put
xi=z² with G(z)=0, E0=B0(z,sqrt(10)), and F=E0(sqrt(11)). The original
irreducibility of G over L implies that F/E0 is quadratic; E0/B0 has
degree dividing4. Since R_n is an irreducible cubic over B0, it has no
root in E0 either.

If Phi(h_n(U)) were a relative norm, look at the zero fibre over the
single root z. Its monic polynomial is

\[
f(U)=U^4-(z/a_n)U+b_n/a_n.
\]

Its zeros do not meet another G-root fibre or a pole. It is squarefree:
a multiple root would force z⁴ to be rational, contradicting degree4
of xi=z². An invariant irreducible factor of this squarefree fibre
would have odd norm valuation. Thus every factor would have to pair
with its conjugate under F/E0, giving

\[
f(U)=(U^2+vU+w)(U^2+\bar vU+\bar w).
\]

Comparing the cubic coefficient gives bar(v)=−v. The linear coefficient
is nonzero, so v is nonzero. Put r=v² in E0; then

\[
w+\bar w=r,\quad v(w-\bar w)=z/a_n,\quad w\bar w=b_n/a_n.
\]

Eliminating w gives exactly R_n(r)=0, a contradiction. Thus the absence
of the cubic root already prevents the required conjugate factorization;
no rank computation, denominator scan, or integer prime veto is involved.

The field irreducibility used here is the independently proved original
G lemma. Here K=Q(sqrt(10)), L=K(sqrt(11)). Explicitly, with
alpha=−178+40sqrt(−11), the relative norms
N(alpha+2)=48576, N(alpha−2)=50000 have rational square classes 759 and5,
and their product has class3795. None belongs to {1,10,11,110}, the
classes of rational numbers that can be squares in L. Hence alpha+2,
alpha−2 and their product cannot be squares in L(sqrt(−11)). The two
radicals are independent; z and z^{-1} recover both and sqrt(−11).
Consequently [L(z):L]=8. This implies irreducibility of M and the
field-degree assertions. Merely being nonsquare over Q would not
have sufficed for this field step.

## 3. The same family still passes all37-adic admissible branches

The literal original period also gives gamma^E=gamma^S=1 modulo37, and

\[
(c,s_n,D_n,J_n,a_n,b_n)=(4,2,9,4,6,32)\pmod{37}.
\]

The following complete table is independently rechecked:

| xi mod37 | q mod37 | R'(q) mod37 | w with q=11 xi w² mod37 |
|---|---|---|---|
| 30 | 21 | 19 | 17 |
| 21 | 30 | 27 | 18 |
| 6 | 32 | 29 | 12 |
| 31 | 5 | 29 | 12 |

All four roots of M are simple. Every displayed cubic root and square
root is simple, so Hensel lifts these compatible data at all B0 places
over37, and hence at all relevant E0 places. This is a full37-adic
admissible-gate pass for each actual member, not just a fixed-precision
pass. The31 obstruction nevertheless rules out the global root.

The result is therefore a **complete37-local-pass / global-function-norm
failure control on the same actual native coefficient family**. The
specialized V_u remains UNKNOWN.

## 4. The single next parameter k=1 also closes, at depth two

As requested, keep p=31 fixed and test only

\[
k=1,\quad c=48/49,\quad a\bmod31=49/2=9,\quad b=1-a=23.
\]

Modulo37 this still gives c=4 and (a,b)=(6,32). The full set of
degree-one M places at31 is xi=3,21, both simple. The cubic screens are:

| xi | reduced R | roots | derivatives | permitted square-class roots |
|---|---|---|---|---|
| 3 | Y³+7Y+8 | 16,30 | 0,10 | 16 only |
| 21 | Y³+7Y+25 | 18 | 18 | 18 |

Thus this candidate passes the degree-one cubic root screen. Root
subsequently supplied a depth-two bad-lift certificate, independently
verified in the attached replay. **The c=48/49 family is also globally
function-closed for every original u.** The exact reason is as follows.

Since X_n²−250Z_n²=1 and (X_n,Z_n)=(1,0) modulo31,
X_n²=1 modulo31². The factor X_n+1 is a unit, so X_n=1 modulo961 for
every original n. Substitution into the literal rational coefficient
formulas gives

\[
(a_n,b_n)=(505,457)\pmod{961}.
\]

The unique M-root lift over xi=3 is xi=871 modulo961. For the resulting
actual resolvent,

\[
R_n(16)=93=3\cdot31\pmod{961},\qquad R_n'(16)=0\pmod{31}.
\]

Therefore R_n(16+31h)=93 modulo961 for every integer h. No root in
Q31 reduces to16. The only remaining residue root30 is nonsquare,
whereas both 11xi and110xi are squares at xi=3 modulo31. Thus root30
belongs to neither permitted global square class.

For completeness, the reduction from E0 to the two classes over B0
is the same37 argument as for c=11/12, since the actual coefficients
remain (6,32) modulo37. At xi=30, the extension E0/B0 splits locally
and R has exactly one Q37 root; any nontrivial E0/B0 conjugates of a
global root would yield distinct Q37 roots. Hence an E0 root must lie
in B0 and is unique. At xi=6 the only residue root is32, a nonsquare,
which excludes classes11 and110. The only surviving classes are
11xi and110xi, and the31 depth-two calculation excludes both. This
uses the already independently proved quartic-factor norm criterion;
the depth-two computation is a new independently replayed control.

The complete37-adic admissible pass remains true for this closed
family as well. Neither closure is an integer V nonnorm statement.
No other k or prime was scanned after these requested checks.

## Replay

```
python3 -I -B mobius_cubic31_replay.py
```

This reads only the supplied frozen input JSON. It checks both exact
original periods, the31 no-root/Bezout certificate, the complete37
simple local data, and the single k=1 depth-two exclusion. It neither
expands V nor reuses any old B+
rank/pairing program. Original9/47/e=73 controls remain in the separate
fixed frozen replay.
