**A macroscopic part of the first Buchstab term now has a physical asymptotic in an omitted region.** On the native cell, Bombieri–Vinogradov controls the sector where the long divisor has one split prime and an inert squarefree cofactor. The result retains the literal quotient and both physical endpoints. A fixed positive-width cofactor band gives a positive signed main term of order \(Y/(W\log X)\). Allowing all smaller cofactors in the same construction gives a negative main term of that order.

### Exact Buchstab sector

Keep \(W=695533608,\ a=644012603,\ s=449674,\ t=922066\), and \(X/\log^C X\le Y\le X\). Both physical remainders are \(1\bmod4\) and units modulo \(W\). They are coprime because \(t-s=2^3 3^{10}\).

For an odd squarefree \(v\), the difference between the growing split-prime screen and the full inert-support indicator selects exactly the **least split prime** \(p>z\) of \(v\). After writing \(v=bp\), the exact condition is that \(b\) is squarefree, \(p\nmid b\), and \(b\) has no split prime below \(p\). In the sector \(p>b\) this reduces to \(b\) being inert squarefree. The sign is then \(\chi_4(v)=\mu_-(b)\).

Take the exponent bands
\[
\begin{aligned}
 X^{\alpha_0}<u&\le X^{\alpha_1},&
 X^{\beta_0}<v&\le X^{\beta_1},&
 X^{\gamma_0}<b&\le X^{\gamma_1},
\end{aligned}
\]
with \(u,b\) inert squarefree and \(v=bp\), \(p\equiv1\bmod4\) prime. Sufficient strict conditions are
\[
 0<\alpha_0<\alpha_1,\quad 0<\beta_0<\beta_1<1,\quad
 0<\gamma_0<\gamma_1,\quad
 \beta_0>2\gamma_1,\quad 2\alpha_1<\beta_0-\gamma_1.
\]
The earlier subpower screen cutoff \(z\) lies below every selected \(p\) for sufficiently large \(X\).

A concrete omitted region is
\[
 (\alpha_0,\alpha_1]=(0.220,0.221],\quad
 (\beta_0,\beta_1]=(0.910,0.911],\quad
 (\gamma_0,\gamma_1]=(0.050,0.051].
\]
Here \(uv>X^{1.13}\), and \(\alpha+2\beta>2\) throughout, outside the earlier reciprocal range.

### Physical asymptotic

Let \(N(u,v)\) count the actual points \(X<N\le X+Y\), \(N\equiv a\bmod W\), with \(u\mid N-s\) and \(v\mid N-t\). On the sector above, uniformly for every fixed \(A>0\),
\[
 \sum_{\substack{u,b,p\ \mathrm{in\ sector}\\(ubp,W)=1,\ (u,bp)=1}}
 \mu_-(u)\mu_-(b)
 \left(N(u,bp)-\frac{Y}{Wubp}\right)
 =O_A\!\left(\frac{X}{(\log X)^A}\right).
\]
The subtracted term uses the **actual prime values** and the exact CRT period \(Wubp\).

To prove this, fix \(b\) and the switched cofactor \(r=(N-t)/v\). On a dyadic \(v\)-block clipped to \((V_0,V_1]\), the two physical endpoints impose the exact prime interval
\[
 p\in (V_0/b,V_1/b]\ \cap\
 \left((X-t)/(br),(X+Y-t)/(br)\right].
\]
The congruences \(N=t+brp\equiv a\bmod W,\ s\bmod u\) fix one reduced prime class modulo \(Wu\) when \((br,Wu)=1\). Incompatible triples give zero. Since \(4\mid W\), the class is split precisely when \(br\equiv1\bmod4\).

On dyadic scales \(b\asymp B,\ v\asymp V\), the prime scale is \(P\asymp V/B\), with \(O(BX/V)\) choices of \(b,r\). The strict inequality \(2\alpha_1<\beta_0-\gamma_1\) places every modulus \(Wu\) inside Bombieri–Vinogradov’s range at scale \(P\). For each fixed \(b,r\), the maximal-endpoint form applies to the two clipped endpoints. Its error \(O_A(P/\log^A X)\), summed over \(b,r\) and the dyadic blocks, stays \(O_A(X/\log^A X)\) after increasing the input log saving. [Bombieri, *On the large sieve*](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-large-sieve/4AE92826645F6F3393D30AF0D2767346)

