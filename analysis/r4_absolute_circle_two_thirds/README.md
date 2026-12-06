# A 2/3 barrier for uniform absolute circle completion

**Uniform absolute-value Fourier completion cannot cross the \(2/3\) threshold even with exact circle coefficients.** Above it, some residue class compatible with both native anchors makes the absolute error larger than the main term for **every** translated nonnegative weight of the allowed width. This is an obstruction to the proof procedure. Signed cancellation and the distribution of particular prescribed profiles remain open.

### Exact obstruction

Let \(m=4m_o\), with every prime factor of \(m_o\) inert, and put \(\omega=\omega(m_o)\). Let \(\Delta\) be the difference of two anchor shifts, with \(12\mid\Delta\). This holds for the difference of the rank-1 and rank-21,281 anchors of the 25,056-cell fixture after dividing out \(133^2\).

For every \(R\ge1\) with \(m\ge96R\), there is an \(A\bmod m\) with \(A\equiv1\bmod4\) and \(\gcd(A(A-\Delta),m_o)=1\) such that the following holds. For every nonzero nonnegative integer-grid weight \(f\) supported in a translate of a square of side \(R\), let \(\mathcal M\) be the zero-frequency term in its circle count and \(\mathcal E\) the sum of the **absolute values of the exact** nonzero Fourier terms. Then
\[
\frac{\mathcal E}{\mathcal M}
\ \ge\
\frac{(3/20)^\omega}{96^2}\frac{m^{3/2}}{R^2}.
\]
The same \(A\) works for every weight and translation. Consequently, for \(m=H^{\theta+o(1)}\), \(R\le H^{1/2+o(1)}\), and \(\theta>2/3\), the ratio diverges for some admissible \(A\). The lower bound does not settle the endpoint, which depends on lower-order factors.

**Proof.** Write \(C_q(h,k;A)\) for the complete Fourier coefficient of \(x^2+y^2=A\bmod q\). At an inert prime power, primitive frequencies reduce by completing the square to a Kloosterman sum \(K(a,b;p^e)\) with \(b\) a unit. At prime level its full fourth moment is
\[
\sum_{a\bmod p}|K(a,b;p)|^4=2p^3-3p^2-3p\qquad(b\ne0).
\]
Indeed, averaging over both parameters counts pairs with the same sum and reciprocal sum. At sum zero the contribution is \((p-1)^2\). At a nonzero sum, the reciprocal sum determines the product, giving \(2p-5\) ordered matches per sum. Subtracting the \(b=0\) contribution gives the formula.

Among unit \(a\), the second moment is at least \(5p/6\) and the fourth moment is at most \(2p^2\). At \(p\ge7\), deleting one unit residue leaves second moment at least \(p/2\): the deleted second-moment summand is at most \((2p^3-3p^2-3p)^{1/2}\) by the fourth moment, and \(p(p-1)-1-(2p^3-3p^2-3p)^{1/2}\ge (p-2)p/2\). The retained fourth moment is at most \(3p^2\). Hölder then gives mean absolute value at least \(\sqrt p/5\). At \(p^e\) with \(e\ge2\), orthogonality gives unit second moment \(p^e\), and elementary stationary phase gives the bound \(2p^{e/2}\). Deleting one class modulo \(p\ge7\) leaves a normalized second moment at least \(p^e(p-5)/(p-2)\ge 2p^e/5\) by the stated pointwise bound; applying the same bound once more gives mean absolute value at least \(p^{e/2}/5\). There is no deletion at 3 because of the condition on \(\Delta\). Common frequency factors reduce by smooth lifting and preserve the lower bound \(p^{e/2}/5\).

CRT now gives mean \(|C_m|\ge4\sqrt m\,5^{-\omega}\) over the allowed \(A\), for frequencies divisible by 4 in both coordinates. There are at least \(\lfloor m/(48R)\rfloor^2\) such nonzero frequencies in the square \(0\le h,k\le m/(12R)\). At every one, \(|\widehat f(h,k)|\ge\widehat f(0,0)/2\) by phase coherence. Choose \(A\) maximizing the sum over this fixed frequency square. Dividing by the main term and using \(\#C_m=2m\prod_{p\mid m_o}(1+1/p)\le2m(4/3)^\omega\) gives the stated bound. The obstruction uses no prime-modulus Weil estimate.

## Standalone native control

Run `python3 verify.py` without optimization. The script checks the energy identity at five actual inert primes and exhibits two equal-size boxes in the height interval of [the full 25,056-label fixture](https://github.com/Samsen879/a303656/pull/137), one empty for the circle congruence and one with an exact square witness. They impose the same frozen 325,728-entry valuation profile. For `m=M/133**2`, the anchor difference after division is divisible by 12 but not by 7, so the local deletion at 7 is needed. The box replay is a finite control, not a numerical verification of the asymptotic lower bound.
