# A303656 R7 P4: a complete unbounded wing and an unconditional obstruction to linear-size single-prime block families

This note proves uniform negative moments for an unbounded subpanel of the fixed-phase long-window model. Run `python replay.py` for an independent exact small-panel control. The complete prime panel, moving short intervals, and pointwise representation are outside scope.

## 1. Model and scope

Fix one phase
\[
(c_0,d_0)\in\{0,1\}\times\{0,\ldots,17\}.
\]
For every prime \(p\ge5\), put
\[
m_p=\begin{cases}p,&p\equiv3\pmod4,\\p^2,&p\equiv1\pmod4.\end{cases}
\]
Let \(x,y\) be independent Haar variables on \(\widehat{\mathbb Z}\), shared by all rows, and set
\[
\lambda_p(x,y)=3^{c_0}9^x+5^{d_0}(5^{18})^y\pmod{m_p}.
\]
At \(p=5\), the eventual second summand is zero modulo 25, so that row has no \(y\)-dependence. Define the actual axis orders
\[
a_p=\operatorname{ord}_{m_p}(9),\qquad
b_p=\operatorname{ord}_{m_p}(5^{18})\quad(p\ne5),\qquad b_5=1.
\]
Thus \(a_5=10\). These are actual minimal orders, not the ambient group orders.

The labels \(N_p\) are independent and uniform modulo \(m_p\). For any finite panel \(F\), let
\[
\delta_F=\prod_{p\in F}(1-1/m_p),\qquad
S_F=\delta_F^{-1}\mu\{\lambda_p\ne N_p\text{ for every }p\in F\}.
\]
All expectations below are over these independent labels. Every assertion is for each fixed phase, with constants uniform over the 36 choices.

## 2. The wing \(\mathcal W\)

Write \(P^+(n)\) for the largest prime divisor of \(n>1\), and \(P^+(1)=1\). Define
\[
L(p)=P^+(\operatorname{lcm}(a_p,b_p)),\qquad
\mathcal W=\{p\ge5:\ p<L(p)^2\}.
\]

### Theorem W

For every fixed phase and every finite \(F\subset\mathcal W\), there is a deterministic complete fresh-coordinate block certificate for \(F\), valid on every old fiber and for every target vector. Moreover,
\[
\sup_{F\subset\mathcal W,\ F\ {\rm finite}}\mathbb E[S_F^{-1}]<2.
\]
For every fixed real \(s>0\),
\[
\sup_{F\subset\mathcal W,\ F\ {\rm finite}}\mathbb E[S_F^{-s}]
\le
\exp\!\left(\frac{27}{32}s(s+1)2^{s+1}\right)<\infty.
\]
Consequently the martingale obtained by enumerating all rows of \(\mathcal W\) has a strictly positive terminal value almost surely.

The set \(\mathcal W\) is not asserted to be all primes.

### 2.1. Actual groups and actual fresh digits

Fix an odd prime \(\ell\), and consider rows in \(F\) with \(L(p)=\ell\). The condition \(p<\ell^2\) has two consequences.

If \(p\ne\ell\), then \(\ell\mid p-1\), because the prime divisors of either actual order divide \(p(p-1)\). Since \(p\) and \(\ell\) are odd,
\[
p=1+2j\ell,\qquad
1\le j\le(\ell-1)/2.
\]
Also \(\ell^2\nmid p-1\), so every actual \(\ell\)-depth in this row is at most one.

There can additionally be the physical split exception \(p=\ell\). It occurs only when \(\ell\equiv1\pmod4\); its modulus is \(\ell^2\), and its actual \(\ell\)-depth is at most one. It includes \(p=5\), with its stated special second axis.

Thus the entire \(L(p)=\ell\) group has at most
\[
k_\ell\le(\ell+1)/2<\ell
\]
rows. No row with \(L(p)=\ell\) can have an actual prime support larger than \(\ell\). Also \(\ell=2\) does not occur in \(\mathcal W\), since \(p\ge5\) and \(p<4\) cannot both hold.

Delete groups in decreasing order of \(\ell\). Within each \(\ell\)-group, delete first all rows with \(\ell\mid a_p\), and then the remaining rows, which necessarily have \(\ell\mid b_p\) and \(\ell\nmid a_p\). This is a reverse certificate:

