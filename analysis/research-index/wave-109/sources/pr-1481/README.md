# A reciprocal resultant forces large actual orders for Pell first hits

A reciprocal resultant gives a new unconditional restriction on first hits in the actual Pell orbit. **Every prime that hits the frozen quartic has actual order \(T_p\gg(\log p)^2\)**, with an explicit constant below. In an order band \(Y<T_p\le2Y\), it rules out primes above \(\exp(C\sqrt Y)\) and bounds the number of distinct new hits from any specified prime band. It leaves the full \(o(H)\) large-order tail open.

### First-hit resultant

Use the frozen \(R,M\), \(\beta=39480499+2496966\sqrt{250}\), and \(E=\beta^{2M}\). Write \(x_k=\beta^{2R}E^k=u_k+z_k\sqrt{250}\) and \(W(z)=100z^4+36z^2+5\). Let \(T_p\) be the actual order of \(E\bmod p\) in the quadratic algebra. [Frozen Pell evaluator](https://github.com/Samsen879/a303656/tree/4de20d15c9c4c9dfbfbff4ab8b3d969a84da50e3/analysis/h91-split-nonsplit-weighted-window)

Set
\[
G(V)=V^4+352V^2+48576,\qquad
C_0(V)=2,\quad C_1(V)=V,\quad C_{a+1}(V)=VC_a(V)-C_{a-1}(V).
\]
Then \(C_a(x+x^{-1})=x^a+x^{-a}\) and \(G(x_k+x_k^{-1})=10000W(z_k)\). For \(a\ge1\) and \(b\in\mathbb Z\), define
\[
D_{a,b}=\operatorname{Res}_V\!\left(
G(V),\ \gamma+\gamma^{-1}-C_a(V)
\right)\in\mathbb Z,\qquad \gamma=\beta^{2(Ra+Mb)}.
\]
The trace \(\gamma+\gamma^{-1}\) is integral, including for negative exponents. For any odd \(p\ne5\),
\[
p\mid W(z_k),\qquad ak\equiv b\pmod{T_p}
\quad\Longrightarrow\quad p\mid D_{a,b}.
\]
Indeed \(x_k^a\equiv\gamma\bmod p\), so the two resultant polynomials have a common root in a field component of the reduced quadratic algebra.

**The resultants are nonzero.** A root \(V\) of \(G\) has \(V=x+x^{-1}\), where \(y=x^2\) satisfies
\[
y+y^{-1}=-(178\pm40\sqrt{-11}).
\]
The discriminant of the quadratic for \(y\) is \(14080\pm14240\sqrt{-11}\). Its norm to \(\mathbb Q\) is \(2^{10}3\cdot5^5\cdot11\cdot23\). It remains nonsquare in \(\mathbb Q(\sqrt{-11},\sqrt{10})\), since a square there lying in \(\mathbb Q(\sqrt{-11})\) must be either a square or ten times a square in that base field, and either case would give square rational norm. Thus \(y\) and \(y^{-1}\) are conjugate over the field containing \(\gamma\). If \(C_a(V)=\gamma+\gamma^{-1}\), then \(x^a=\gamma^{\pm1}\), so conjugation of \(y^a=\gamma^{\pm2}\) forces \(y^{2a}=1\). This contradicts the nonreal value of \(y+y^{-1}\).

Both \(|x|\) and \(|x^{-1}|\) are less than \(15\). Multiplying over the four roots of \(G\) gives the explicit height bound
\[
\log|D_{a,b}|
\le4\left[\log4+\max\{a\log15,\ 2|Ra+Mb|\log\beta\}\right].
\]

### Dyadic bound for distinct new hits

For every \(q\ge1\), two of \(0,k,\ldots,qk\bmod T_p\) give
\[
1\le a\le q,\qquad |b|\le \lceil T_p/q\rceil,\qquad ak\equiv b\bmod T_p.
\]
Using \(q=\lceil\sqrt{T_p}\rceil\) gives the pointwise restriction
\[
\boxed{\log p\le 4\log4+8(R+M)\log\beta\,\lceil\sqrt{T_p}\rceil.}
\]
This uses the actual order for the root address, with no enlarged-group substitution.

More explicitly, fix a window of length \(H\), an order band \(Y<T_p\le2Y\) with \(Y\ge H\), and a prime band \(P\le p<2P\) with \(P\ge3\). Put
\[
m=\lceil\sqrt{2Y}\rceil,\qquad B=4\log4+8(R+M)m\log\beta.
\]
All such hit primes divide the same nonzero product of the \(m(2m+1)\) resultants with \(1\le a\le m\), \(|b|\le m\). Hence the number of **distinct new odd-valuation hits** contributed by the band is at most
\[
\boxed{\min\!\left\{H,\ \frac{8m(2m+1)B}{\log P}\right\},}
\]
and is zero if \(\log P>B\). The factor eight comes from at most eight actual addresses per prime, each occurring at most once in the window. The bound applies after any earlier exclusions, since it counts an upper envelope before they are removed.

The gain over the cyclotomic bound is the \(O(Y^{3/2})\) log-height budget for the entire active order band, with the constant displayed above. At \(Y\asymp H\) and \(P\) polynomial in \(H\), the bound can still exceed \(H\). That range, among others, remains a blocker for the desired \(o(H)\) estimate.

### Native parity control

At \(p=839\), the actual order is \(419\) and the full address set is \(\{36,55\}\). For address \(36\), the relation is \(12\cdot36\equiv13\bmod419\). I computed
\[
D_{12,13}\equiv0\pmod{839^2},
\qquad D_{12,14}\equiv381\pmod{839}.
\]
The original equation at \(k=36\) has valuation **one**, since \(W(z_{36})/839\equiv397\bmod839\). At \(k=23081=36+55\cdot419\), the same order relation holds, but the valuation is **two**, since \(W(z_{23081})/839^2\equiv119\bmod839\). Thus even the resultant’s divisibility by \(p^2\) cannot substitute for the original parity test.

The following replays the control with the frozen `verify.py`. It computes the resultant as a four-dimensional multiplication determinant.


Run `python -I -B first_hit.py` next to the pinned #1400 evaluator. Root verified the exact parity and discriminant norm controls. No all-prime o(H) claim.
