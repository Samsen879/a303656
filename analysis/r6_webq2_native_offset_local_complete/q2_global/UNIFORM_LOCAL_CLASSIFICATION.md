# Complete local classification of the integer-offset nonsquare chart

## Exact theorem

For every integer `e`, let `C_e` be the smooth projective completion of

\[
S^2=250T^2+T,\qquad
q^2=11(S+e)^2+(200T+36)(S+e)-16,
\]

and let `Delta_e` be the nonzero discriminant of its quartic model `y^2=f_e(x)`.
Then

\[
\boxed{\mathcal C_e(\mathbb Q_v)\ne\varnothing
\quad\text{for every place }v\ne41.} \tag{1}
\]

At 41 the exact criterion is

\[
\boxed{\mathcal C_e(\mathbb Q_{41})\ne\varnothing
\iff
\left(e\not\equiv4\pmod {41}\right)
\ \text{or}\ 
\left(v_{41}(\Delta_e)\text{ is odd}\right).} \tag{2}
\]

The parity clause in (2) is needed only when `e==4 (mod41)`. Thus (2) also characterizes, for **every integer offset**, exactly when the curve is everywhere locally soluble. The fixed leading coefficient `2750+1000 sqrt(10)` remains nonsquare in `Q(sqrt(10))` throughout this family.

Local points may depend on the place. Neither (1) nor (2) is a rational point, an integer point, or an assertion about a shared frozen index. For the literal `w1`, they prove the previously isolated all-place theorem and its genuine Selmer membership; the actual global image question is still open.

## 1. The only possible bad prime outside 2, 3, 5 is 41

Write

\[
f_e=Ax^4+Bx^3+Cx^2+Dx+H
\]

with the coefficients displayed in `LITERAL_EVERYWHERE_LOCAL.md`. The exact identity

\[
B^2-44A=2000
\]

shows that no prime `p>=7` can divide both `A` and `B`. If `p|A`, the projective point `(1:0:0)` has nonzero `Z` derivative `-B`, so it lifts to `Q_p`.

Suppose `A` is a unit. The only obstruction to obtaining a smooth finite-field point from the genus-one/conic argument would be a reduction of `f_e` that is a scalar polynomial square. Its necessary coefficient conditions are

\[
Q_1=B^3-4ABC+8A^2D=0,
\qquad Q_2=64A^3H-(4AC-B^2)^2=0.
\]

For this family the exact polynomials simplify to

\[
Q_1=800 P_3(e),\quad
P_3=396e^3+944e^2-1673e+602,
\]
\[
Q_2=-160000P_6(e),
\]
\[
P_6=484e^6+3168e^5+9826e^4+34772e^3
+47504e^2-57280e+12825.
\]

Their exact resultant is

\[
\boxed{\operatorname{Res}_e(P_3,P_6)
=2^4 3^4 5^8 11^8\cdot41\cdot1252721.} \tag{3}
\]

The last integer is prime; trial division up to its square root is included in the checker. Consequently a common zero modulo any prime `p>=7` can occur only at `11,41,1252721`. Exact polynomial gcds over the three finite fields give

\[
\begin{array}{c|c}
p&\gcd(P_3,P_6)\text{ made monic}\\\hline
11&1\\
41&e-4\\
1252721&e+415753.
\end{array}
\]

At `p=1252721` the only residue is `e=836968`. There the leading coefficient is

\[
A=60526=194489^2\pmod p.
\]

Thus even the scalar-square reduction has square scalar and has smooth points away from the roots of its quadratic factor. An explicit control is obtained at `x=0`: the monic quadratic square root has constant coefficient `1230223`, which is nonzero; take `y=194489*1230223 (modp)`. Its nonzero `y` derivative gives a Hensel lift. This handles every lift of that residue class in the parameter.

At all remaining residues/primes, the reduction is not a scalar polynomial square. The proof in `LITERAL_EVERYWHERE_LOCAL.md` applies: a smooth genus-one reduction has a finite-field point; a singular nonsquare quartic normalizes to a conic with `p+1` points, and at most two are lost over singular points. Hence a smooth point lifts. That note also supplies a Frobenius-isogeny proof of existence for a genus-one curve without assuming a rational origin.

It follows that every `p>=7` is soluble except possibly `p=41,e==4 (mod41)`.

## 2. The small places are uniformly soluble

For the prime 2, use the homogeneous quartic `f_e(X,Z)`. For each residue `r=e (mod8)`, the following primitive pair satisfies

