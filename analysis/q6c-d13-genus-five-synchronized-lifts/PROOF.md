# Q6c: an exact genus-5 interface and an infinite elliptic-coset exclusion

## Status and quantifiers

This note adds a structural interface and an infinite-family exclusion at the
**original receiver tagged 1694572635**. All constants are reconstructed from
the three SHA-pinned files in fixed_inputs by verify_genus5_interface.py.
The code imports neither the principal Q6c verifier nor a derived anchor file.

The genus-5 curve below is the rational envelope of the original axis problem.
Integer axes still require the original lattice cuts, signs, Gaussian
orientation, stock allocation, and both physical endpoints. Rational points on
one elliptic quotient do not replace those requirements.

The main additional exclusion has the following mother-problem quantifier:

> For every original integer-axis solution at this fixed receiver, with either
> whole-block allocation J=f34 or J=f36 (indeed, with any allocation), its
> E1-projection does not belong to the explicitly defined infinite coset
> \(\{[7+60k]P:k\in\mathbb Z\}\).

This exclusion is unconditional once the pinned original anchor and constants
have been checked. The coset has infinitely many rational partial lifts in the
literal signed physical interval, all of ternary depth 3124. These partial
lifts are **not claimed to be integer circle points or actual stock axes**.
Their missing S-side square is irrational for every k, so none can become a
complete original solution.

## 1. The exact three-quadrics model

Write

\[
 \alpha=52A,\qquad \beta=\sigma,\qquad
 \gamma=\beta+52S.
\]

All three are positive, and \(\gamma>\beta\). With the original notation,

\[
 \alpha+\beta=26(U-3^{22610}),\quad
 \gamma=26(U+3^{22610}),\quad
 \alpha+\gamma=26(U+3^{92378}).
\]

Let C be the projective curve in coordinates \([L:T:M:V:Z]\) given by

\[
 L^2+T^2=\beta Z^2,\qquad
 M^2-L^2=\alpha Z^2,\qquad
 V^2-T^2=(\gamma-\beta)Z^2.                 \tag{1}
\]

Every original axis gives a point of C with \(Z=1\), where

\[
 L=b-13a,\quad T=t-13d,\quad M=b+13a,\quad V=t+13d.
\]

Conversely, an affine integer point satisfying the original signs and cuts

\[
 M-L\equiv V-T\equiv0\pmod{26},\qquad
 M+L\equiv V+T\equiv0\pmod2
\]

recovers

\[
 a=(M-L)/26,\quad b=(M+L)/2,\quad
 d=(V-T)/26,\quad t=(V+T)/2.
\]

Equation (1) gives \(ab=A\) and \(dt=S\). With \(L<0<T\) and positive M,V,
positivity follows from \(\alpha>0,\gamma-\beta>0\). To identify an original
D=13 axis, retain \(T\equiv5L\pmod{13}\), the physical bridge, the actual
integer t endpoints, and the original stock decomposition with its quantifiers.
No quotient construction removes these tests.

The two original square radicands are
\[
 R_0=\beta-T^2=L^2,\qquad R_1=\beta-T^2+\alpha=M^2.
\]
The separate reverse S-side square is \(V^2=T^2+52S\).
They must not be conflated. Once an integer circle point is constructed,
\(R_0\) is already a square; testing M and V then tests two additional roots.

### Projective smoothness, including infinity

The coefficient columns of the diagonal quadrics are

\[
 (1,-1,0),\ (1,0,-1),\ (0,1,0),\ (0,0,1),\
 (-\beta,-\alpha,-(\gamma-\beta)).
\]

Their ten ordered 3-by-3 minors are

\[
 1,\ 1,\ -(\alpha+\gamma),\ 1,\ -(\gamma-\beta),\
 \alpha+\beta,\ 1,\ -\gamma,\ \alpha,\ -\beta.
\]

Every minor is nonzero. If a point were singular, a nonzero linear
combination of the gradients would annihilate all coefficient columns whose
coordinates are nonzero. Since every three columns are independent, at most
two coordinates could then be nonzero. But the equations say that the
corresponding one or two independent columns have a nontrivial linear
combination with coefficients equal to coordinate squares. This is
impossible. Thus C is smooth everywhere.

