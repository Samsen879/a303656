# Distinct shifts in the ordinary A303656 second moment

Let \(a(n)\) count the original witnesses \((u,v,c,d)\) with \(0\le u\le v\), \(c,d\ge0\), and \(u^2+v^2+3^c+5^d=n\). Write \(L=1+\log X\) for \(X\ge2\). An explicit family of distinct numerical shifts contributes \(\gg XL^4\) to the second moment, while the full equal-numerical-shift contribution is \(O(XL^3)\). The total second moment satisfies
\[
X L^4\ \ll\ \sum_{1\le n\le X}a(n)^2
\ \ll\ X L^4(1+\log L).
\]
All pair counts are ordered pairs of literal witnesses. The arguments below use only the original definition and elementary arithmetic. [Public OEIS definition](https://github.com/oeis/oeisdata/blob/main/seq/A303/A303656.seq)

## Exact finite separation

Let \(r(j)\) count the canonical pairs \(0\le u\le v\) with \(u^2+v^2=j\). Put \(r(j)=0\) for \(j<0\) and retain \(r(0)=1\). For a label \(\lambda=(c,d)\), let \(s_\lambda=3^c+5^d\). Write \(m_s\) for the number of labels with numerical shift \(s\). Define
\[
B(T)=\sum_{0\le j\le T}r(j),\qquad
F(T)=\sum_{0\le j\le T}r(j)^2,\qquad
C_{s,t}(X)=\sum_{n\le X}r(n-s)r(n-t).
\]
The exact four-part decomposition is
\[
\begin{aligned}
\sum_{n\le X}a(n)^2
={}&\underbrace{\sum_{s\le X}m_sB(X-s)}_{\text{identical witnesses}}\\
 &+\underbrace{\sum_{s\le X}m_s\big(F(X-s)-B(X-s)\big)}
                  _{\text{same label, different square pairs}}\\
 &+\underbrace{\sum_{s\le X}m_s(m_s-1)F(X-s)}
                  _{\text{different labels, equal numerical shifts}}\\
 &+\underbrace{\sum_{\substack{s,t\le X\\s\ne t}}m_s m_t C_{s,t}(X)}
                  _{\text{different numerical shifts}}.
\end{aligned}
\]
For a residual \(j\) they allocate \(r(j)\) identical choices and \(r(j)(r(j)-1)\) choices of different square pairs. The third case has \(m_s(m_s-1)\) choices of two different labels at the same shift. In particular \((c,d)=(3,0),(1,2)\) both give shift \(28\), and at input \(28\) their two origin witnesses produce two ordered pairs in the third part. The distinct-shift sum is symmetric and both orientations are included.

## A uniform construction for different shifts

Set \(M=\lfloor\sqrt{X/9}\rfloor\). Fix two different shifts \(s<t\le M^2/2\) with \(t-s\) divisible by \(4\), and write \(h=(t-s)/4\). Choose coprime integers \(x,z\) with
\[
1\le x,z\le M,\qquad z>M/8 .
\]
There are at least \(M^2/8\) such choices. The number of noncoprime pairs in the whole square is at most
\[
\sum_{d\ge2}\lfloor M/d\rfloor^2
 \le M^2\left(\frac14+\int_2^\infty u^{-2}\,du\right)=\frac{3M^2}{4},
\]
and the strip \(z\le M/8\) removes at most \(M^2/8\) pairs.

Take the unique \(0\le y<z\) with \(xy\equiv h\bmod z\), and put \(w=(xy-h)/z\). At \(z=1\) use \(y=0\). Since \(h\le M^2/8\) and \(z>M/8\), we have \(-M<w\le M\). The signed coordinate pairs
\[
U=(x+y,z-w),\qquad V=(x-y,z+w)
\]
satisfy
\[
\|U\|^2-\|V\|^2=4(xy-zw)=t-s.
\]
Each coordinate has absolute value at most \(2M\). Therefore the common input \(s+\|U\|^2=t+\|V\|^2\) is at most \(9M^2\le X\). Take absolute values and sort each pair to obtain the required nonnegative canonical square coordinates.

The two signed pairs recover \(x,y,z,w\) uniquely by taking half-sums and half-differences. Each canonical pair admits at most eight lifts to a signed ordered pair, so a pair of canonical square pairs has at most 64 preimages in the construction. Thus for every such \(s<t\),
\[
C_{s,t}(X)\ge M^2/512.
\]
For instance at \(s=2,t=6\), the choice \(x=z=1,y=0,w=-1\) gives the two actual witnesses \((1,2,0,0)\) and \((0,1,0,1)\) at input \(7\).

Now take the explicit label family
\[
\mathcal L_M=\{(2i,d):9^i\le M^2/4,\ 5^d\le M^2/4,\ i,d\ge0\}.
\]
Every numerical shift is \(2\bmod4\) and at most \(M^2/2\). Let \(b_3,b_5\) be the counts of the allowed powers on the two axes, and \(B_M=b_3 b_5\). A numerical shift has at most \(\min(b_3,b_5)\) labels in this family, because fixing either exponent determines the other. There are therefore at least \(B_M(B_M-\min(b_3,b_5))\) ordered label pairs with genuinely different shifts. Applying the construction to each, with reversal for the other orientation, gives the explicit contribution
\[
\frac{M^2}{512}B_M\big(B_M-\min(b_3,b_5)\big).
\]
Here different original label pairs remain distinct even when they share a pair of numerical shifts. As \(M^2\asymp X\) and \(b_3,b_5\asymp L\), this proves the lower bound \(\gg XL^4\).

## Upper bounds for fixed correlations and equal shifts

Use canonical square pairs \(U,V\) counted in a correlation. For \(U\ne V\), write the difference vector as \(U-V=g(a,b)\), with \(g>0\), \(\gcd(a,b)=1\), and \(q=\max(|a|,|b|)\ge1\). Then
\[
g(a,b)\cdot(U+V)=t-s.
\]
Each coordinate of \(U,V\) is between 0 and \(\sqrt X\). Thus \(gq\le\sqrt X\) and the sum vector lies in \([0,2\sqrt X]^2\). For a fixed primitive direction, its integral sum vectors form at most one progression with step \((-b,a)\), so the box contains at most \(1+2\sqrt X/q\le3\sqrt X/q\) of them. Together the difference and sum recover the original pairs. The shell of directions of size \(q\) has at most \(8q\) members.

If \(s\ne t\), then \(g\mid |t-s|\). For each such \(g\) summing the shell bound up to \(q\le\sqrt X/g\) gives at most \(24X/g\) pairs. In particular
\[
C_{s,t}(X)\le24X\,\sigma_{-1}(|t-s|),
\qquad \sigma_{-1}(h)=\sum_{g\mid h}1/g .
\]
At \(s=t\), the identical square pairs contribute \(O(X)\). For the rest, summing first over \(g\le\sqrt X/q\) gives \(O(X/q)\) per shell. Thus \(F(T)\ll (T+1)(1+\log(T+1))\) for \(T\ge0\), by applying the same argument at radius \(\sqrt T\) and treating \(T<1\) directly.

There are fewer equal-shift label collisions than a trivial multiplicity bound might suggest. Suppose
\[
3^{c_1}+5^{d_1}=3^{c_2}+5^{d_2},\qquad c_1<c_2,\quad d_2<d_1 .
\]
Writing \(\alpha=c_2-c_1\) and \(\beta=d_1-d_2\), take valuations in
\[
3^{c_1}(3^\alpha-1)=5^{d_2}(5^\beta-1).
\]
It gives
\[
c_1=\begin{cases}0&\beta\text{ odd},\\1+v_3(\beta/2)&\beta\text{ even},\end{cases}
\qquad
d_2=\begin{cases}0&4\nmid\alpha,\\1+v_5(\alpha/4)&4\mid\alpha.\end{cases}
\]
For the first use \(5^2-1=24\), and for the second the order of \(3\) modulo \(5\) is four and \(3^4-1=80\). The lift rule used here is \(v_p(U^k-1)=v_p(U-1)+v_p(k)\) for odd \(p\mid U-1\). For an exponent prime to \(p\), factor out \(U-1\) and reduce the geometric sum modulo \(p\). Raising to \(p\) increases the valuation by one by the binomial expansion. These two cases prove the rule.

Since \(\alpha,\beta=O(L)\), the low cross-exponents \(c_1,d_2\) are both \(O(1+\log L)\). After choosing them and \(c_2\), the equation determines \(5^{d_1}\), leaving at most one \(d_1\). Hence there are \(O(L(1+\log L)^2)\) unordered collisions, even if a shift has more than two labels. The different-label equal-shift part is \(O(XL^2(1+\log L)^2)\). The same-label contribution including identical witnesses is \(O(XL^3)\) because there are \(O(L^2)\) feasible labels. Together all equal-numerical-shift terms are \(O(XL^3)\).

## Summing the off-diagonal upper bound

For clarity an elementary estimate suffices for the divisor factor:
\[
\sup_{1\le h\le X}\sigma_{-1}(h)\ll1+\log L .
\]
The central binomial coefficient shows that \(\vartheta(2n)-\vartheta(n)\le 2n\log2\), where \(\vartheta(y)=\sum_{p\le y}\log p\). Each prime in \((n,2n]\) divides the coefficient. Summing dyadically gives \(\vartheta(y)\ll y\), so partial summation gives \(\sum_{p\le y}(\log p)/p\ll 1+\log y\). Take \(\eta=1+1/\log y\) for \(y\ge2\). The logarithm of the ratio of \(\prod_{p\le y}(1-p^{-1})^{-1}\) to \(\prod_{p\le y}(1-p^{-\eta})^{-1}\) is at most
\(2(\eta-1)\sum_{p\le y}(\log p)/p=O(1)\), by \(1-e^{-u}\le u\) and \(\log(1+u)\le u\). The second product is bounded by \(\sum_{n\ge1}n^{-\eta}\le1+\log y\), using a positive geometric expansion and the integral bound. For \(y=\max(2,\log X)\), the prime divisors of \(h\) above \(y\) number at most \(\log X/\log y\). Their factors \((1-p^{-1})^{-1}\) have bounded product, since its log is at most \(2\log X/(y\log y)\). The inequality \(\sigma_{-1}(h)\le\prod_{p\mid h}(1-p^{-1})^{-1}\) gives the estimate.

Summing \(C_{s,t}\) over at most \(O(L^4)\) ordered label pairs proves the stated upper bound. A direct consequence is
\[
\#\{n\le X:a(n)>0\}\gg \frac{X}{1+\log L}.
\]
Indeed, the small-shift family above and all square pairs \(0\le u\le v\le M\) give \(\sum_{n\le X}a(n)\gg XL^2\) by direct counting. Cauchy–Schwarz then gives the displayed support bound. This is a lower bound for the number of represented inputs. It supplies neither a positive limiting proportion nor almost-everywhere or pointwise positivity.

## Exact replay

The standalone verifier enumerates every literal witness at small cutoffs and compares the four-part formula with a direct ordered-pair count. It verifies the full construction for three \(M\) values, checking nonnegative sorted coordinates, the original \(c,d\) labels, and the collision bound of 64 for each pair. It also checks the valuation identities on actual equal-shift collisions up to \(10^{20}\), by enumerating only the feasible exponent labels there.

    python3 -B verify.py
    python3 -B verify.py | diff -u ROOT_REPLAY.txt -
    sha256sum -c SHA256SUMS
