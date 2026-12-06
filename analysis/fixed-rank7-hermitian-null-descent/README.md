**The original \(C\) remains unresolved.** Its known three-square witness gives a rank-four integral lattice with an exact coordinate descent. Any rational null point yields an integer two-square pair for \(C\) by a Gaussian Bézout computation. On the actual witness, an exact continued-fraction bound excludes all null columns with \(|a|\le 2^{130}\) and \(|b|\le2370\), as well as all integer norm pairs within distance \(2^{138}\) of the witness’s Gaussian coordinate.

### Lattice and denominator descent

Write the frozen three-square witness as \(C=x^2+y^2+s^2\), where \(s=2370\), and put \(w=x+iy\). The lattice is \(\mathbb Z[i]^2\) with the Hermitian form
\[
H(a,b)=s\bigl(N(a)-N(b)\bigr)+2\Re(a\bar b\bar w),\qquad
M=\begin{pmatrix}s&w\\\bar w&-s\end{pmatrix}.
\]
The identity
\[
sH(a,b)=N(sa+wb)-C N(b)
\]
gives a rational Gaussian coordinate \(\gamma=w+sa/b\) of norm \(C\) at any nonzero null column. Here \(a,b\ne0\) follows from \(H(a,0)=sN(a)\) and \(H(0,b)=-sN(b)\). The replay reconstructs the exact witness used in [#209](https://github.com/Samsen879/a303656/pull/209).

To recover **integer coordinates**, clear denominators and divide the column by its Gaussian gcd. For the resulting primitive column \((a,b)\), compute \(c,d\in\mathbb Z[i]\) by Bézout so that \(ad-bc=1\). The matrix with columns \((a,b),(c,d)\) transforms \(M\) to
\[
\begin{pmatrix}0&h\\\bar h&k\end{pmatrix}
\]
with the same determinant \(-C\). Thus \(N(h)=C\), and the off-diagonal entry gives the required pair directly.

There are two useful denominator consequences.

- For a primitive null column, \(\gcd_{\mathbb Z[i]}(b,\bar b)\mid s\). If an inert or ramified Gaussian prime occurs in \(b\) to higher order than in \(s\), then \(sa+wb\) has exactly the order of \(s\) at that prime, by primitivity. This contradicts \(N(sa+wb)=C N(b)\). At a split prime, apply the same argument to both conjugate orientations if both occur to higher order than in \(s\).
- Conversely, any integer \(\gamma\) of norm \(C\) gives the primitive column
  \[
  a=(\gamma-w)/g,\qquad b=s/g,\qquad g=\gcd_{\mathbb Z[i]}(\gamma-w,s).
  \]
  Thus the test can require \(b\mid s\) and \(|a|<2\sqrt C\) without losing any possible integer representation. This gives a finite decision region. The native exclusion below closes only its smaller part.

### Exact obstruction on the frozen witness

Let \(P/Q\) be a reduced fraction with \(Q>U\) and \(\delta=|Qx-Py|\). For a nonzero integer pair \((r,t)\) with \(|r|\le U\), the integer \(Pr+Qt\) is nonzero. Hence
\[
|xr+yt|\ge \frac{y-U\delta}{Q}.
\]
For a null column, use \(r+it=a\bar b\). If \(|a|\le R\) and \(|b|\le B\), then \(U=RB\) suffices, while
\[
2|xr+yt|=s|N(a)-N(b)|\le s\max(R^2,B^2).
\]
At \(R=2^{130}\), \(B=2370\), the replay finds a convergent of \(x/y\) and checks the strict opposite inequality entirely over the integers. For an integer \(\gamma\) of norm \(C\), apply the same bound to \(r+it=\gamma-w\) and use \(2(xr+yt)=s^2-N(r+it)\). This excludes \(|\gamma-w|\le2^{138}\).

The small control \(49=2^2+3^2+6^2\) separates the chart conditions. With \(s=6,\ w=2+3i\), the primitive null column \(a=5-2i,\ b=3-9i\) gives the nonintegral quotient \((21+28i)/5\). Bézout descent returns \(-7i\). A unit \(b\) would require an integer norm pair congruent to \(2+3i\bmod6\), but none of \(\pm7,\pm7i\) has that residue. The negative control \(33=4^2+4^2+1^2\) has no rational null column, by its odd valuation at the inert prime 3.



## Replay

Run `python null_descent.py`. The finite native exclusion does not exhaust the full decision region or resolve the original C.