- At the first deletion, the selected \(x\)-coordinate is the first \(\ell\)-adic digit. All remaining rows outside the deleted set are independent of that coordinate.
- At the second deletion, the selected \(y\)-coordinate is the first \(\ell\)-adic digit. All remaining rows outside that set are independent of it.

Reading this deletion sequence backwards gives true fresh-coordinate insertions. In particular, the \(y\)-only group is inserted before the \(x\)-reading group; it does not read the new \(x\)-digit. Rows with smaller \(L\) read neither new digit.

The CRT step must preserve all already present orders. Equivalently, the fresh digit is taken in the \(\ell\)-component of the full old-plus-new order lcm. A step computed from the new rows alone need not preserve old prime-to-\(\ell\) coordinates and is not being used here.

For a fixed old fiber, every row that reads the selected digit is injective as a function of that digit, so one target excludes at most one of its \(\ell\) values. Each group has fewer than \(\ell\) rows. Hence every old fiber and every target vector leaves at least one fresh value. This proves literal noncover for the complete finite subpanel \(F\), not merely for one favorable fiber.

### 2.2. Exact ordinary inverse cost

Within each inserted one-coordinate group, insert rows in increasing numerical \(p\). After \(j\) preceding rows of that group, every fixed external fiber has at least
\[
q=\ell-j
\]
allowed values of the fresh coordinate. The next row is injective in that coordinate. Its actual posterior label masses \(w_t\), \(t\bmod m\), therefore satisfy
\[
0\le w_t\le1/q,\qquad \sum_t w_t=1.
\]
This remains true after averaging over the external fibers; no independence between old rows is assumed.

The normalized one-row ratio is
\[
R=\frac{1-w_{N}}{1-1/m}.
\]
Conditionally on every previous target history,
\[
\mathbb ER=1,
\]
and
\[
\mathbb E[R^{-1}]
\le
1+c(p,q),\qquad
c(p,q)=\frac{m-q}{m^2(q-1)}.
\]
Indeed,
\[
\sum_t\frac1{1-w_t}
=m+1+\sum_t\frac{w_t^2}{1-w_t}
\le m+1+\frac1{q-1}.
\]
Multiplication by \((m-1)/m^2\) gives the displayed cost exactly.

For a nonphysical row \(p=1+2j\ell\), every axis-group size is at most \((\ell+1)/2\). Consequently
\[
q-1\ge(\ell-1)/2,\qquad
c(p,q)\le\frac{2}{p(\ell-1)}
\le\frac1{j\ell(\ell-1)}.
\]
Summing over all possible such rows, including both axis groups, costs at most
\[
\frac{H_{(\ell-1)/2}}{\ell(\ell-1)}.
\]
If the physical row \(p=\ell\) occurs, it is first in its axis group because every nonphysical row exceeds \(2\ell\). Then \(m=\ell^2,q=\ell\), and its exact cost is
\[
c(\ell,\ell)=\ell^{-3}.
\]

Each actual row is charged once. Products of the conditional row factors, rather than one plus their sum, give the inverse-moment bound:
\[
\mathbb E[S_F^{-1}]
\le\prod_{p\in F}(1+c_p)
\le\exp\!\left(\sum_{p\in F}c_p\right).
\]

### 2.3. A fully explicit universal constant

Bounding the sum over odd primes \(\ell\) by the sum over all odd integers \(2r+1\) yields
\[
\sum_{p\in F}c_p
\le
C:=
\sum_{r\ge1}
\left(\frac{H_r}{2r(2r+1)}
+\frac1{(2r+1)^3}\right)
<\frac{27}{50}.
\]

Here is an elementary, finite rational verification of the last inequality. Keep the first 20 terms. Since \(H_r\le1+\log r\),
\[
\sum_{r>20}\frac{H_r}{2r(2r+1)}
\le
\frac14\int_{20}^{\infty}\frac{1+\log t}{t^2}\,dt
=\frac{2+\log20}{80}<\frac1{16}.
\]
The summand used for the integral comparison is decreasing for \(t\ge20\). Similarly,
\[
\sum_{r>20}\frac1{(2r+1)^3}
\le\int_{20}^{\infty}\frac{dt}{8t^3}
=\frac1{6400}.
\]
The finite rational upper bound is
\[
\sum_{r=1}^{20}
\left(\frac{H_r}{2r(2r+1)}
+\frac1{(2r+1)^3}\right)
+\frac1{16}+\frac1{6400}
=
\frac{
88558124992124085612237728549541614616625987940653
}{
164251900948474662583062577570058766888737352000000
}
<\frac{27}{50}.
\]
Using \(n!\ge2\cdot3^{n-2}\) for \(n\ge2\),
\[
e^{27/50}
\le1+\frac{27}{50}
+\frac{(27/50)^2}{2(1-9/50)}
=\frac{7043}{4100}<2.
\]

