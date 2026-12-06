**The dominant-largest-split-prime aggregate cancels across all smaller split-prime patterns on any fixed positive-exponent cofactor band.** On the native cell, its physical signed sum is \(O_A(Y/(W(\log X)^A))\) for every fixed \(A\). The exactly-one-split subfamily has a positive main term of order \(Y/(W\log X)\), so **all the multiple-split corrections together have the opposite main term**. This holds for a growing screen \(z\le \exp(c\log X/\log\log X)\) with any fixed \(c>0\).

The lower cofactor endpoint matters. If the same aggregate starts at \(b=1\), it has a negative main term of order \(Y/(W\sqrt{\log X\log(2z)})\). Thus the band cancellation cannot be extended through that endpoint.

### Exact aggregate and physical reduction

Keep the native cell \(W=695533608,\ a=644012603,\ s=449674,\ t=922066\), with \(X/\log^C X\le Y\le X\). Both original remainders are \(1\bmod4\) and units modulo \(W\). They are coprime, since \(t-s=2^3 3^{10}\).

Take the literal divisors \(u\mid N-s\) and \(v\mid N-t\) in exponent bands \((\alpha_0,\alpha_1]\) and \((\beta_0,\beta_1]\), respectively. The short coefficient is \(\mu_-(u)\). Require the long divisor to be \(v=bq\), where \(b\) is odd squarefree, has no split prime \(\le z\), and \(q\equiv1\bmod4\) is prime. Impose \(b\le X^\gamma\) and
\[
 \beta_1<1,\qquad \beta_0>2\gamma,\qquad
 2\alpha_1<\beta_0-\gamma .
\]
These inequalities make \(q>b\) and put it above the short modulus at the Bombieri–Vinogradov scale by a fixed power margin. Thus \(q\) is the unique largest prime of \(v\), and \(v\) is squarefree. The aggregate includes every allowed pattern of smaller split primes. In the first Buchstab correction each \(v\) still belongs to its **least** split-prime term exactly once. Selecting its largest prime is a way to estimate that same sum.

Let \(L=\log X\),
\[
 K(y)=\log\frac{\beta_1-y}{\beta_0-y},\qquad
 G_{M,z}(b)=\chi_4(b)\mu^2(b)\mathbf1_{(b,M)=1}
              \mathbf1_{\text{no split prime }\le z\text{ divides }b}.
\]
For either \(b\)-cut considered below, the physical signed sum is
\[
 \frac{Y}{2W}\!
 \sum_{\substack{X^{\alpha_0}<u\le X^{\alpha_1}\\(u,W)=1}}
 \frac{\mu_-(u)}u
 \sum_{b\ \mathrm{in\ cut}}\frac{G_{Wu,z}(b)}b
           K\!\left(\frac{\log b}{L}\right)
 +O_A(X/L^A).
 \tag{1}
\]

For this reduction, fix the literal switched cofactor \(r=(N-t)/(bq)\) and \(b\). In a \(v\)-block clipped to \((V_0,V_1]\), the prime interval is exactly
\[
 (V_0/b,V_1/b]\cap
 ((X-t)/(br),(X+Y-t)/(br)].
\]
The original congruences give one reduced class modulo \(Wu\) for \(q\), provided \((br,Wu)=1\). This class is split precisely when \(br\equiv1\bmod4\). For \(b\asymp B\), \(v\asymp V\), the prime scale is \(V/B\), and there are \(O(BX/V)\) choices of \(b,r\). Maximal-endpoint Bombieri–Vinogradov therefore gives \(O_A(X/L^A)\) after tiling. Averaging \(r\) in its required unit and parity class gives density \(\varphi(Wu)/(2Wu)\), with prefix error \(O(\tau(Wu))\). The clipped prime integral has variation \(O((V/B)/\log X)\) in \(r\), so the aggregate error of this averaging is \(VX^{o(1)}\). Interchanging the real integrals gives \(Y/(bq)\) as the exact \(r\)-length. The fixed-modulus prime number theorem converts the remaining split-prime harmonic sum to \(K/2\), to arbitrary log-power accuracy. This retains the literal CRT term \(Y/(Wubq)\) before that final conversion. [Bombieri, *On the large sieve*](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-large-sieve/4AE92826645F6F3393D30AF0D2767346)

### Cancellation on the cofactor band

For \(X^{\gamma_0}<b\le X^\gamma\), with \(\gamma_0>0\), the inner sum in (1) is \(O_A(L^{-A})\), uniformly even for \(M=Wu\).

Indeed, the unrestricted odd squarefree character has
\[
 \sum_{n\le x}\chi_4(n)\mu^2(n)\mathbf1_{(n,M)=1}
 \ll \sqrt{x}\,\tau(M).
\]
Expand \(\mu^2\) by square divisors and use bounded character sums with the unit condition imposed by inclusion–exclusion. Removing split primes \(p\le z\) from this coefficient convolves it with the inverse factors \((1+p^{-s})^{-1}\) at the removed primes. The convolution multipliers are supported on integers with primes \(\le z\), with coefficients of absolute value at most one.

