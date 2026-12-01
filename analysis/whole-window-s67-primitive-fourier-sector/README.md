**Subtracting every proper-denominator Fourier mode from the \(17\)-free branch can recover at most \(4{,}718{,}464\) limiting ticks.** This includes all retained-denominator modes, whose combined charge is at most \(20{,}543\) ticks. Even with the finite-prefix allowance, the entire proper-denominator sector costs at most \(6{,}024{,}520\) ticks. This rules out closing the \(368{,}843{,}436\)-tick certificate deficit by subtracting that sector alone. The \(s=67\) gate remains unproved.

### Exact square decomposition

Let \(\mathscr S_X\) be the original \(17\)-free omitted core set, with its smoothness cutoff and low-prime exclusions. Let \(Q\) be the frozen retained modulus. For the whole-period exponent law, write \(L=3^c+5^e\). At each frozen phase \((m,j)\), let \(\Phi\) be its joint dyadic and first-exponent label, with \(N_{m,j}\) compatible values. Define
\[
V(\xi)=\sum_{m,j}w_m5^{-j}\sum_\phi
 \left|\mathbb E\left[
  \left(\mathbf1_{\Phi=\phi}-N_{m,j}^{-1}\right)e^{2\pi i\xi L}
 \right]\right|^2,
\qquad
A(k)=\sum_{\substack{a\bmod k\\(a,k)=1}}V(a/k).
\]
This keeps the two shared exponent coordinates. The phase law is uniform on its compatible values, so \(V(0)=0\) exactly. For \(j\ge1\), fixing the first exponent determines the sum modulo 4, and the \(5\)-axis fills the allowed lifts uniformly. For \(j=0\), the two first-axis parities give equal mass to the two even classes modulo 4.

Parseval in the target coordinate gives
\[
\frac{\mathcal D^\infty_d}{d}=\frac1{d^2}\sum_{k\mid d}A(k).
\]
The coefficient \(A(k)\) is the same in every multiple of \(k\). Let \(P_X\) be the normalized tick sum of the terms \(k=d\), and let \(D_X^\infty\) be the normalized limiting residual on the whole \(17\)-free branch. Every term is nonnegative. If \(k\mid d\), \(d\in\mathscr S_X\), and \(k\nmid Q\), then \(k\) itself lies in \(\mathscr S_X\). Thus the proper multiples of these omitted denominators contribute at most \((J_2-1)P_X\), where \(J_2\) is the reciprocal-square sum over integers using only allowed primes. The replay gives
\[
J_2\le 1.011241206,\qquad
D_X^\infty\le 20{,}543+J_2P_X .
\]
In particular, once the retained contribution is removed, at least \(1/J_2\) of the remaining energy is already at full primitive denominators.

### Paying all retained denominators

Put \(\beta=5/4-\Theta\). Positivity and the frozen phase weights give \(A(k)\le\beta k\rho(k)\). For a retained \(k\mid Q\), an omitted multiple \(d\) must contain a missing prime power. Fix such a prime \(p\), write \(E=v_p(Q)\), and put \(k=p^a m\) with \(p\nmid m\). Reduction of the same shared-exponent collision gives \(\rho(p^a m)\le \rho(m)\le1/\operatorname{ord}_m3\). The reciprocal-square sum over the missing powers is therefore bounded using
\[
\sum_{a=0}^E p^{-a-2(E+1-a)}
=\frac{p^{-(E+1)}-p^{-2(E+1)}}{p-1}.
\]
For \(p\le Z\) this is below \(1/[Z(p-1)]\). For \(p>Z\) it is at most \(p^{-2}\), including unselected primes with \(E=0\). The inherited whole-cofactor sum is below \(41/25\). Also \(\sum_{m\mid Q}1/m<81\), and every allowed prime is at least 13, so \(\sum_{p\le Z,\ {\rm allowed}}1/(p-1)\le(7/6)\log81\). These bounds give the \(20{,}543\)-tick retained charge. Adding \((J_2-1)\) times the established \(417{,}919{,}676\)-tick ceiling gives the stated proper-denominator bound. [Whole-cofactor estimate] · [Frozen disjoint ledger]

The primitive sector is nonzero on the native support. Take \(d=13p\) with the certified omitted prime \(p=43811017175060311549\), whose orders are \(3q,q\) for \(q=(p-1)/12\). For \(m=8,j=0\), the actual sum phase reads the sign \((-1)^e\). Its centered transform is a product of the \(3\)-orbit sum and the signed \(5\)-orbit sum. The signed \(5\)-sum factors across \(13,p\) because its orders are \(4,q\). At every primitive frequency of \(13p\), both factors and the \(3\)-sum are nonzero. For the latter, express it as a polynomial in \(\zeta_p\) over \(\mathbb Q(\zeta_{13})\). Its constant coefficient is zero and some other coefficient is nonzero, so it cannot be a multiple of \(\Phi_p\), which remains irreducible over that field. The same coefficient test applies to the two \(5\)-factors.

### Finite-window consequence

For the literal finite prefixes, the zero mode need not vanish. Projecting onto the proper-denominator modes is an orthogonal contraction in the same Hilbert norm used for the prefix comparison. Charging the inherited \(79{,}686\)-tick squared prefix error once gives
\[
\left\lceil(\sqrt{4{,}718{,}464}+\sqrt{79{,}686})^2\right\rceil
=6{,}024{,}520.
\]
The separate short-exponent boundary charge and adaptive weight remain in place, with the denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\). A sufficient missing estimate is **\(P_X\le27{,}545{,}774\) limiting ticks**, uniformly over the original smooth cutoff. That pays the retained frequencies and the \(17\)-present tower charge, including the extra tick for retained roots, within \(49{,}076{,}240\). No bound of that strength on \(P_X\) follows from the proper-denominator subtraction. [Whole-window transfer]


Rerun `python3 -I -B check.py` for independent rational arithmetic. The proper-denominator sector cannot pay the existing *certificate deficit* by itself; not a lower bound for the actual limiting residual. The primitive estimate remains open.
