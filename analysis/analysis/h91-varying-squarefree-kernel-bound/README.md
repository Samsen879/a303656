# Bound every H91 frozen squarefree kernel using Pell units

**Every squarefree kernel on the frozen H91 orbit exceeds \(10^{203}\).** More precisely, with \(n=E+St\) and \(h=\operatorname{sf}(W(Z_n))\),
\[
\boxed{2^{59}h(\log n)^3>n.}
\]
This bound applies separately to each kernel, even if it occurs only once. It gives a stronger restriction on the varying-kernel ansatz \(h=m^2+1\): a frozen solution in that squarefree family would require **\(\log h>10^{105}\)**.

### A Pell-unit constraint on a varying kernel

Write \(W(Z_n)=hy^2\) and \(A=X_n^2+44\). The original equations give
\[
 A^2+1100=625W(Z_n),\qquad
 \alpha=A+25y\sqrt h,\qquad
 \operatorname{Norm}(\alpha)=-1100.
\]
Here \(W\) is odd, so \(h\ne10\). Also \(h\ne1\) on the frozen orbit, since \(A^2+1100\) lies strictly between \(A^2\) and \((A+1)^2\). For \(q=\gamma^2\), the exact trace comparison is
\[
 2\alpha-q^n=q^{-n}+178+\frac{2200}{\alpha},
 \qquad 0<2\alpha-q^n<180.
\]

Take **any** norm-one unit \(\epsilon>1\) in \(\mathbb Z[\sqrt h]\). Write \(\alpha=\beta\epsilon^k\) with \(1\le\beta<\epsilon\), and let \(L=\log\epsilon>1\). Then \(0\le k<100n\), and \(|\bar\beta|=1100/\beta\). In the real degree-four compositum \(\mathbb Q(\sqrt{10},\sqrt h)\), valid modified heights for \(q,\epsilon,2\beta\) are \(110,2L,22L\). In particular,
\[
 4\,\mathrm h(2\beta)\le2L+2\log1100+4\log2<22L,
\]
where \(\mathrm h\) is the absolute logarithmic height. The product \(2\beta\epsilon^k q^{-n}-1\) is positive by the exact trace comparison. Matveev's real bound therefore gives
\[
 \log|2\beta\epsilon^k q^{-n}-1|
 >-2^{56}L^2(1+\log(100n)).
\]
The coefficient is bounded by \(2^{56}\) using \(1.4\cdot30^6\cdot3^5\cdot16\cdot3\cdot110\cdot44\). The trace comparison gives an upper bound below \(-24n\), while \(1+\log(100n)<2\log n\). Consequently every such unit obeys
\[
\boxed{(\log\epsilon)^2\log n>2^{-53}n.}
\]
[Bugeaud, Mignotte and Siksek, Theorem 9.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=21)

To turn this into a kernel bound, let \(\Delta\) be the field discriminant and \(R_h\) the regulator. The real quadratic class number formula and the elementary period-sum bound \(L(1,\chi_\Delta)\le\log\Delta+2\) give \(R_h\le\sqrt h(\log(4h)+2)\). The period-sum bound follows by summing through one period, then bounding the remaining tail by \(1\) by partial summation. A positive fundamental unit has a power of exponent at most three congruent to \(1\bmod2\mathcal O_h\). Squaring if needed gives an integral norm-one unit with \(\log\epsilon\le6R_h\). If \(h\le n\), this implies \((\log\epsilon)^2<64h(\log n)^2\) at the frozen heights. If \(h>n\), the kernel inequality holds directly. [Real quadratic class number formula, equation (1)](https://link.springer.com/article/10.1007/s00605-026-02202-5)

### A varying-kernel construction and what it would require

If a frozen index satisfied \(W(Z_n)=(m^2+1)y^2\) with \(m^2+1\) odd and squarefree, then
\[
 ((2m-1)y)^2+((m+2)y)^2=5W(Z_n)=\operatorname{target}(Z_n)+25.
\]
This ansatz would produce actual integer coordinates. Its kernel has the explicit norm-one unit \((m+\sqrt{m^2+1})^2\), with logarithm below \(\log h+2\log3\). The unit constraint therefore forces
\[
 (\log h+2\log3)^2\log n>2^{-53}n.
\]
The integer comparison in the replay gives \(\log h>10^{105}\) throughout the frozen orbit for this family. This excludes polynomial-height parameters \(m\). It leaves larger parameters and other kernel families open.

For any two-square positive, the prime factors of \(h\) also have to lie in the classes \(1,5,9,25,37\bmod44\). The two-square condition forces \(p\equiv1\bmod4\), and the original norm equation forces \((-11/p)=1\) away from its ramified primes, with \(5\) already in the list. For example, a search restricting those primes to \(p\le10^6\) needs **at least 34 distinct kernel primes**, since \(h>10^{203}\).


### Replay

Run `python3 -I -B replay.py protected.py`. Candidate Matveev and regulator argument bounds every individual H91 frozen squarefree kernel below by >10^203 and restricts explicit m²+1 low-regulator ansatz. Exact checks and protected 9/47/e73 replayed; independent analytic audit pending, no tenth.
