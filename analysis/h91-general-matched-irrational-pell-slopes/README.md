**The matched \(\sqrt{10}\) slopes have an exact conic criterion, and their residual irrational term cannot vanish at a normalized offset.** This gives disjoint exclusion intervals of width \(\asymp Z^{1/5}\) at each fixed eligible slope, including a new protected example at \(h=149,\ r/Z=10/149\).

### Classification

Keep \(D=2hr^2\equiv2\pmod{40}\), with \(h\) squarefree and all odd primes of \(hr\) congruent to \(1\bmod4\). In particular \(5,11\nmid hr\). For the reduced positive slope \(r/Z=a/d\), the leading square root of
\[
F=44h^2r^4+400hZ^2r^2+72hr^2-16
\]
lies in \(\mathbb Q(\sqrt{10})\) precisely in either of these cases:
\[
d=hb,\qquad
\begin{cases}
11a^2+100hb^2=w^2 & \text{rational branch},\\
11a^2+100hb^2=10q^2 & \text{irrational branch}.
\end{cases}
\]
Indeed its squareclass is that of \(h(100d^2+11ha^2)\). A prime dividing \(h\) but missing from \(d\) would have valuation one and is coprime to \(10\). Thus \(h\mid d\), after which dividing by \(h^2\) gives the two tests.

In the irrational branch, reduction modulo \(5,25,8\) gives \(a=10u,\ q=10v\), and the criterion becomes
\[
hb^2=10v^2-11u^2,\qquad \gcd(10u,hb)=1.
\]
Modulo \(4\) forces \(u\) odd and \(v\) even. Every prime \(p\mid h\) also satisfies \((110/p)=1\), by the conic equation and reducedness. These prime conditions are necessary. The displayed conic equation with reducedness is the exact test.

### Effective exclusion and separation

Put \(j=hbr-aZ\) and assume \(Y^2-250Z^2=1\) with \(Y,Z>0\). Expanding the square root through its constant term gives
\[
S=\sqrt{10}(A Z^2+BjZ+Cj^2+D_0),
\]
where
\[
 A=\frac{2aq}{hb^2},\quad B=\frac{2}{hb^2}\left(q+\frac{11a^2}{10q}\right),
 \quad C=\frac{11a}{5hb^2q}+\frac{11a}{q^3},
 \quad D_0=\frac{9a}{5q}.
\]
The exact Pell replacement \(Y-5\sqrt{10}Z=1/(Y+5\sqrt{10}Z)\) replaces \(S\) by
\[
S_*=\frac{(AZ+Bj)Y}{5}+\sqrt{10}\,V,\qquad V=Cj^2+D_0-A/500.
\]
The constant correction \(-A/500\) is essential. Substitution of \(a=10u,\ q=10v\) shows that \(V=0\) would require
\[
(30v^2-11u^2)j^2=20v^2(9u^2-8v^2).
\]
The coefficient on the left is odd and the right side is even. But \(j\) is odd because \(h,b,r\) are odd and \(a\) is even. Thus \(V\ne0\) on the whole normalized family.

For an exact height test, take \(J=500hb^2q^3\). Both \(JV\) and \(J(AZ+Bj)Y/5\) are integers. Factoring the nonzero quadratic norm of the difference from an integer gives
\[
\operatorname{dist}(S_*,\mathbb Z)\ \ge\
\frac{1}{J(2\sqrt{10}|JV|+1)}.
\]
On a fixed compact range \(0<L\le a/b\le U\), set \(x=|j|/b\). Here \(q/b\) is bounded above and below, \(J=O(b^5)\), and \(|V|=O(1+x^2)\). The approximation error is \(O((1+x)^3/Z)\) with computable constants. For clarity, writing \(w=\sqrt{10}q\), \(f=2/(hb^2)\), \(N=hb^2(550j^2/w^3+9/w)\), and \(\delta=100hb^2/w\), the exact error before the Pell replacement is
\[
F-S^2=2f^2N\delta j(aZ+j)-f^2a^2N^2-16.
\]
Bounding this identity and using \(S\gg Z^2\), then applying the exact Pell identity to \(S-S_*\), gives the indicated error whenever \(x\le \min(1,L/2)Z\). Comparing with the norm bound gives a sufficient height condition
\[
Z>K_{h,L,U}\,b^{10}(1+|j|/b)^5
\]
for a computable constant. For fixed \(b\) it gives the \(Z^{1/5}\) width. For varying \(b\), it gives \(b\le (Z/K_{h,L,U})^{1/10}\) and radius at most \(K_{h,L,U}^{-1/5} Z^{1/5}/(hb^2)\) in \(r\). Two centers are separated by at least \(Z/(hb_1b_2)\), so these certified strips are disjoint for sufficiently large \(Z\).

### Independent protected control at \(h=149\)

Take \(a=10,b=1,q=40\), so \(149=10\cdot4^2-11\). In this case the irrational part of \(S_*\) is exactly \(\sqrt{10}(5159j^2+418880)/953600\). The quadratic norm gives distance at least \(1/[3\cdot10^{12}(1+|j|)^2]\), and the exact error formulas give \(|\sqrt F-S_*|<3(1+|j|)^3/Z\) for \(|j|\le Z\). Thus \(Z\ge10^{13}(1+|j|)^5\) suffices.

On the frozen suborbit \(k=K+745Tn\), \(n\ge0\), the offset \(j=15933\) gives an integer \(r\equiv7\bmod10\). The required \(F/100\) has residues \(1,1,9,125\) modulo \(8,5,11,149\), all unit squares at the indicated places. The real exclusion applies throughout this suborbit. Gaussian support of that specific \(r\) was not separately verified. I reran the nine positive and 47 negative controls, and the suborbit inherits \(e73\) from \(K+Tn\). [Frozen orbit verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f885d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py) · [Nine-positive and 47-negative verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py)

Run beside the pinned orbit `verify.py`:

See `check.py`.

This is an exclusion for the stated multiplier intervals. It gives neither a new positive family nor a tenth protected witness.

Root independently ran the literal protected suborbit replay. The height threshold is an exclusion criterion, not an estimate of the number of remaining witnesses.
