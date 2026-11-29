# R6 P3: conceptual closure of the sixteen quadratic ramification seeds

This note treats precisely the fixed anchored determinant model. It is not a
claim about the unramified degree-eight residue domain, real paths at other
anchors, or arbitrary target integers. The inputs are

\[
 (a_i,b_i)=(1,9),(5,81),(25,1),(125,729),\qquad
 M(0)=\begin{pmatrix}450&609\\609&7578\end{pmatrix},
\]
\[
 y_i(0)=(1740,1722,1688,\epsilon1362)_i,\quad \epsilon\in\{1,-1\},
\]
with all four identities
\[
 \Phi_i(A,B,C,y)=(A-a_i)(B-b_i)-C^2-y_i^2=0.
\]
The root degrees are at most eight and matrix-entry degrees at most sixteen.

## 1. Precise finite lifting statement

Put \(p=11\), \(\pi^2=p\), and \(\mathcal O=\mathbb Z_{11}[\pi]\).
Let a normalized tuple have the parity property
\[
 [t^j]P\in \pi^{j\bmod2}\mathbb Z_{11}
\]
for each of its seven components. This property follows from the rational
coefficient origin of a quadratic weighted normalization; it is not imposed
on all arbitrary \(\mathcal O\)-polynomial paths.

Suppose the reduction is one of the four quartic-root/eighth-degree-matrix
residue classes in the R5 data, composed with \(s=t^2\). Keep both unit-square
classes of the \(s\)-scaling and both fourth-root signs. Then:

* For the three old classes numbered 1, 2 and 7 in `hits8.jsonl`, there is no
  anchored parity lift satisfying the four identities modulo \(\pi^3\).
* For the remaining old class 4 (the exceptional IV class), there is no such
  lift modulo \(\pi^5\).

Consequently none of the sixteen quadratic ramification residue seeds can
come from an exact \(\mathbb Q_{11}[t]\) tuple. This closes the entire
quadratic-ramification branch, provided the independent quartic residue
census identifying the four classes is taken as input. The proof below does
not use the old full root-degree-at-most-six classification.

## 2. A change-of-variable lemma preserving the anchor

Let \(E(s)\) be the seven-component residue tuple, lifted to integral
polynomials with the exact prescribed constant terms. Root components have
degree at most four, and matrix components at most eight. The first odd layer
of a parity tuple is
\[
 P(t)=E(t^2)+\pi t\,O(t^2)+p F(t^2)\pmod{\pi^3},
\]
where the root components of \(O\) have degree at most three and its matrix
components degree at most seven.