At \(Z=0\), scaling L to 1 gives
\[
 [1:\pm i:\pm1:\pm i:0],
\]
eight geometric points and no rational points. In particular, every rational
point of C is in the affine chart \(Z=1\).

### Degree and genus: a squareclass proof

Put \(x=L^2\) on the affine chart and define

\[
 f_1=x,\qquad f_2=\beta-x,\qquad
 f_3=x+\alpha,\qquad f_4=\gamma-x.
\]

The four finite zeros \(0,\beta,-\alpha,\gamma\) are distinct. For each i,
the valuation at the unique zero of \(f_i\) is odd for \(f_i\) and zero for
the other three. Therefore the four squareclasses are independent, even over
\(\overline{\mathbb Q}(x)\). Consequently

\[
 \mathbb Q(C)=
 \mathbb Q(x)(\sqrt{f_1},\sqrt{f_2},\sqrt{f_3},\sqrt{f_4})
\]

has degree 16 and is geometrically a field. This proves geometric
irreducibility. The five branch points are the four finite zeros and infinity.
At each, the inertia group has order two. At infinity its generator changes
all four root signs simultaneously. Riemann-Hurwitz gives

\[
 2g(C)-2=16(-2)+5\cdot8=8,\qquad g(C)=5.       \tag{2}
\]

This calculation is specific to the actual nondegenerate parameters and does
not assume smoothness or independence merely from the visual form of (1).

## 2. Five explicit elliptic interfaces

There are four triple-product characters and one four-product character.
Their equations and maps are:

| Curve | Equation | Map from C, with x=L² |
|---|---|---|
| E1 | \(Y^2=X(X-\alpha)(X+\beta)\) | \(X=-x,\ Y=LTM\) |
| E2 | \(Y^2=X(X-\beta)(X-\gamma)\) | \(X=x,\ Y=LTV\) |
| E3 | \(Y^2=X(X-\alpha)(X+\gamma)\) | \(X=-x,\ Y=LMV\) |
| E4 | \(Y^2=(X-\beta)(X+\alpha)(X-\gamma)\) | \(X=x,\ Y=TMV\) |
| E5 | \(Y^2=(X+\beta\gamma)(X-\alpha\gamma)(X-\alpha\beta)\) | \(X=\alpha\beta\gamma/x,\ Y=\alpha\beta\gamma LTMV/x^2\) |

The last formula follows from the quartic
\(y^2=x(\beta-x)(x+\alpha)(\gamma-x)\) by \(X=\alpha\beta\gamma/x\).
All maps extend as maps of smooth projective curves.

The discriminants are respectively

\[
\begin{split}
 &16\alpha^2\beta^2(\alpha+\beta)^2,\\
 &16\beta^2\gamma^2(\gamma-\beta)^2,\\
 &16\alpha^2\gamma^2(\alpha+\gamma)^2,\\
 &16(\alpha+\beta)^2(\alpha+\gamma)^2(\gamma-\beta)^2,\\
 &16\alpha^2\beta^2\gamma^2
       (\alpha+\beta)^2(\alpha+\gamma)^2(\gamma-\beta)^2.
\end{split}
\]

All are nonzero, and all five curves have full rational 2-torsion. The
original integer anchor maps to an explicitly verified rational point on
each curve.

The displayed character maps have degree **eight**: C has degree 16 over x,
whereas each character curve has degree two over x. Separately, negating one
of the five projective coordinates defines an involution with eight fixed
points. Its quotient has genus one by Riemann-Hurwitz, and the quotient map
has degree **two**. The corresponding genus-one quotient maps to the displayed
character curve with degree four. These degrees describe different maps.

After using the rational anchor to choose origins, the degree-four map is an
isogeny with kernel the full rational 2-torsion. Indeed its deck group is the
four even root-sign changes, acting freely. It therefore factors as
multiplication by two followed by an isomorphism. Thus the natural
degree-two genus-one quotient has Jacobian isomorphic to the displayed
elliptic curve, although the displayed product formulas themselves have
degree eight.

The five pulled-back differentials \(dx/y_I\), for the four triples I and the
four-element set I, have distinct sign characters. They are linearly
independent. Since (2) says the space of regular differentials has dimension
five, they form a basis. The resulting map
\(\operatorname{Jac}(C)\to E1\times\cdots\times E5\) is an isogeny.
This says nothing by itself about ranks, generators, integral points, or
closure of the original branch.

