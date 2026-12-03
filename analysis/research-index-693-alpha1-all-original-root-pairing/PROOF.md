# #693: stepwise recovery and an all-root pairing for two original charts

**Fixed application.** Native index 76, q=4, alpha=1, beta=7, twist one,
gauge x0=1, p=11 and labels (1740,1722,1688,1362). This applies to
charts **4 and 5** at addresses (211,358,18,347,32,4,0) and
(248,425,21,412,38,5,0), over the same literal mod-121 parent.
All row indices below are zero-based.

The principal result is a bijection of **all original roots modulo
\(11^{10}\)** in these two charts, with \(12\cdot11^{34}\) in each.
It preserves the original row-28 next digit. With explicit
representatives obtained by solving the original 25 unit rows,
the other next digits can also be matched. There is no root
modulo \(11^{11}\) in either chart, since the shared row-28 digit
is nonzero. This chart-wide result is for the two stated charts.

## Local theorem at a matched low root

After the 25 original unit rows and original rows 26,27 are
eliminated, let \(H\) be the six-row packet for original rows
14,15,28,29,30,31, scaled by \(p^7\). On the affine normal chart
\(y=Y(w)+p e\eta\), write \(H=pG\) coefficientwise. Suppose the
two active rows of \(G\bmod p\) are
\(C_{14}(w)+M(w)\eta,\ C_{15}(w)\), with \(C_{15}=0\),
\(M\ne0\), and some \(t_i=\partial_{w_i}C_{15}\ne0\) at the
low root. The first normal digit is \(-C_{14}/M\).

At that low point the two pivot coordinates \((w_i,\eta)\) have
the Jacobian block
\[
J_i=\begin{pmatrix}
\partial_{w_i}(C_{14}+M\eta)&M\\
t_i&0
\end{pmatrix},\qquad \det J_i=-Mt_i\ne0.
\]
For any \(k\ge1\) for which the exact packet coefficients are
available modulo \(p^{k+1}\), adjust \((w_i,\eta)\) by \(p^k h\).
Modulo \(p^{k+1}\) the change in the active rows of \(G\) is
\(p^kJ_ih\); all nonlinear terms have valuation at least \(2k\).
The block stays fixed modulo \(p\) at every step. This gives a
unique pivot digit for any fixed values of the other three
tangent digits and any required pair of residual digits.

In this application \(k=1\) restores both rows modulo \(p^2\)
in \(G\), hence modulo \(p^{10}\) in the original equations.
At \(k=2\) one may prescribe the row-14 and row-15 digits at
\(p^{10}\) in the original equations. That does not restore
every row modulo \(p^{11}\). Specifically, if
\(H_{28,29,30,31}=p^3(R(w),0,0,0)\pmod{p^4}\) coefficientwise,
no higher \(w,\eta\) choices alter the row-28 digit.

## Why every root in charts 4 and 5 is covered

The eight surviving rows after the first 25 unit rows are
\(p^5 Q(z)\) at \(t=t_{\rm chart}+p z\). Solve its row-26 unit
pivot, then the row-27 unit pivot in the \(p^6 B(u)\) packet.
The lowest row-15 coefficient of \(H\) is a nonzero scalar times
the square of the normal linear form. Therefore every root must
admit the parametrization \(y=Y(w)+p e\eta\). The tangent basis
uses \(y_0,y_2,y_3,y_4\) as coordinates and \(e\) is the unit
vector in \(y_1\), so recovery of \(w,\eta\) is integral and
unique to the corresponding precisions.

The verifier substitutes the affine maps into the polynomial
coefficients. Translation \(w\mapsto w+(2,6,0,0)\) identifies
\(C_{15}\), \(M\), and \(R\) from chart 4 to chart 5. The
row-14 constant changes by an affine expression and its first
normal digit is recomputed. Quotient by the directions
\((3,6,1,0),(5,7,0,1)\), using the section \((s,t,0,0)\). Then
\[
 C=2s^2+8st+5t^2+7s+2t+7,\qquad M=5+2s+2t .
\]
The center is \((5,9)\), the value there is 6, and the Hessian
is invertible. Thus every zero is smooth. Centering and completing
the square give the norm equation \(x^2-7t^2=8\). Since 7 is a
nonsquare, this has exactly \(p+1=12\) points. On \(M=0\), set
\(t=3-s\); the discriminant is 2, another nonsquare. Every root
therefore meets both hypotheses of the local theorem.

