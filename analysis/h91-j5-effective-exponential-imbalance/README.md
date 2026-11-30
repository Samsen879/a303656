# Effective exponential imbalance lower bound on the literal frozen j=5 branch

**The \(j=5\) imbalance has an effective lower bound on every frozen index.** Write \(m=R+Mk\) as in #213. For any nonnegative integers \(x,d\) satisfying the \(j=5\) Gram equation
\[
x^2+d^2=92Z^2+58,
\]
one has
\[
\boxed{\log d>\frac{m}{10^{14}\log m}} .
\]
In particular, on the #1430 class \(k\equiv18\pmod{75\,688\,829}\), this gives \(\log d>5\cdot10^{101}\) from the first index onward. The proof uses an explicit three-logarithm bound in the two fixed quadratic fields. It requires no search over \(d\). [Frozen progression #213](https://github.com/Samsen879/a303656/pull/213) · [Joint trace veto #1430](https://github.com/Samsen879/a303656/pull/1430) · [Previous minus-38 bound #1433](https://github.com/Samsen879/a303656/pull/1433)

### Effective comparison

Let
\[
\beta=39480499+2496966\sqrt{250},\quad
Y+\sqrt{250}Z=\beta^{2m},\quad
\alpha=x+2\sqrt{23}\,Z,\quad
\eta=24+5\sqrt{23},\quad c=\sqrt{46/125}.
\]
Since \(4\mid Z\), the Gram equation mod 8 forces \(x,d\) odd. Put \(D=58-d^2\ne0\). The norm of \(\alpha\) in \(\mathbb Q(\sqrt{23})\) is \(D\), and \(\eta\) is an integral norm-one unit. Choose \(n\ge0\) so that \(\rho=\alpha\eta^{-n}\) lies in \([\sqrt{|D|},\eta\sqrt{|D|})\). This is possible since \(\alpha^2\ge |D|\). The conjugate of \(\rho\) has absolute value at most \(\sqrt{|D|}\). In particular, its absolute logarithmic height satisfies
\[
h(\rho)\le \log\eta+\tfrac12\log|D|.
\]
This reduction uses a single explicit unit. It does not require a fundamental unit or a classification of the norm-\(D\) elements.

The quantity
\[
\Lambda=(\rho/c)\eta^n\beta^{-2m}-1
\]
is nonzero. Equality would give \(\alpha=c\beta^{2m}\). The automorphism of \(\mathbb Q(\sqrt{10},\sqrt{23})\) that flips \(\sqrt{10}\) and fixes \(\sqrt{23}\) would then give \(\alpha=-c\beta^{-2m}\), contradicting positivity. On the other hand, subtracting the conjugate terms gives
\[
|\Lambda|<\frac{|D|+1}{Z^2}\le\frac{60d^2}{Z^2}.
\]

For the real-field form of Matveev’s bound, use degree \(4\), three logarithms, exponent bound \(16m\), and modified heights \(8,38,36+4\log d\) for \(\eta,\beta,\rho/c\), respectively. Indeed \(3<\log\eta<4\), \(18<\log\beta<19\), and \(\alpha<20Z\) gives \(n<16m\). The polynomial \(125c^2-46=0\) gives \(4h(c)=2\log125<10\), and \(|D|\le59d^2\). The real-field coefficient, before multiplying by the modified heights, is less than \(5.5\cdot10^{12}\). Thus
\[
2\log Z
<
1.7\cdot10^{15}(1+\log(16m))(36+4\log d)+2\log d+\log60 .
\]
Here the form of the theorem used is the bound on the **multiplicative** expression \(\Lambda\). [Bugeaud, Mignotte and Siksek, Theorem 9.4 in the arXiv version](https://arxiv.org/pdf/math/0403046#page=16)

Now \(m\ge R>10^{100}\), so \(1+\log(16m)<1.02\log m\). If \(\log d\le m/(10^{14}\log m)\), the right side is less than \(70m\), using \(\log m\le\sqrt m\) for the term independent of \(d\). But the Pell expression gives \(\log Z>36m-5\). This proves the contradiction. On the #1430 class, \(m\ge R+18M\), and the replay verifies the claimed uniform numerical bound using integer comparisons.

### Conditional height consequence

Put \(E(m)=\exp(m/(10^{14}\log m))\) and \(B_5=10Z^2+11-\lceil\sqrt{92Z^2+58}\rceil\). If \(t+25\) has an integer two-square witness on the #1430 class, its least primitive square-direction height satisfies
\[
\boxed{H\le B_5-\left\lfloor E(m)/2\right\rfloor}.
\]
In the high-height regime of #1433, \(j=5\) gives \(10Z^2+11-H\ge x+d\) and \(x+d-\sqrt{x^2+d^2}\ge d/2\). The new imbalance bound then gives the displayed saving. The \(j\ge6\) branch already saves more than \(10Z/11-3\) from \(B_5\), while \(E(m)<\sqrt Z\). The low-height regime lies below the displayed bound directly. This effective saving is asymptotically weaker than the previous ineffective power saving. The existence of a \(t+25\) witness remains open.

I reran the original nine-positive/47-negative verifier and the joint first-four veto, including the exact \(e=73\) residue. Neither the exponent class nor the target changed.

### Exact constant replay


Exact integer and rational constants are separately replayed. This result is conditional for the height of a witness and does not decide whether one exists.
