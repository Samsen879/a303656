**All 132 rank-zero \(m=7\) parent–pair combinations first fail at \(11^{11}\).** Every tenth-layer root has raw original row-28 carry
\[
\boxed{F_{28}/11^{10}\equiv 8z^3\pmod{11}},
\]
where \(z\) is the second coordinate of its ninth-layer norm pair. Every allowed \(z\) is nonzero. Original Jacobian row 28 is zero mod 11, so no eleventh digit can remove the carry. The exact eleventh-layer count on this line is **zero**.

### Coefficient certificate

Set \(p=11\). Use catalog index 7, twist \(1\), gauge \(x_1=1\), and zero-based original rows. The rank-27 graph has free coordinates \(27,\ldots,31\) and residual rows \(14,15,28,29,30,31\). Its free coordinates are \(y_{\rm free}+p\,a(s)+p^2h\), with \(a(s)=(162+20s,12+2s,77+9s,s,14)\) for \(0\le s<11\). [Pinned original evaluator and catalog](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

For each canonical pair \((r,z)\) with \(7r^2+8z^2=1\bmod p\), keep the exact tenth-layer section
\[
R=r-f+pK,\qquad V=z-g+pN,\qquad I=I_0+pM,
\]
\[
I_0=-[r^{-1}]_p\bigl(r\alpha+z(J+\beta)+4r^2-(s+1)rz+(5-4s)z^2+s+5\bigr).
\]
The replay preserves all integer sections through to \(h\). On this **entire** section, before solving the tenth-layer row-14 and row-15 conditions, the new coefficient identity is
\[
\frac{(F_{28},F_{29},F_{30},F_{31})}{p^{10}}
 \equiv (8z^3,0,0,0)\pmod p.
\]
The integral unit graph and the section give weights \((1,2,4,5,5,4)\) on \((s,W,J,M,K,N)\), hence weighted degree at most ten mod \(p^{11}\). The **115 lower Newton nodes per pair** have unit factorials. Their raw divisibility checks and normalized comparisons certify the identity coefficientwise, across all twelve pairs and eleven \(s\)-values. Every tenth-layer root is covered by these sections. Changing the representative by a top original digit leaves its row-28 carry unchanged.

### Original-coordinate controls

The replay constructs an actual tenth-layer root in each of the 132 combinations whose eleventh-layer representative satisfies **every original equation except row 28**. In the \((s,r,z)=(0,2,3)\) fibre, the matched negative shares the original residue mod \(11^6\) and additionally fails row 14 with carry \(2\). Both have raw row-28 carry \(7\). Full original digit solves verify the exclusion, and the row-28-deleted solve accepts the first point and rejects the second. The previous tenth-layer witness also has raw row-28 carry \(7\).

If row 28 alone is omitted at level eleven while the full level-ten conditions are retained, the exact relaxed count is \(12p^{31}\) per parent. The previous unit pivots \(14r,r\) fix \(K,M\bmod p^2\), respectively. At level eleven \(W,J,M,K,N\) run mod \(p^9,p^7,p^6,p^6,p^7\), leaving \(p^{31}\) choices per pair. This verifies that row 28 alone accounts for the exclusion.


### Replay

Run `python -B index7_m7_eleventh.py`. The original evaluator is embedded and SHA-256-checked; all 1,380 coefficient nodes and 132 original-coordinate controls run locally. This excludes the named rank-zero line, not every catalog seed or integer realization.
