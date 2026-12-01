The unweighted inverse-congruence estimate extends to **short Möbius convolutions on the inner divisor**. It also gives a signed estimate for a fixed arithmetic filter that removes every eligible inert prime up to \(\exp(c\log X/\log\log X)\) from that divisor. Shared factors of the two moduli enter through an exact determinant condition, and each compatible class has its own physical main term.

### Short-factor estimate with the determinant retained

Use the previous physical setup. Let \(I=(X,X+Y]\), with \(X/\log^C X\le Y\le X\), and take distinct native shifts \(s,t=3^c+5^d\) from a band with each power at most \(X^{b_1}\), \(b_1<1/2\). Write \(\Delta=t-s\). Keep a feasible cell \(n\equiv a_*\pmod W\), where \(W\) is polylogarithmic in \(X\). This can include the previous small square-root congruences on both remainders. Keep the original \(1\bmod4\) condition on those remainders.

Fix \(0<\epsilon<1/12\), a prime \(X^{1/2+\epsilon}\le q\le X^{2/3-\epsilon}\), and \(D\asymp q\). Let \(g\) be a polylogarithmic positive integer coprime to \(Wq\), with \((q,W)=1\). Define
\[
 N(u)=\#\{n\in I:n\equiv a_*\pmod W,\ u\mid n-s,\ gq\mid n-t\}.
\]
Here \((u,Wq)=1\). With small square-root congruences included in \(W\), the two divisibility tests are also equivalent to testing the corresponding quotients.

Split the inner moduli into the exact classes \(h=\gcd(u,g)\). If \(h\nmid\Delta\), then \(N(u)=0\). If \(h\mid\Delta\), put \(B=Wg/h\). The physical CRT main term in this class is \(Y/(Buq)\).

For \(H\le X^\epsilon\) and coefficients \(|\alpha_b|\le1\) supported on \(b\le H\), \((b,Wgq)=1\), put \(\lambda(u)=\sum_{b\mid u}\alpha_b\). In each compatible \(h\)-class,
\[
\boxed{\displaystyle
\left|\sum_{\substack{D<u\le2D\\(u,Wq)=1\\(u,g)=h}}
 \lambda(u)\left(N(u)-\frac{Y}{Buq}\right)\right|
\ll \log^2(2q)
  \left(
    \sqrt{\frac Xh}\,q^{-1/4}\sum_b\frac{|\alpha_b|}{\sqrt b}
    +B\sqrt q\sum_b|\alpha_b|
  \right).}
\]
In particular, this bound applies to \(\alpha_b=\mu(b)\) restricted to the permitted primes and \(b\le H\). The error saves a power of \(X\) relative to the *unweighted* compatible-class mass. This comparison allows the signed convolution’s own main term to cancel.

