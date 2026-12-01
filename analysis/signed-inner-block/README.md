I obtain a power-saving bound for **signed physical intersection errors** in an unweighted inner divisor block, even when the product of the two divisors exceeds \(X\). I also obtain a sharp obstruction to extending the bound to arbitrary common \(0/1\) inner weights. The obstruction survives averaging over the growing native label band.

### Signed intersection estimate

Let \(I=(X,X+Y]\), with \(X/\log^C X\le Y\le X\). Let \(s,t\) be distinct shifts \(3^c+5^d\) in a retained native band, with each power at most \(X^{b_1}\) for fixed \(b_1<1/2\). Take a fixed physical cell \(n\equiv a\bmod M\) on which both remainders are units modulo \(M\) and are \(1\bmod4\).

One can also impose \(d_0^2\mid n-s\) and \(e_0^2\mid n-t\) for fixed \(d_0,e_0\le(\log X)^A\). Feasibility requires \((d_0e_0,M)=1\) and \(\gcd(d_0,e_0)^2\mid t-s\). In a feasible cell write the combined congruence as \(n\equiv a_*\bmod W\), where \(W=M\operatorname{lcm}(d_0,e_0)^2\).

Fix \(0<\epsilon<1/12\), a prime \(X^{1/2+\epsilon}\le q\le X^{2/3-\epsilon}\), and \(D\asymp q\). For \(D<u\le2D\) with \((u,Wq)=1\), let \(N(u,q)\) count the actual integers in the combined cell satisfying \(u\mid(n-s)/d_0^2\) and \(q\mid(n-t)/e_0^2\). Then, uniformly in the feasible labels and roots,
\[
\boxed{\displaystyle
\left|\sum_{\substack{D<u\le2D\\(u,Wq)=1}}
\left(N(u,q)-\frac{Y}{Wuq}\right)\right|
\ll \left(X^{1/2}q^{-1/4}+Wq^{1/2}\right)\log^2(2q).}
\]
For \(W\) bounded by a fixed power of \(\log X\), the error relative to the summed main term is \(O(X^{-\epsilon/2})\). Every product \(uq\) here is \(\gg X^{1+2\epsilon}\). The relative estimate can be summed with nonnegative outer weights on the labels, roots, and \(q\), including inert \(q\).

**Proof.** Coprimality with \(W\) reduces the two divisibilities to \(u\mid n-s\) and \(q\mid n-t\). Write \(n-s=uj\). On each reduced class of \(u\bmod W\), the residue \(j_0=(a_*-s)u^{-1}\bmod W\) is constant. Writing \(j=j_0+Wk\) leaves
\[
 k\equiv W^{-1}\big((t-s)u^{-1}-j_0\big)\pmod q,\qquad
 \frac{X-s}{Wu}-\frac{j_0}{W}<k\le
 \frac{X+Y-s}{Wu}-\frac{j_0}{W}.
\]
Here \(t-s\) is a unit modulo \(q\) for all sufficiently large \(X\), by the native shift bound.

For a fixed real interval in \(k\), the discrepancy on one progression of \(u\bmod W\) is \(O(\sqrt q\log^2(2q))\). Complete \(q\)-blocks in \(k\) contribute exactly. After splitting the remaining \(k\)-intervals and the \(u\)-progression into residue intervals, Fourier completion gives a factor \(O(\log q)\) from each interval. The zero \(k\)-frequency gives the main term. Each nonzero \(k\)-frequency has a nonzero inverse coefficient and is bounded by \(2\sqrt q\) by the prime-modulus Kloosterman bound. Replacing integer interval length by real length contributes \(O(1)\) per rectangle. [Weil, *On Some Exponential Sums*](https://doi.org/10.1073/pnas.34.5.204)

Partition the \(u\)-interval into \(J\) pieces of length \(O(D/J)\), and bound the moving \(k\)-interval above and below by its endpoint rectangles on each piece. Each endpoint moves by \(O(X/(WDJ))\). The total change in the rectangle main terms is \(O(X/(WqJ))\). Completion over the pieces and reduced \(W\)-classes costs \(O(WJ\sqrt q\log^2(2q))\). Take
\[
J=\max\!\left(1,\left\lceil\frac{\sqrt X}{Wq^{3/4}}\right\rceil\right).
\]
The summed main term is \(\gg Y/(W^2q)\), already by retaining one reduced \(W\)-class. Comparing the two error terms with this lower bound gives the stated relative saving.

### A sharp limit on common inner weights

Use \(d_0=e_0=1\) and one fixed \(q\) in the range above. Let \(S\) be the actual retained numerical shifts, with \(|S|\asymp\log^2 X\). For example, on the five-row \(179\bmod216\) address in the replay below, one can freeze \(c,d\) to \(10,8\bmod\varphi(M)\) and retain both powers in \([X^{b_0},X^{b_1}]\) for fixed \(0<b_0<b_1<1/2\). This freezes the shift modulo \(M\), using \(c\ge3\) on its \(3\)-part. The shifts are distinct for large \(X\). Indeed, if both exponents change in a collision, the \(3\)-valuation of the difference of the \(3\)-powers is \(\gg\log X\), whereas that of the difference of the \(5\)-powers is at most \(1+v_3(d-d')=O(\log\log X)\).

Write
\[
T(u)=\sum_{s\ne t\in S} N_{s,t}(u,q),\qquad
L(u)=|S|(|S|-1)\frac{Y}{Muq},\qquad
\mathcal L=\sum_u L(u).
\]
The signed theorem gives \(\sum_u T(u)=(1+o(1))\mathcal L\). Yet \(\max_u L(u)=O(\log^4 X\,X^{-2\epsilon})=o(1)\). Since \(T(u)\) is an integer, at most \(\sum_u T(u)\) moduli have \(T(u)>0\). Consequently the single weight \(w(u)=\mathbf 1_{T(u)>0}\), used unchanged across all ordered label pairs, gives
\[
\sum_u w(u)(T(u)-L(u))=(1+o(1))\mathcal L,\qquad
\sum_u |T(u)-L(u)|=(2+o(1))\mathcal L.
\]
The complementary weight gives signed error \(-(1+o(1))\mathcal L\). Thus an \(o(\mathcal L)\) bound uniform over all bounded common inner weights is impossible. This uses the physical counts on one interval, including their sparsity after summing over the labels.

The remaining near-root input is cancellation for **the specific divisor coefficients of the pair problem**, including their support and the two modulus variables. The rectangle argument handles complete unweighted inner blocks. The sharpness example uses a weight depending on the full label panel and interval. It leaves the signed estimate for the arithmetic coefficients, and hence the true Boolean pair bound, open.

### Exact replay

This finite check uses the original five-row physical address and three actual \(3/5\) labels. It checks the inverse formula against direct enumeration of the same integers, including the signed-weight identity. The three labels are a finite comparison within the address, outside the growing \(\varphi(M)\)-stride example above.

Run `python3 verify.py` from this evidence directory.
