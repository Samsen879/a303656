# The physical sixth-layer discriminant across the full index-1 rank-one family

**All 110 rank-one heads reach \(11^5\), and exactly 55 reach \(11^6\).** The sixth-layer survivors are precisely \(X\in\{3,4,5,8,10\}\), with all eleven \(s\)-values at each surviving \(X\). The decisive original equation is row 28. After the earlier head corrections, its carry is a quadratic in one free digit, with a discriminant independent of \(s\).

### Exact classification

Use catalog index 1, twist \(1\), gauge \(x_2=1\), and zero-based row indices. Set \(p=11\). The literal free-coordinate section for the 110 mod-\(121\) heads is
\[
\begin{aligned}
h &= (114,0,41,33,44)+p\,\tau(X,s)+p^2v,\\
\tau(X,s)&=(X,2X,0,0,0)+(10X+28)K+sE+7W,
\end{aligned}
\]
where \(K=(2,7,1,0,0)\), \(E=(7,4,0,1,0)\), \(W=(1,1,0,0,1)\), \(1\le X\le10\), and \(0\le s\le10\). The term \(10X+28\) is unreduced. Its residue gives the prior fourth-layer condition \(r+7t=-X\).

| \(X\) | Sixth-layer condition in the remaining scalar digit | Sixth-layer roots per head |
|---|---|---:|
| \(1,2,6,7,9\) | Nonsquare discriminant | \(0\) |
| \(3\) | One double root | \(p^{14}\) |
| \(4,5,8\) | Two simple roots | \(2p^{14}\) |
| \(10\) | One linear root | \(p^{14}\) |

Each of the 110 heads has \(p^{12}\) fifth-layer roots. Over the whole rank-one family the exact totals are \(110p^{12}=345227121439310\) at layer five and \(88p^{14}=33417985355325208\) at layer six.

### Original-row reduction

The 27 regular rows determine a unique graph. The other rows are \(14,15,28,29,30,31\). At precision \(p^6\), the graph residuals have weighted support at most five in \((X,s,v)\), with weights \((1,1,2,2,2,2,2)\). **116 original graph evaluations** recover this packet. Its row 28 is divisible by \(p^5\) coefficientwise, and rows 29–31 vanish modulo \(p^6\) throughout the chart.

Let \(e_y=(0,1,0,0,0)\), \(N=(1,2,0,0,0)\), and
\[
d=6X^2+3Xs+4X+8s^2+9s+5.
\]
The fourth-layer head fixes \(v\) to \(d e_y\) plus a tangent vector. Along the tangent \(nN+rK+jE+tW\), row 15 divided by \(p^4\) changes by \(X^2(5n+5r+t)\bmod p\). Its unit \(W\)-slope fixes \(t\). If \(v_*\) is the resulting section at \(n=r=j=0\), the remaining first-digit choices are
\[
v\equiv v_*+nN+rK+jE+6(n+r)W\pmod p.
\]

With \(q=n+r\), the original row-28 carry \(F_{28}/p^5\bmod p\) on this section is
\[
P_{X,s}(q)=Aq^2+Bq+C,\qquad A=5(X+1),
\]
and its discriminant satisfies
\[
B^2-4AC=-(X-3)^2(X^4-5X^3-X^2-5X-3)\pmod{11}.
\]
At \(X=10\), \(A=0\) and \(B=3\). The verifier recovers \(B,C\) from three actual divided values and checks the full quadratic identity on ten degree-two nodes for every \((X,s)\). Since row 28 is divisible by \(p^5\) coefficientwise, its carry is unchanged by higher free digits.

At level five, \(v\bmod p\) has \(p^3\) choices. The next digit has \(p^4\) choices after the row-14 correction, and the top digit contributes \(p^5\). At level six, each \(q\)-root leaves \(p^2\) choices for \(v\bmod p\). The next digit has \(p^3\) choices after the row-14 normal correction and the row-15 tangent correction. The following digit has \(p^4\) choices after a final row-14 correction, and the top digit contributes \(p^5\). This gives \(p^{14}\) roots per \(q\)-root.

### Native controls and incremental replay

The replay checks full original sixth-layer roots in the double, simple, and linear cases \((X,s)=(3,0),(4,0),(10,0)\). It also checks a genuine fifth-layer root at \((1,0)\) with original row-28 carry \(1\) and an inconsistent full 33-row sixth-layer lift.

Run `python3 -B verify.py seed.py FROZEN_DIR`, with `seed.py` the [pinned #598 predecessor replay](https://github.com/Samsen879/a303656/blob/cf0b37b53a13c7f554930a5a4a560799471bd1f4/analysis/index1-full-seed-lower-layers/verify.py). That dependency checks the evaluator and catalog digests. I ran the incremental check against the local frozen files. [Pinned source files](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)