If \(O=\lambda E'\pmod p\), take \(\lambda\in\mathbb Z_{11}\) and define
\[
 z=t^2+\pi\lambda t.
\]
This is a monic quadratic and has zero constant term. Exactly, not merely as
a truncated series, every parity polynomial of degree at most \(2m\) has a
unique expression
\[
 P(t)=F_0(z)+\pi t F_1(z),\qquad
 F_0,F_1\in\mathbb Z_{11}[z],\quad
 \deg F_0\le m,\quad \deg F_1\le m-1.
\]
Indeed, put \(w=\pi t\). The relation
\[
 w^2+p\lambda w=pz
\]
reduces all powers without denominators, and the parity-invariant ring is
\(\mathbb Z_{11}[z]\oplus w\mathbb Z_{11}[z]\). Equivalently, ordinary monic
division by \(t^2+\pi\lambda t-z\) over \(\mathcal O[z]\) gives the basis
\(1,t\); the coefficient parity gives the stated coefficient rings.

The derivative condition makes \(F_1\) divisible by \(p\). To see it directly,
\[
 E(z)=E(t^2)+\pi\lambda tE'(t^2)
          +\frac{p\lambda^2t^2}{2}E''(t^2)\pmod{\pi^3}.
\]
Thus the exact tuple can be written
\[
 P(t)=\widetilde E(z)+\pi^3tH(z),\qquad
 \widetilde E,H\in\mathbb Z_{11}[z]^7.
\]
The original degree bounds descend to root degree four and matrix degree
eight for \(\widetilde E\). Its constant terms equal the original anchor
because \(z(0)=0\) and the other term contains \(t\).

For any of the quadratic determinant equations, expand exactly:
\[
 \Phi(P)=\Phi(\widetilde E)
       +\pi^3t L_{\widetilde E}(H)+\pi^6t^2Q(H),
\]
where \(L\) is the derivative and \(Q\) the homogeneous quadratic part.
Using \(t^2=z-\pi\lambda t\), its scalar component in the basis \(1,t\) is
\[
 \Phi(\widetilde E)+p^3zQ(H).
\]

If the original identities hold modulo \(\pi^5\), this scalar component is
divisible by \(\pi^5\). Monic reduction is integral and preserves divisibility
by \(\pi^5\), even though the quotient coefficient ring has zero divisors.
Alternatively, the highest degrees of \(F(z)\) and \(tG(z)\) have opposite
parity, so descending from the highest coefficient proves the same claim.
Since the scalar coefficients lie in \(\mathbb Z_{11}\), divisibility by
\(\pi^5\) implies divisibility by \(11^3\). The \(p^3zQ(H)\) term already has
this divisibility. Therefore
\[
 \Phi_i(\widetilde E)=0\pmod{11^3}\quad\text{for every }i.
\]

Similarly, a \(\pi^3\) lift with the derivative odd layer produces an ordinary
anchored quartic/eighth-degree lift modulo \(11^2\). No translation of the
anchor has occurred: completing the square by shifting \(t\) would change the
anchor and is not the argument used here.

## 3. Odd tangent spaces and their second-order obstruction

All the calculations here use the full seven-variable equations, without
eliminating \(A,B,C\). The odd tangent space has 40 coefficients: four roots
of degree at most three (16 slots), and three matrix entries of degree at
most seven (24 slots). The 64 rows are the coefficients of degrees 0 through
15 in the four linearized equations
\[
 (B-b_i)\delta A+(A-a_i)\delta B-2C\delta C-2y_i\delta y_i=0.
\]
The independently calculated ranks are

| Old class | Odd tangent rank | Kernel dimension | Ordinary anchored mod-121 lift |
|---|---:|---:|---|
| 1 | 39 | 1 | no |
| 2 | 39 | 1 | no |
| 4 (IV) | 38 | 2 | yes |
| 7 | 39 | 1 | no |

Every kernel contains the nonzero derivative vector \(D=E'\). Thus the
one-dimensional kernels are exactly the derivative direction. The previous
lemma immediately reduces their \(\pi^3\) lifting problem to the impossible
ordinary mod-121 problem. Each inconsistency has an explicit row-vector
certificate \(\ell L=0\), \(\ell b\ne0\), saved in
`quadratic_descent_certificates.json`. The script checks both signs and both
square classes, rather than assuming a finite table entry transfers.

For IV, choose a second tangent vector \(N\) and write
\(O=\lambda D+\mu N\). The degree caps make \(E''\) and \(N'\) legal tangent
vectors. Differentiating the exact residue identity and the tangent identity
gives
\[
 L(E'')+2Q(D)=0,\qquad
 L(N')+\operatorname{polar}Q(D,N)=0.
\]
Consequently the derivative square and the mixed term vanish in the
cokernel of \(L\). An independently generated left vector \(\ell\) satisfies
\[
 \ell L=0,\qquad \ell Q(N)=1.
\]
The ordinary IV mod-121 problem is soluble, so its constant residual is in
the image of \(L\). Here the anchored ordinary linearized equations have all
components divisible by \(s\); division by \(s\) identifies their coefficient
matrix with the odd-tangent matrix \(L\). Likewise the odd-square contribution
is \(sQ(O)\), so division by \(s\) gives precisely \(Q(O)\). The necessary second-order compatibility condition for a
ramified lift therefore reduces to
\[
 \boxed{\mu^2=0\quad\text{in }\mathbb F_{11}}.
\]
It follows that \(\mu=0\). This proves the derivative condition for every IV
candidate through \(\pi^3\), including all higher odd normal coefficients;
those coefficients have not been set to zero.

## 4. Ordinary IV cannot lift to 1331: a polynomial certificate

Normalize the unit derivative \((y_0-y_1)'(0)\) to its value in the displayed
seed. This removes only the ordinary parameter-scaling direction. The
ordinary mod-121 lifts form one affine family, with parameter \(\alpha\).
The full coefficient equations for the next lift, projected into the left
kernel, contain the necessary polynomials
\[
 f(\alpha)=6\alpha^2+6\alpha+7,\qquad
 g(\alpha)=3\alpha^2+8\quad\pmod{11}.
\]
They obey the exact polynomial identity
\[
 \boxed{(5\alpha+2)f(\alpha)+(\alpha-3)g(\alpha)=1
 \quad\text{in }\mathbb F_{11}[\alpha].}
\]
Thus there is no ordinary IV lift modulo \(11^3\). The parameter used here
depends on the chosen full-variable elimination and differs from another
implementation's parameter; no equality of parameter labels is asserted.

All coefficients of these obstruction polynomials are computed symbolically
from the quadratic expansion of the four determinant identities. They are
not inferred by sampling \(\alpha\in\mathbb F_{11}\). The accompanying script
also checks the complete finite zero set as a redundant calibration.

Combining this obstruction with section 2 closes the remaining four IV
quadratic-ramification seeds at \(\pi^5\).

Both fourth-root signs transfer by the exact symmetry \(y_3\mapsto-y_3\).
For the second square class, ordinary variable substitution
\(s\mapsto2s\) is an invertible substitution over \(\mathbb Z_{11}\) and
preserves the anchor and all degree bounds. It transfers the ordinary
mod-1331 obstruction, the tangent derivative line, and the nonzero transverse
quadratic obstruction. These are exact transformations of the systems; the
claim does not rely only on matching a sampled parameter value.

## 5. What has and has not been independently repeated

`quadratic_descent.py` is an independent standard-library implementation of
the full seven-variable tangent and mod-121 systems. It imports neither the
root-eliminated lifting arithmetic nor the R5 implicit-function machinery.
It checks the determinant residual of each displayed seed and all sixteen
rank and compatibility claims. `iv_descent.py` uses that independent kernel
to calculate the transverse-square and ordinary mod-1331 certificates. Both
scripts use only the Python standard library, including direct coefficient
multiplication of the displayed Bezout identity.

These calculations establish a new exclusion in a strictly specified local
system. They do not enumerate the full unramified E8/D16 residue domain and do
not assert independent repetition of the original root-degree-at-most-six
classification. Local determinant closure here does not construct new real
paths or integer representations. Existing fixed-anchor integer controls
remain separate from this result.

Replay:

```
python degree_geometry/quadratic_descent.py
python degree_geometry/iv_descent.py
```

Observed elapsed subprocess times in this session were 0.091 s and 0.264 s,
respectively. These numbers are computation times, not claimed net research
time.