### Common-x squareclass gluing is reversible

Fix \(x\in\mathbb Q\) for which all \(f_i(x)\ne0\), as is true in the physical
window. Suppose, **at this same x**, that four rational numbers \(y_i\) obey

\[
 y_i^2=\prod_{j\ne i}f_j(x),\qquad i=1,2,3,4.
\]

Writing \(F=\prod_i f_i(x)\), define

\[
 z_i=\frac{\prod_{j\ne i}y_j}{F}.             \tag{3}
\]

Then \(z_i^2=f_i(x)\), and in fact \(\prod_{j\ne i}z_j=y_i\).
This proves both necessity and sufficiency of the four common-x
triple-product conditions for a rational lift. An equivalent linear
description is that the four-by-four matrix with zero diagonal and ones
off the diagonal is invertible over \(\mathbb F_2\).

If x is an integer, a rational square root of each integer \(f_i(x)\) is
automatically an integer. Even then, retain the original signs and lattice
cuts, stock allocation and physical bounds. Four unrelated elliptic points
with different x-values cannot be glued.

In the existing exact integer-circle interface, L and T are already known.
Then E1 at \(X=-L^2\) tests M, and E2 at \(X=L^2\) tests V. Their product
ordinates must be divisible by LT in the rational sense; rational roots of
the integer radicands are integer automatically. This gives a precise place
to attach elliptic methods without dropping either original square.

No genus-zero or genus-one curve can admit a nonconstant rational map onto
the complete smooth C: a rational map extends to the smooth projective
models, and Riemann-Hurwitz would require
\(2g_{\rm source}-2\ge d(2\cdot5-2)>0\).
Thus a global rational section of one elliptic quotient cannot supply a
complete unrestricted inverse.

## 3. Infinite coset exclusion with real nonvacuity

Let \((L_*,T_*,M_*,V_*)\) be the pinned original positive-axis anchor and put

\[
 P=(-L_*^2,L_*T_*M_*)\in E1(\mathbb Q),\qquad
 \mathcal K=\{[7+60k]P:k\in\mathbb Z\}.
\]

### The exclusion theorem

For every \(Q=(X,Y)\in\mathcal K\),
\[
 \gamma+X\notin\mathbb Q^{\,2}.              \tag{4}
\]
In particular, for every complete original D=13 integer-axis solution,
\[
 (-L^2,LTM)\notin\mathcal K.                 \tag{5}
\]
Both J=f34 and J=f36 inherit (5) without a change of coefficients or proof.
This is a statement about the original full-axis projection, not a
replacement of its quantifiers by congruence solvability.

**Proof.** At 31 the actual coefficients and anchor are
\[
 (\alpha,\beta,\gamma)\equiv(18,21,20),\qquad
 P\equiv(29,4).
\]
Thus \(E1\) is \(Y^2=X^3+3X^2+25X\) modulo 31 and has good reduction there.
Exact group operations give

| Point | Reduction modulo 31 |
|---|---|
| P | (29,4) |
| 2P | (19,4) |
| 3P | (11,27) |
| 5P | (30,16) |
| 7P | (24,30) |

The denominators in the indicated doubling and additions by 2P are
8,21,8,20, all nonzero modulo 31. A complete 20-step group computation shows
that P has exact order 20 in \(E1(\mathbb F_{31})\). Therefore every
\([7+60k]P\) has the same finite affine reduction (24,30). Its rational X,Y
are 31-integral, and
\[
 \gamma+X\equiv20+24=13\pmod{31}.
\]
The value 13 is a nonzero nonsquare modulo 31. A rational square that is
31-integral and a 31-unit reduces to a square, contradiction. This proves
(4) for every integer k. In a complete original axis, however,
\(\gamma+X=\gamma-L^2=T^2+52S=V^2\), proving (5). ∎

This argument is an infinite arithmetic obstruction. The finite field
calculation certifies a group period, not an upper bound on searched axes.

### P is non-torsion

The same pinned coefficients have good reduction at 11, and direct counting
of the 121 affine pairs plus infinity gives
\[
 \#E1(\mathbb F_{11})=12.
\]
If P were torsion, the order-20 reduction at 31 would force its rational
torsion order to have a factor 5. Prime-to-11 torsion injects under good
reduction at 11, which would force \(5\mid12\). This contradiction proves
that P is non-torsion. The proof needs no Mordell-Weil generators or rank
upper bound.

