# Uniform-scale and counting refinements of the growing-cutoff construction

## 1. Reusable constructor, with the actual probability space retained

Write
\[
 P_w=\prod_{p\le w,p\equiv3(4)}\frac p{p+1},\quad
 K_w^2=\frac12\prod_{p\le w,p\equiv3(4)}(1-p^{-2})^{-1},
 \quad A_w=\prod_{7\le p\le w,p\equiv3(4)}\frac{p-5}{p-3}.
\]
Let \(L\) be an integer with \(L\asymp w^{10}\), and put
\[
 k=\left\lfloor\frac{P_w\sqrt L}{2K_w}\right\rfloor,
 \qquad H_* =\left\lceil\frac{24(k+1)}{A_w}\right\rceil.
\]
The already proved low-phase average and coordinate CRT construction supply
integers \(Q,x_0,y_0\), with \(0\le y_0<Q\), such that every sufficiently large
\[
 N=x^2+y_0^2,\qquad x\equiv x_0\pmod Q,
\]
has all the following properties:

* \(N\equiv13\pmod{108}\), and \(N,N-4,N+4\) satisfy the required low-prime even-valuation gates.
* \(b(N)=1\), and \(b(N+u)=0\) for every integer
  \(-7\le u\le H_*-4\), \(u\ne0\).
* At least \(k\) of the positions \(1\le j\le H_*\) satisfy
  \(N+j\equiv1\pmod4\) and
  \(B_w(N+j-4)B_w(N+j-8)=1\).
* The coordinate modulus obeys
  \[
   \log Q=O(H_*\log(w+H_*)+w\log w).
  \]

All four properties are uniform in \(x\). The first and third follow from the
fixed low residues. The second follows from the assigned large-prime
valuation-one certificates for every nonzero offset, and the direct norm
identity at offset zero. No large prime is included in the sampling condition.

The prime-product estimates proved in `growing_window_refinement.md` give,
uniformly when \(L\asymp w^{10}\),
\[
 k\asymp\frac{\sqrt L}{\sqrt{\log w}},\qquad
 H_*\asymp\sqrt{L\log w},\qquad
 \log Q=O(w^5(\log w)^{3/2})=o(L).
\]
For each such \(N\), let \(H(N)\) be the first endpoint at which the third
count is \(k\). Then \(H(N)\le H_*\). Since every counted point lies in one
class modulo four, \(H(N)\ge4k-O(1)\to\infty\), so positions \(j=4,8\)
are included eventually. There are exactly one true first-label hit and one
true second-label hit, and they are different positions.

If \(c\) is odd and \(X=N+3^c-3\), set
\(s=3^c+1\), \(t=3^c+5\). The shift is divisible by four. On the actual set
\[
 \Omega_X=\{X<n\le X+H(N):n\equiv1\pmod4,
             \ B_w(n-s)B_w(n-t)=1\},
\]
we have exactly
\[
 |\Omega_X|=k,\quad \mathbb E b(n-s)=\mathbb E b(n-t)=1/k,
 \quad b(n-s)b(n-t)=0,
 \quad\operatorname{Cov}=-1/k^2.
\]
Every remainder is odd and congruent to one modulo four. Their difference is
four, hence they are coprime. These statements hold for the natural actual
Boolean low gate, not merely its unit subgate.

Whenever \(W=\lfloor(\log X)^{1/10}\rfloor=w\) and
\(L/\log X\to1\), uniformly in the family under consideration,
\[
 \theta_X k=\frac{2Kk}{P_w\sqrt{\log X}}\to1.
\]
Indeed \(K_w\le K\le K_w\sqrt{(w+1)/w}\), and rounding \(k\) contributes
\(O(1/k)\). Thus both the true covariance and the \(\theta_X\)-centered
product are \(-\theta_X^2(1+o(1))\).

## 2. Many disjoint bad windows at every sufficiently large scale

**Theorem.** For every \(\varepsilon>0\), there exists \(Y_\varepsilon\)
such that every real \(Y\ge Y_\varepsilon\) has at least
\(Y^{1/2-\varepsilon}\) pairwise disjoint windows \((X,X+H]\subset[Y,2Y]\)
with the preceding calibrated negative covariance. The windows have a common
integer length \(H\), a common cutoff
\(W=\lfloor(\log X)^{1/10}\rfloor\), a common original native label pair
\((3^c+1,3^c+5)\), and the same physical class \(n\equiv1\pmod4\).
Moreover
\[
 \sqrt{\frac{\log Y}{\log\log Y}}\ll H
 \ll\sqrt{\log Y\,\log\log Y}.
\]
Constants are absolute, apart from the sufficiently large threshold.

