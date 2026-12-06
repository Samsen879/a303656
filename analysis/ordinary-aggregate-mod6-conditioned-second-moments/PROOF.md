# Exact parity refinement of the ordinary mod-3 second moments

Let \(r(k)\) count canonical integer pairs \(0\le a\le b\) with \(a^2+b^2=k\), with \(r(0)=1\) and \(r(k)=0\) for \(k<0\). For each original label \(\lambda=(c,d)\) put \(s_\lambda=3^c+5^d\) and \(a(n)=\sum_\lambda r(n-s_\lambda)\). Let \(I=(L,U]\cap\mathbb Z\) be \([1,X]\cap\mathbb Z\) or \((X,2X]\cap\mathbb Z\) with its exact integer cuts. Write \(W=U-L\), and \(N=\#\{\lambda:s_\lambda\le U\}\). The normalized second moment in each physical represented class mod \(6\) has a limit:
\[
 \frac{\sum_{n\in I,\ n\equiv r\bmod6}a(n)^2}{WN^2}\longrightarrow C^{(6)}_r.
\]
The six directed bounds below use the same cutoffs as the earlier aggregate mod-\(3\) and parity order certificates.

| Physical residue \(r\bmod6\) | Lower | Upper |
| ---: | ---: | ---: |
| \(0\) | \(0.046535166084\) | \(0.048967503332\) |
| \(1\) | \(0.019114746826\) | \(0.020651139111\) |
| \(2\) | \(0.019963747605\) | \(0.021806506462\) |
| \(3\) | \(0.048751486545\) | \(0.050799377600\) |
| \(4\) | \(0.019905955366\) | \(0.021748697709\) |
| \(5\) | \(0.019163401468\) | \(0.020699793753\) |

The even budgets use exact norm halving on both shifts. The odd budgets are obtained from the exact total-minus-even identity. Both labels \((1,2),(3,0)\) at shift \(28\) remain present. [Public original witness definition](https://github.com/oeis/oeisdata/blob/main/seq/A303/A303656.seq#L5)

## Odd half-gaps have their own exact bridge

For arbitrary integer shifts \(u<v\) with \(h=v-u\) odd, let signed integer vectors \(U_1,V_1\) have squared lengths \(m-u,m-v\). Their difference \(D=U_1-V_1\) and sum \(S=U_1+V_1\) satisfy \(D\equiv S\bmod2\) and \(D\cdot S=h\). The common parity vector has exactly one odd coordinate because \(h\) is odd. Thus
\[
 D=(a,b),\qquad S=(d,-c)
\]
puts the matrices \(M=(a,b;c,d)\) in the two mod-\(2\) classes \(I\) and the swap matrix, with \(\det M=h\). The inverse \((U_1,V_1)=((S+D)/2,(S-D)/2)\) is integral, and
\[
 \|M\|_F^2=4(m-v)+2h .
\]
The matrices use the odd half-gap parity classes for a determinant-\(h\) lattice with a different cutoff-to-length relation. This gives an exact integer chart. There is also a direct canonical reduction which transfers the mod-\(3\) theorem without redoing the determinant estimate.

The canonical map \((a,b)\mapsto(b-a,b+a)\) preserves order and proves \(r(2k)=r(k)\), including \(k=0\). Double both shifts to \(2u,2v\) and double the represented integer. At an odd integer in the doubled problem both candidate norms would be odd, hence \(1\bmod4\) if represented. Their difference \(2h\equiv2\bmod4\) makes this impossible. Therefore for any real bounds \(L_1,U_1'\) and any residue \(j\),
\[
 \sum_{\substack{L_1<m\le U_1'\\m\equiv j\bmod3}}r(m-u)r(m-v)
 =
 \sum_{\substack{2L_1<n\le2U_1'\\n\equiv2j\bmod3}}r(n-2u)r(n-2v).
\]
The right side is now an even shift gap with odd half-gap, covered by the verified uniform mod-\(3\) determinant theorem. Doubling cycles the nonzero residues and preserves their incidence with the represented residue, as well as \(v_3(h)\). The available length doubles, so the leading coefficient is \(F(h)=\sigma_{-1}(h)/8\) times the same mod-\(3\) share, with error \(O_\epsilon((1+Y+h)^{15/16+\epsilon})\) where \(Y\) is the available length of the initial cut. This works also when \(3\mid h\). For an even half-gap after halving, the previously verified even-gap theorem applies directly. Together these observations supply the uniform individual theorem for every distinct half-shift pair used here. [Wide odd-half-gap theorem](https://github.com/Samsen879/a303656/pull/2765) · [Valuation-one case](https://github.com/Samsen879/a303656/pull/2768) · [Higher valuations](https://github.com/Samsen879/a303656/pull/2770) · [Even-half-gap theorem](https://github.com/Samsen879/a303656/pull/2773)

## Sum over original labels and retain the physical cuts

On even represented integers, define \(m=n/2\) and use the half-shifts \(s_\lambda/2\) for exactly the same labels. An even \(n\equiv j\bmod3\) gives \(m\equiv2j\bmod3\). The actual reduced endpoints are \((\lfloor L/2\rfloor,\lfloor U/2\rfloor]\). Hence for a pair \(s,t\) and \(b=\max(s,t)\), the exact number of available half-cut integers is
\[
 D_E(b)=(\lfloor U/2\rfloor-b/2+1)_+
        -(\lfloor L/2\rfloor-b/2+1)_+ .
\]
For the total mod-\(3\) cut keep
\[
 D_T(b)=(U-b+1)_+-(L-b+1)_+ .
\]
Both include their zero-norm atom if the larger shift is in the physical interval. A labelled shift available at the upper cut before halving remains available after halving, since all original shifts are even.

For a nonzero original gap \(h=|s-t|\), let \(\Lambda_j(s,t)\) denote its mod-\(3\) share. For \(3\nmid h\) it is \(2/3\) at the residue distinct from \(s,t\) and \(1/6\) elsewhere. For \(e=v_3(h)\ge1\), put \(S_e=\sum_{i=0}^e3^{-i}\) and \(S_{-1}=0\). The common residue has share \(S_{e-2}/(9S_e)\) and each other residue has \(2/(3S_e)\). Division of all residues by \(2\) identifies the share at \(m\equiv2j\) for the half-shifts with \(\Lambda_j(s,t)\) for the original shifts.

With \(d=h/2^v\) odd, use \(F(h)=|2^{v+1}-3|\sigma_{-1}(d)/(8\cdot2^v)\), now also valid for odd \(h\). The even-pair main term at represented residue \(j\) is exactly taken as \(\Lambda_j F(h/2) D_E(b)\); the total uses \(\Lambda_j F(h) D_T(b)\). The odd-pair main term is their difference. The endpoint difference between the available integer count and the continuous main length costs at most one unit of coefficient at each cut and is absorbed in the individual uniform error. The underlying counts retain the integer endpoints. [Published unrestricted coefficient](https://doi.org/10.1007/s00009-021-01959-3)

For any ordered unequal-shift pair with \(s,t\le U\), the individual error is \(O_\epsilon((1+X)^{15/16+\epsilon})\) for both cuts. Summed over labels this is \(o(WN^2)\) for fixed \(\epsilon<1/16\), even if the available length of a particular pair is small. The equal-shift terms are separately exact sums of \(m_b^2 r(n-b)^2\), where \(m_b\) is the number of labels at shift \(b\). Their half-cut identities also follow pointwise from \(r(2k)=r(k)\). When two distinct labels share a numerical shift, order them as \(c<c'\), \(d>d'\); the equality gives \(c=v_3(5^{d-d'}-1)=O(1+\log\log X)\), and \(c,d,d'\) determine at most one \(c'\). Hence \(\sum_bm_b^2=O((\log X)^2(1+\log\log X))\). The one-shift square correlation \(O(X\log X)\) follows by writing the difference of two equal-norm vectors as a multiple of a primitive direction and counting their sum on the perpendicular lattice line. The resulting \(O((1+\sqrt X/\|v\|)^2)\) bound sums to \(O(X\log X)\) over nonzero directions. Identical vectors cost \(O(X)\). Thus all equal-shift terms are \(o(WN^2)\). In particular their finite shift-\(28\) contribution uses \(m_{28}^2=4\).

Replacing \(D_T\) by \(W\) and \(D_E\) by \(W/2\) costs \(O(X(\log X)^3(1+\log\log X))\) in the main sum. Their lost lengths are \(O(1+b)\); the sum of shifts is \(O(X\log X)\); and \(\sup_{h\le 2X} F(h)\ll1+\log\log X\) by the elementary reciprocal-divisor product bound. This step only passes to normalized limits after the exact window formulas.

## Six limiting budgets as collision series

For even \(h\), define \(\alpha(h)=F(h/2)/2\) and use the exact subtraction \(\beta(h)=F(h)-\alpha(h)\). Then
\[
 \beta(h)=\tfrac18\mathbf1_{4\mid h}\sigma_{-1}(h/2^{v_2(h)}).
\]
Indeed \(v_2(h)=1\) gives equality of \(F(h)\) and \(F(h/2)/2\), using the odd-gap coefficient. For higher valuation direct subtraction gives \(\sigma_{-1}(h/2^{v_2(h)})/8\). Define three divisor weights by the following table.

| \(v_2(q)\) | \(w_T(q)\) total | \(w_E(q)\) even | \(w_O(q)=w_T(q)-w_E(q)\) odd |
| --- | ---: | ---: | ---: |
| \(0\) | \(1/16\) | \(1/16\) | \(0\) |
| \(1\) | \(0\) | \(0\) | \(0\) |
| \(2\) | \(3/8\) | \(-1/8\) | \(1/2\) |
| \(\ge3\) | \(3/8\) | \(3/8\) | \(0\) |

Then \(F(h)=\sum_{q\mid h}w_T(q)/q\), \(\alpha(h)=\sum_{q\mid h}w_E(q)/q\), \(\beta(h)=\sum_{q\mid h}w_O(q)/q\). The terms with \(v_2(q)=0,1\) are already paired using the fact that all shifts are even.

Use the joint distributions of the aggregate mod-\(3\) theorem. For \(3\nmid q\), let \(p_i(r)\) be the raw probability of shift \(r\bmod q\) with simultaneous shift residue \(i\bmod3\) on the eventual exponent cycles, \(i=1,2\). Each has mass \(1/2\). Put \(K_i(q)=\sum_rp_i(r)^2\), \(G(q)=2\sum_r p_1(r)p_2(r)\), and \(\kappa_q=K_1+K_2+G\). Define
\[
 B_0(q)=2\kappa_q/3,\quad
 B_1(q)=G(q)/6+2K_2(q)/3,\quad
 B_2(q)=G(q)/6+2K_1(q)/3.
\]
For \(9\mid m\) define \(B'_j(m)=\kappa_{m,j}\) when \(j=1,2\), the squared shift probability mass on shift residue \(j\bmod3\) within the mod-\(m\) distribution, and \(B'_0(m)=0\). For any of the listed weights define
\[
 {\cal L}_j(w)=
 \sum_{3\nmid q}\frac{w(q)}{q}B_j(q)
 +\sum_{9\mid m}\frac{w(m)}{m}B'_j(m).
\]
Then the even budget at residue \(j\bmod3\) is \(E_j={\cal L}_j(w_E)\), and the total budget is \(T_j={\cal L}_j(w_T)\). The odd budget is **the exact difference**
\[
 O_j=T_j-E_j={\cal L}_j(w_O).
\]
Thus \(C^{(6)}_r=E_{r\bmod3}\) when \(r\) is even and \(O_{r\bmod3}\) when \(r\) is odd.

For the series derivation, discard \(c=0\) labels only in the limiting normalized average: they are \(O(\log X)\) among \(N\asymp(\log X)^2\) and each coefficient is \(O(1+\log\log X)\). The eventual shifts are then \(1,2\bmod3\), determined by the original \(d\)'s parity. After removing the common \(3\)-power factor \(S_e\) in the scalar divisor expansion, the represented class \(0\) always gets \(2/3\). Class \(1\) gets \(1/6\) for unlike shift residues, \(2/3\) for two shifts in residue \(2\), and \(S_{e-2}/9=\sum_{i=2}^e3^{-i}\) for two shifts in residue \(1\); the last weight gives the deep moduli. Class \(2\) exchanges \(1,2\). This is exactly the joint collision expression, since all \(w\) are unchanged on multiplication by \(3\).

For convergence let \(q=3^v u\) with \(3\nmid u\) and \(\ell(u)=\operatorname{ord}_u(3)\), \(\ell(1)=1\). Fix the other label and the remaining exponent of \(5\). The exponent of \(3\) occupies at most one class modulo \(\ell(u)\). This gives an envelope \(1/\ell(u)+O(1/\log X)\) for the normalized finite collision counts. For fixed modulus the eventual exponent cycles give the claimed joint limit in the full rectangle, with the top edges and preperiods negligible. Equal numeric shifts have already been removed and their normalized number tends to zero. Between fixed \(T\) and \(X^\delta\), the normalized absolute divisor tail is at most the convergent order-envelope tail plus \(O(\delta)\). Beyond \(X^\delta\), each nonzero gap contributes \(O_\delta(\tau(h)X^{-\delta})=O_\delta(X^{-\delta/2})\). This allows \(X\to\infty\), then \(\delta\downarrow0\), then \(T\to\infty\), even with the signed \(w_E\). The limiting identity \(T_j=E_j+O_j\) uses the same physical normalization \(WN^2\) for all three.

## Directed numerical bounds following the subtraction

Compute all relevant cores through \(M=4096\), with fixed exponent periods and no independence assumption between the \(q\) and mod-\(3\) shift residues. For each \(3\)-free \(q\), \(\nu_q\le1/\ell(q)\) and \(p_i\) has mass \(1/2\). Consequently \(B_0(q)\le2/(3\ell(q))\), \(B_1(q),B_2(q)\le1/(3\ell(q))\). For example \(B_1=\sum_r p_2(r)(p_1(r)+2p_2(r))/3\) and \(p_1+p_2\le1/\ell(q)\). In the deep term \(B'_i(m)\le1/(2\ell(m/3^{v_3(m)}))\) for \(i=1,2\), and \(B'_0=0\).

For \(w_E\) pair every odd \(q\) with \(4q\). For either the base or deep core \(D_j\), the paired contribution is \((D_j(q)/16-D_j(4q)/32)/q\). Projection gives \(D_j(4q)\le D_j(q)\), so the pair is bounded below by \(D_j(q)/(32q)\). For a squared mass, every fiber has at most two possible slots, since all shifts are even, so the fine mass is at least half the coarse mass. Thus for the base \(j=0\) and for the deep cores the paired upper is \(3D_j(q)/(64q)\). For the base \(j=1,2\),
\[
 G(4q)\ge0,\qquad K_{\rm other}(4q)\ge K_{\rm other}(q)/2,
\]
so the paired upper is \([G(q)/96+K_{\rm other}(q)/32]/q\). The last numerator is at most \(1/(64\ell(q))\) by \(p_1+p_2\le1/\ell(q)\) and total mass \(1/2\) of \(p_{\rm other}\). This yields the same envelope factor as \(3/64\) times the core order bound. For odd \(q\le M/4\) compute both terms exactly. For odd \(M/4<q\le M\) use these two-sided paired inequalities, and for \(8\mid q,\ q\le M\) compute the exact positive even term. Beyond \(M\) use the nonnegative even envelope \(w_E^+=3/64\) on odd \(q\), \(3/8\) on \(8\mid q\), zero otherwise. This grouping accounts for negative terms at \(4q>M\) without omitting their companions.

For \(w=w_E^+,w_O,w_T\), retain the same directed order-envelope calculation as in the earlier even/odd budgets. On \(q\) prime to \(3\), bound \(\sum w(q)/(q\ell(q))\) by exact smooth-order recurrence through \(16384\) with smooth-prime cutoff \(177147\), plus the residual tail. The high-order unweighted bound is \(3773/122880\). The weighted ratios to apply to it are \(9/128,\ 8192/131071,\ 1/8\), respectively. These follow from the two-adic reciprocal divisor factors of the products in the dyadic order blocks: their exponent at \(2\) is at least 16. The factors are \(9/64-(3/8)2^{-e}\), \(1/8\), and \(1/4-(3/8)2^{-e}\), versus \(2-2^{-e}\). The deep full envelope is one sixth of the base full envelope, by summing \(3^{-i}\) for \(i\ge2\). Subtract the respective exact finite envelope prefixes before multiplying by the core factors. The bundled order input performs the rational recurrence and upward rounding. [Public unweighted order certificate](https://github.com/Samsen879/a303656/pull/2743/files) · [Existing weighted order inputs](https://github.com/Samsen879/a303656/pull/2759)

Finally compute \(T_j\) and \(E_j\) with directed lower and upper endpoints. Intersect \([T_j^{\rm lo}-E_j^{\rm hi},\,T_j^{\rm hi}-E_j^{\rm lo}]\) with the positive-tail interval for the series obtained by the exact coefficientwise subtraction \(w_O=w_T-w_E\). This is the odd interval in the opening table. In particular a lower bound for an even moment is used when subtracting it from a total upper bound. The code never uses a point approximation or subtracts two upper bounds to certify an odd cap.

## Exact controls and replay

The physical replay window is \(X=107/4\), so the integers of \((X,2X]\) form \((26,53]\). Shifts \(26,28\) and \(10,28\) have odd half-gaps \(1,9\), while \(8,28\) has even half-gap \(10\). Both labels at \(28\) are applied in each pair. The script compares direct even and odd sums with the half-cut identity and verifies the odd-gap determinant matrices by independent enumeration. It also tests the four ordered pairs of equal numeric shift \(28\), including the atom at \(n=28\). The finite checks concern the exact identities; the uniform individual theorem and the order-envelope argument prove the limiting budgets. The table is asymptotic, without a numerical onset.

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. The bundled `order_input.py` is the previously verified standard-library order arithmetic.
