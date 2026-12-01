# Obtain a growing denominator exclusion for frozen H91 anchors

**The anchored exclusion now grows with the frozen Pell exponent.** For every \(n=E+St\), \(t\ge0\), a genuine anchored square with reduced slope denominator \(b\) must satisfy
\[
\boxed{2^{78}b^4(\log n)^3>n.}
\]
In particular, the proof excludes **every \(b\le10^{49}\)** throughout the frozen orbit, and it excludes **every \(b\le n^{43/200}\)** at its own height. The fixed cutoff was previously \(10^{24}\). The improvement uses an unconditional regulator bound and does not enumerate slopes or heights.

### Effective denominator bound

Use \(\lambda=(19+6\sqrt{10})^{10}\), \(w=\lambda^n\), and \(T=w+w^{-1}\). For a reduced anchor \(0<a<2b\), the coefficients are
\[
 A=17600b^2+2ab,\qquad B=a(2b-a),\qquad C=356ab,\qquad H^2=A+B+C.
\]
A square in the original anchored equation requires an integer norm root \(\nu\) with
\[
 \nu^2=PT^2+JT+Q,\qquad
 P=AB,\quad J=C(A+B),\quad Q=(A-B)^2+C^2.
\]
Write \(P=c^2D\) with \(D\) squarefree, \(X=2PT+J\), \(N=J^2-4PQ\), and \(\alpha=X+2c|\nu|\sqrt D\). Then \(X^2-4P\nu^2=N\) and
\[
 \alpha-4Pw=4P/w+2J-N/\alpha.
\]
Here \(N=(A-B)^2(C^2-4P)\ne0\). Indeed \(A>B\), and the rational equation \(C^2-4P=0\) would make \(24640^2+70400\) a square. The coefficient bounds \(P<2^{15}b^4,\ J<2^{26}b^4,\ Q<2^{31}b^4\) give \(|N|<2^{52}b^8\). Since \(\alpha\ge2Pw\),
\[
 |\alpha-4Pw|<2^{53}b^8.
\]

To prove the boxed condition, suppose \(2^{78}b^4(\log n)^3\le n\), which implies \(b\le n^{1/4}\). The exceptional squareclasses have direct exclusions. For \(D=1\), the two integer factors of \(N\) give \(\alpha\le|N|\), inconsistent with \(\alpha\ge2Pw\). For \(D=10\), \(\delta=\alpha-4Pw\) is a nonzero algebraic integer. Its nonvanishing follows from the trace difference \(2J>0\). The conjugate satisfies \(|\bar\delta|\le (|N|/(2P)+4P)/w<2^{53}b^8/w\). Thus \(|\operatorname{Norm}(\delta)|<2^{106}b^{16}/w<1\), impossible. Both estimates use \(w>2^{50n}\) and \(n\ge E>10^{229}\).

For \(D\ne1,10\), let \(\Delta\) be the field discriminant and \(R\) the regulator of \(\mathbb Q(\sqrt D)\). The real quadratic class number formula gives \(2hR=\sqrt{\Delta}\,L(1,\chi_\Delta)\). Summing through one period gives \(L(1,\chi_\Delta)\le\log\Delta+2\): the initial harmonic sum is at most \(1+\log\Delta\), and partial summation bounds the remaining tail by \(1\) using the zero period sum. [Real quadratic class number formula, equation (1)](https://link.springer.com/article/10.1007/s00605-026-02202-5)

A positive fundamental unit has a power of exponent at most three congruent to \(1\bmod 2\mathcal O_D\), since \((\mathcal O_D/2\mathcal O_D)^\times\) has at most three elements. Squaring if needed gives a norm-one unit \(\epsilon>1\) in \(\mathbb Z[\sqrt D]\), because \(2\mathcal O_D\subseteq\mathbb Z[\sqrt D]\). Thus, with \(L=1+\log b\),
\[
 \log\epsilon\le6R
 \le6\sqrt D\,(\log(4D)+2)
 <2^{15}b^2 L.
\]
The last inequality uses \(D\le P<2^{15}b^4\) and \(6\cdot2^8\cdot19<2^{15}\).

Reduce \(\alpha=\beta\epsilon^k\) with \(1\le\beta<\epsilon\), and take
\[
 \Lambda=\frac{\beta}{4P}\epsilon^k\lambda^{-n}-1.
\]
This is nonzero: \(\alpha\) lies in \(\mathbb Q(\sqrt D)\), while \(4P\lambda^n\) is irrational in the distinct quadratic field \(\mathbb Q(\sqrt{10})\). Also \(0\le k<100n\), using \(\log\epsilon>1\), \(\log\lambda<40\), and the bound on \(\alpha-4Pw\).

In the real degree-four compositum, valid modified heights for the three factors \(\lambda,\epsilon,\beta/(4P)\) are \(100,2^{16}b^2L,2^{17}b^2L\). In particular \(|\bar\beta|=|N|/\beta\le|N|\), so
\[
 4h(\beta/(4P))
 \le2\log\epsilon+2\log|N|+4\log(4P)
 < 2^{17}b^2L.
\]
The ordinary absolute logs fit the same bounds. The real product-form estimate of Matveev consequently gives
\[
 \log|\Lambda|>-2^{84}b^4 L^2(1+\log(100n)).
\]
The coefficient uses \(2\cdot30^6\cdot3^5\cdot16\cdot3\cdot100\cdot2^{33}<2^{84}\). [Bugeaud, Mignotte and Siksek, Theorem 9.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=21)

For \(x=\log n\), we have \(L\le x/3\) and \(1+\log(100n)\le2x\). Hence \(\log|\Lambda|>-2^{82}b^4x^3\ge-16n\) under the proposed denominator bound. But the exact approximation gives
\[
 \log|\Lambda|<53+8\log b-25n<-24n.
\]
This proves the contradiction.

At \(n=E\), the exact integer comparisons in the replay establish the cutoffs \(10^{49}\) and \(E^{43/200}\), using \(\log E<690\). The ratios \((\log n)^3/n\) and \((\log n)^3/n^{7/50}\) decrease for \(n\ge E\), so the comparisons hold throughout the orbit.


### Reproduction

Run `python3 -I -B replay.py`. This is a scoped result. Refines #1985 using a real quadratic regulator bound and Matveev; exact controls include an anchor beyond 10^24. The candidate necessary condition implies exclusion for b <= 10^49 or b <= n^(43/200) on the frozen orbit. Root exact constants replayed; independent analytic audit pending. No unanchored exclusion and no tenth positive.
