# Nontrivial small moving cofactors in exact physical split routing

**The split-route power saving survives a squarefree cofactor \(c\le X^\eta\) for every fixed \(\eta<\epsilon/4\)**, where each core prime is at least \(X^\epsilon\). The cofactor can have unboundedly many prime factors, and all its root allocations can be summed. The key is to absorb the cofactor into the actual target fibre and expand the resulting phase on its unit group. This costs \(O(\sqrt c)\) in Fourier coefficient mass. Core primes that divide the label difference contribute a separate \(O(X^{1-\epsilon+o(1)})\) bound.

### Statement

Fix \(a,b\ge2\), \(432\mid J\), \(Z=X^\theta\) with \(1/2<\theta<1\), and a band \(m\asymp X\) with fixed positive endpoints. Take distinct native labels \(s,t\le2X\) with \(s\equiv t\pmod {16}\), put \(h=(t-s)/4\), and use a fibre \(B\bmod J\) with \(B\equiv4\bmod216\) and \(B-s\equiv4\bmod16\). Let \(I=(l,r]\subseteq(X,2X]\) have arbitrary real endpoints.

The core consists of \(a+b\) distinct primes \(7\bmod12\), each at least \(X^\epsilon\), with \(a\) assigned to \(n-s\) and \(b\) to \(n-t\). The extra squarefree cofactor \(c\) is supported on allowed inert sieve primes and is coprime to the core and \(J\). The **full** modulus \(m\) includes \(c\). Count common roots once. For a given \(c\), one may sum all cofactor allocations or any fixed subset of them.

Let \(C_B\) count the assigned hits in the actual fibre and let \(N_B\) be the number of targets in that fibre. With the original hard-cutoff weight \(W_h(m)=\sum_{[d,e]=m}\lambda_d\lambda_e\), or with weight \(1\), the sum of
\[
W_h(m)\left(C_B-\frac{N_B}{m}\right)
\]
over these routes and \(c\le X^\eta\) is \(O(X^{1-\delta})\) for every
\[
0<\delta<\frac{\epsilon}{16}-\frac{\eta}{4}.
\]
The bound is uniform in the label pair and the endpoints. In particular, \(\eta=\epsilon/8\) permits every \(\delta<\epsilon/32\). A prescribed subpolynomial cofactor range permits every \(\delta<\epsilon/16\). There is no ambiguity in identifying the core by size, since \(c<X^\epsilon\).

### Proof

**1. Fix the cofactor in the fibre.** For one allocation \(c=c_s c_t\), combine \(n\equiv B\bmod J\), \(n\equiv s\bmod c_s\), and \(n\equiv t\bmod c_t\) into \(n\equiv B_c\bmod F\), where \(F=Jc\). This CRT step also works when a cofactor prime has a common root.

In each dyadic box take the larger core product as the varying side, exchanging the labels if necessary. Write that product as \(xY\), where \(x\) is one prime and \(Y\) groups all its companions, and let \(Q\) be the opposed core product. Fix \(Q\). Put \(D=F/4\) and
\[
v_0=\left[\frac{B_c-s}{4}\overline{xY}\right]_D,
\qquad
k=\left[(h\overline{xY}-v_0)\bar D\right]_Q .
\]
The true count is the upper floor minus the lower floor, with the floor at endpoint \(e\) equal to
\[
\left\lfloor
\frac{e-s}{4xY DQ}-\frac{v_0}{DQ}-\frac{k}{Q}
\right\rfloor .
\]
In particular, the interval length is exactly \(|I|/(Jm)\). The ground term can be replaced by \(N_B/m\) with error \(O(1/(xYQ))\) per tuple. Equivalently, if \(N_{B_c}\) counts the refined fibre, then \(|N_{B_c}-N_B/c|\le1\) by counting one residue among the consecutive indices of the original fibre.

**2. Pay only \(\sqrt c\) for the enlarged modulus.** First consider cores coprime to \(h\). In a fixed arc, the nonzero frequency \(j\bmod Q\) gives
\[
e_Q(jh\bar D\,\bar x\bar Y)\,f_j(xY\bmod D),
\qquad f_j(w)=e_Q(-j\bar D\,v_0(w)).
\]
The character coefficients of \(f_j\) on \((\mathbb Z/D\mathbb Z)^\times\), with probability normalization, have squared sum one. Their absolute sum is at most \(\sqrt{\varphi(D)}\ll_J\sqrt c\). Each character separates exactly as \(\chi(x)\chi(Y)\).