**Proof.** Let \(a=\log(5Y/4)\), \(D=\log(6/5)\), and consider the two
fixed-length intervals
\[
 J_1=[a+D/8,a+3D/8],\qquad
 J_2=[a+5D/8,a+7D/8].
\]
Adjacent boundaries \(w^{10}\) have spacing tending to infinity. For large
\(Y\), one of \(J_1,J_2\), denoted \(J\), has distance at least \(D/8\)
from every boundary \(w^{10}\). To see this, there is at most one boundary
near the displayed interval, and a point cannot have distance less than
\(D/8\) from both \(J_1\) and \(J_2\). All other boundaries are farther
away. In particular \(w=\lfloor t^{1/10}\rfloor\) is constant for \(t\in J\).
Choose \(L\) to be the integer part of the midpoint of \(J\).

Construct the same \(Q,x_0,y_0\) for these \((w,L)\), and let \(x\) range
over its positive residue class while \(N=x^2+y_0^2\in\exp(J)\).
The allowed \(x\)-interval has length \(\gg\sqrt Y\); since
\(Q=Y^{o(1)}\), it contains \(\gg\sqrt Y/Q=Y^{1/2-o(1)}\) choices.
Fix, for all these choices, the largest odd integer
\(c\le(3/4)\log_3Y\). Then
\[
 Y^{3/4}/9<3^c\le Y^{3/4},\qquad X=N+3^c-3.
\]
Every \(X\) is in \([Y,2Y]\), all the corresponding windows remain there,
and the native inequalities
\(2\sqrt X\le3^c\le X/2\), \(1,5\le\sqrt X\) hold for large \(Y\).
The logarithmic shift \(\log X-\log N=o(1)\) is smaller than the fixed
boundary margin, so \(\lfloor(\log X)^{1/10}\rfloor=w\) exactly.
The calibration \(\theta_Xk\to1\) is uniform because
\(L=\log X+O(1)\).

Consecutive positive \(x\)'s differ by \(Q\), so their \(N\)'s, and hence
\(X\)'s, differ by \(\gg\sqrt Y\,Q\gg H_*\). The windows are therefore
pairwise disjoint. There are at most \(H_*=(\log Y)^{1/2+o(1)}\) possible
integer endpoints \(H(N)\). Pigeonholing one common value leaves at least
\[
 \gg\frac{\sqrt Y}{QH_*}=Y^{1/2-o(1)}
\]
windows. For each fixed \(\varepsilon>0\), this is at least
\(Y^{1/2-\varepsilon}\) for sufficiently large \(Y\), proving the stated
quantifiers. \(\square\)

This is still a sparse collection of windows and one selected native pair.
It does not contradict an almost-every-window estimate, an average over all
native pairs, or a result for a long fixed window.

## 3. A bad window inside every square-root-plus neighborhood

**Theorem.** For every fixed \(0<\varepsilon<1/2\), there is
\(Y_\varepsilon\) such that every real \(Y\ge Y_\varepsilon\) has a bad
window of the same kind with
\[
 [X,X+H]\subset[Y,Y+Y^{1/2+\varepsilon}],\quad
 W=\lfloor(\log X)^{1/10}\rfloor,
 \quad H\ll\sqrt{\log X\,\log\log X}.
\]
The labels may depend on the selected window, as in the original statement.

**Proof.** Put \(R=Y^{1/2+\varepsilon}\),
\(w_0=\lfloor(\log Y)^{1/10}\rfloor\), and
\(B=\exp((w_0+1)^{10})\). If \(B-Y>R/2\), choose \(T=Y\) and \(w=w_0\).
If \(B-Y\le R/2\), choose \(T=B\) and \(w=w_0+1\). In both cases
\(Y\le T\le Y+R/2\), and choose \(L=\lfloor\log T\rfloor\).

Use the constructor for \((w,L)\); take the first positive
\(x\equiv x_0\pmod Q\) with \(x\ge\sqrt T\), and fix \(0\le y_0<Q\).
Then
\[
 T\le N=x^2+y_0^2<T+2Q\sqrt T+2Q^2=T+o(R).
\]
Choose \(c\) to be the smallest odd integer with \(3^c\ge3\sqrt N\).
It obeys \(3\sqrt N\le3^c<27\sqrt N\). Hence
\(X=N+3^c-3=N+O(\sqrt N)\), and the native inequalities hold eventually:
\(3^c\ge3\sqrt N>2\sqrt X\) and \(3^c<X/2\).
Thus
\(Y\le X<X+H\le T+o(R)\le Y+R\).

