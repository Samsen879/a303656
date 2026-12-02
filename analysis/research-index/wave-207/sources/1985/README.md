# Effective H91 frozen-height exclusion for bounded anchored denominators

**All frozen heights are excluded for every anchored slope with reduced denominator \(b\le10^{24}\).** This includes \(172/181\), whose previous certificate stopped at \(t=10^{100}\), and \(380/233\), another anchor that passes both original component tests at 79. The new proof gives an explicit cutoff in the Pell exponent \(n\), and the first frozen exponent already exceeds it. It requires neither a finite-height scan nor enumeration of norm representatives.

### Effective cutoff

Write \(\lambda=(19+6\sqrt{10})^{10}\), \(w=\lambda^n\), and \(T=w+w^{-1}\). For a primitive anchored triple \(0<a<2b\), \(b>0\), set
\[
 A=17600b^2+2ab,\qquad B=a(2b-a),\qquad C=356ab,\qquad H^2=A+B+C.
\]
A square in the anchored equation requires an integer \(\nu\) with
\[
 \nu^2=PT^2+JT+Q,\qquad
 P=AB,\quad J=C(A+B),\quad Q=(A-B)^2+C^2.
\]
Define \(X=2PT+J\), write \(P=c^2D\) with \(D\) squarefree, and put
\[
 N=J^2-4PQ,\qquad \alpha=X+2c|\nu|\sqrt D.
\]
Then \(X^2-4P\nu^2=N\), and
\[
 N=(A-B)^2(C^2-4P)\ne0.
\]
Here \(A>B\), and \(C^2-4P=8ab(a^2+24640ab-17600b^2)\) cannot vanish at rational \(a/b\) because \(24640^2+70400\) lies strictly between consecutive squares.

For \(b\le10^{24}\), the uniform bounds are
\[
 P<10^{101},\qquad J<10^{104},\qquad |N|<10^{208}.
\]
They follow from \(P<2^{15}b^4,\ J<2^{26}b^4,\ Q<2^{31}b^4\). Since \(\alpha\ge X\ge2Pw\), the exact identity
\[
 \alpha-4Pw=4P/w+2J-N/\alpha
\]
gives \(|\alpha-4Pw|<10^{209}\).

The two exceptional squareclasses have elementary exclusions:

- If \(D=1\), the integer factors \(\alpha\) and \(X-2c|\nu|\) have product \(N\), so \(\alpha\le |N|\), impossible at the asserted height.
- If \(D=10\), the algebraic integer \(\delta=\alpha-4Pw\) is nonzero. Equality would give \(\operatorname{Tr}(\alpha)=4PT\), whereas \(\operatorname{Tr}(\alpha)=4PT+2J\). Its conjugate satisfies \(|\bar\delta|=|N/\alpha-4P/w|<10^{209}/w\). Thus \(|\operatorname{Norm}(\delta)|<10^{418}/w<1\), impossible for a nonzero algebraic integer at the asserted height.

For \(D\ne1,10\), take an integral norm-one Pell unit \(\epsilon>1\) in \(\mathbb Q(\sqrt D)\), and write \(\alpha=\beta\epsilon^k\) with \(1\le\beta<\epsilon\). The ordinary continued fraction of \(\sqrt D\) has period at most \(2D\): each reduced complete quotient is specified by integers \(0<p<\sqrt D\) and \(0<q<2\sqrt D\). At most two periods give a norm-one unit, with partial quotients at most \(2\sqrt D\). Bounding its convergent by the product of the partial quotients plus one gives
\[
 1<\log\epsilon<(4D+2)\log(2\sqrt D+2)+\log2<10^{105}.
\]
Both embeddings of \(\beta\) are controlled, since \(|\bar\beta|=|N|/\beta\le|N|\).

Use the product form
\[
 \Lambda=\frac{\beta}{4P}\epsilon^k\lambda^{-n}-1.
\]
It is nonzero because \(\alpha\in\mathbb Q(\sqrt D)\), while \(4P\lambda^n\) is irrational in the distinct quadratic field \(\mathbb Q(\sqrt{10})\). This field separation supplies the required nonvanishing without a separate independence assumption on the three logarithms.

In the real degree-four compositum, valid modified heights for \(\lambda,\epsilon,\beta/(4P)\) are \(100,10^{106},10^{106}\). In particular,
\[
 4h(\beta/(4P))
 \le 2\log\epsilon+2\log |N|+4\log(4P)<10^{106}.
\]
The ordinary absolute logs fit the same bounds. Also \(0\le k<100n\), since \(\log\epsilon>1\), \(\log\lambda<40\), and \(\alpha<4Pw+10^{209}\) at the asserted height. The real product-form bound of Matveev, as stated in Theorem 9.4, now gives
\[
 \log|\Lambda|>-2\cdot10^{227}\bigl(1+\log(100n)\bigr).
\]
The coefficient follows by bounding \(1.4<2,\ 3^{4.5}<3^5,\ 1+\log4<3\) in that theorem. [Bugeaud, Mignotte and Siksek, Theorem 9.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=21)

On the other hand, \(\lambda>2^{50}\) and the exact error bound give
\[
 \log|\Lambda|<627-25n.
\]
These estimates contradict each other for every \(n\ge10^{229}\). At the endpoint, \(1+\log(100n)<694\) suffices, and the ratio \((1+\log(100n))/n\) decreases thereafter. The frozen \(E>10^{229}\), so this excludes the **entire** frozen orbit for the stated denominator range.


### Replay

Run `python3 -I -B replay.py` for exact constant checks and the two passing mod-79 anchors. The general claim uses the real product-form Matveev bound cited above. It excludes the frozen orbit for b ≤ 10^24; it does not give a tenth witness or address unanchored targets. Compare #1975 and #1981.