**Proof.** Fix \(b\) and write \(u=hbv\). The exact gcd requirement and the unit conditions are equivalent to \((v,Bq)=1\). With \(n-s=uj\), the two auxiliary congruences on \(j\) are
\[
 j\equiv(a_*-s)u^{-1}\pmod W,\qquad
 j\equiv(\Delta/h)(bv)^{-1}\pmod{g/h}.
\]
Thus on each reduced \(v\)-class modulo \(B\), their combined residue \(j_0\bmod B\) is constant. Put \(j=j_0+Bk\). Then
\[
 k\equiv B^{-1}\bigl(\Delta(hbv)^{-1}-j_0\bigr)\pmod q,
 \qquad
 \frac{X-s}{Bu}-\frac{j_0}{B}<k\le
 \frac{X+Y-s}{Bu}-\frac{j_0}{B}.
\]
For sufficiently large \(X\), \(0<|\Delta|<q\). The inverse coefficient is therefore a unit for **every** allowed \(b,h\). On a fixed rectangle, completion in \(v\) and \(k\) gives signed error \(O(\sqrt q\log^2(2q))\), by the same prime-modulus Kloosterman bound as before. The zero \(k\)-frequency contributes the rectangle main term. [Weil, *On Some Exponential Sums*](https://doi.org/10.1073/pnas.34.5.204)

Split the \(u\)-interval into \(J\) pieces and bracket the moving \(k\)-interval by endpoint rectangles. Each endpoint varies by \(O(X/(BDJ))\). There are \(O(D/(hb))\) eligible multiples, so the total bracketing charge is \(O(X/(BhbqJ))\). Completion costs \(O(BJ\sqrt q\log^2(2q))\). Take \(J=\max(1,\lceil\sqrt{X/(hb)}/(Bq^{3/4})\rceil)\), then sum the resulting errors against \(|\alpha_b|\).

The determinant dependence has two distinct effects. A shared \(h\) kills the class unless \(h\mid\Delta\), and divides the surviving CRT period by exactly \(h\). At the nonshared large prime, \(\Delta\) supplies the unit needed for completion. If one drops the band assumption and instead has \(q\mid\Delta\), the same near-root geometry can give *zero* physical intersections throughout a class with positive CRT main term. Then \(j\equiv0\bmod q\), while \(0<j\le(X+Y-s)/u<q\) for \(s=o(X)\) and all sufficiently large \(X\).

### Fixed inert presift with a net signed saving

For any fixed \(A>0\), there is a \(c=c(\epsilon,A)>0\) such that one may take
\[
 z=\exp(c\log X/\log\log X),\qquad
 P=\prod_{\substack{p\le z,\ p\equiv3\ (4)\\p\nmid Wgq}}p.
\]
For **each** compatible \(h\)-class, write \(U_h\) for its eligible inner moduli. Then
\[
 \sum_{\substack{u\in U_h\\(u,P)=1}}
 \left(N(u)-\frac{Y}{Buq}\right)
 =
 O\!\left((\log X)^{-A}
 \sum_{\substack{u\in U_h\\(u,P)=1}}\frac{Y}{Buq}\right).
\]
This filter is determined by prime divisibility, uniformly in the paired labels. It uses no observed hit counts.

Here is the truncation argument. For \(b\mid P\), \(b\le X^\epsilon\), elementary harmonic summation over the reduced classes of \(v\) gives
\[
 \sum_{\substack{u\in U_h\\b\mid u}}\frac{Y}{Buq}
 =\frac{V_h}{b}
  +O\!\left(\frac{Y(\tau(B)+1)}{BqD}\right),
 \qquad
 V_h=\frac{Y}{Bhq}\frac{\varphi(B)}B\log 2.
\]
Inclusion–exclusion over divisors of \(B\) gives the harmonic error. Removing multiples of \(q\) costs \(O(1)\) terms in the harmonic interval, since its upper endpoint is \(O(q)\).

Take \(k\) even of size \(K\log\log X\), and choose \(c\) small enough that \(z^{k+1}\le X^\epsilon\). Bonferroni sums through \(k\) and \(k+1\) bracket the filter pointwise. Their difference in the CRT main terms is at most
\[
 V_h\frac{(\sum_{p\mid P}1/p)^{k+1}}{(k+1)!}
 + O\!\left(\frac{X^\epsilon Y(\tau(B)+1)}{BqD}\right).
\]
The Euler product at \(1+1/\log z\) gives \(\sum_{p\mid P}1/p\le e\log(1+\log z)\). Consequently \(\prod_{p\mid P}(1-1/p)\ge\exp(-2\sum_{p\mid P}1/p)\). Taking \(K\) large in terms of \(A\) makes the factorial tail smaller than that product by \(O((\log X)^{-A})\). Both the harmonic error and the short-factor discrepancy have a fixed power saving relative to \(V_h\). For the discrepancy, the two worst powers relative to \(V_h\) are \(X^{-\epsilon/4}\) and \(X^{-\epsilon/2}\), up to polylogarithmic factors. The physical counts and the CRT main terms thus lie in the same narrow bracket, and the filtered main term is asymptotic to \(V_h\prod_{p\mid P}(1-1/p)\).

The resulting scope includes the literal small-inert-prime presift at near-root product levels and the stated short-factor convolutions. The larger inert-prime restrictions and a general weighted long factor in the pair sieve remain open. This estimate does not by itself give a true Boolean pair bound.

### Exact physical replay

The finite control uses the original five-row address and three actual shifts. It has a live overlap at \(h=5\), a live overlap at \(h=13\), and a physical hit removed by the fixed inert filter. It compares direct enumeration with the determinant-sensitive inverse formula for every tested modulus.

Run `python3 verify.py` for the exact determinant-sensitive physical control; this finite replay does not test the asymptotic rate.