For clarity, the core estimate used here has relative saving \(X^{-\epsilon/8+o(1)}\) for arbitrary bounded separated coefficients. If \(L,H\) are the sizes of the \(x,Y\) axes, then \(LH\gg Q\). At effective modulus \(P=Q/\gcd(j,Q)>1\), when both axes fit inside \(P\), the relative fourth-power bound is
\[
X^{o(1)}\left(\frac{P}{HL^2}+\frac{\sqrt P}{H\sqrt L}+\frac1H\right).
\]
Indeed, Cauchy and Parseval bound the fourth power by \(PH^3\) times the inverse-difference energy. In Lemma 5.1 the nonunit term is charged using
\(\sum_{z\ne0}J_P(z,L)\gcd(z,P)\ll 2^{\omega(P)}L^2\). This follows by counting distinct pairs congruent modulo each divisor of \(P\). If an axis reaches a constant multiple of \(P\), use Parseval with aggregated coefficient squared norms \(O(L(1+L/P))\) and \(O(H(1+H/P))\). Thus collisions after reduction to a proper divisor are included. Every \(P>1\) is at least \(X^\epsilon\). [Kerr–Shparlinski–Wu–Xi, Lemma 5.1](https://arxiv.org/pdf/2204.05038#page=19)

**3. Keep the Selberg cutoff and control the moving endpoints.** For squarefree \(m\), there are at most \(3^{a+b+\omega(c)}\) placements in \([d,e]=m\). The cofactor primes are fixed in each placement. Their factors in the optimal coefficient and the number of cofactor allocations cost \(X^{o(1)}\) in total, since \(A^{\omega(c)}=X^{o(1)}\) uniformly for \(c\le X^\eta\) and fixed \(A\).

For the varying primes, retain the original coefficients. The exact expansion
\[
V_{h,E p}(y)=\sum_{j\ge0}(-g(p))^j V_{h,E}(y/p^j)
\]
removes a varying exclusion in a bounded number of terms, taking \(V(y)=0\) for \(y<1\). After expanding over the remaining positive divisors, their mass divided by \(V_h(Z)\) is at most one. For each ordered companion tuple, the product band, ordering and cutoff masks restrict \(x\) to an exact interval. Its indicator separates by finite Fourier expansion with \(O(\log X)\) coefficient mass. Then unique factorization transfers the ordered companion coefficient to \(Y\). This keeps the equalities \(d=Z\) and \(e=Z\) whenever they occur.

Partition \(xY\) into relative bins of width
\[
\Delta=X^{-\epsilon/16}c^{1/4}.
\]
On a bin, the first term in each true floor endpoint moves by \(O(\Delta)\), since \(m\asymp X\). Freeze it and omit \(v_0/(DQ)\) **only in the arc endpoint**, keeping \(v_0\) in the frequency phase. Its omission moves the endpoint by less than \(1/Q\). Compare with the exact count by enclosing both endpoints with strips of width \(O(\Delta+1/Q)\). Use the same character estimate on the unweighted strip counts and \(|W_h(m)|\le 3^{a+b+\omega(c)}\).

The zero-frequency strip terms sum against the actual eligible mass in the bins. They cost \(O(LH(\Delta+1/Q))\) before the \(X^{o(1)}\) weight factors. The \(O(1/\Delta)\) bins cost
\[
LH X^{o(1)}\Delta^{-1}\sqrt c\,X^{-\epsilon/8}
\]
in nonzero frequencies, including the strips. This gives \(LH X^{o(1)}\Delta\) per inner box. Since \(LH\ll X/(cQ)\), summing over the fixed opposed primes costs only logarithmic powers. For a prescribed cofactor set \(\mathcal C\), the resulting estimate is
\[
X^{1-\epsilon/16+o(1)}\sum_{c\in\mathcal C}c^{-3/4}.
\]
The ground-rounding errors are smaller. Summing over \(c\le X^\eta\) gives the claimed exponent.

**4. Charge growing common-root primes directly.** Since \(0<|h|\le X\), at most \(1/\epsilon\) distinct primes \(\ge X^\epsilon\) divide \(h\). Fix one such prime \(p\) in the core and fix \(c\). The other core primes have product \(O(X/(pc))\), so there are \(O((X/(pc))(\log X)^{a+b-2})\) choices by the ordered divisor-tuple bound. The hit count and ground term are both \(O(1)\) in the full \(m\asymp X\) band. Sum this bound over the exceptional \(p\) and \(c\), with the \(X^{o(1)}\) allocation and weight factors. The result is \(O(X^{1-\epsilon+o(1)})\). If the original sieve support omits common-root primes, its weighted terms in this class are zero. The direct bound also covers an admitted one-root row with \(|\lambda_d|\le1\).

The proof uses a fixed number of core primes, a squarefree modulus, distinct numerical labels and the stated product band. It does not bound the full high-lcm remainder.

### Exact native replay

The control uses the same labels and target window for a regular core and a core with common prime \(67\). Reversing the two cofactor assignments kills each hit. Dropping the fibre offset without a strip estimate also kills each one-point hit. The cutoff calculation enumerates support placements, with the common row admitted for that check.

Run `python3 verify.py`. This proves a selected split-block result for squarefree cofactor c within the stated size range, and charges rare common-root growing primes separately. Neither unrestricted cofactor nor total sieve remainder is covered.