### Rational partial lifts for every odd multiple

For the three roots \(e_i=0,\alpha,-\beta\), the original point has
squareclass signature
\[
 \bigl([X(P)-e_1],[X(P)-e_2],[X(P)-e_3]\bigr)=(-1,-1,1).
\]
The chord identity proves this signature is a group homomorphism away from
the roots, with its usual continuous extension at 2-torsion: if the line
through R,S is \(\ell(X)\), substitution at \(e_i\) gives
\[
 (X(R)-e_i)(X(S)-e_i)(X(R+S)-e_i)=\ell(e_i)^2.
\]
Consequently every odd multiple of P has the same signature. None of the
nonzero multiples under discussion is 2-torsion because P is non-torsion.
Thus each Q in \(\mathcal K\) admits rational roots
\[
 -X=L^2,\qquad \alpha-X=M^2,\qquad \beta+X=T^2.
\]
These give the circle and A-side square exactly. Equation (4) forbids the
remaining rational root V.

### Exact original ternary depth for the whole coset

Let \(r=3124\), and let \(Q_0=(-\beta,0)\) be the rational 2-torsion point.
At 3, \(\beta\) and \(\alpha+\beta\) are units, whereas
\(v_3(\alpha)=22610\). Put \(c_0=\beta(\alpha+\beta)\), a 3-unit, and
\(R=P+Q_0\). Translation by this 2-torsion point gives

\[
 X(R)=-\beta+\frac{c_0}{T_*^2},\qquad
 Y(R)=-\frac{c_0\,Y(P)}{T_*^4}.
\]

Since \(v_3(T_*)=r\) and L*,M* are 3-units,
\[
 v_3(X(R))=-2r,\quad v_3(Y(R))=-3r,\quad
 v_3(z(R))=r,\qquad z=-X/Y.
\]

The formal group at infinity of this integral Weierstrass equation has
integral coefficients, whether or not the special fiber at 3 is smooth.
For every integer n,
\[
 [n]z=nz+z^2G_n(z),\qquad G_n\in\mathbb Z_3[[z]].
\]
If \(3\nmid n\), the first term has valuation r and all later terms have
valuation at least 2r, so \([n]z\) has valuation r. Its X-coordinate
therefore has valuation \(-2r\). For odd n, \(nP=Q_0+nR\), and translating
back gives
\[
 X(nP)+\beta=\frac{c_0}{X(nR)+\beta}.
\]
The right side has valuation \(2r\). The rational T supplied by the
squareclass argument has valuation exactly r.

Every \(n=7+60k\) is odd and a 3-unit. Hence **all** partial lifts in the
coset have \(v_3(T)=3124\). The script separately confirms this for 7P
using division polynomials modulo \(3^{6250}\), whose denominator is a
3-unit; this finite confirmation is not the proof of the all-k assertion.

### A separate exact infinite family at every deeper ternary depth

There is a stronger transfer statement. Because \(r=3124>1\), for every
formal parameter of valuation \(v\ge r\),
\[
 [3]z=3z+O(z^2)
 \quad\Longrightarrow\quad v_3([3]z)=v+1:
\]
the linear term has valuation \(v+1<2v\), while every nonlinear term has
valuation at least \(2v\). Iterating this observation and then applying a
3-unit multiplier proves, for **every nonzero odd integer n**,
\[
 v_3(T_n)=3124+v_3(n).                       \tag{6}
\]

The mod-31 proof of (4) in fact excludes the larger coset
\[
 \mathcal B=[7]P+[20]\mathbb ZP.
\]
Accordingly, every complete original integer-axis projection avoids
\(\mathcal B\), not merely the smaller \(\mathcal K\).

For every integer \(a\ge0\), define \(c_a\) by the four-term cycle
\[
 \begin{array}{c|rrrr}
 a\bmod4&0&1&2&3\\ \hline
 c_a&7&49&43&1 .
 \end{array}
\]
Equivalently, \(0<c_a<60\),
\[
 c_a\equiv7\cdot3^{-a}\pmod{20},\qquad c_a\equiv1\pmod3.
\]
Define the exact infinite layer
\[
 \mathcal B_a=
 \{[\,3^a(c_a+60k)\,]P:k\in\mathbb Z\}.
\]
Every multiplier is nonzero and odd, has 3-adic valuation exactly a, and is
7 modulo 20. Therefore every point of \(\mathcal B_a\) has rational
L,T,M, exact T-depth \(3124+a\), and an irrational missing V. All
\(\mathcal B_a\) are subsets of the excluded coset \(\mathcal B\).

