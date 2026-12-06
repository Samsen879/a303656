# Effective parametric native Gram imbalance and a first-48 height sharpening

**The effective imbalance bound now holds uniformly for a growing range of Gram traces.** For every original frozen index \(m=R+Mk\), \(k\ge0\), and every \(1\le j\le m^{3/4}\), any nonnegative integral solution of
\[
x^2+d^2=(20j-8)Z^2+2(j^2+j-1)
\]
satisfies
\[
\boxed{\log d>\frac{m}{2\cdot10^{14}\sqrt j\,(\log m)^2}}.
\]
The square class \(5j-2=3s^2\) gives a stronger bound, \(\log d>m/(4\cdot10^{13}\log m)\), throughout \(1\le j\le m\). This class includes \(j=49\), where \(s=9\).

On the actual #1436 first-48 refinement, the \(j=49\) bound is already \(\log d>10^{147}\) at the least allowed index. Consequently, **if** \(t+25\) has an integer two-square witness there, its least primitive square-direction height satisfies
\[
\boxed{
H\le 10Z^2+99-\left\lceil\sqrt{972Z^2+4898}\right\rceil
-\left\lfloor\frac12\exp\!\left(\frac{m}{4\cdot10^{13}\log m}\right)\right\rfloor .
}
\]
I replayed all 48 valuations at the least index, the 22 excluded phase digits that define the refinement, and the original nine-positive/47-negative verifier, including \(e=73\). The existence of a \(t+25\) witness remains open. [Frozen progression #213](https://github.com/Samsen879/a303656/pull/213) · [First-48 refinement #1436](https://github.com/Samsen879/a303656/pull/1436/files) · [Fixed-field starting method #1437](https://github.com/Samsen879/a303656/pull/1437)

### Uniform proof

Write \(a=20j-8\), \(b=2(j^2+j-1)\), and \(D=b-d^2\). The equation modulo 4 forces \(x,d\) odd, so \(d\ge1\) and \(D\ne0\). The two field degeneracies are absent for **every** positive integer \(j\). The radicand \(5j-2\equiv3\bmod5\) is nonsquare, and \(v_5(5j-2)=0\) precludes square class \(10\), the field of the frozen Pell unit.

Let \(\alpha=x+\sqrt a\,Z\), \(c=\sqrt{a/250}\), and \(\beta=39480499+2496966\sqrt{250}\), so \(Y+\sqrt{250}Z=\beta^{2m}\). In \(\mathbb Q(\sqrt a)\), choose an integral norm-one unit \(\eta>1\), and normalize \(\rho=\alpha\eta^{-n}\) into \([\sqrt{|D|},\eta\sqrt{|D|})\). As in #1437,
\[
h(\rho)\le\log\eta+\tfrac12\log|D|,\qquad
0<\big|(\rho/c)\eta^n\beta^{-2m}-1\big|<\frac{6j^2d^2}{Z^2}.
\]
The upper bound follows by subtracting conjugate terms and using \(|D|+1\le6j^2d^2\). For nonvanishing, the automorphism of the biquadratic compositum that fixes \(\sqrt a\) and flips \(\sqrt{250}\) would turn \(\alpha=c\beta^{2m}\) into \(\alpha=-c\beta^{-2m}\).

The varying-field step is an explicit bound on \(\log\eta\). The real quadratic discriminant \(\Delta\) satisfies \(\Delta\le20j\). Squaring a fundamental unit if its norm is \(-1\), the real quadratic class-number formula gives
\[
\log\eta\le\sqrt\Delta\,L(1,\chi_\Delta)
\le 5\sqrt j\,(\log(20j)+2).
\]
For the last inequality, the first \(\Delta\) terms are bounded by \(1+\log\Delta\). The tail is bounded by 1 by summation by parts, since the character has mean zero over a period and its partial sums have absolute value at most \(\Delta\). [Real quadratic class-number formula, equation (1)](https://link.springer.com/article/10.1007/s00605-026-02202-5)

Put \(L=\log m\). For \(j\le m\) we have \(\log\eta\le6\sqrt j L\) and \(n<100m\), using \(\alpha<12jZ\) and \(\log\eta>1/2\). For the degree-four real Matveev bound, valid modified heights for \(\eta,\beta,\rho/c\) are
\[
12\sqrt j L,\qquad 38,\qquad 31\sqrt j L+4\log d.
\]
For the third height, use \(4h(c)\le2\log(250j)\) from \(250c^2-a=0\) and \(|D|\le5j^2d^2\). Since \(1+\log(100m)<1.03 L\), the resulting inequality is
\[
2\log Z<
2.6\cdot10^{15}\sqrt j\, L^2(31\sqrt j\, L+4\log d)
+2\log d+2\log j+\log6.
\]
If \(jL^3\le m/10^{17}\) and \(\log d\le m/(2\cdot10^{14}\sqrt j\,L^2)\), the two terms in the product contribute at most \(0.806m+52m\). The remaining terms are less than \(m\), contradicting \(\log Z>36m-5\). Every \(j\le m^{3/4}\) meets the stated condition for \(m\ge R>10^{100}\). Indeed, \(m^{1/4}/(\log m)^3\) increases there and exceeds \(10^{17}\) already at \(10^{100}\). [Real Matveev bound, Theorem 9.4](https://arxiv.org/pdf/math/0403046#page=16)

For \(5j-2=3s^2\), use \(\eta=2+\sqrt3\). The modified heights improve to \(3,38,7L+4\log d\), and the product bound becomes \(6.5\cdot10^{14}L(7L+4\log d)\). Under \(\log d\le m/(4\cdot10^{13}L)\) its \(d\)-dependent part is at most \(65m\), and the rest is less than \(m\) for \(m\ge R\). The same Pell lower bound gives a contradiction.

### From \(j=49\) to height

At \(j=49\), put \(U=10Z^2+99\). The four reflection heights give \(U-H\ge x+d\) in the odd-diagonal regime, with \(x\ge d\). Thus \(x+d-\sqrt{x^2+d^2}\ge d/2\), which gives the displayed effective saving. The other high-height case is \(j\ge50\). Its trace cap already saves at least \(5Z/16-3\) from the #1436 bound, by comparing \(\sqrt{992Z^2+5098}\) with \(\sqrt{972Z^2+4898}\). This exceeds the proposed saving since \(\exp(m/(4\cdot10^{13}\log m))<\sqrt Z\). A height above the proposed bound would exceed \(9Z^2\) for the frozen \(Z\ge64\), so the odd-diagonal reduction applies in both cases.

### Standalone replay

The script reconstructs the excluded phase digits from the 48 assignments. Since none of the excluded digits is zero, \(K_0\) really is the minimum of this refinement.


`verify.py` replays the exact arithmetic constants and original protected CRT constraints. Both height bounds remain conditional; no new frozen witness is claimed.
