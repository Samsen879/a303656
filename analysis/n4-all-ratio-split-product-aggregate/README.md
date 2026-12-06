A mixed Type I/II switch controls **all ordered split-prime pairs \(z<p<q\)** in an exact two-split layer on the native cell. There is no ratio cutoff. On the same \(u,v\) bands, a second aggregate allows an unbounded number of smaller split primes in a screened cofactor. Its physical signed sum cancels to arbitrary log-power accuracy. The exactly-two-split part has a positive main term, so the contributions with additional split primes have the opposite main term.

### Aggregate physical estimate

Keep \(W=695533608,\ a=644012603,\ s=449674,\ t=922066\), and \(X/\log^C X\le Y\le X\). On \(N\equiv a\bmod W\), the two remainders are units modulo \(W\), are \(1\bmod4\), and are coprime since \(t-s=2^3 3^{10}\).

Use the exponent bands
\[
 (\alpha_0,\alpha_1]=(0.340,0.341],\qquad
 (\beta_0,\beta_1]=(0.920,0.921],\qquad
 (\gamma_0,\gamma_1]=(0.050,0.070]
\]
for \(u,v,b\), respectively. Take \(u\) inert squarefree and \(v=bpq\) with distinct split primes \(p<q\). The estimate below holds more generally for fixed positive-width bands with \(\beta_1<1\) and \(2\alpha_1<\beta_0-\gamma_1\).

Two exact support choices are useful:

- **All ratios, exactly two split primes.** Take \(b\) inert squarefree and require \(z<p<q\). There is no additional lower bound on \(p\) and no bound on \(q/p\).
- **Mixed cofactor.** Take \(b\) odd squarefree with no split prime \(\le z\), and require \(\max(b,z)<p<q\). Thus \(p,q\) are the two largest prime factors, and every permitted smaller split-prime pattern belongs to the sum. In the explicit bands \(3\gamma_1<\beta_0\), so the prime-pair interval is nonempty throughout the cofactor band.

In either case the factorization is unique. If \(N(u,v)\) counts the actual physical points, then for every fixed \(A>0\),
\[
 \boxed{\displaystyle
 \sum_{\substack{\text{stated support}\\(ubpq,W)=1,\ (u,bpq)=1}}
 \mu_-(u)\chi_4(b)
 \left(N(u,bpq)-\frac{Y}{Wubpq}\right)
 =O_A(X/(\log X)^A).}
\]
The discrepancy bound also permits arbitrary bounded weights in \(u,b\) on these supports. The explicit bands have \(uv>X^{1.26}\), beyond the preceding reciprocal range.

### The switch, the two endpoints, and the conductor check

Fix \(b\) and the literal cofactor \(r=(N-t)/(bpq)\). On a \(v\)-tile clipped to \((V_0,V_1]\), the exact product interval is
\[
 pq\in (V_0/b,V_1/b]\cap
       ((X-t)/(br),(X+Y-t)/(br)].
\]
Split the primes into \(i,j\in\{1,5\}\bmod8\). Keep the parity test \(brij\equiv a-t\bmod8\) and distribute \(pq\) in the single reduced class modulo \(W_o u\), where \(W=8W_o\). All prime factors of \(W_o u\) are inert. Consequently **both split primes are units at every physical modulus**, even when \(p<u\). Passing from an imprimitive character to its primitive inducing character loses no terms.

Choose \(\epsilon_0>0\) with \(2\alpha_1+\epsilon_0<\beta_0-\gamma_1\), for instance \(\epsilon_0=0.10\) in the displayed bands. For \(p\le X^{\epsilon_0}\), freeze \(p,b,r\) and use the last-prime Bombieri–Vinogradov argument at scale \(v/(bp)\), with both clipped endpoints. For \(p>X^{\epsilon_0}\), both prime lengths are positive powers of \(X\). At dyadic lengths \(P,Q\), use product-level character averaging. A conductor block \(d\asymp R\) costs, up to logarithms,
\[
 PQ\left(R^{-1}+P^{-1/2}+Q^{-1/2}+R/\sqrt{PQ}\right).
\]
This follows from the character large sieve and Cauchy–Schwarz, with the induced-character weight \(\sum_{m\le D,\,d\mid m}1/\varphi(m)\ll L^{O(1)}/d\), where \(L=\log X\). The upper modulus \(D\) is below \(\sqrt{PQ}\) by a fixed power margin. For the small conductors, every primitive nonprincipal character has **odd** conductor \(d\). Siegel–Walfisz modulo \(8d\) applies on either chosen class modulo \(8\), since the character sum over the units modulo \(d\) is zero. The character modulo \(4\) with a main term on split primes does not occur. [Bombieri, *On the large sieve*](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-large-sieve/4AE92826645F6F3393D30AF0D2767346)