The relevant original phase comparisons are precise:

| Actual whole-block allocation | Necessary phase for depth \(3124+a\) | Depth layers within the certified outer range |
|---|---|---|
| J=f34 | \(\tau=3124+a\) | \(0\le a\le1608\) |
| J=f36 | \(\tau=19486-a\) | \(0\le a\le1605\) |

These are depth-compatible candidate layers, not stock factorizations.
The theorem is that **no complete original axis in either allocation can
project into these layers**. No e,k or actual J is assigned to a rational
partial lift.

### Infinitely many points lie in the exact signed physical window

The directed integer interval calculation proves
\[
 \frac{16831031266473882797}{10^{20}}
 <\frac{-X(7P)}{\beta}
 <\frac{16831031266473882798}{10^{20}},
\]
and compares both endpoints directly, using integers, with
\[
 \frac{L_1^2}{\beta}<\frac{-X(7P)}{\beta}
 <\frac{L_0^2}{\beta}.
\]
It also proves \(Y(7P)<0\). No floating-point estimate is used as evidence.
The separate literal integer endpoints \(t_0,t_1\) are also retained: the
code derives them from the two original radical heights by integer square
roots and certifies
\[
 (t_0^2-13S)^2<t_0^2 T_7^2,\qquad
 t_1^2 T_7^2<(t_1^2-13S)^2,
\]
where \(T_7^2=\beta+X(7P)\). Since both \(t_i^2>13S\), these are exactly
\(t_0<t_7^{\rm real}<t_1\), not just an approximate or rounded height test.

For clarity, the interval algorithm normalizes \(X=\beta x\) and
\(Y=Y(P)y\). Put \(a=\alpha/\beta\),
\(\kappa=x_P(x_P-a)(x_P+1)\). In these coordinates the ordinary chord slope
is used in the exact rational formulas
\[
 x_{R+S}=\kappa\ell^2-(1-a)-x_R-x_S,\quad
 y_{R+S}=-y_R+\ell(x_R-x_{R+S}),
\]
where \(\ell=(y_S-y_R)/(x_S-x_R)\); for doubling,
\[
 \ell=\frac{3x_R^2+2(1-a)x_R-a}{2\kappa y_R}.
\]
Compute 2P, then P+2P, 3P+2P, and 5P+2P. Each operation is enclosed at
scale \(2^{256}\) with outward integer rounding; each division interval
excludes zero. This avoids constructing the enormous exact denominators of
7P while still certifying its exact position.

Since E1 has three real roots, \(E1(\mathbb R)\) is isomorphic as a Lie group
to \((\mathbb R/\mathbb Z)\times(\mathbb Z/2)\). The non-torsion point 60P is
in the identity component, so its integer multiples are dense there:
an infinite cyclic subgroup of a circle is dense, since a proper closed
subgroup of a circle is finite. Thus \(7P+60\mathbb ZP\) is dense in the
component containing 7P. Intersect the strict signed L bridge and the strict
literal t-endpoint inequalities just certified. They define a nonempty open
arc containing 7P, so the coset has infinitely many distinct points in that
arc. Choosing L<0 and T,M>0 gives the required real signs. The uniquely
associated real t-height is monotone in T and lies strictly between the
original integer endpoints. It is irrational because V is irrational.

These infinitely many partial lifts are an exact nonvacuity statement for
the excluded family. They are not claimed to meet integer 26/2 cuts or the
native 13 direction, and no value of J is assigned to them. The theorem
about complete axes is instead (5), which preserves all mother-problem
conditions and applies to both genuine stock allocations.

For the concrete 7P control this distinction is material, not merely
unverified: the same directed real-sign calculation and a separate chord
calculation modulo 13 give physical root residues
\[
 (L_7,M_7,T_7)\equiv(3,3,11)\pmod{13},
 \qquad T_7/L_7\equiv8=-5\pmod{13}.
\]
Thus 7P also fails the original direction \(T\equiv5L\pmod{13}\).
It is a negative control for an incomplete elliptic lift, never a claimed
native integer-circle control or a point passing every earlier local gate.
The all-k missing-V obstruction and the mother-problem exclusion remain
valid independently of this additional failure.

