For the verified eight-prime sieve, the finite discrepancy can be bounded **without paying for the product of the truncated prime-power periods**. The bound counts the residue classes in the truncated parity expansion. It also separates an exact bias caused by uneven intercepts.

### Finite-rectangle bound

Put \(p=199,\ q=6367,\ L=42333984\). Use slices \(j=an+b\) with the unit-slope conditions from the transfer theorem: exclude \(a\equiv18\bmod47\), \(150,170\bmod199\), \(4783\bmod6367\), \(168\bmod223\), \(275\bmod331\), and \(144\bmod367\). This includes \(a=0\), so the result applies to ordinary exponent rectangles.

Let \(\widehat D_{J,N}\) be the veto fraction when \(b,n\) range over integer intervals of lengths \(J,N\). Write \(D_8\) for the verified eight-prime grid density. For any even \(K\ge2\), define
\[
\begin{aligned}
C_K&=(K-1)^3(K+1),\\
\tau_K&=47^{-K}+199^{-K}
+\max\!\left(223^{-K}+\frac1{199\cdot6367^K},\
                   331^{-K}+367^{-K}\right),\\
\lambda&=\frac{q}{(p+1)(q+1)},\\
d_L(X)&=\frac{r(L-r)}{LX},\qquad r=X\bmod L.
\end{aligned}
\]
Then
\[
\boxed{
|\widehat D_{J,N}-D_8|
\le
(C_K+4)\frac{\min(L,N)}{N}+\tau_K
+d_L(J)+d_L(N)+\lambda\min(1,L/J).
}
\]
The last term is zero when \(Lp\mid J\).

For example, \(K=2,\ J=20L,\ N=10000L\) gives discrepancy **below \(0.145\) percentage points**. This is useful as a bound on a large arithmetic rectangle. The \(n\)-interval alone is about \(4.23\times10^{11}\) exponents.

**Proof.** Fix an actual intercept \(b\) and \(n_0\bmod L\). Write \(n=n_0+Lt\). The \(11,23\) tests are constant on this chart. At each active simple gate other than \(q\), Hensel lifting makes \(v_\ell(Q)\ge i\) one class modulo \(\ell^{i-1}\). At an eligible \(q\)-gate, the root label first fixes \(t\bmod p\). The threshold \(v_q(Q)\ge i\) then gives one class modulo \(p q^{i-1}\).

Truncate each valuation at even depth \(K\). Its survival indicator is \(1-\sum_{i=1}^K(-1)^{i-1}1_{v\ge i}\). An active simple gate contributes \(K-1\) terms after cancelling its constant term. The \(q\)-gate contributes at most \(K+1\). On odd \(j+n\) there are at most three active simple gates plus \(q\). On even \(j+n\) there are at most four simple gates and \(q\) is inactive. Each product term is empty or a single residue class by generalized CRT. Its count on an interval of \(T\) consecutive \(t\)'s differs from its periodic mean times \(T\) by at most one. Thus the truncated discrepancy is at most \(C_K/T\).

Even truncation only adds survivors, and only where some valuation exceeds \(K\). The limiting mass of this tail is at most \(\tau_K\). Its finite-interval mass is at most \(\tau_K+4/T\), by counting the at most four tail classes. Subtracting the finite and limiting truncation errors therefore costs at most \(\tau_K+4/T\). Summing the chart errors over the rectangle yields the first two terms of the bound.

The total variation of an interval of length \(X\) modulo \(L\) is exactly \(d_L(X)\). This gives the two base-mass terms. On a doubly eligible base cell, let \(w\in[0,1]\) be the survival factor from the other gates and let \(k_*\bmod p\) be the unique coincident intercept digit. With conditional intercept law \(\mu\), the change in limiting survival relative to uniform intercept digits is exactly
\[
-w\lambda\bigl(\mu(k_*)-1/p\bigr).
\]
For a fixed residue \(b_0\bmod L\), the \(m\) intercepts in the interval give consecutive digits \(k\), so \(|\mu(k_*)-1/p|\le 1/m\). Weighting by \(m/J\) and summing over base intercepts proves the last term. This formula also gives a direct test for a nonuniform transverse family when its conditional masses are known.

### Near-miss and native checks

On the verified slope-one chart based at \((3,178)\), only \(p,q\) are active and the coincident intercept digit is \(26\). Taking the 198 other digits uniformly leaves the base residues intact but raises limiting survival by exactly
\[
\lambda/p=\frac{6367}{253446400}.
\]
Thus even omitting one intercept digit can bias the conditional mean.

On \(0\le t<10000\), the actual survival counts are **50** for intercept digit \(0\) and **0** for digit \(26\). The replay obtains these from four lifted residue classes. At digit \(26\), \(t=642806\) gives valuation exactly two at both primes.

The replay passed. Applying the estimate to a selected physical window would require both its base/intercept residue masses and discrepancy bounds for its finite-depth classes within each chart. The interval calculation supplies those facts for the arithmetic rectangles above.

Replay with `python3 -B verify.py`; see [#2892](https://github.com/Samsen879/a303656/pull/2892) and [#2895](https://github.com/Samsen879/a303656/pull/2895).
