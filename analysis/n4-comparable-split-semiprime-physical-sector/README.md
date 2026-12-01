**The nondominant two-split-prime correction has a physical asymptotic.** On the native cell, I obtain a positive signed term when the two literal primes satisfy \(2p<q\le4p\), with \(uv>X^{1.26}\). The error relative to the exact CRT sum is \(O_A(X/(\log X)^A)\) for every fixed \(A\). Averaging the semiprime \(pq\) as a unit is essential here. Neither prime is large enough for the previous last-prime argument.

### Sector and physical estimate

Keep
\[
 W=695533608,\quad a=644012603,\quad s=449674,\quad t=922066,
 \qquad X/\log^C X\le Y\le X .
\]
The remainders on \(N\equiv a\bmod W\) are units modulo \(W\), both \(1\bmod4\), and coprime because \(t-s=2^3 3^{10}\).

Take \(u,b\) inert squarefree, with exponent bands
\[
 (\alpha_0,\alpha_1]=(0.340,0.341],\quad
 (\gamma_0,\gamma_1]=(0.050,0.070],\quad
 (\beta_0,\beta_1]=(0.920,0.921]
\]
for \(u,b,v\), respectively. Require the literal factorization \(v=bpq\), with \(p,q\equiv1\bmod4\) prime and \(2p<q\le4p\). It is unique, and \(p,q>b\) for sufficiently large \(X\). Thus \(p,q\) are exactly the two split primes of \(v\) in this Buchstab sector, and the coefficient is \(\mu_-(u)\mu_-(b)\).

Let \(N(u,v)\) count the actual points \(X<N\le X+Y\) in the cell with \(u\mid N-s,\ v\mid N-t\). With the exact tests \((uv,W)=1\) and \((u,v)=1\), the estimate is
\[
 \boxed{\displaystyle
 \sum_{\mathrm{sector}}\mu_-(u)\mu_-(b)
 \left(N(u,bpq)-\frac{Y}{Wubpq}\right)
 \ll_A X(\log X)^{-A}.}
\]
Here \(pq>X^{0.850}\) and each prime is between \(X^{0.425}\) and \(X^{0.4355}\) up to constant factors. The level \(u\le X^{0.341}\) is below the square root of the **product**, while it exceeds the square root of either prime.

### Why the semiprime distribution applies

Write \(W=8W_o\) with \(W_o\) odd. Fix \(b\) and the literal cofactor \(r=(N-t)/(bpq)\). On a \(v\)-block clipped to \((V_0,V_1]\), the two physical endpoints impose
\[
 pq\in(V_0/b,V_1/b]\cap
       ((X-t)/(br),(X+Y-t)/(br)] .
\]
The odd congruences give one reduced class for \(pq\bmod W_o u\) when \((br,Wu)=1\). For each pair \(i,j\in\{1,5\}\) of split residue classes modulo \(8\), retain the exact compatibility test \(brij\equiv a-t\bmod8\). This separates the parity restriction before applying distribution on odd moduli.

Here is the distribution argument for the clipped product. On prime dyadic scales \(P,Q\) with \(PQ=Z\), let the odd modulus limit be \(D\). In this application \(D\ll X^{0.341}\), \(\min(P,Q)>D\), and \(D<Z^{1/2}X^{-\epsilon}\) for a fixed \(\epsilon>0\). For rectangular prime sums in the selected classes modulo \(8\), expand in characters modulo each odd modulus. Since \(p,q>D\), passing to the primitive inducing character loses no prime terms. The total weight of moduli divisible by a conductor \(d\) is \(\ll (\log X)^{O(1)}/d\). On \(d\asymp R\), the character large sieve and Cauchy–Schwarz therefore bound the large-conductor contribution, up to logarithms, by
\[
 \frac{\sqrt{PQ}}R\sqrt{(P+R^2)(Q+R^2)}
 \ll Z\left(R^{-1}+P^{-1/2}+Q^{-1/2}+R/\sqrt Z\right).
\]
For \(d\le(\log X)^B\), Siegel–Walfisz modulo \(8d\) controls the nonprincipal odd characters, including powers \(p^{i\xi},q^{i\zeta}\) of polylogarithmic frequency by partial summation. The odd conductor condition is important here. It excludes the character modulo \(4\) that would have a main term on the split-prime sequences. [Bombieri, *On the large sieve*](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-large-sieve/4AE92826645F6F3393D30AF0D2767346)