For the complex separation, set \(x=\log(p/P)\), \(y=\log(q/Q)\). The two product endpoints are bounds on \(x+y\), and \(p<q\) is a bound on \(y-x\). Smooth these lines on a strip of width \(L^{-B}\), inside a fixed compact logarithmic rectangle. Fourier inversion gives separated complex powers \((p/P)^{i\xi}(q/Q)^{i\zeta}\). They preserve the large-sieve norms. The smoothed cutoff has polylogarithmic Fourier \(L^1\) norm, and derivatives of arbitrary fixed order allow truncation to polylogarithmic frequencies with arbitrary log-power error. On those frequencies, partial summation in the small-conductor argument costs only a polylogarithmic factor. Each boundary strip has \(O(L^{-B}PQ+P+Q)\) integer pairs. Applying the same distribution estimate to a nonnegative smooth strip majorant restores the sharp inequalities, including \(p=q\) and either physical endpoint. This works uniformly when the clipped product interval is very short or empty.

For \(b\asymp B,\ v\asymp V\), the Type II product scale is \(V/B\), and there are \(O(BX/V)\) choices of \(b,r\). The Type I calculation pays the extra number of frozen \(p\)'s against the correspondingly shorter last-prime length \(V/(Bp)\). Both errors sum to \(O_A(X/L^A)\). In the main term, interchange the cofactor sum with the literal prime sums. The \(r\)-window then has length \(Y/(bpq)\), with unit and modulo-\(8\) density \(\varphi(W_o u)/(Wu)\). This cancels the odd-modulus denominator and gives \(Y/(Wubpq)\). Its summed endpoint error is \(VX^{o(1)}\) per dyadic block.

### Signed aggregates

Set \(z=\exp(cL/\log L)\) with fixed \(c>0\), \(\ell=\log z/L\), and \(D_\alpha=\alpha_0^{-1/2}-\alpha_1^{-1/2}\). For the all-ratios exactly-two-split sector, the physical leading term is
\[
 \boxed{\displaystyle
 \frac{Y\log(1/\ell)}{8WL}\,
 c_-^2 A_W^2 P_W D_\alpha
 \int_{\gamma_0}^{\gamma_1}
 \frac{\log((\beta_1-y)/(\beta_0-y))}{y^{3/2}}\,dy .}
\]
It is positive. Here \(c_-\) is normalized by \(\sum_{n\le x}\mu_-(n)/n\sim c_-/\sqrt{\log x}\), \(A_W=\prod_{p\mid W,\,p\equiv3(4)}(1-1/p)^{-1}\), and \(P_W=\prod_{p\nmid W,\,p\equiv3(4)}(1-(p-1)^{-2})\).

In logarithmic prime coordinates \(T=\log(pq)/L\), \(x=\log p/L\), the ordered split-prime harmonic integral is
\[
 \frac14\int_{\beta_0-y}^{\beta_1-y}\int_{\ell}^{T/2}
          \frac{dx\,dT}{x(T-x)}
 =\frac14\int_{\beta_0-y}^{\beta_1-y}\frac1T
             \log\frac{T-\ell}{\ell}\,dT.
\]
The fixed-modulus prime number theorem gives this integral with arbitrary log-power accuracy, since both primes exceed \(z\). The remainder after extracting the displayed \(\log(1/\ell)\) term is bounded in \(C^1\) on the cofactor band. Signed harmonic partial summation in \(u,b\), with exact inversion of \((u,b)=1\), therefore gives the formula. [Granville–Koukoulopoulos, *Beyond the LSD method*](https://link.springer.com/article/10.1007/s11139-018-0119-3)

For the mixed cofactor \(p>b\), replace \(\ell\) by \(y\) in that integral. The resulting kernel is fixed, smooth, and positive. With inert \(b\), it gives a positive \(Y/(WL)\) main term by the same calculation. With all screened \(b\), the weighted signed cofactor sum is \(O_A(L^{-A})\) uniformly in the exclusions \(Wu\). This follows from the squarefree-character prefix bound \(O(\sqrt{x}\tau(Wu))\), convolution with the inverses of the removed small split-prime factors, and Rankin truncation of the smooth multipliers, as in the preceding dominant-prime aggregate. Thus the **combined contribution with at least three split primes** in this sector has the negative of the exactly-two-split leading term. It cancels that term on the physical interval, without bounding the number of smaller split primes.

### Literal control and remaining input

I checked an actual hit at \(X=10^{21}\) with
\[
 (u,b,p,q,r)=(13803919,\ 23,\ 40433,\ 22950799760689,\ 79).
\]
It gives \(v=21343302794650581751\) and \(N=1686120920777396880395\). The cell, divisibilities, and exponent bounds hold, and \(p<u,\ q<u^2\). The selected prime product is included for \((N-1,N]\) and excluded for \((N,N+1]\). This illustrates the case where the first prime is shorter than the modulus and the last prime alone lacks the half-level margin.

The first missing input for this construction is a signed physical estimate when the extracted split product has scale \(pq\le X^{2\alpha_1+o(1)}\), so that averaging over \(Wu\) is no longer below the product half-level. For arbitrary screened cofactors with \(p\le b\), the exact ordering condition \(P^+_{\rm split}(b)<p\) also couples the signed cofactor support to the prime cut. The present cancellation covers the stated Buchstab corrections. It does not determine the exact-inert physical sum throughout the omitted triangle or the full Boolean correlation.

Run `python3 verify.py` for the literal control, exact prime checks, and native odd modulus factorization. The proof retains actual CRT discrepancy and uses both short-first-prime and balanced region estimates. It concerns the prescribed correction layers, not the full exact inert-support sum.
