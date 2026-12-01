# A genuine infinite exclusion on a nonsquare-leading chart

This is a negative local theorem with universal parameter and index quantifiers. It is separate from the literal `w1` chart, which was proved everywhere locally soluble.

## Theorem

For every `e` in `Z_41` satisfying

\[
e\equiv4\pmod {41},\qquad
 e\not\equiv660,988\pmod {1681}, \tag{1}
\]

the projective quartic

\[
y^2=f_e(x),
\]
\[
f_e(x)=11[x+e(x^2-250)]^2+
[200+36(x^2-250)][x+e(x^2-250)]-16(x^2-250)^2
\]

has no point over `Q_41`.

In particular, for every **integer** `e` satisfying (1), for every original Pell index `n>=0`, and for every rational `q`,

\[
q^2=11(X_nZ_n+e)^2+(200Z_n^2+36)(X_nZ_n+e)-16
\]

is impossible. The statement covers every frozen index `n=E+S_frozen*t`, `t>=0`, in this parameter family. It requires no identification of `n` with an auxiliary exponent. The leading coefficient is the same genuine nonsquare

\[
2750+1000\sqrt{10}
\]

as in the literal chart. This is an infinite nonsquare-leading exclusion, not a claim derived from modular passage.

## Proof

Modulo 41, for every `e==4 (mod41)`,

\[
\boxed{f_e(x)=17(x-13)^2(x-34)^2.} \tag{2}
\]

The number 17 is a quadratic nonresidue modulo 41. Thus any finite `Q_41` point with integral `x` must reduce to `x=13` or `x=34`, with `y=0` modulo 41. A point with nonintegral `x` is impossible: after dividing its equation by `x^4`, its unit square would reduce to the leading coefficient 17. Equivalently, the projective points at infinity would require a square root of 17 in the residue field.

Write `e=4+41k`. At the two possible finite residue classes, the exact Taylor calculations give

\[
f_e(13)\equiv41(39-5k)\pmod {41^2},
\]
\[
f_e(34)\equiv41(38-5k)\pmod {41^2}. \tag{3}
\]

The derivative with respect to `x` vanishes modulo 41 at each node in (2). Therefore replacing either root `r` by an arbitrary lift `r+41z` does not change the value modulo `41^2`. Since `y=0 (mod41)`, any square would have to be zero modulo `41^2`. Equation (3) forces

\[
k\equiv16\quad\hbox{or}\quad k\equiv24\pmod {41},
\]

which is exactly `e==660` or `e==988 (mod1681)`. Under (1), neither is possible. This proves the theorem.

At the concrete negative control `e=4`, the two values are

\[
f_4(13)\equiv1599=39\cdot41,
\qquad f_4(34)\equiv1558=38\cdot41\pmod {1681}.
\]

Both have odd 41-adic valuation, so neither can be a square. This is an actual exact impossibility certificate for the whole curve, not just a failure at a selected index. The two exceptional congruence classes are left undecided by this theorem; modular passage there is not called a point.

## Replay and controls

```
python q2_global/uniform_41_adic_check.py
```

uses only integer arithmetic. It verifies (2), the nonsquare Legendre symbol, the two values and derivatives giving (3), and the exact exceptional classes. The literal

`w1=145136801226917022041956472894336429954`

is not congruent to 4 modulo 41 and is explicitly outside this exclusion. Its all-place local solubility is proved in `LITERAL_EVERYWHERE_LOCAL.md`.

Together, the actual point `e=2,T=S=0,q=10`, the complete `e=4` local impossibility, and the literal everywhere-local-but-globally-undecided class provide different mathematically meaningful controls. None replaces the protected original nine positives, 47 negatives, or `e=73` control.

## Complete classification in the bad residue class

The first theorem admits an exact refinement; it need not stop after modulo `41^2`. For every `e in Z_41` with `e==4 (mod41)` and nonzero quartic discriminant `Delta_e`,

\[
\boxed{\mathcal C_e(\mathbb Q_{41})\ne\varnothing
\iff v_{41}(\Delta_e)\text{ is odd}.} \tag{4}
\]

For every rational `e` the discriminant is nonzero by the uniform discriminant certificate, so in particular no additional exception is needed for integer parameters in (4).

To prove this, Hensel factorization of (2) yields

\[
f_e=A g_1g_2,
\qquad g_i\in\mathbb Z_{41}[x]\text{ monic quadratic},
\qquad g_i\equiv(x-r_i)^2\pmod {41},
\]

where `r1=13,r2=34`. The two factors are coprime modulo 41. Write

\[
g_i=x^2+b_ix+c_i,
\qquad \delta_i=b_i^2-4c_i.
\]

At a candidate point with `x==r_i (mod41)`, the other factor `g_j(x)` is a square unit, because its reduction is `(r_i-r_j)^2`. Divide `y` by its square root and set `z=x+b_i/2`; then the local equation becomes

