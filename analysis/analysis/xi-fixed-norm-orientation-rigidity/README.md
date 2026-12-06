# Prove fixed-norm Xi orientation rigidity at ordinary height

Any integral direction pair, or rational directions with common denominator at most 2^27000, gives only the same cross-products up to signs/conjugation. One actual flipped-353 control shows short integral directions absent and rational directions recover the same integer coordinates. No alternative sixth-row witness, and nothing claimed for arbitrary norms/denominators. Root exact replay passed.

Changing the Gaussian orientation while preserving \(N(\Xi)\) does **not** open a new ordinary-height chart with integral directions. Even rational directions with a common denominator up to \(2^{27000}\) give the same two Gaussian cross-products, up to conjugation and the individual signs that disappear on squaring. Thus this route leads back to the existing split-direction trace test.

The replay flips the actual Gaussian factor above \(353\), producing a different integer representation of \(N(\Xi)\). Neither endpoint has an integral direction short enough for ordinary height in that orientation. Rational directions of denominator \(353\) do work, and the replay verifies that they give the **same complete integer coordinates at the same ordinary height**. This control fails the \(3\)-head. No new factor or sixth row was found, and the accepted five-row witness remains in its verified chart.

### Rigidity theorem

Put \(B=b^2\), \(C=c^2\), \(R=N(\Xi)\), and let
\[
 K_-=(-153,104),\qquad K_+=(153,104),\qquad h=185^2.
\]
Suppose \(N(\Psi)=R\) and two rational Gaussian directions \(J_-,J_+\), with common positive denominator \(e\le2^{27000}\), satisfy
\[
 J_-\cdot\Psi=-B,\qquad J_+\cdot\Psi=C,\qquad
 N(J_\pm)R\le U^2\le2B^2+25.
\]
The norm bounds are necessary whenever each cross-product comes from two Gaussian factors whose norms sum to \(2U\).

Then a single orthogonal map takes \((K_-,K_+,\Xi)\) to \((J_-,J_+,\Psi)\). If the directions are integral, this map is multiplication by a Gaussian unit, possibly followed by conjugation. In the rational case, orthogonality still makes the two cross-products \(J_\pm\bar\Psi\) equal to the original cross-products or to their simultaneous conjugates. Any genuine pair with these cross-products therefore has the same trace discriminant \(U^2-hR\).

For the proof, put \(V_i=eJ_i\), \(H_i=N(V_i)\), \(s=V_-\cdot V_+\), and \(m=\det(V_-,V_+)\). Dependent directions would have length ratio \(B/C=3^{69768}\), impossible for nonzero integer \(V_i\) in the height bound. Solving the two projection equations gives
\[
 m^2 R=e^2(H_+B^2+2sBC+H_-C^2).
\]
The original directions give the same identity with \(e=1\), \(H_\pm=h\), \(s_0=-12593\), and \(m_0=-31824\). Subtract after clearing determinants and divide by \(C^2\). The result is a quadratic in \(B/C\) whose integer coefficients have absolute value below \(2^{58}e^4<B/C\). Successive reductions modulo \(B/C\) force all three coefficients to vanish. Thus the Gram matrix of the \(J_i\) is a positive scalar multiple \(\lambda\) of the original matrix, with \(\lambda=m^2/(e^4m_0^2)\). The Gram determinant gives \(\lambda=\lambda^2\), so \(\lambda=1\). This fixes the orthogonal map, and the two projections fix \(\Psi\).

For integral directions, a reduced Gaussian denominator of the rotation must divide both \(K_-\) and \(K_+\). These are coprime because \(K_+=z^2,\ K_-=-\bar z^2\) with \(z=13+4i\) and \(\gcd_{\mathbb Z[i]}(z,\bar z)=1\).

### Standalone replay

Run `python3 -I -B check.py` in this directory.

```text
partial conjugation 353 minimum integer direction bits [221149, 221148]
rational directions 353 both cross-products unchanged
same genuine height and coordinate pairs 27 0
```
