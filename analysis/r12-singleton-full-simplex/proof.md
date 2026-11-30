**The selected singleton-versus-rest routes extend to the full fixed positive exponent simplex.** For a singleton against at least two primes, the original weighted remainder is \(O(X^{1-\delta})\) for every fixed \(\delta<\epsilon/24\), where all primes are at least \(X^\epsilon\). The two estimates meet when the singleton scale is \(X^{\epsilon/3}\) times the opposed product scale. Both give a relative phase saving of \(X^{-\epsilon/12+o(1)}\) there.

### Scope

Fix \(a\ge2\), \(Z=X^\theta\) with \(1/2<\theta<1\), and a band \(c_1X<m\le c_2X\) with fixed positive endpoints. Let
\[
A=\prod_{i=1}^a p_i,\qquad p_1<\cdots<p_a,\qquad m=pA.
\]
All \(a+1\) primes are distinct, \(7\bmod12\), above the fixed sieve floor, at least \(X^\epsilon\), and coprime to \(Jh\). Here \(s,t\le2X\) are distinct native labels, \(s\equiv t\bmod16\), \(h=(t-s)/4\), \(432\mid J\), and the selected fibre satisfies \(B\equiv4\bmod216,\ B-s\equiv4\bmod16\).

On any actual interval \(I=(l,r]\subseteq(X,2X]\), let \(C_B\) count \(A\mid n-s,\ p\mid n-t,\ n\equiv B\bmod J\), and let \(N_B\) count all targets in that fibre. Then, uniformly in the labels, fibre and both endpoints,
\[
\sum W_h(m)\left(C_B-\frac{N_B}{m}\right)=O(X^{1-\delta})
\qquad (0<\delta<\epsilon/24).
\]
Here \(W_h(m)=\sum_{[d,e]=m}\lambda_d\lambda_e\) uses the original hard cutoff. The result also holds with \(W_h=1\) and with the labels exchanged. There is no growing cofactor in this theorem. [Balanced predecessor #599](https://github.com/Samsen879/a303656/pull/599/files)

### The two estimates

Work in dyadic boxes and write \(P\) for the singleton scale. Write \(L,H\) for the scales of \(x=p_1\) and \(Y=p_2\cdots p_a\), respectively.

**If \(P\le LH X^{\epsilon/3}\), vary \(x,Y\) with the singleton fixed.** The modulus is the singleton prime \(p\). An ordered companion tuple has a unique integer address \(Y\), so any bounded coefficient on the tuple transfers to that address. With both axes shorter than \(p\), the inverse-energy argument gives the relative fourth-power bound
\[
X^{o(1)}
\left(\frac{p}{HL^2}+\frac{\sqrt p}{H\sqrt L}+\frac1H\right).
\]
Cauchy and Parseval give this bound from the inverse-difference energy \(O(X^{o(1)}(L^2+L^{7/2}/\sqrt p+L^4/p))\). The nonzero differences use Lemma 5.1 and the zero difference contributes \(O(L^2)\). The first two terms in the display are \(O(X^{-2\epsilon/3})\) and \(O(X^{-\epsilon/3})\). If an axis reaches a constant multiple of \(p\), aggregate the coefficients by residue before using Parseval. The squared norms are \(O(L(1+L/p))\) and \(O(H(1+H/p))\), which give at least the same saving. Thus this branch gives the required \(X^{-\epsilon/12+o(1)}\) relative bound, including when the multi-prime product is slightly smaller. [Inverse-energy predecessor #625](https://github.com/Samsen879/a303656/pull/625/files) · [Kerr–Shparlinski–Wu–Xi, Lemma 5.1](https://arxiv.org/pdf/2204.05038#page=19)

**If \(P>LH X^{\epsilon/3}\), vary the singleton with \(Q=A\) fixed.** A nonzero frequency \(j\bmod Q\) reduces to \(d=Q/\gcd(j,Q)>1\), with unit inverse coefficient modulo \(d\). In particular,
\[
d\ge X^\epsilon,\qquad P/d\gg X^{\epsilon/3}.
\]
Here is the squarefree Vaughan–Weil estimate for any of these \(d\), including \(d=Q\). Completion on an interval of length \(T\), also in a fixed progression coprime to \(d\), costs
\[
X^{o(1)}(T/d+1)\sqrt{d\gcd(u,d)}
\]
for inverse coefficient \(u\), with any linear coefficient. CRT and the prime-modulus Weil bound give \(2\sqrt{\ell}\) at factors \(\ell\nmid u\) and the trivial \(\ell\) at the others.

Use Vaughan's identity with parameter \(\lfloor P^{1/8}\rfloor\). The Type I short factor is at most \(P^{1/4}\), so completion and summation give relative bound \(X^{o(1)}(d^{-1/2}+P^{-3/4}\sqrt d)\). In Type II, let \(U\gg\sqrt P\) be the longer axis and \(V\gg P^{1/8}\) the shorter. After Cauchy on \(U\), the full congruence diagonal has \(O(V+V^2/d)\) pairs. For every other pair the CRT loss is \(\sqrt{\gcd(v_1-v_2,d)}\), and
\[
\sum_{v_1\not\equiv v_2\bmod d}\sqrt{\gcd(v_1-v_2,d)}
\ll V^2\sum_{e\mid d}e^{-1/2}\ll_a V^2.
\]
For each divisor \(e\), a nonzero multiple of \(e\) occurs as the difference in \(O(V^2/e)\) pairs, with zero pairs for \(e\) larger than the interval length. This includes partial diagonals sharing several prime factors. The surviving long-axis intervals after Cauchy are intersections of intervals, so completion gives the relative bound
\[
X^{o(1)}\left(V^{-1}+d^{-1/2}+\frac{\sqrt d}{U}\right)^{1/2}.
\]
Here \(P\gg X^{2\epsilon+\epsilon/3}\) and \(\sqrt d/U\ll X^{-\epsilon/6}\). This gives the same \(X^{-\epsilon/12+o(1)}\) saving. Removing prime powers and partial summation preserve it for primes on every inner subinterval. The fixed progression is handled on the factor classes in Vaughan's identity. [Squarefree predecessor #604](https://github.com/Samsen879/a303656/pull/604/files) · [Vaughan's identity](https://doi.org/10.4064/aa-37-1-111-115) · [Weil's complete-sum bound](https://www.pnas.org/doi/10.1073/pnas.34.5.204)

### Exact windows and weights

In either branch call the varying product \(M\), the fixed modulus \(Q\), and their labels \(s_0,t_0\), exchanging the labels for the singleton-varying branch. Fix the varying residues modulo \(D=J/4\). Put
\[
v_0=[((B-s_0)/4)\bar M]_D,\qquad
k=[(((t_0-s_0)/4)\bar M-v_0)\bar D]_Q.
\]
The exact count is the difference at \(e=r,l\) of
\[
\left\lfloor\frac{(e-s_0)/(4M)-v_0}{DQ}-\frac{k}{Q}\right\rfloor.
\]
Its interval length is \(|I|/(Jm)\). Freeze both endpoints on relative \(M\)-bins of width \(\Delta=X^{-\epsilon/24}\). Each endpoint moves by \(O(\Delta)\) because \(m\asymp X\). Bound the two boundary strips by the unweighted phase estimate. The zero frequency uses the actual eligible mass, with grid error \(O(1/Q)\). There are \(O(\Delta^{-1})\) bins, so the phase and boundary errors together cost a relative \(X^{-\epsilon/24+o(1)}\).

For the weights, expand each ordered placement in \([d,e]=m\) using the exact divisor identity
\[
V_{h,E\ell}(y)=\sum_{j\ge0}(-g(\ell))^j V_{h,E}(y/\ell^j),
\qquad V_{h,E}(y)=0\quad(y<1).
\]
Each varying prime has only boundedly many relevant powers. After expanding the remaining positive divisor sums, their mass divided by \(V_h(Z)\) is at most one. In the two-axis branch, each resulting monomial cutoff, ordering constraint or bin restriction cuts \(x\) to an exact interval for each ordered companion tuple. Separate its indicator by finite Fourier expansion with \(O(\log X)\) coefficient mass, then group the tuple into \(Y\). In the single-axis branch the absolute summands of the coefficient expansion are bounded nonincreasing functions of the varying prime, permitting partial summation against the uniform subinterval estimates. Both procedures retain equality at the cutoff. Boundary strips can use the uniform bound \(|W_h|\le3^{a+1}\).

Replacing \(|I|/J\) by \(N_B\) costs \(O(1/m)\) per tuple. The inner box sizes are \(O(X/Q)\). Summing over fixed primes and dyadic scales loses logarithmic powers, yielding the asserted bound.

For the separate \(1+1\) edge case of #599, the same full-simplex conclusion holds with \(\delta<\epsilon/640\). Vary the longer prime. If \(P/Q>X^{\epsilon/80}\), the squarefree argument above gives phase saving \(\epsilon/320\). Otherwise Fouvry–Kowalski–Michel gives the bound for \(e_Q(a\bar p+bp)\) with \(Q\) prime and \(a\ne0\). Its rank-one sheaf has a wild simple pole at zero and bounded conductor, so it is outside the exceptional class. Split the fixed-progression condition into \(O(1+P/Q)\) modulus periods and Fourier-expand on each period using the original prime endpoints. The \(Q^{-1/64}\) bound then loses at most \(X^{\epsilon/80+o(1)}\), again leaving phase saving \(\epsilon/320\). The same endpoint argument halves that exponent. [Fouvry–Kowalski–Michel, Theorem 1.5](https://arxiv.org/pdf/1211.6043#page=3)

### Native replay

The first irregular \(3+1\) fixture has the singleton larger but inside the inverse-energy range. The second uses the long singleton and realizes **all six proper nontrivial gcd classes** of its three-prime opposed modulus. Both have a true hit, an empty reversed route, and exactly two positive-weight placements at the first supported cutoff.