\[
f_e(X,Z)\equiv4\pmod {32}.
\]

| `r` | `X` | `Z` |
|---:|---:|---:|
| 0 | 1 | 2 |
| 1 | 3 | 1 |
| 2 | 1 | 0 |
| 3 | 5 | 1 |
| 4 | 1 | 6 |
| 5 | 7 | 1 |
| 6 | 1 | 4 |
| 7 | 1 | 1 |

This is not a test of finitely many integer parameters: the checker verifies the value at `e=r` and that its derivative with respect to `e` is divisible by 4. Since the polynomial is quadratic in `e`, changing `e` by `8k` changes the value by a multiple of 32 for every integer or 2-adic `k`. The value has valuation two and unit part 1 modulo 8, so it is a square in `Q_2`. These are actual Hensel points over `Q_2` for all integer offsets.

At 3, if `e!=0 (mod3)`, the leading coefficient is 1 modulo 3, so infinity gives a local point. If `e==0 (mod3)`, the homogeneous value at `(X,Z)=(1,1)` is 1 modulo 3. At 5, the leading coefficient is 1 or 4 except at `e==2 (mod5)`, where the homogeneous value at `(1,1)` is 1 modulo 5. In each case a nonzero square root lifts.

At the real place,

\[
f_e(\sqrt{250})=2750+200\sqrt{250}>0,
\]

independently of `e`. Thus every real curve has points, including when the leading coefficient `A` is negative.

## 3. Complete 41-adic classification

For `e==4 (mod41)`, the exact criterion

\[
\mathcal C_e(\mathbb Q_{41})\ne\varnothing
\iff v_{41}(\Delta_e)\text{ is odd}
\]

is proved with both directions in `UNIFORM_41_ADIC_EXCLUSION.md`. Briefly, Hensel factorization gives two monic quadratics reducing to `(x-13)^2` and `(x-34)^2`, with nonsquare unit scalar 17. In either node neighborhood, the equation becomes a norm equation from the unramified quadratic extension, so it is soluble precisely when that quadratic discriminant has even valuation. The two node-lift residues differ by one, so at least one quadratic discriminant has valuation exactly one. Their valuations add to the quartic discriminant valuation. This gives the stated parity criterion and completes the proof of (1)-(2).

In particular, the entire infinite set

\[
e\equiv4\pmod {41},\qquad e\not\equiv660,988\pmod {1681}
\]

has no local point and no rational point, at any original index. The growing family of these offsets that also satisfies all frozen physical integer, mod-10 and budget gates is given in the same 41-adic note.

## 4. Exact reproduction and controls

```
python q2_global/uniform_local_classification_check.py
python q2_global/uniform_41_adic_check.py
```

Both use only the Python standard library. The first independently computes the polynomial identities, the exact nine-by-nine Sylvester determinant (3), the three finite-field polynomial gcds, the exceptional smooth-point control, and the complete small-place table. The second checks the node residues, both signs of the discriminant-parity criterion, and the growing frozen physical exclusion.

The negative control `e=4` has discriminant valuation two and no `Q_41` point. The parameters `e=660,988` have valuation three, with explicit square-root Hensel points over `Q_41`; these are local positives only. The actual rational/integer point `e=2,T=S=0,q=10` remains a separate global positive. The literal `w1` lies outside `e==4 (mod41)` and is therefore everywhere locally soluble, with rational/global frozen status still undecided.

## 5. A separate generic obstruction: no rational section in the offset parameter

The all-integer local theorem does not produce a rational basepoint formula in `e`. In fact, the genus-one curve over the function field `Q(e)` has **no** `Q(e)` point, and even has no point over `Q((u))` with `e=u^(-1)`.

For an affine point over `Q((u))`, if `T` had negative `u` valuation, the first equation would force `S/T` to have valuation zero and residue whose square is 250 in `Q`, which is impossible. Hence `T` and `S` have nonnegative valuation. The second equation then has dominant term `11e^2`, so `q/e` would have residue whose square is 11 in `Q`, again impossible. A projective point omitted from the affine model would require `S/T=+/-sqrt(250)`, also impossible in `Q((u))`. These cases exhaust the smooth projective curve.

Thus no rational-function section exists. This generic valuation obstruction does not exclude a specialized rational point, as the actual `e=2` control demonstrates, and it does not decide the literal curve's global Kummer-image question. Its purpose is to distinguish a nonexistent uniform formula from a possible successful computation for one fixed parameter.
