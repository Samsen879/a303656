The complementary-divisor switch gives an asymptotic for **the entire exact inert-squarefree contribution** in the previously omitted native box
\[
(\alpha,\beta)\in(.340,.341]\times(.920,.921].
\]
It includes every number of inert prime factors, with the original Möbius sign. The same proof covers any fixed rectangle with \(\beta_0>2\alpha_1\) and \(\beta_1<1\), including \((.420,.421]\times(.920,.921]\). The essential correction is to retain \(\chi_4\) in the progression mean.

### Native physical result

Put
\[
W=695533608,\quad a=644012603,\quad
s=3^{10}+5^8,\quad t=3^{12}+5^8.
\]
Let \(f(m)=\mu(m)\) when every prime dividing \(m\) is \(3\bmod4\), and \(f(m)=0\) otherwise. For fixed \(C>0\), take \(X/(\log X)^C\le Y\le X\). Write \(U=(X^{\alpha_0},X^{\alpha_1}]\) and \(V=(X^{\beta_0},X^{\beta_1}]\), where \(0<\alpha_0<\alpha_1\), \(2\alpha_1<\beta_0<\beta_1<1\). Then for every fixed \(A>0\),
\[
\begin{aligned}
&\sum_{\substack{X<N\le X+Y\\N\equiv a\ (W)}}
\ \sum_{\substack{u\in U,\ u\mid N-s\\v\in V,\ v\mid N-t}}
 f(u)f(v)\\
&\qquad =
\frac{Y}{W}\sum_{\substack{u\in U,\ v\in V\\(uv,W)=1,\ (u,v)=1}}
 \frac{f(u)f(v)}{uv}
 +O_{A,W,U,V}\!\left(\frac{X}{(\log X)^A}\right),
\end{aligned}
\]
where the error constant depends on the four fixed exponents. The coprimality in the main term is literal. Here \(t-s=8\cdot3^{10}\), every prime dividing \(t-s\) divides \(W\), and \((a-s,W)=(a-t,W)=1\).

### Distribution input and the physical switch

Let \(\Xi=\{1,\chi_4\}\) consist of primitive characters, with a character included at modulus \(q\) only when its conductor divides \(q\). For every \(A>0\) there is a \(B\) such that \(f\) satisfies Bombieri–Vinogradov up to \(z^{1/2}/(\log z)^B\), with the main term projected onto \(\Xi\). Here are the two source checks needed to apply Granville–Shao’s published Corollary 7.1. [Granville–Shao, Corollary 7.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/FDFD27B36BF017F5F7B246E274D44622/S2050509418000142a.pdf/when_does_the_bombierivinogradov_theorem_hold_for_a_given_multiplicative_function.pdf)