To check the carry, reduce \(R\) by the monic conic
\(s^2+A(t)s+B(t)\). The remainder is \(U(t)s+V(t)\), with
\[
 A=9+4t,\quad B=9+t+8t^2,\quad
 U=5+9t+5t^2,\quad V=4+7t+10t^2+4t^3 .
\]
The necessary common-root polynomial \(V^2-AUV+BU^2\) takes
values \(6,2,4,9,9,4,2,6,10,4,10\) in order on \(\mathbf F_{11}\).
Hence \(R\) is nonzero on the entire low root locus. This is a
coefficient check plus eleven single-variable evaluations. No
chart-root table is traversed.

## Exact original digit pairing

Modulo \(p^{10}\), the seven free original coordinates
\(x_{\rm free}=X_{\rm free}+p^2 t\) determine \(t\bmod p^8\) and
\(z\bmod p^7\). Solving the two unit pivots determines \(z_0\)
modulo \(p^5\) and \(u_0\) modulo \(p^4\), leaving their unused
tails \(a\bmod p^2\) and \(b\bmod p^3\). The remaining five
coordinates \(y\bmod p^7\) determine \(w\bmod p^7\) and
\(\eta\bmod p^6\). The first 25 original coordinates are uniquely
recovered at the requested precision by the original unit graph.

For each of the 12 low quotient roots, the complete digit list is:

| Digits | Number of free base-\(p\) digits |
|---|---:|
| Two low tangent coordinates in the quotient fibre | 2 |
| Three tangent increments at normalized level 1 | 3 |
| All normalized higher digits: \(w\) levels 2 through 6 and \(\eta\) levels 2 through 5 | 24 |
| The two unused pivot tails \(a,b\) | 5 |

Each digit list determines one literal root and is uniquely
recoverable from it. Copy the digit list under the low
translation, reevaluating the same two pivot equations on
each side. This constructs the announced all-root bijection.

For a refinement, replace the two pivot digits at normalized
level 2 by the **required residual pair** for original rows
14,15, and copy those two labels between charts. The invertible
block makes this an equivalent encoding of the same roots.
The row-26 pivot slope in \(Q\bmod p\) is \(6 e_{26}\), and the
row-27 pivot slope in \(B\bmod p\) is \(7 e_{27}\), as checked in
both charts. Consequently, the unused tails contribute only
\(6a\) and \(7b\) to their respective next digits. They do not
modify \(R\). Copying these tails matches rows 26,27 as well.
With the chosen unit-restored representatives, this pairs the
whole vector of 33 residuals mod \(p^{11}\). In particular,
we are pairing representatives via recovered digits, rather
than asserting a polynomial identity in the original coordinates.

**Precision control.** The Schur routines return free coordinates
reduced to their working moduli. To construct a literal root, use
only the solved pivot coordinate of each such routine and
reattach the full free tuple before forming the next graph.
The numeric replay deliberately uses high free digits and
checks that the clipped-coordinate return and the raw literal
restoration have identical residuals but different coordinates.
It also sets both unused tails nonzero, recovers them from the
literal free coordinates modulo \(p^{10}\), and checks all 33
original equations on the matched pair (4,6,0,0)→(6,1,0,0).
The nonzero next digits are 14:2, 15:9, 26:6, 27:7 and 28:4
on both recovered representatives.

## Replay and pins

Run

    python3 -I -B verify.py OBSTRUCTION_VERIFIER JOINT_VERIFIER STAGED_ROOT

The verifier hashes [the #3411 loader](https://github.com/Samsen879/a303656/blob/1ea34d04ed8247b2bdab39a704e6b3024b0168e9/analysis/research-index-693-chart-lift-obstruction/verify.py) and [the #3416 loader](https://github.com/Samsen879/a303656/blob/1ed472ad0459040cba509f8d55154361a7506094/analysis/research-index-693-local-joint-normal-restoration/verify.py) before loading them.
The first helper's PINS.json supplies the seven exact public sources
at #217, #322, #334 and #345. None of their full-search entry points run.
The fixed original #693 head is f563e903d1c083157a5ff3f94d906ce220a12cdf,
on frozen main 21ca85cc4eb2058ea165ceedabeb60425532a54d.
The earlier carry-7 and carry-5 checks do not run.
