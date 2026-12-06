# Q4 d=65. Simultaneous period shifts for an unbalanced native pair

Use the original nearby-alias construction and exact hard CRT stripe of [HIGH-MASK.md](../q4-high-mask-increment/HIGH-MASK.md) at frozen [Samsen879/a303656 commit 21ca85cc4eb2058ea165ceedabeb60425532a54d](https://github.com/Samsen879/a303656/commit/21ca85cc4eb2058ea165ceedabeb60425532a54d). Write the true periods as \(sQ,sQ'\), with fixed full shared \(s\) and coprime private \(Q,Q'\asymp P^2\). Here \(P\asymp X^{47/80}, T\asymp X^{4/5}, A\asymp X^{7/80}\). Keep the exact phase classes, unequal shared powers, both native neighborhoods with \(53/77\), both literal physical endpoints \(Z,Z+H\) with \(H=CX^{2/3}\), and the hard \(q\) prefix in \(X/32<q\le X/16\).

Assume there is one unbalanced split on **each** private alias:
\[
 Q=m n,\qquad Q'=m'n',\qquad
 m,m'\asymp X^{3/8},\qquad n,n'\asymp T,\qquad
 (m,n)=(m',n')=1.
\]
Require \(n,n'\) squarefree. The removed periodic factors \(m,m'\) need no squarefreeness. In particular this covers a subfamily with both \(Q,Q'\) squarefree, with no requirement of two medium factors in either one. The last section proves compatibility with simultaneous squarefreeness in the original nearby progression.

For a consecutive integer interval \(J\) of length \(B\) inside the original \(1\le j\le L_*\asymp T/A\), write \(\mathcal C_i(J)\) for the exact signed stripe contribution on original window \(i\). If \(P\ll B\le L_*\), then
\[
 |\mathcal C_i(J)|\ll_{s,\epsilon}
 X^\epsilon \,\mathcal V_i
 \left(\sum_{z\ {\rm hard}} |G(z)|\right)T\sqrt B.
 \tag{1}
\]
The implicit constant may depend on the fixed comparability constants for \(m,m'\) and the fixed lower constant in \(B\gg P\). Thus the full original \(J=[1,L_*]\) saves \(X^{-3/160+\epsilon}\) relative to \(P^2\mathcal V_i\sum_{\mathrm{hard}\ z}|G(z)|\). This is a result about the whole \(r,j\) stripe within this split class. Pairs without the split and high modes outside this stripe remain open.

## Shift both original variables

For a true hard time \(z\), true near pair \((t,t')\), and its two full shared residues \((\tau,\tau')\), expand the exact rounded mask as in HIGH-MASK.md. The resulting arithmetic factor is \(F(v)H(r)\) with \(v=r+j\) and hard domain
\[
 \Omega=\{(v,r):r\in I,\ v-r\in J\},
 \qquad I=[1,R_*]\cap\mathbb Z,\quad R_*\asymp T.
\]
An exact clipping of \(I\) to an interval is also allowed. Here \(F(v)=f_1(z-v)e(-v t/S)e_s(-\bar Q\tau(z-v))\), \(H(r)=f_2(z-r)e(r t'/S')e_s(\overline{Q'}\tau'(z-r))\), with \(S=sQ,S'=sQ'\). The \(f_i\) are the original private-unit reciprocal phases with the signed endpoint coefficients \(+h_L,-h_R\). The physical factor \(G(z)\) and the exact multiplier from the full fixed shared classes stay outside this sum.

By CRT put \(F(v)=F_m(v)F_n(v)e(\theta_1 v+\gamma_1)\) and \(H(r)=H_{m'}(r)H_{n'}(r)e(\theta_2 r+\gamma_2)\). Each modular factor retains its original unit test. The shared-class linear phases are included in \(\theta_i,\gamma_i\). The factors \(F_m,H_{m'}\) are periodic and of modulus at most 1. Let \(W(v,r)\) be the product of the two other factors and the two real linear phases, extended by zero off the **literal** \(\Omega\).

For a fixed small \(c>0\) use all integer shifts
\[
 {\cal H}=\{(a,b):0\le am,bm'\le cT,\quad |am-bm'|\le cB\}.
\]
Its cardinality \(N_{\cal H}\asymp TB/(mm')\). The upper count follows by first fixing \(a\), and the lower by taking \(am\) in the middle third of \([0,cT]\) and counting \(bm'\) within distance \(cB/2\). Here \(B=o(T)\) and \(B\gg m+m'\). Each shift preserves both outer periodic factors. The exact average of \(W(v+am,r+bm')\) is supported in a set of \(O(TB)\) lattice points, since the \(r\)-range grows by \(O(T)\) and the \(v-r\) range by \(O(B)\). Cauchy in both original variables gives
\[
 \left|\sum_{\Omega} F(v)H(r)\right|^2
 \ll \frac{TB}{N_{\cal H}^{\,2}}
      \sum_{\sigma,\sigma'\in{\cal H}} |C_{\sigma-\sigma'}|,
 \quad
 C_{(h,k)}=\sum_{v,r}W(v+hm,r+km')\,\overline{W(v,r)} .
 \tag{2}
\]
There is no replacement of a hard cutoff. In \(C_{(h,k)}\), the exact intersection is given by
\[
 r\in I\cap(I-km'),\qquad
 v-r\in J\cap(J-(hm-km')).
 \tag{3}
\]
In particular each surviving selector is a single integer interval or empty. The phase difference of each real linear factor is a constant, including the exact shared-class phase. The two arithmetic times in the initial sum are \(z-r-j,z-r\). The shifts in (2) act on their own integer variables.

## Charge both displacement axes and the genuine differences

For \(h,k\ne0\), write the exact indicator of the second interval in (3) by circle orthogonality in \(v-r\). Use the implied consecutive range for \(v\) and the first interval for \(r\), both of length \(O(T)\). The interval Dirichlet factor has integral \(O(\log(2B))\). The two remaining modular functions are reciprocal differences on \(n,n'\), with shifts \(hm,km'\) and exact double unit tests. At any prime not dividing the corresponding displacement there are two distinct simple poles with unit residues, so the ordinary rational additive Weil bound applies with any linear completion twist. At a prime dividing the displacement use the prime itself as the bound and retain its unit gate. Since \((m,n)=(m',n')=1\), CRT and hard interval completion give
\[
 |C_{(h,k)}|\ll_\epsilon X^\epsilon
              \sqrt{nn'}\sqrt{(h,n)(k,n')}.
 \tag{4}
\]
Completion is uniform for the real twists from the selector and for all true interval ends. If necessary cut the bounded number of length-\(O(T)\) ranges into pieces of length at most their comparable complete moduli. With \(h=0\) and \(k\ne0\), sum the right reciprocal difference on its exact \(r\)-interval for each fixed \(v\) and use the left gate directly. This gives \(O_\epsilon(X^\epsilon T\sqrt{n'}\sqrt{(k,n')})\). The other axis costs \(O_\epsilon(X^\epsilon T\sqrt n\sqrt{(h,n)})\). The zero displacement costs \(O(TB)\).

Each difference has multiplicity at most \(N_{\cal H}\). The supported differences obey \(|h|\ll T/m, |k|\ll T/m', |hm-km'|\ll B\). For fixed \(h\), the weighted count of nonzero \(k\) in this region satisfies
\[
 \sum_k\sqrt{(k,n')}
 \ll_\epsilon X^\epsilon\left(B/m'+\sqrt{T/m'}\right).
\]
Indeed expand the gcd majorant as \(\sum_{d\mid(k,n')}\sqrt d\), count multiples in the \(k\)-interval by \(O(B/(m'd)+1)\), and restrict \(d\ll T/m'\) since \(k\ne0\). The unconditioned sum over nonzero \(h\) is \(O_\epsilon(X^\epsilon T/m)\) by counting nonzero multiples. Thus the double gcd mean in (2) is \(O_\epsilon(X^\epsilon(1+\sqrt{Tm'}/B))=O_\epsilon(X^\epsilon)\). This is where \(B\gg P\) is used, since \(\sqrt{Tm'}\asymp P\). When \(h=0,k\ne0\), the nonzero multiples estimate in \(|k|\ll B/m'\) gives mean \(O_\epsilon(X^\epsilon m/T)\) after division by \(N_{\cal H}\), and the mirrored axis gives \(O_\epsilon(X^\epsilon m'/T)\).

Consequently the average in (2) is
\[
 O_\epsilon\!\left(X^\epsilon[
 mm'+m\sqrt{n'}+m'\sqrt n+\sqrt{nn'}]\right)
 =O_\epsilon(X^\epsilon T).
\]
The four bracket exponents are \(3/4,31/40,31/40,4/5\). This proves the inner bound \(O_\epsilon(X^\epsilon T\sqrt B)\). Sum over the true near pairs, the exact full shared classes, and the original hard \(z\) with its original signed \(G(z)\). The fixed classes have bounded multipliers and the total near-pair count is \(O_s(\mathcal V_i)\). This proves (1). The saving is \(47/40-(4/5+57/160)=3/160\). No small-period choice on the dual lattice is involved.

## Unequal period sizes and the scope of completion

For the full \(B\asymp X^{57/80}\), the same proof is valid for \(m\asymp X^\mu\) and \(m'\asymp X^{\mu'}\) with \(0\le\mu,\mu'\le47/80\), retaining coprimality and squarefreeness of \(n,n'\). In fact all the divisor-counting inequalities just used are still valid since \(\sqrt{Tm},\sqrt{Tm'}\ll B\). Replace \(\sqrt n\) in the completed intervals by \(D(n)=\sqrt n(1+T/n)\), and similarly for \(n'\). This simply cuts each consecutive interval into at most \(O(1+T/n)\) consecutive pieces of length at most \(n\). The diagonal and axis counts are unchanged. The bracket in the preceding estimate is therefore bounded by \((m+D(n))(m'+D(n'))\). With
\[
 f(\mu)=\max\{\mu,\ 47/80-\mu/2,\ 17/80+\mu/2\},
\]
the sufficient condition for a power saving is \(f(\mu)+f(\mu')<67/80\). Its relative saving exponent is \((67/80-f(\mu)-f(\mu'))/2\). In particular one exponent \(3/8\) allows any fixed \(3/10<\mu'<7/16\) on the other side. This uses the actual factorization and all its remaining conductors.

If even one alias has only its two native prime factors of size \(\asymp P\), its available shift-period exponents are \(0,47/80\) or a period beyond the shift range. Each of the first two choices has \(f=47/80\). The minimum on the other side is \(2/5\), at \(\mu'=3/8\), so even the best exponent sum in this completion estimate is at least \(79/80\), above \(67/80\). This scopes the completion estimate at the original full width, independently of the hard prefix and with the native phase factors in (2). It yields no lower bound on the signed stripe.

## Compatibility with the original squarefree nearby aliases

As in TRANSPORT.md the four linear forms arise from \(y,2y+C,y+\Delta,2y+C+2\Delta\), removing the fixed \(p^2,p,p^2,p\) and taking \(y\equiv y_0\bmod Mp^3\) with fixed \(M,p,C,\Delta=Mp^3\). Choose \(y\) in an interval of length \(Y_0\asymp P/\log X\) beginning at \(MP\). Preserve the original endpoint-unit, slope, shifted and pairwise coprimality exclusions, including the fixed cross differences. Their forbidden products have polynomial size and their local density and total inclusion–exclusion error are as in TRANSPORT.md.

Let \(U=X^{17/80}\). Vary distinct primes \(a\in[U,2U]\), \(b\in[3U,4U]\), avoiding all original forbidden products and fixed cross differences. Require \(a\mid y\) and \(b\mid y+\Delta\), using the original progression and the two new congruences. Then \(m=(y/p^2)/a\) divides \(Q\), \(m'=((y+\Delta)/p^2)/b\) divides \(Q'\), and both are \(\asymp X^{3/8}\). The other factors are \(n=a(2y+C)/p\), \(n'=b(2y+C+2\Delta)/p\), both \(\asymp T\). The forced primes divide only their respective plus forms, by the exclusions.

There are \(\asymp U/\log X\) choices on each prime interval. First sieve all original gcd gates and squarefreeness outside the forced primes for primes at most \(Y=(\log X)^{1/2}\). This costs bounded squarefree density relative to the previous gcd sieve, and aggregate error \(U^2X^{o(1)}\). The good count of pairs and \(y\) is \(\gg Y_0/((\log X)^2(\log\log X)^{C_0})\) for an absolute fixed exponent \(C_0\) of the original sieve. A forced \(a^2\) or \(b^2\) costs \(O(Y_0/(a^2b)+Y_0/(ab^2)+1)\) per forced pair, because it is one extra residue in that progression.

For other squares with prime \(Y<\ell\le Z_0=X^{1/100}\), count per forced progression. The aggregate cost is \(O(Y_0/(Y(\log X)^2)+U^2Z_0/(\log X)^2)\). For \(\ell>Z_0\) count the rejected original \(y\) before forcing, giving \(O(Y_0/Z_0+\sqrt P)\). Each \(y\) can give at most four forced pairs since each plus form has at most two distinct prime divisors in a chosen interval of size \(\asymp U\), as \(U^3\gg P\). All three costs are negligible using \(2(17/80)+1/100<47/80\). The remaining four original private quotients are simultaneously squarefree with all original gates. After division by the bounded multiplicity this gives \(\gg P/((\log X)^3(\log\log X)^{C_0})\) distinct native \(y\). This constructed family lies outside the particular two-primes-on-one-plus construction of DUAL-STRIPE.md: each plus quotient already contains a prime \(\asymp X^{17/80}\). Two more distinct primes \(\asymp X^{11/40}\) on that same plus quotient would force its size to be at least order \(X^{61/80}\), whereas it has size \(\asymp X^{47/80}\). The more general balanced-factor hypothesis can still hold by other divisors across the pair of private legs, so this disjointness concerns the construction rather than the full hypothesis. Bound (1) can also be summed over these distinct \(y\), with each pair's original \(G(z)\) and \(\mathcal V_i\). No density or cancellation assertion for the rest of the complement follows.

## Exact controls

Run `python3 -IB check_simultaneous_stripe.py` with the original q4-high-mask-increment directory as a sibling. It uses the original physical fixtures and forces two coprime cofactors of the indicated size in the original shifted aliases. It checks the exact private and shared characters on both windows, the literal shifted intersections including both displacement axes, the periodic factors that are removed in (2), and the exponent budget. The finite fixtures certify the two imposed cofactors and exact CRT algebra. Their remaining large quotients are retained at full size. Squarefreeness of the analytic subslice is supplied by the separate sieve above.