\[
y'^2-Az^2=-A\delta_i/4,\qquad y',z\in41\mathbb Z_{41}. \tag{5}
\]

The unit `A` is a quadratic nonresidue. Thus (5) is a norm equation from the unramified quadratic extension `Q_41(sqrt(A))`. Such a norm has even valuation, and every unit is a norm: the residue-field norm from `F_(41^2)` is surjective, and a nonzero residue solution lifts by Hensel. Since `v_41(delta_i)>=1`, equation (5) has a solution in the required neighborhood if and only if `v_41(delta_i)` is even. If it is even, it is at least two, so multiplication by the appropriate power of 41 puts both coordinates in `41 Z_41`; there is no lost neighborhood condition.

The values in (3) show that at least one `delta_i` has valuation exactly one. Indeed, `r_i+b_i/2` is divisible by 41, so

\[
g_i(r_i)\equiv-\delta_i/4\pmod {41^2}.
\]

The two coefficients `39-5k` and `38-5k` cannot both vanish modulo 41. Therefore

\[
\min(v_{41}(\delta_1),v_{41}(\delta_2))=1.
\]

Finally,

\[
\Delta_e=A^6\delta_1\delta_2\operatorname{Res}(g_1,g_2)^2,
\]

and both `A` and the resultant are units. Hence

\[
v_{41}(\Delta_e)=v_{41}(\delta_1)+v_{41}(\delta_2).
\]

Since the minimum summand is one, one summand is even exactly when the total is odd. This proves (4), with both directions and all 41-adic lifts included.

The checker gives controls for both sides of the exact criterion:

* `e=4` has `v_41(Delta_e)=2` and no local point.
* `e=660` has `v_41(Delta_e)=3`. At `x=13`, the integer `f_e(x)/41^2` is congruent to `32=14^2 (mod41)`, with nonzero derivative in the square-root variable, so a genuine Hensel lift gives a `Q_41` point.
* `e=988` also has `v_41(Delta_e)=3`. The analogous Hensel control is `x=198`, with `f_e(x)/41^2==37=18^2 (mod41)`.

These last two are **proved local points only**, not rational points and not frozen integer witnesses. They show that the exceptional congruence classes in the first theorem cannot simply be included in its negative conclusion.

## A growing family that already satisfies the frozen physical gates

The negative theorem yields a more direct frozen corollary with parameters of unbounded height. For **every** frozen index `n=E+S_frozen*t`, `t>=0`, write `X=X_n,Z=Z_n` and choose any integer `h>=0` satisfying

\[
h\not\equiv18,27\pmod {41},\qquad
4+410h\le Z^2.
\]

Put

\[
\boxed{e=4+410h,\qquad R=XZ+e.}
\]

Then all of the following hold simultaneously:

\[
R\in\mathbb Z_{>0},\qquad R\equiv2\pmod {10},
\qquad 9R^2<50W(Z)-16,
\]

but

\[
\boxed{11R^2+(200Z^2+36)R-16\ne q^2
\quad\text{for every rational }q.}
\]

Indeed, the frozen constants satisfy `E==2 (mod10)` and `S_frozen==0 (mod10)`. The recurrence for `beta=39480499+2496966 sqrt(250)` modulo 10 gives `X_n==1,Z_n==8`, hence `XZ==8 (mod10)` at every frozen index. Since `e==4 (mod10)`, the required residue follows. The Pell equation gives

\[
X/Z=\sqrt{250+Z^{-2}}<16,
\]

and the bound `e<=Z^2` yields `0<R<17Z^2`. Therefore

\[
9R^2<2601Z^4<5000Z^4+1800Z^2+234=50W(Z)-16.
\]

Finally `(e-4)/41=10h`; the two excluded node-lift residues `16,24` correspond exactly to `h==18,27 (mod41)`, since the inverse of 10 modulo 41 is 37. The 41-adic theorem therefore rules out the exact square for all the stated choices of `h`.

The number of distinct excluded physical integers at each frozen index is exactly

\[
\boxed{A+1-\left\lfloor\frac{A+23}{41}\right\rfloor
-\left\lfloor\frac{A+14}{41}\right\rfloor,
\qquad
A=\left\lfloor\frac{Z_n^2-4}{410}\right\rfloor.}
\]

The two subtracted terms count `h==18` and `h==27` in the interval `0<=h<=A`. This is a growing unbounded-height family, not a finite table of isolated failures. For every fixed offset `e`, the corresponding chart retains the formal nonsquare leading coefficient `2750+1000 sqrt(10)`; allowing different offsets at different indices does not change the theorem's quantified pointwise exclusion.

This corollary does not remove the independent auxiliary exponents or the final congruence `C==Yb (mod5T)` from the original problem. It excludes a larger full local quartic locus before those additional necessary restrictions are applied, so it remains valid after all of them are retained.
