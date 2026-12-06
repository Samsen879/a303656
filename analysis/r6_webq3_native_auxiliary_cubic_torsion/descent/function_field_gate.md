# Fixed auxiliary M: no uniform rational point formula on the new dual curve

## Exact theorem

For every fixed nonzero rational number \(m\), let \(r\) be an indeterminate and

\[
d(r)=m(r^2+m),\qquad J_r:\ w^2=u(u+d(r))(u+9d(r)).
\]

Then

\[
J_r(\mathbb Q(r))=\{O,(0,0),(-d(r),0),(-9d(r),0)\}.
\]

The same statement holds over \(K(r)\) for any characteristic-zero field \(K\) and \(m\in K^\times\). In particular it also applies to the two independent variables \((m,r)\) over \(\mathbb Q\). There is no unrestricted rational-function recipe, of any degree, producing a nontorsion point from just the nearest-square parameters.

## Proof

The nonsingular conic

\[
s^2=m(r^2+m)
\]

has the rational point \((r,s)=(0,m)\). Its function field is \(K(t)\), with explicit parameterization

\[
r=\frac{2mt}{m-t^2},\qquad s=\frac{m(m+t^2)}{m-t^2}.
\]

The deck involution above \(K(r)\) is \(t\mapsto-m/t\); it fixes \(r\) and negates \(s\). Over this conic a point on \(J_r\) gives a point on the fixed elliptic curve

\[
J_0:\ y^2=x(x+1)(x+9)
\]

by \(x=u/d\), \(y=w/(ds)\). This is a rational map from a genus-zero curve to a genus-one curve. If nonconstant it extends to a morphism of smooth projective curves, and Riemann–Hurwitz would give

\[
-2=\deg(f)\cdot0+\deg(R)\ge0,
\]

a contradiction. Thus the point on \(J_0\) is constant. But the deck involution fixes \(x\) and negates \(y\); a constant point descending from \(K(r)\) must satisfy \(y=-y\), hence \(y=0\), or be the point at infinity. Rescaling gives exactly the four displayed points.

The same proof works for the original image family \(y^2=x(x-d)(x-4d)\), replacing the fixed curve by \(y^2=x(x-1)(x-4)\).

A primary reference for the only general curve theorem used is The Stacks Project, Section 53.12, Lemma 53.12.2 (Riemann–Hurwitz), https://stacks.math.columbia.edu/tag/0C1B. All arithmetic and the explicit twist/parameterization are derived above.

## A finite-degree quantitative consequence

Take any rational-function pair

\[
u(r)=A(r)/B(r),\qquad w(r)=E(r)/F(r)
\]

with the degrees of all four polynomials at most \(d_0\), and with \(B,F\ne0\). If this is not one of the four torsion identities, the polynomial

\[
H(r)=E(r)^2B(r)^3-F(r)^2A(r)(A(r)+d(r)B(r))(A(r)+9d(r)B(r))
\]

is nonzero and has degree at most \(5d_0+4\). Therefore this one formula can produce genuine finite points on specialized curves for at most \(5d_0+4\) distinct rational values of \(r\), excluding poles. A finite list of \(N\) such formulas produces nontorsion points at no more than \(N(5d_0+4)\) rational parameters. This is a degree bound, not a restriction on the height of an individual specialized point.

## Exact specialized countercontrol

The function-field assertion does not imply that any particular specialization has rank zero. At

\[
m=69,\quad r=166,\quad d=1906125,
\]

the actual point

\[
(u,w)=(791775,6191680500)
\]

is nontorsion and was used in the independent class-changing control. Indeed the good-prime counts at 7 and 41 are 8 and 36, so rational torsion has order dividing 4; the displayed rational 2-torsion already has size 4, whereas this point has nonzero ordinate. Its constant formula has the exact defect

\[
6191680500^2-791775(791775+d(r))(791775+9d(r))
\]

\[
=-33926766975\,(r-166)(r+166)(r^2+40444).
\]

Thus it works at the two rational parameters \(r=\pm166\), and does not extend to a uniform rational point formula. This is a same-family actual positive control for the distinction between generic rank and specialized arithmetic.

The literal problem uses the fixed value \(m=M\) and the single enormous integer \(r=\lfloor\sqrt{PC}\rfloor\). The theorem excludes uniform rational formula methods, not a specialized point at that integer. It gives no representation or negative certificate for literal C.

## Frozen-M positive-norm family with no rational quartic section

The quadratic-polynomial basechange theorem independently developed and audited in this round applies to every \(r(t)=At^2+Bt+c\), \(A\ne0\), when \(M\) has an odd valuation at the literal good prime 1327. In particular take

\[
r(t)=\frac{t^2+1-M}{2},\qquad T(t)=r(t)^2+M.
\]

Then

\[
T(t)=(r(t)-1)^2+t^2.
\]

Writing \(b=r(t)-1\) and \(P=173^2+100^2\), the explicit rational functions

\[
a(t)=\frac{173b+100t}{P},\qquad c(t)=\frac{173t-100b}{P}
\]

satisfy \(a(t)^2+c(t)^2=T(t)/P\). Thus this family uses the very same frozen auxiliary \(M\) and split factor \(P\), and is positively a Gaussian norm over \(\mathbb Q(t)\).

Nevertheless the corresponding auxiliary width-two quartic has no rational section over \(\mathbb Q(t)\): its elliptic image family has only 2-torsion by the quadratic-polynomial theorem, while the desired first Kummer class \([M]\) differs from the exceptional classes 1 and \([MT(t)]\). This is a function-field countercontrol to global lifting. It does not assert absence of rational points on any individual rational or integer fiber, and it is not a conclusion on the literal original integer C.