For multipliers \(d\le X^{\gamma_0/2}\), the character bound and partial summation give a power saving on the cofactor interval, also with the smooth weight \(K\). For larger \(d\), put \(Z=\exp(cL/\log L)\). Rankin’s bound at any fixed \(J/\log Z\) gives
\[
 \sum_{\substack{d>X^{\gamma_0/2}\\P^+(d)\le z}}\frac1d
 \ll_J L^{O(1)-J\gamma_0/(2c)} .
\]
The exponent in the Euler-product factor is independent of \(J\). Indeed,
\(p^{J/\log Z}-1\le(e^J-1)\log p/\log Z\), and \(\sum_{p\le Z}(\log p)/p\ll\log Z\). The extra contribution to the logarithm of the Euler product is therefore \(O_J(1)\). Taking \(J\) large gives arbitrary log savings. This proves physical cancellation with squarefreeness and the growing screen retained.

For example, take
\[
 (\alpha_0,\alpha_1]=(0.340,0.341],\quad
 (\beta_0,\beta_1]=(0.920,0.921],\quad
 (\gamma_0,\gamma]=(0.050,0.070].
\]
Here \(uv>X^{1.26}\) and \(q>X^{0.850}\). Write \(D_\alpha=\alpha_0^{-1/2}-\alpha_1^{-1/2}\), with \(c_-,A_W,P_W\) the signed harmonic, unit, and coprimality constants from the preceding sector. The exactly-one-split part, where \(b\) is inert, has leading term
\[
 \frac{Y}{WL}\,c_-^2 A_W^2P_W
       \frac{D_\alpha}{4}
       \int_{\gamma_0}^{\gamma}\frac{K(y)}{y^{3/2}}\,dy>0 .
\]
Consequently the physical sum over **all** \(b\) with at least one smaller split prime has the negative of this leading term. This evaluates the combined multiple-split correction without a fixed bound on the number of its split primes. [Granville–Koukoulopoulos, *Beyond the LSD method*](https://link.springer.com/article/10.1007/s11139-018-0119-3)

### The cumulative cut has a boundary main term

For the same \(u,v\)-bands but \(1\le b\le X^\gamma\), put
\[
 C_{z,W}=\prod_{\substack{p\le z,\ p\equiv1\ (4)\\p\nmid W}}(1+1/p)^{-1},
 \qquad
 E_W=\sum_{(n,W)=1}\frac{\chi_4(n)\mu^2(n)}n>0 .
\]
The cumulative physical sum is asymptotic to
\[
 \boxed{\displaystyle
 -\frac{Y}{2W\sqrt L}\,
 c_-A_WE_WP_W D_\alpha K(0) C_{z,W}.}
\]
In particular \(C_{z,W}\asymp(\log(2z))^{-1/2}\). At \(z=\exp(cL/\log L)\) this boundary term is larger than \(Y/(WL)\) by a factor of order \(\sqrt{\log L}\).

The useful way to retain the signed constant is to write
\[
 K(y)=\int_{\beta_0}^{\beta_1}\int_0^\infty e^{-(\beta-y)t}\,dt\,d\beta .
\]
After exact inversion of \((u,b)=1\), extract the common inert squarefree factor \(k\) and first keep \(k\le L^6\). Truncate the Laplace variable at a sufficiently large multiple of \(\log L\). The discarded part is log-power small because \(\beta_0>\gamma\). Within that range, the preceding convolution bound extends the truncated cofactor series to its Euler value at \(1-t/L\), with arbitrary log-power error. For bounded \(t\), the screened split-prime factor divided by its value \(C_{z,W}\) at \(1\) tends uniformly to one. This ratio is at most one throughout the truncated interval. The unrestricted character Euler factor tends uniformly to \(E_{Wk}\) there, since \(k\le L^6\). The Laplace integral therefore gives \(K(0)E_{Wk}C_{z,W}\) to relative \(o(1)\). The \(u\)-harmonic difference supplies the negative sign. Both extracted factors contribute \((1-1/p)^{-1}\) at inert \(p\mid k\), giving \(P_W\) after summation with \(\mu(k)/k^2\). The trivial tail for \(k>L^6\) is \(O(L^{-4})\).

### Literal controls

I checked both rows below at \(X=10^{21}\), with the same short divisor \(u=13804831\). The first belongs to the multiple-split part for \(z=5\), and the second to the exactly-one-split part.

| \(b\) | \(r\) | Largest split prime \(q\) | Physical \(N=t+rbq\) | Signed weight |
|---:|---:|---:|---:|---:|
| 13 | 53 | 1617918611592243881 | 1114745923387056956075 | \(-1\) |
| 23 | 67 | 917008366169828021 | 1413109892267705902427 | \(+1\) |

Both satisfy the stated exponent bands, \(N\equiv a\bmod W\), and \(u\mid N-s\). The exact prime window for \((N-1,N]\) includes the displayed \(q\), and shifting to \((N,N+1]\) excludes that same prime.

This resolves cancellation across an aggregate with no fixed smaller-split-prime count. It also locates a nonzero boundary term when the cofactor band is extended to \(1\). Sectors without a dominant split prime in the stated Bombieri–Vinogradov range, and the full Boolean correlation, remain open.

Run `python3 verify.py` for Lucas prime certificates, original factor bounds, and exact half-open endpoint and congruence tests. The bounds concern a canonical dominant-largest-split-prime aggregate. They do not settle sectors in which no split prime dominates or the full Boolean pair.