1. **Their class and prime hypothesis.** The Euler factors \(1-p^{-z}\) at inert primes give \(\Lambda_f(p^j)=-\log p\) there and zero elsewhere, so \(f\) belongs to their class \(\mathcal C\). On primes \(f(p)=-1_{p\equiv3\ (4)}\). A reduced class \(b\bmod q\), intersected with \(3\bmod4\), is either empty or one reduced class modulo \(\operatorname{lcm}(4,q)\). Classical prime Bombieri–Vinogradov therefore gives the prime estimate with projection \(\Xi\). The \(\Xi\)-reference is the same prime main term up to the fixed-class prime number theorem error and the primes dividing \(q\). Take \(B\) large enough that the prime estimate holds throughout Corollary 7.1’s window \([z/(\log z)^\gamma,z]\). To enlarge the projection to the corollary’s set of all primitive conductors \(\le(\log z)^B\), apply prime Siegel–Walfisz to each extra primitive \(\psi\) and \(\psi\chi_4\). Both are nonprincipal after passing to primitive inducing characters. There are \(O((\log z)^{2B})\) such characters, and the modulus sum of \(1/\varphi(q)\) is \(O(\log z)\). Arbitrary logarithmic savings absorb both losses. [Bombieri’s large-sieve theorem](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-large-sieve/4AE92826645F6F3393D30AF0D2767346) · [Granville–Shao, §§2 and 7](https://arxiv.org/pdf/1706.05710)

2. **Removing the extra small conductors for the full coefficient.** For a primitive \(\psi\notin\Xi\), the Euler product of \(f\psi\) has the form
   \[
   L(w,\psi)^{-1/2}L(w,\psi\chi_4)^{1/2}H_\psi(w),
   \]
   where the local factor at 2 and the absolutely convergent corrections at odd primes make \(H_\psi\) uniformly bounded for \(\Re w\ge3/4\). For \(\operatorname{cond}\psi\le(\log z)^B\), the classical zero-free region and Siegel’s bound give a zero-free rectangle of width \(c/\sqrt{\log z}\) at height \(\exp(\sqrt{\log z})\) for both primitive \(L\)-functions. Their logarithms in a narrower rectangle are \(O_B(\log\log z)\), by the Dirichlet-series bound and Borel–Carathéodory applied to the zero-free logarithm. Euler removal for an induced character modulo \(q\le z\) also costs at most a power of \(\log z\). Indeed, at \(\sigma\ge1-c/\sqrt{\log z}\), the sum of \(p^{-\sigma}\) for \(p\mid q\) is \(O(\log\log z)\), by splitting at \(\log z\). Truncated Perron for the bounded coefficients, shifted across this rectangle, gives \(O_{B,K}(z/(\log z)^K)\) for each such induced character, for every \(K\). Summing with \(1/\varphi(q)\) removes the extra projection at the desired precision. This step uses no conjectural distribution estimate.

For the switch, fix an eligible \(u\), set \(Q=Wu\), and let \(c_u\bmod Q\) be defined by \(c_u\equiv a\bmod W\) and \(c_u\equiv s\bmod u\). The difference \(c_u-t\) is a unit modulo \(Q\). Write \(N=t+rv\). In a dyadic piece of \(V\) at scale \(Z\), fixed \(r\) gives the exact \(v\)-interval
\[
J_r=V_{\rm piece}\cap\big((X-t)/r,\,(X+Y-t)/r\big].
\]
This interval is independent of \(u\). The residue is \(v\equiv(c_u-t)\bar r\bmod Q\), and only \((r,Q)=1\) contributes. The maximum over reduced residues in Bombieri–Vinogradov permits this varying residue. Both endpoints of a nonempty \(J_r\) lie at scale \(Z\). Since \(Q\le W X^{\alpha_1}\) and \(Z\gg X^{\beta_0}\), the power margin \(2\alpha_1<\beta_0\) absorbs every logarithmic loss. There are \(O(X/Z)\) possible \(r\) in the piece. Summing the two endpoint estimates over these \(r\) and the dyadic pieces gives \(O_A(X/(\log X)^A)\), after choosing one extra logarithmic saving.

Since \(4\mid Q\), the projected main term for any reduced \(b\bmod Q\) is exactly
\[
\frac{2}{\varphi(Q)}
\sum_{\substack{v\in J_r\\(v,Q)=1\\v\equiv b\ (4)}} f(v).
\]
Reverse its \(r,v\) sums. For a fixed \(v\), the remaining \(r\)-condition is one class modulo \(4\), coprime to the odd part \(Q_o\) of \(Q\), in the interval \(((X-t)/v,(X+Y-t)/v]\). Its count is
\[
\frac{Y}{v}\frac{\varphi(Q_o)}{4Q_o}+O(\tau(Q_o)).
\]
The coefficient \(2/\varphi(Q)\) turns the leading term into \(Y/(vQ)\), **even though the physical modulus contains \(8\)**. The error after reversing is \(O_\epsilon(X^{\beta_1+\epsilon})\), since \(\sum_{u\le X^{\alpha_1}}\tau(Q_o)/\varphi(Q)\ll_{W,\epsilon}X^\epsilon\). This proves the physical formula with both original endpoints.

### The main term is nonzero

Set \(D_\alpha=\alpha_0^{-1/2}-\alpha_1^{-1/2}\), and define \(D_\beta\) likewise. The physical sum is asymptotic to
\[
\frac{Y}{W\log X}\,D_\alpha D_\beta\,
\frac12\prod_{p\equiv3(4)}(1-p^{-2})
\prod_{\substack{p\mid W\\p\equiv3(4)}}(1-1/p)^{-2}
\prod_{\substack{p\nmid W\\p\equiv3(4)}}\left(1-\frac1{(p-1)^2}\right).
\]
All factors are positive. To see the signed constant, write \(F(w)=\zeta(w)^{-1/2}G(w)\) for the Dirichlet series of \(f\). The Euler factors give \(G(1)^2=(\pi/2)\prod_{p\equiv3(4)}(1-p^{-2})\). Selberg–Delange with exponent \(-1/2\), followed by partial summation, gives the signed harmonic interval constant \(-G(1)D_\alpha/\sqrt{\pi\log X}\). Removing a fixed inert prime multiplies this constant by \((1-1/p)^{-1}\). [Granville–Koukoulopoulos, Theorem 1](https://link.springer.com/article/10.1007/s11139-018-0119-3)

For the coprimality inversion, write \(u=di,\ v=dj\) on the \(d\mid(u,v)\) term. Squarefreeness requires \((ij,d)=1\) and \(f(u)f(v)=f(i)f(j)\); the inversion weight is \(\mu(d)/d^2\). The normalized harmonic sums are \(O_\epsilon(d^\epsilon)\) uniformly for \(d\le X^{\alpha_0/2}\). One way to see this is to restore the removed Euler factors by convolution with integers \(k\) supported on primes dividing \(d\). For \(k\le X^{\alpha_0/4}\), the harmonic intervals still start above a fixed power of \(X\). The tail uses \(\sum_k k^{-3/4}\ll_\epsilon d^\epsilon\) on that support. For larger \(d\), the trivial harmonic estimate and \(d^{-2}\) suffice. This justifies summing the fixed-\(d\) limits and yields the last Euler product.

### Physical control

The principal-only shortcut fails already at \(q=4\). For each odd \(b\), its discrepancy is exactly \(\chi_4(b)\sum_{m\le z}|f(m)|/2\), because \(f\chi_4=|f|\). This has order \(z/\sqrt{\log z}\), so the missing term cannot fit inside the claimed logarithmic error. [Granville–Koukoulopoulos, Theorem 1](https://link.springer.com/article/10.1007/s11139-018-0119-3)

The replay below verifies a physical intersection in the stated box with **three distinct inert factors** on the long side. It also checks an inert-squarefree long divisor in the same box which is impossible with the same \(u\) because they share a prime outside the determinant. The large prime is certified by the full factorization of \(p-1\) and the Lucas criterion.



Output is `1420476748665713339219 21201145502473319659 6757753014320003 21201145525863218879`.

The result concerns the signed physical \(d=e=1\) divisor term. The switch leaves the region \(2\alpha_1\ge\beta_0\) outside this proof, and a Boolean pair asymptotic would require control of the remaining physical terms.

Run `python3 verify.py` for the original physical intersection, local residues and explicit failed nearby coprimality control. The proof uses the literal signed inert-squarefree coefficient, not the screened split-prime correction. Granville–Shao Corollary 7.1 is applied with B large enough for the whole prime window and the low-conductor projection removed exactly except for the two indicated characters. No complete Boolean or all-rectangle claim.