A standard-library exact replay of the arithmetic is:
```python
from fractions import Fraction as Q
H = S = Q(0)
for r in range(1, 21):
    H += Q(1, r)
    S += H / (2*r*(2*r+1)) + Q(1, (2*r+1)**3)
B = S + Q(1, 16) + Q(1, 6400)
assert B < Q(27, 50)
x = Q(27, 50)
assert 1+x+x*x/(2*(1-x/3)) == Q(7043, 4100) < 2
assert Q(1, 250)-Q(2, 999) == Q(499, 249750) > Q(1, 1000)
print("PASS", B, Q(7043, 4100), Q(499, 249750))
```

### 2.4. All fixed negative moments

The same one-row ratio obeys \(R\ge1/2\), since \(q\ge2\). Its conditional variance is at most
\[
v(p,q)=\frac{m-q}{q(m-1)^2}.
\]
When \(c(p,q)>0\),
\[
\frac{v(p,q)}{c(p,q)}
=\frac{m^2(q-1)}{q(m-1)^2}
\le\frac{25}{16},
\]
because \(m\ge5\). The zero-cost case is immediate. Therefore
\[
\sum v(p,q)<\frac{25}{16}\frac{27}{50}=\frac{27}{32}.
\]
Taylor's theorem on \(R\ge1/2\), with \(\mathbb ER=1\), gives
\[
\mathbb E[R^{-s}]
\le1+s(s+1)2^{s+1}v(p,q).
\]
Multiplying conditional factors proves the stated uniform bound for every fixed \(s>0\).

Enumerate \(\mathcal W\) in increasing prime order. The normalized finite-panel variables form a nonnegative martingale and converge almost surely. Fatou's lemma and the \(s=1\) bound rule out a zero terminal value. The proof works for all finite subpanels, so the certificate's convenient reordering does not alter the martingale being bounded.

## 3. The wing has a substantial inert part

The one external prime-distribution input used here is the first assertion of Corollary 1 in Carl Pomerance, *Cyclotomic primes*, author final version, May 2, 2025, printed page 6. With \(\theta=3/5\), it gives
\[
\#\{p\le X:p\equiv3\pmod4,\ 
P^+(p-1)>X^{3/5}(\log X)^2\}
\gg X/\log X.
\]

Primary URL:
https://math.dartmouth.edu/~carlp/cyclotomicprimesfinal%2B.pdf

Let \(q=P^+(p-1)\) for a prime in this set. Since \(q>X^{3/5}(\log X)^2\), it occurs to the first power in \(p-1\). If \(q\) does not divide \(\operatorname{ord}_p(9)\), then
\[
\operatorname{ord}_p(9)
\le(p-1)/q<X^{2/5}.
\]
Every prime with an order this small divides
\[
\prod_{1\le n\le X^{2/5}}(9^n-1).
\]
The logarithm of this integer is \(O(X^{4/5})\), so its number of distinct prime factors is \(O(X^{4/5})=o(X/\log X)\). This elementary argument applies to base 9 directly; it does not substitute an order-of-2 statement for the native order.

For all remaining primes,
\[
q\mid a_p,\qquad L(p)\ge q>\sqrt p,
\]
and hence \(p\in\mathcal W\). Thus, for some constant \(c>0\) and all sufficiently large \(X\),
\[
\#\{p\le X:p\in\mathcal W,\ p\equiv3\pmod4\}
\ge cX/\log X.
\]
Partial summation then gives
\[
\sum_{\substack{p\in\mathcal W\\p\equiv3\ (4)}}\frac1p=\infty.
\]

This is a genuine infinite family with positive lower relative density among inert primes, not merely a sparse Chebotarev-selected list. It remains a proper subpanel statement.

