# CORE-X32: A fixed-progression barrier for a positive surviving fraction

[#3859](https://github.com/Samsen879/a303656/pull/3859) gives uniform survival for panels with enough order digits. [#3862](https://github.com/Samsen879/a303656/pull/3862) gives positive-fraction survival for almost all targets when their common modulus grows with the low-prime cutoff. A fixed progression cannot guarantee a positive fraction through the growing range.

**Theorem.** Fix a modulus \(M\), a class \(a\bmod M\), and \(\delta>0\). Write \(H(n)\) for the number of legal exponent pairs \(c,d\ge0\) with \(3^c+5^d\le n\). Let \(S(n)\) count those pairs whose residual has no odd valuation at any prime \(p\equiv3\bmod4\) up to \((\log n)^\delta\). Treat a zero residual as a survivor. Then \(S(n)/H(n)\to0\) in relative density on the fixed progression: for every \(\epsilon>0\), the proportion of its targets in \([X,2X)\) whose ratio is at least \(\epsilon\) tends to zero as \(X\to\infty\). This remains true for distinct shift values and if both counts are restricted to residuals locally admissible at 2 and 3.

## Finite bound on actual targets

Let \(T\) count progression targets in \([X,2X)\), and put
\[
z=\lfloor(\log X)^{\min(\delta,1/2)}\rfloor,\quad
\mathcal P=\{p:3<p\le z,\ p\equiv3\bmod4,\ p\nmid M\},\quad
D=\prod_{p\in\mathcal P}p^2.
\]
For a fixed shift \(s\), exactly \(p-1\) residue classes modulo \(p^2\) have \(n-s\) divisible by \(p\) but not by \(p^2\). When \(n-s>0\) they are exact odd-valuation witnesses; \(n=s\) is not rejected. Since \(D\) is coprime to \(M\), each block of \(D\) successive progression terms visits every class modulo \(D\). CRT gives surviving proportion \(B(z)=\prod_{p\in\mathcal P}(1-1/p+1/p^2)\) for this particular test in a complete block, plus at most \(D\) terms in the incomplete block. If \(H_X=O((\log X)^2)\) counts exponent pairs with \(3^c+5^d<2X\), then
\[
\frac{1}{T}\sum_{\substack{X\le n<2X\\n\equiv a\bmod M}} S(n)
\le H_X\bigl(B(z)+D/T\bigr).
\]
Here counting even nonphysical survivors for any one shift is only an upper bound. The same upper bound holds for distinct surviving shifts or for survivors in a subset selected after seeing \(n\).

We have \(T\ge X/M-1\) and \(D\le z^{2z}=X^{o(1)}\). Also \(B(z)\to0\), since the reciprocals of primes \(3\bmod4\) diverge. For example, Euler products at \(t>1\) give \(\log\zeta(t)-\log L(t,\chi_4)=2\sum_{p\equiv3\bmod4}p^{-t}+O(1)\) with bounded error as \(t\downarrow1\). The alternating series keeps \(L(t,\chi_4)\) between \(1-3^{-t}\) and 1, whereas \(\zeta(t)\ge1/(t-1)\).

## Uniform denominator on the legal menu

Choose the parity of \(d_0\) so \(5^{d_0}\not\equiv n\bmod3\); \(c_0=1\) or 2 then ensures the residual is a unit at 3. For the chosen parity, \(d_0\in\{0,\ldots,7\}\) gives all four lifts to modulo 32 of \(5^{d_0}\bmod8\). The two choices of \(c_0\) change the residual by 6 modulo 8, hence at least one residual class lies in \(\{0,1,2,4,5\}\bmod8\). Pick the lift to \(8,1,2,4,5\bmod32\), respectively. This makes the odd part of the residual \(1\bmod4\) and fixes its dyadic valuation at most three; it is a local two-square norm at 2. As in #3859, the odd part is either a 2-adic square or becomes one upon subtraction of 4, and \(2(x^2+y^2)=(x+y)^2+(x-y)^2\).

Use \(c,d\) in these classes modulo 8 and in \([h,2h]\) with \(h=\lfloor\log X/(4\log5)\rfloor\). Their shifts are at most \(2\sqrt X<X\) for large \(X\); the tests persist because \(3^8\equiv5^8\equiv1\bmod32\) and the parity of \(d\) remains fixed. There are \(\gg(\log X)^2\) such pairs uniformly in \(n\). They give distinct shifts: a collision with \(c<c'\) implies \(d>d'\) and \(c=v_3(5^{d-d'}-1)\). The exponent difference must then be even; factoring geometric sums gives \(v_3(5^{d-d'}-1)=1+v_3(d-d')\le1+\log_3 h<h\) for large \(X\), a contradiction.

Thus even the restricted distinct-shift denominator is \(\gg(\log X)^2\). Divide the finite bound by this denominator and apply Markov's inequality to bound the exceptional proportion by \(O((B(z)+D/T)/\epsilon)\). In particular, an actual target with surviving fraction \(O(B(z)+D/T)\) lies in every sufficiently large \([X,2X)\) on the progression.

This does **not** prove that any target has zero survivors; an absolute positive bound, a useful vanishing lower fraction, or a positive fraction on a much smaller target-dependent submenu remain open. It does not contradict #3862, whose growing target modulus removes the primes contributing the divergent sum in this proof. A303656 remains unresolved.