For the sharp product and ratio cuts, smooth the bounding lines in \((\log(p/P),\log(q/Q))\) at width \((\log X)^{-B'}\) and separate by Fourier inversion. The Fourier cost is polylogarithmic. A strip around any bounding line contains \(O((\log X)^{-B'}Z+\min(P,Q))\) integer pairs, by fixing one variable. Applying the same smooth estimate to a nonnegative majorant for each strip controls its progression counts as well. Taking the internal savings large proves an error \(O_A(Z/(\log X)^A)\) summed over moduli, uniformly for both clipped endpoints.

For \(b\asymp B,\ v\asymp V\), there are \(O(BX/V)\) choices of \(b,r\), and \(Z\asymp V/B\). Summing the distribution errors and the dyadic tiles gives the stated \(O_A(X/(\log X)^A)\) error. In the main term, interchange the \(r\)-sum with the literal \(p,q\)-sum. For each prime pair the \(r\)-window is \(((X-t)/(bpq),(X+Y-t)/(bpq)]\). Its required unit class modulo \(W_o u\) and single class modulo \(8\) have density \(\varphi(W_o u)/(Wu)\), with endpoint error \(O(\tau(W_o u))\). This cancels the prime-product factor \(1/\varphi(W_o u)\) and leaves exactly \(Y/(Wubpq)\). The total error from these \(r\)-endpoints is \(VX^{o(1)}\) per dyadic block.

### Positive signed asymptotic

Let \(L=\log X\), \(D_\alpha=\alpha_0^{-1/2}-\alpha_1^{-1/2}\), and \(K(y)=(\beta_0-y)^{-1}-(\beta_1-y)^{-1}\). With the preceding signed harmonic, unit, and coprimality constants \(c_-,A_W,P_W\), the physical signed sum is asymptotic to
\[
 \boxed{\displaystyle
 \frac{Y}{WL^2}\,c_-^2A_W^2P_W\,
      \frac{D_\alpha\log2}{4}
      \int_{\gamma_0}^{\gamma_1}\frac{K(y)}{y^{3/2}}\,dy .}
\]
The constant is strictly positive. To see the additional \(1/L\) from comparable primes, use \(T=\log(pq)\), \(R=\log(q/p)\). Their split-prime harmonic measure becomes \(dT\,dR/[2(T^2-R^2)]\). The fixed ratio interval has width \(\log 2\) in \(R\), giving \((\log 2)K(y)/(2L)\) for \(y=\log b/L\). Applying signed harmonic partial summation in \(u,b\) gives the other \(1/L\). Keeping the smooth kernel in \(y\) during partial summation preserves the signed error. Exact inversion of \((u,b)=1\) gives \(P_W\). [Granville–Koukoulopoulos, *Beyond the LSD method*](https://link.springer.com/article/10.1007/s11139-018-0119-3)

A wider, still nondominant variant uses \(X^{0.005}<q/p\le X^{0.010}\) with the same three exponent bands. Both primes still exceed the modulus limit, and their product still has the required half-level margin. The identical physical estimate applies. Now \(R/L\in(0.005,0.010]\), so the signed main term has order \(Y/(W L)\). Its positive constant is obtained by replacing \((\log2)K(y)/L\) above with
\[
 \int_{\beta_0-y}^{\beta_1-y}\int_{0.005}^{0.010}
 \frac{d\rho\,d\tau}{\tau^2-\rho^2}.
\]
This gives a main-order physical sector while keeping the two prime exponents within \(0.010\) of one another.

### Literal fixed-ratio control

I found a point in the fixed-ratio sector at \(X=10^{21}\). The following verifies its prime factors, literal quotient, CRT reads, and both endpoint orientations.



This controls two support-preserving nondominant sectors. Contributions with other prime structures, their cancellation over the full omitted triangle, and the Boolean correlation remain open.

Run `python3 verify.py` for the verified native original factorization, actual prime tests and both physical endpoints. The large-sieve estimate uses the whole literal product of two split primes over odd moduli; splitting mod 8 before the odd-character expansion is necessary. This is not a general rank or Boolean estimate.