The nonvacuity statement also holds separately for every deeper layer
\(\mathcal B_a\). Its step \([60\cdot3^a]P\) is non-torsion and in the
identity component, whereas its initial multiplier \(3^a c_a\) is odd.
Hence \(\mathcal B_a\) is dense in the same bounded real component as 7P.
It meets the already certified signed L-and-literal-t open arc infinitely
often. This proves infinite real nonvacuity at each exact depth in the
table, without enumerating or expanding any large elliptic multiples.

## 4. Independent audit of the signed ternary interface

In the principal verifier put \(\delta=v_3(T)\),
\[
 s=\max(\delta+1,246-\delta),\qquad
 \varepsilon=\begin{cases}+1&J=f34,\\-1&J=f36.\end{cases}
\]
The condition \(V-\varepsilon T\equiv0\pmod{3^s}\) is correct.

Since \(s>\delta\), it forces \(v_3(V)=\delta\). The opposite factor
\(V+\varepsilon T\) has exact valuation \(\delta\), as 2 is a 3-unit.
Therefore
\[
 v_3(V^2-T^2)\ge s+\delta\ge246.
\]
Because \(v_3(52S)=22610\), the error
\(E=V^2-T^2-52S\) is divisible by \(3^{246}\). The stock CRT independently
gives \(H^2\mid E\); the two physical square bands give
\[
 |E|\le W<H^2\,3^{246}.
\]
Hence E=0 exactly. This is an integer equality argument, not a congruence
projection.

After the 26/2 cuts, set \(d=(V-T)/26\), \(t=(V+T)/2\).
For the plus sign, \(v_3(t)=\delta\) and \(v_3(d)=22610-\delta\).
For the minus sign the roles are reversed. The real whole-block ranges keep
all tested \(\delta\le4732\), far from the equal-depth midpoint. Thus the
recovered tau is the intended original phase. The CRT signs similarly
recover the intended whole H-block allocation.

Conversely, every actual original axis in the indicated phase satisfies
the signed condition: its strong factor has valuation \(22610-\delta\),
which exceeds s throughout the certified outer ranges. Therefore the gate
is necessary as well as sufficient after the other exact interface tests.
At \(\delta=123\), s=124 intentionally retains the sign/phase information;
it is not an off-by-one version of an unsigned square congruence.

## 5. Reproduction and next operation

Run, with assertions enabled:

    python verify_genus5_interface.py
    python verify_source_support_height.py

Both accept an optional --inputs path. The JSON receipts record the pinned
bytes and the short exact arithmetic outputs. The source-support/height
certificate is independent of the genus-5 proof and remains valid on its own.

A concrete next Codex operation is to encode the two simultaneous
common-x lifts E1 and E2, with their fixed squareclasses, physical intervals,
and the already proved signed stock CRT. Attach a quotient-descent or
Mordell-Weil-sieve experiment only after the common-x inverse and these
controls are in place. The present note does not compute the full
Mordell-Weil groups, establish rank bounds, or assert closure of either J.

## Public mathematical references

The calculations and specialization proofs above are supplied explicitly.
The following primary sources verify the standard general background:

1. Michael Stoll, *Diagonal genus 5 curves, elliptic curves over Q(t), and
   rational diophantine quintuples*, §2:
   https://arxiv.org/pdf/1711.00500
2. J. S. Milne, *Elliptic Curves*, second edition, §II.2.7, formal expansions
   at infinity and the integral formal group:
   https://www.jmilne.org/math/Books/EC2.pdf
3. Andrew Snowden, *Elliptic curves over DVRs*, “Reduction of torsion points”,
   for the prime-to-11 torsion injection used here:
   https://websites.umich.edu/asnowden/teaching/2013/679/L08.html
4. Bjorn Poonen, *Elliptic Curves*, §5.2, the real Lie group:
   https://math.mit.edu/~poonen/papers/elliptic.pdf

No text from these sources is quoted verbatim. In particular, the 3-adic
argument uses Milne's general integral formal group, not the characteristic
restriction in Snowden's introductory reduction lecture.
