# Exact native trace cap and effective/asymptotic conditional height deficit

On the exact #1430 class \(k\equiv18\pmod{75\,688\,829}\), the near-maximal height regime forces \(j=5\). In that regime, the two Gram coordinates must also satisfy a simultaneous approximation constraint with the original Pell coordinate. This gives two improvements to the conditional height bound. [Joint first-four veto #1430](https://github.com/Samsen879/a303656/pull/1430)

Let \(H\) be the **least primitive square-direction height**, assuming \(t+25\) is a two-square norm, and put
\[
B_5(Z)=10Z^2+11-\left\lceil\sqrt{92Z^2+58}\right\rceil .
\]

- **Effective on the entire class:** \(H\le B_5(Z)-38\).
- **Asymptotic:** For every \(0<\varepsilon<1/2\), all sufficiently large indices in the class with a witness satisfy
  \[
  H<B_5(Z)-Z^{1/2-\varepsilon}.
  \]
  The proof gives no effective starting index for this second bound.

The original nine positive identities and 47 negative gates, including \(e=73\), stay on the same frozen progression. I reran the original verifier. The existence of \(t+25\) coordinates remains open. [Frozen progression #213](https://github.com/Samsen879/a303656/pull/213)

### Exact trace cap

Write \(S=10Z^2+1\), \(W=100Z^4+36Z^2+5\), and let the reduced Gram matrix have diagonals \(A,B\) and off-diagonal \(C\). Suppose \(W<3H^2/2\). Every reflection height is at least \(H\). An even diagonal would give \(AB\ge2H^2\), contrary to \(W\ge3AB/4\). Thus both diagonals are odd. For \(U=(A+B)/2\) and \(V=(B-A)/2\), the four heights are \(A,B,U+C,U-C\). Consequently
\[
|V|,|C|\le U-H,\qquad U\le B\le\frac{4W}{3H}<2H.
\]
The determinant modulo 8 gives \(U\) odd and \(V,C\) even. With \(U=S+2j\), the exact cap is
\[
\boxed{S+2j\le 2H-\left\lceil\sqrt{2H^2-W}\right\rceil}.
\]
Indeed \(W=U^2-V^2-C^2\ge2H^2-(2H-U)^2\). In particular, for any fixed \(c\), the condition \(H\ge S-cZ\) bounds \(j\) independently of \(Z\). More specifically, for \(H\ge B_5(Z)-o(Z)\), the first-four veto and this inequality force \(j=5\) for large \(Z\). If \(j\ge6\), the same inequality evaluated at \(U_6=S+12\) yields \(H\le U_6-\lceil\sqrt{112Z^2+82}\rceil\), whose gap below \(B_5(Z)\) grows linearly. [Four-vector reflection and parity rule #1419](https://github.com/Samsen879/a303656/pull/1419/files)

### The arithmetic constraint at \(j=5\)

Set \(x=(|V|+|C|)/2\) and \(d=\big||V|-|C|\big|/2\). They are nonnegative integers with \(x\ge d\), and
\[
x^2+d^2=92Z^2+58,\qquad x+d\le S+10-H,\qquad Y^2=250Z^2+1.
\]
Both \(x,d\) are odd by the first equation mod 8. The frozen residues mod \(25,23,31\) give \(92Z^2+58\equiv21,12,27\), respectively. The replay excludes every positive odd \(d<39\). The value \(d=39\) passes these three square tests, with local \(x\)-roots \(0,3,5\), respectively.

For \(Z\ge80\), write \(T=92Z^2+58\). Since \(d\le\sqrt{T/2}\), the function \(\sqrt{T-d^2}+d\) increases up to that endpoint. Hence
\[
x+d\ge\sqrt{T-39^2}+39>\sqrt T+38,
\]
where the last inequality follows from \(\sqrt T>761\). This proves the effective improvement at \(j=5\). To see that it holds on the whole class, suppose \(H>B_5(Z)-38\). For \(Z\ge80\) this implies \(H>9Z^2\), so the parity argument applies. Also \(\sqrt{112Z^2+82}-\sqrt T>10Z/11\), so the \(j\ge6\) bound already gives more than the required improvement. Every frozen \(Z\) here exceeds 80.

For the asymptotic result, suppose \(H\ge B_5(Z)-Z^{1/2-\varepsilon}\) along infinitely many indices. The trace cap forces \(j=5\) eventually. Since
\[
x+d-\sqrt{x^2+d^2}\ge d/2,
\]
we get \(d=O(Z^{1/2-\varepsilon})\). Now apply Schmidt’s Subspace Theorem to the independent linear forms \(Z,\ Y-\sqrt{250}\,Z,\ x-\sqrt{92}\,Z\) on \((Z,Y,x)\). Their product in absolute value is
\[
\frac{Z\,|58-d^2|}
     {(Y+\sqrt{250}\,Z)(x+\sqrt{92}\,Z)}
=O(Z^{-2\varepsilon}).
\]
Since \(\|(Z,Y,x)\|_\infty\asymp Z\), the triples lie in finitely many proper rational subspaces after discarding finitely many small \(Z\). An infinite subsequence in one subspace would give a rational linear relation among \(1,\sqrt{250},\sqrt{92}\) by dividing by \(Z\) and taking limits. These numbers are independent over \(\mathbb Q\) because the square roots generate distinct quadratic fields. This is the contradiction. [Schmidt, *Norm Form Equations*](https://annals.math.princeton.edu/1972/96-3/p06)

### Integer replay


The fixed effective 38 improvement and ineffective asymptotic Subspace Theorem statement are distinct. Neither proves an actual frozen witness.
