# H91 A+: rational quotient decomposition of the genus-17 lift

This builds on the exact degree and ramification in [#3297](https://github.com/Samsen879/a303656/pull/3297), retaining the original parameters from [#3284](https://github.com/Samsen879/a303656/pull/3284).

The genus-17 lift is a biquadratic cover of the original genus-three curve, with intermediate genera **9, 9, and 5**. The genus-five quotient is a single square pullback on the original elliptic curve, and its map back to the physical point is **signed doubling**. Its two-dimensional Prym reduces to an elliptic rank over \(\mathbb Q(\sqrt{-11})\), with only two twist classes across the four values of \(d\). The Prym has no elliptic factor over \(\mathbb Q\).

### Rational involutions and quotient fields

Write \(\eta=a+b\omega\), \(s=\sqrt{-11}\), \(\omega=(1+s)/2\), and \(\eta^4=f+g\omega\). On the first genus-five curve use
\[
B^2=f-\frac{17}{10}g,\quad H^2=f-\frac74g,\quad
h=H/B,\quad \ell=N(\eta)/B,\quad L=\ell^2,\quad e=h^2-1.
\]
For fixed \(\epsilon\), retain the actual functions
\[
r=\frac{\epsilon L-h}{e},\qquad W=r+h(r^2-3036).
\]
The involutions
\[
\kappa:(B,H)\mapsto(-B,-H),\qquad
\sigma:(a,b,B,H)\mapsto(-a-6b,\,2a+b,\,11B,\,11H)
\]
commute and fix \(h,L,r,W\). The second is multiplication of \(\eta\) by \(s\), with the indicated weighted scaling. The field \(\mathbb Q(h,L)=\mathbb Q(r,W)\) has index four: \(h^2\) has degree four as a function of \(t=b/a\), the two quartic square roots give degree four over \(\mathbb Q(t)\), and \(\mathbb Q(h,L)\) has degree four over \(\mathbb Q(h^2)\). After adjoining the actual \(q^2=r/d\), both involutions fix \(q\), and the common quotient is \(C_d:W^2=D(d^2q^4)\).

Set \(R=1-44e\). The three quadratic functions over the common quotient are
\[
F_1=L,\qquad F_2=\frac{2(L+R)}{L},\qquad F_3=2(L+R).
\]
Indeed, \(\rho=\eta/\bar\eta\) satisfies \(\rho^2=(R-10es)/L\), so \(\rho+\rho^{-1}\) is a square root of \(F_2\). The roots of \(F_1,F_2\) have independent characters under \(\kappa,\sigma\).

On the genus-one base \(\mathbb Q(h,L)\), \(F_1\) has four odd places, the four simple zeroes of \(L\). The cover for \(F_3\) is étale: \(\kappa\sigma\) fixes exactly the eight points above the two isotropic directions of \(\eta\) on the first genus-five curve, giving a genus-one quotient. Hence \(F_2\) has the same odd places as \(F_1\). The two zeroes and two poles of \(r\) on \(W^2=D(r^2)\) are disjoint from these four places, since at \(L=0\) one has \(r=-h/e\), finite and nonzero. This gives the full character-genus table over the genus-one base.

| Square class adjoined | Quotient genus |
|---|---:|
| \(F_1,\ F_2\) | \(3,3\) |
| \(F_3\) | \(1\) |
| \(r/d,\ (r/d)F_3\) | \(3,3\) |
| \((r/d)F_1,\ (r/d)F_2\) | \(5,5\) |

In particular the intermediate fields over \(C_d\) obtained by adjoining \(\sqrt{F_1},\sqrt{F_2},\sqrt{F_3}\) have genera \(9,9,5\). Their Jacobians together are isogenous to the genus-17 Jacobian times \(J(C_d)^2\), by the three nontrivial characters of the biquadratic group.

### The mixed genus-five quotient and its Prym

Put \(X=r^2\) and \(k=3036\). The signed identity
\[
L+R=(X-3080-\epsilon W)
       \left(\frac{W+\epsilon X-r-\epsilon k}{X-k}\right)^2
\]
replaces the mixed square root by \(z^2=(X-3080-\epsilon W)/2\). Thus the mixed quotient has the equation
\[
d^2q^4z^2=z^4+3080z^2-275.
\]
This quotient retains the original lift exactly as follows. Given its ordinary rational point, recover \(r=dq^2\), \(W=\epsilon(X-3080-2z^2)\), and \(h=(W-r)/(X-k)\). The one remaining test is that \(L=\epsilon(h+r(h^2-1))\) be a rational square. The mixed identity then supplies the other lift test.

Writing \(V=rz\), the elliptic quotient before adjoining \(q\) is \(V^2=z^4+3080z^2-275\). It is the **original** elliptic curve under
\[
x_S=3080+2(V+z^2),\qquad y_S=2zx_S.
\]
The tangent formula gives
\[
r=\frac{x_S^2-9487500}{2y_S},\qquad Q+U=-\epsilon[2]S.
\]
Thus the mixed genus-five quotient can also be read directly as \(q^2=(x_S^2-9487500)/(2d\,y_S)\).

Over \(H=\mathbb Q(s)\), the functions \(u_\pm=z\pm5s/z\) give
\[
u_\pm^2=d^2q^4-3080\pm10s,\qquad u_+u_-=-\epsilon W.
\]
They exhibit the mixed curve as the fibre product of two genus-one quartics over the \(q\)-line. Their root sets are disjoint, so the product has degree four, with \(C_d\) as its third quadratic quotient. Conjugation exchanges the two genus-one factors. The mixed Prym is therefore \(\mathbb Q\)-isogenous to the Weil restriction of
\[
E_{+,d}/H:\quad y^2=x^3+d^2(12320-40s)x.
\]
Here the elliptic model follows by scaling the quartic to \(y^2=x^4+c\), then using \(X=2(y+x^2)\), \(Y=2xX\). Its rank over \(H\) is the rank of the mixed Prym over \(\mathbb Q\). Multiplication of \(d\) by \(11\) gives an \(H\)-isomorphic curve because \(11^2=s^4\). Only \(d=1,10\) remain as rank computations.

At the prime over \(23\) with \(s\equiv9\), the coefficient \(12320-40s\) has valuation one, while its conjugate is a unit. The discriminant valuations are \(3\) and \(0\), so the reductions are bad and good respectively. Good reduction is invariant under isogeny. The two conjugate elliptic factors are therefore not \(H\)-isogenous, which rules out an elliptic quotient of their Weil restriction over \(\mathbb Q\).

An exact control on the common elliptic quotient is \(S=P=(3125,3125)\), giving \(z=1/2,\ r=89/2\). With \(\epsilon=+1\), the mixed square holds, but \(L=158778401/17833729\) is nonsquare and \(r/d\) has odd \(89\)-adic valuation for every allowed \(d\). This control satisfies the mixed relation before the two remaining square tests. The two ranks over \(H\) and the rational points on the full covers remain unresolved.

### Replay

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B verify.py | cmp ROOT_REPLAY.txt -

The replay checks the signed rational identity in the quadratic function field via a polynomial degree bound, the exact doubling control, and the different reduction at the prime above 23. The theoretical ramification and Jacobian arguments are in the text; the script does not compute either rank.