For the prime main term, sum over \(r\) with \((r,Wu)=1,\ br\equiv1\bmod4\). This progression has density \(\varphi(Wu)/(2Wu)\), with prefix error \(O(\tau(Wu))\). The integral of \(dp/\log p\) over the clipped prime window has variation \(O(P/\log P)\) as a function of \(r\). Partial summation therefore replaces the discrete \(r\)-sum by its density integral with aggregate error \(VX^{o(1)}\) on the block. Interchanging the two integrals gives the length \(Y/(bp)\) in \(r\), leaving
\[
 \frac{Y}{2Wub}\int_{V_0/b}^{V_1/b}\frac{dp}{p\log p}.
\]
The fixed-modulus prime number theorem for \(p\equiv1\bmod4\) restores the literal harmonic sum over the primes in this interval. The selected \(p\) exceeds both \(u\) and \(b\) for large \(X\), so this step adds no unaccounted common-prime condition.

### The cofactor cut changes the sign

Set \(L=\log X\), \(D_\alpha=\alpha_0^{-1/2}-\alpha_1^{-1/2}\), and
\[
 K(y)=\log\frac{\beta_1-y}{\beta_0-y}.
\]
With the previous signed harmonic constants \(c_-,A_W,P_W\), the physical sum on the positive-width cofactor band is asymptotic to
\[
 \boxed{\displaystyle
 \frac{Y}{WL}\,c_-^2 A_W^2 P_W\,
 \frac{D_\alpha}{4}\int_{\gamma_0}^{\gamma_1}
                  \frac{K(y)}{y^{3/2}}\,dy .}
\]
The integral is strictly positive. The two signed harmonic differences are negative, and their product is positive. Exact inversion of \((u,b)=1\) gives \(P_W\). In that inversion, small common factors are handled with the signed harmonic prefix with the corresponding excluded primes. The tail beyond \((\log X)^6\) is \(O((\log X)^{-4})\) by the trivial harmonic bound and the squared divisor denominator. [Granville–Koukoulopoulos, *Beyond the LSD method*, Theorem 1](https://link.springer.com/article/10.1007/s11139-018-0119-3)

The physical estimate also works with the **cumulative** cut \(1\le b\le X^\gamma\). Its signed leading term is instead
\[
 -\frac{Y}{WL}\,c_-^2 A_W^2P_W\frac{D_\alpha}{2}
 \left(\frac{K(\gamma)}{\sqrt\gamma}
       -\int_0^\gamma \frac{K'(y)}{\sqrt y}\,dy\right).
\]
Signed partial summation of the \(b\)-prefix gives the endpoint term in parentheses. It is strictly positive when \(3\gamma<\beta_0\), since \(K'(y)\le K(\gamma)/(\beta_0-\gamma)\) on the integration interval. Thus for \(\gamma=0.051\) the cumulative sector is strictly negative to leading order, while the band \((0.050,0.051]\) is strictly positive.

### Literal control

For the cumulative sector, I checked
\[
 X=10^{15},\quad u=1999,\quad b=1,\quad r=25,\quad
 p=44739835559401,\quad N=1118495889907091.
\]
Here \(N=t+brp\), \(N\equiv a\bmod W\), \(u\mid N-s\), and both exponent bounds for \(u,v=p\) hold. The split prime has
\[
 p-1=2^3\cdot3\cdot5^2\cdot56993\cdot1308343
\]
with Lucas witness \(7\). The following checks primality and both endpoint orientations.



This settles a main-order sector of the first large-split-prime correction. It leaves the other least-prime sectors, their joint cancellation, and the exact-support Boolean correlation open.

Run `python3 verify.py` for the literal prime, congruence and physical endpoint checks. The sector is part of the difference between the growing and exact split-prime screens of #2166; it is not a result for the whole exact-support box.
