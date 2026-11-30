**An exact Pell reduction excludes an infinite family of residual norms at every pole depth in the original ordinary-height chart.** The family consists of odd \(B\) for which both \(B-1\) and \(5B-1\) are squares. The exclusion uses the actual native height window and leaves all six marks and the exact quotient as requirements. No native inverse or giant power needs to be expanded.

The reduction also gives a general test for any proposed \(B\). Its only possible directions come from the fundamental negative Pell solutions for \(D=B\) and \(D=5B\), with at most one direction per depth parity.

### A power-of-five denominator forces the fundamental solution

**Lemma.** Let \(D\) be an odd positive nonsquare integer. If
\[
x^2-D\,5^{2t}=-1,\qquad x>0,\quad t\ge0,
\]
then \(x+5^t\sqrt D\) is the fundamental positive unit of norm \(-1\) in \(\mathbb Z[\sqrt D]\).

To prove it, let \(\varepsilon=a+b\sqrt D>1\) be the smallest positive unit of norm \(-1\). There is no unit of norm \(+1\) strictly between \(1\) and \(\varepsilon\), since dividing \(\varepsilon\) by such a unit would give a smaller unit of norm \(-1\). Reduction by powers of \(\varepsilon\) therefore shows that every positive norm-\(-1\) solution is \(\varepsilon^j\) for odd \(j\). Also \(a\) is positive and even by the norm equation modulo \(4\).

The \(\sqrt D\)-coefficient of \(\varepsilon^j\) is \(bU_j\), where
\[
U_j=\sum_{i\ge0}\binom{j}{2i+1}a^{j-2i-1}(Db^2)^i.
\]
If that coefficient is a power of \(5\), then \(U_j\) is a power of \(5\). For \(j>1\), \(U_j>j\).

- If \(5\mid Db\), the first summand has valuation \(v_5(j)\), and every later summand has strictly larger valuation by \(5^i>2i+1\). Hence \(U_j=5^{v_5(j)}\le j\), a contradiction.
- If \(5\nmid Db\) and \(a\equiv0\bmod5\), the odd-index \(U_j\) is a unit modulo \(5\).
- In the other case \(a^2\equiv1,\ Db^2\equiv2\bmod5\). The ratio \(\varepsilon/\bar\varepsilon\) has order three modulo \(5\): its trace is \(-1\) and its norm is \(1\). Thus \(5\mid U_j\) requires \(3\mid j\). Then \(U_3=4a^2+1\) divides \(U_j\), so \(4a^2+1\) must be a power of \(5\). An even exponent is impossible by factoring a difference of squares. For an odd exponent, the already proved \(5\mid D\) case with \(D=5\) forces \(2a=2\), since \(2+\sqrt5\) is fundamental. That contradicts \(a\) even.

Thus \(j=1\).

For the actual pole equation \(1+s^2=5^mB\), apply the lemma to \(D=B\) for even \(m\) and \(D=5B\) for odd \(m\). If the relevant fundamental \(\sqrt D\)-coefficient is absent or is not a power of \(5\), that parity is excluded. If it is \(5^t\), the sole direction is the fundamental rational coefficient and the sole depth is \(2t\) or \(2t+1\). A square \(D\) gives no positive direction by a difference of squares. This test concerns the direction and depth. A surviving pair still needs the actual \(D(k,s)/p\), cancellation, marks, and height.

### Effective exclusion of the doubly near-square family

Suppose \(B=a^2+1\) and \(5B=c^2+1\), with \(B>1\) odd. Both negative Pell equations have fundamental coefficient \(1\), witnessed by \(a+\sqrt B\) and \(c+\sqrt{5B}\). The lemma excludes all positive even depths and leaves only \(m=1,\ |s|=c\) at odd depth.

Here \(a,c\) are even, and \(c^2-5a^2=4\). Thus, writing \(\eta=9+4\sqrt5\),
\[
c=\eta^j+\eta^{-j}\qquad(j\ge1).
\]
This follows by dividing the equation by four and using the positive norm-\(+1\) powers of \(2+\sqrt5\).

The native ordinary-height strip requires \(0.35\lambda<|s|<0.51\lambda\). With
\[
J=2054759297846869940908,
\]
the rational replay certifies
\[
2\eta^J<0.35\lambda<0.51\lambda<\eta^{J+1}.
\]
For \(j\le J\), \(c<2\eta^J\). For \(j\ge J+1\), \(c>\eta^{J+1}\). Therefore the entire family is excluded at ordinary height across all six cofactors. The family includes infinitely many norms coprime to \(5\): if \(\eta^j=a_j+b_j\sqrt5\), then \(B=1+4b_j^2\) is coprime to \(5\) whenever \(j\not\equiv\pm1\bmod5\).

### Standalone replay

The logarithms are enclosed by rational series bounds. The smaller control \(B=20737,\ s=322\) verifies that the depth-one norm equation genuinely occurs in this family, outside the native height strip.


Run `python -I -S check.py`. Fundamental unit here is in Z[sqrt(D)], not an assertion about the full ring of integers. For odd nonsquare D with a solution, b is odd and a is even by the mod-4 equation. The exact native log interval excludes this infinite family only; other residual norms remain open.
