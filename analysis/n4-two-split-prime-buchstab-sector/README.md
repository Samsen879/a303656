**The second split-prime Buchstab term has an exact physical asymptotic on a new sector with \(uv>X^{1.26}\).** It lies beyond the previous reciprocal range. Both split primes are literal factors of the same divisor \(v=bpq\). A positive-width inert cofactor band contributes a positive signed main term of order \(Y/(W\log X)\). The cumulative cut through the same upper endpoint contributes a negative main term of that order.

### Exact sector and physical estimate

Keep the native cell
\[
 W=695533608,\qquad a=644012603,\qquad s=449674,\qquad t=922066,
 \qquad X/\log^C X\le Y\le X.
\]
Both remainders are units modulo \(W\) and are \(1\bmod4\). Their gcd is one throughout the cell because \(t-s=2^3 3^{10}\).

In the first Buchstab correction, select the least split prime \(p>z\) of a squarefree long divisor \(v\). If \(v/p\) still has a split prime, select its least one, \(q>p\). Write \(v=bpq\). In the sector \(b<p<q\), the least-prime conditions force \(b\) to be inert squarefree. Conversely, such a squarefree \(v\) has exactly those two split primes and belongs to the second correction once. Its sign is \(\chi_4(v)=\mu_-(b)\).

Take the following bands for the exponents in base \(X\).

| Factor | Exponent band |
|---|---:|
| Short inert squarefree divisor \(u\) | \((0.340,0.341]\) |
| Long divisor \(v\) | \((0.920,0.921]\) |
| Inert squarefree cofactor \(b\) | \((0.050,0.070]\) |
| First split prime \(p\) | \((0.160,0.161]\) |

Then \(q=v/(bp)>X^{0.689}\). Thus \(b<p<q\), both split primes exceed the earlier subpower cutoff, and \(2(0.341)<0.689\) gives a fixed Bombieri–Vinogradov margin. Also \(uv>X^{1.26}\), beyond the preceding \(6/5\) product ceiling.

Let \(N(u,v)\) count actual integers \(X<N\le X+Y\) in the cell with \(u\mid N-s\) and \(v\mid N-t\). In this sector, with both primes literal and all unit and coprimality tests retained, for every fixed \(A>0\),
\[
 \boxed{\displaystyle
 \sum_{\substack{u,b,p,q\ \mathrm{in\ sector}\\(ubpq,W)=1,\ (u,bpq)=1}}
 \mu_-(u)\mu_-(b)
 \left(N(u,bpq)-\frac{Y}{Wubpq}\right)
 \ll_A \frac{X}{(\log X)^A}.}
\]

Fix \(b,p\) and the actual switched cofactor \(r=(N-t)/v\). On a dyadic \(v\)-block clipped to \((V_0,V_1]\), the allowed last primes lie in the **exact** interval
\[
 (V_0/(bp),V_1/(bp)]\ \cap\
 ((X-t)/(bpr),(X+Y-t)/(bpr)].
\]
The congruences \(t+bprq\equiv a\bmod W,\ s\bmod u\) fix one reduced class for \(q\bmod Wu\) when \((bpr,Wu)=1\). It is a split class exactly when \(bpr\equiv1\bmod4\). The determinant and unit conditions exclude the incompatible cases.

On dyadic scales \(b\asymp B,\ p\asymp P,\ v\asymp V\), the last prime has scale \(V/(BP)\). The number of \(b,p,r\) choices is \(O(BPX/V)\). For each such triple, maximal-endpoint Bombieri–Vinogradov applies to the two literal prime endpoints, with \(u\) summed over its band. Multiplying its error by the number of triples and summing the polylogarithmic number of dyadic blocks gives the displayed log-power error. [Bombieri, *On the large sieve*](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-large-sieve/4AE92826645F6F3393D30AF0D2767346)

In the prime main term, the permitted \(r\)'s are units modulo \(Wu\) in one odd class modulo \(4\). Their density is \(\varphi(Wu)/(2Wu)\), with prefix error \(O(\tau(Wu))\). The clipped prime integral has variation \(O((V/(BP))/\log X)\) in \(r\), so replacing the \(r\)-sum by its density integral costs \(VX^{o(1)}\) per dyadic block. Interchanging the integrals gives the exact real length \(Y/(bpq)\) in \(r\). The resulting term for \(u,b,p\) is
\[
 \frac{Y}{2Wubp}\int_{V_0/(bp)}^{V_1/(bp)}\frac{dq}{q\log q}.
\]
The prime number theorem in \(1\bmod4\) restores the literal harmonic sum over \(q\) with arbitrary log-power accuracy. The selected \(q\) exceeds \(u,b,p\) for large \(X\), so this restoration introduces no common-prime exception.

### Signed main term

Write \(L=\log X\), \(D_\alpha=\alpha_0^{-1/2}-\alpha_1^{-1/2}\), and let \((\lambda_0,\lambda_1]\) denote the first split-prime exponent band. Define
\[
 K_2(y)=\int_{\lambda_0}^{\lambda_1}
       \frac1x\log\frac{\beta_1-y-x}{\beta_0-y-x}\,dx .
\]
On the positive-width \(b\)-band the physical sum is asymptotic to
\[
 \boxed{\displaystyle
 \frac{Y}{WL}\,c_-^2 A_W^2 P_W\,
 \frac{D_\alpha}{8}
 \int_{\gamma_0}^{\gamma_1}\frac{K_2(y)}{y^{3/2}}\,dy .}
\]
Here \(c_-\) is normalized by \(\sum_{n\le x}\mu_-(n)/n\sim c_-/\sqrt{\log x}\), and \(A_W,P_W\) are the preceding unit and coprimality factors. The two split-prime harmonic integrations give \(K_2/4\). The signed harmonic differences in \(u,b\) are both negative, so the displayed coefficient is positive. Inverting \((u,b)=1\) gives \(P_W\), with the tail past \((\log X)^6\) bounded by \(O((\log X)^{-4})\) using the squared common-divisor denominator. [Granville–Koukoulopoulos, *Beyond the LSD method*, Theorem 1](https://link.springer.com/article/10.1007/s11139-018-0119-3)

The same physical estimate applies to \(1\le b\le X^\gamma\) with \(\gamma=0.070\). Signed partial summation gives instead
\[
 -\frac{Y}{WL}\,c_-^2 A_W^2 P_W\frac{D_\alpha}{4}
 \left(\frac{K_2(\gamma)}{\sqrt\gamma}
       -\int_0^\gamma\frac{K_2'(y)}{\sqrt y}\,dy\right).
\]
The parentheses are positive since \(3\gamma+\lambda_1<\beta_0\). Indeed \(K_2'(y)\le K_2(\gamma)/(\beta_0-\gamma-\lambda_1)\) on this interval. Thus the smaller cofactors contribute enough negative signed mass to reverse the sign of the cumulative cut.

### Literal replay

I found an actual point in the positive-width band. This verifier uses integer exponent comparisons, recursive Lucas certificates for the large primes, and both physical endpoint orientations.



The new asymptotic applies to this exact two-split-prime correction. It leaves the other least-prime sectors and their aggregate cancellation open, including the full omitted triangle and the Boolean pair correlation.

Run `python3 verify.py` for recursive prime certificates, exact literal divisor bands, congruences, and both half-open endpoint controls. This is the exact-two-prime sector, not the full omitted triangle; compare #2169.