In the first case \(X<T+o(R)<B\), so the cutoff is exactly \(w_0\).
In the second case \(X\ge B\), while the next logarithmic band endpoint is
vastly farther than \(R\); the cutoff is exactly \(w_0+1\). This deals with
the floor-function boundary and does not assume \(Y\) avoids it.
Finally \(L/\log X\to1\), so the same exact hit counts and the same
calibrated covariance apply. \(\square\)

## 4. Unified physical-interval refinement, independently audited

The following version strengthens Section 3 and also recovers the counting
conclusion in Section 2. It directly chooses the physical left endpoints,
so no later shift can cross an unintended cutoff band.

**Theorem.** Fix \(1/2<\tau\le1\) and \(0<\eta<\tau-1/2\).
There exists \(Y_0(\tau,\eta)\) such that, for every real \(Y\ge Y_0\),
there are at least \(Y^{\tau-1/2-\eta}\) pairwise disjoint windows
\[
 (X,X+H]\subset[Y,Y+Y^\tau]
\]
with one common integer \(H\), one common native pair
\((3^c+1,3^c+5)\), one common cutoff
\(w=\lfloor(\log X)^{1/10}\rfloor\), and the same natural low-gate
probability space in the fixed physical class \(n\equiv1\pmod4\).
They have the exact counts and the uniform calibrated covariance of Section 1,
and
\[
 \sqrt{\log Y/\log\log Y}\ll H
 \ll\sqrt{\log Y\,\log\log Y}.
\]

**Proof.** Put \(R=Y^\tau\), and first fix the smallest odd integer \(c\)
with \(3^c\ge3\sqrt{Y+R}\). Write \(g=3^c\), \(k_0=g-3\). Then
\[
 3\sqrt{Y+R}\le g<27\sqrt{Y+R},\qquad k_0=O(\sqrt Y)=o(R).
\]
The physical interval
\(I=[Y+R/4,Y+3R/4]\) meets at most one cutoff boundary
\(\exp(w^{10})\) for sufficiently large \(Y\), because adjacent such
boundaries eventually have ratio greater than two. Choose a closed
subinterval \(J\subset I\) of length at least \(R/8\), contained in one
cutoff band and separated from any cutoff boundary by at least \(R/16\).
One can do this by taking the inner half of the longer component of \(I\)
when there is a boundary, or the inner half of \(I\) otherwise. Let \(w\)
be that band's integer cutoff, and take the integer \(L=\lfloor\log Y\rfloor\).
Then \(L\asymp w^{10}\), which is all the constructor requires.

Use the same coordinate CRT \(Q,x_0,y_0\) for these parameters, fix
\(0\le y_0<Q\), and allow all positive \(x\equiv x_0\pmod Q\) such that
\[
 N=x^2+y_0^2\in J-k_0.
\]
The allowed \(x\)-interval has length \(\gg R/\sqrt Y\), so there are
\[
 \gg\frac{R}{Q\sqrt Y}=Y^{\tau-1/2-o(1)}
\]
choices. Set \(X=N+k_0\). By construction \(X\in J\), so the cutoff
\(\lfloor(\log X)^{1/10}\rfloor=w\) is exact. It is irrelevant whether
\(N\) itself lies in the same cutoff band; the constructor applies to
any large norm height for the chosen integer \(w\).

Every selected pair is native, because
\(g\ge3\sqrt{Y+R}>2\sqrt X\) and \(g<X/2\) for large \(Y\).
The shift \(k_0\) is divisible by four, since \(c\) is odd.
The windows remain inside \([Y,Y+R]\), as \(X\le Y+3R/4\) and
\(H\le H_*=o(R)\). The coordinate spacing gives physical left-endpoint
spacing \(\gg\sqrt Y\,Q\gg H_*\), so the windows are disjoint.

Each adaptive endpoint \(H(N)\) lies among at most \(H_*\) integers.
Pigeonholing one common endpoint leaves
\[
 \gg\frac{R}{Q\sqrt Y H_*}=Y^{\tau-1/2-o(1)}
 \ge Y^{\tau-1/2-\eta}
\]
windows for sufficiently large \(Y\). Finally \(L=\log X+O(1)\)
uniformly, so the exact count calibration \(\theta_X k\to1\) is uniform.
All other conclusions follow from Section 1. \(\square\)

Taking \(\tau=1\) gives the dyadic counting theorem. Taking
\(\tau=1/2+\varepsilon\) and \(\eta=\varepsilon/2\) gives at least
\(Y^{\varepsilon/2}\) disjoint calibrated bad windows, with the same pair,
cutoff and length, inside every sufficiently large
\([Y,Y+Y^{1/2+\varepsilon}]\). This remains an existence/counting statement;
it is not a statement that most windows are bad.
