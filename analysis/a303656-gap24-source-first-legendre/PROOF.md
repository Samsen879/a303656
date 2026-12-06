# A source-first lattice large sieve for the fixed Gap-24 Legendre correlation

Work in either original phase 73 or 181 modulo 216, with \(m=3\bmod5\), in the native primitive high-top chart \(Qw-uz=6\), \(A=Q^2+u^2\in[X/10^6,X/1000]\). Retain actual anchor labels, marked branches, and own nonzero isotropic orientations. For a source branch \(\delta\in\{0,24\}\), let \(v_i\) denote its marked two-square vector, of norm \(m_i+\delta\). Its other leg has norm \(|v_i|^2+24-2\delta\). Each anchor is a split prime in \([X^b,2X^b)\), with \(\beta/2<b<\beta<1/87\). A pair with distinct \(q_i,q_j\) is private when each anchor misses both norms of the other row. We use the usual coprime-pivot pair restriction, with the source-dependent part handled explicitly below.

Put \(H=CX^{2/3}\), \(J=[U,V]\subset[X/3,X]\), \(\Delta=V-U\), and retain the native real supports and original Brun weights
\[
 I_i=J\cap[m_i-H,m_i)\cap[A_i+36/A_i-12+H,\infty),\qquad
 w_i=-y(q_i)P_{q_i}(A_i)(1-R_{q_i}(A_i)/q_i).
\]
Write \(f_i(Z)=w_i{\bf1}_{I_i}(Z)\), \(c_i=f_i-\bar f_i\), \(\bar f_i=w_i|I_i|/\Delta\), \(F_p=\sum_{q_i=p} f_i\), \(F=\sum_i f_i\), and \(L=1+\log X,\ W=1+\log L\). The positive native inputs are \(w_i\ll W/L\), \(\mu=\mathbb E_J F\asymp H/L^2\), \(\sup F_p\ll HW/(pL)\), and \(\sup F\ll \mu W\). Use the inherited range \((\log\log X)X^{17/20}\le\Delta\le X^{7/8}\).

For the fixed prescribed Legendre characters set
\[
 s_{ij}=\chi_{q_i}(\det(v_i,v_j))\chi_{q_j}(\det(v_i,v_j)),\qquad
 g_{i,p}(Z')=\sum_{\substack{j:q_j=p\\(i,j)\ {\rm private,\ retained}}}
                 s_{ij}c_j(Z').
\]
The following bound holds at any three real starts \(Z,Z',Z''\in J\):
\[
 \left|\sum_i f_i(Z)\sum_{\substack{p,p'\ne q_i\\p\ne p'}}
                g_{i,p}(Z')\overline{g_{i,p'}(Z'')}\right|
       \ll_\epsilon \mu^3 LW^3 X^{-b+\epsilon}.
 \tag{1}
\]
The same bound holds for the full mixed square, including \(p=p'\). In particular the actual centered distinct-anchor contribution is \(o(\mu^3)\) by taking \(Z=Z'=Z''\) and integrating. This also bounds the complementary unit-frequency contribution after removing any fixed finite collection of the separately priced CRT components of the same correlation. The proof of (1) uses no packet estimate or character selection.

## 1. The exact source factor

Fix a source anchor \(q\), branch \(\delta\), and own orientation \(\varepsilon\). Write \(v_i=x_i(1,\varepsilon\omega_q)\bmod q\) with \(x_i\ne0,\ \omega_q^2=-1\bmod q\). A partner of anchor \(p\) and orientation \(\tau\) is \(v_j=x_j(1,\tau\omega_p)\bmod p\). For an arbitrary integer source vector \(v=(a,b_0)\), define
\[
 \Psi_{p,\tau}^{\delta}(v)
 =\chi_p(a+\tau\omega_p b_0)\,
      {\bf1}_{p\nmid |v|^2(|v|^2+24-2\delta)} .
 \tag{2}
\]
The source privacy at \(p\) is entirely a function of its marked vector and branch. For each \(p,\tau\), collect the true partners, including their privacy at \(q\), nonzero own mark and their two partner-side pivot tests \(p,q\nmid Q_j\). Their coefficient is
\[
 B_{p,\tau}(Z')
 =\sum_j c_j(Z')\,
        \chi_q(v_{j,1}+\varepsilon\omega_qv_{j,2})
        \chi_p(\tau\omega_p x_j).
 \tag{3}
\]
Its absolute value is at most \(F_p(Z')+\bar F_p\). Other restrictions on an individual partner independent of the actual source once \((q,\delta,\varepsilon)\) are fixed may be placed in this coefficient. The exact determinant identity then gives
\[
 \sum_{p\ne q}g_{i,p}(Z')
 =\chi_q(-\varepsilon\omega_q x_i)
        \sum_{p\ne q,\tau} B_{p,\tau}(Z')\Psi_{p,\tau}^{\delta}(v_i)
                              {\bf1}_{p\nmid Q_i}.
 \tag{4}
\]
Source-side own pivot and individual native cuts stay in the true source set. The scalar before the sum has modulus one and is the same for every partner. The two independent-start centerings are already in (3) with the actual two endpoint inclusions.

The complete mean of (2) over \(\mathbb F_p^2\) is **exactly zero**, with the privacy restriction present. In split coordinates \(x=a+\tau\omega_p b_0,\ y=a-\tau\omega_p b_0\), the norm is \(xy\). For each \(x\ne0\), fixing \(x\) leaves exactly \(p-2\) values of \(y\) after the two distinct norm exclusions \(xy=0,-(24-2\delta)\). The sum is \((p-2)\sum_{x\ne0}\chi_p(x)=0\). This is why the source-first operation retains orthogonality. The two orientations at the **same** prime are handled together in one block.

## 2. Unweighted marked-vector annulus

For fixed \(q,\delta,\varepsilon\) and real \(Z\), let \(\mathcal V\) consist of all integer vectors \(v\) satisfying
\[
 Z+\delta<|v|^2\le Z+H+\delta,\qquad
 v\bmod q\in\{x(1,\varepsilon\omega_q):x\in\mathbb F_q^\times\}.
\]
The shell area is \(\pi H\). For each residue class modulo \(d\), its exact lattice count in the half-open shell is
\[
 \frac{\pi H}{d^2}+O\!\left(\frac{\sqrt X}{d}+1\right)
 \tag{5}
\]
uniformly in the class and the real endpoints. To see this, tile with squares of side \(d\) centered at points of the class. Squares capable of changing the count relative to area lie within \(O(d)\) of one of the two boundary circles, of combined thickened area \(O(d\sqrt X+d^2)\). The same bound covers both integer-boundary conventions. In particular \(\#\mathcal V\ll H/q\).

For two distinct partner primes \(p,p'\ne q\), the complete contribution to the Gram entry
\(\sum_{v\in\mathcal V}\Psi_{p,\tau}^{\delta}(v)\overline{\Psi_{p',\tau'}^{\delta}(v)}\)
vanishes. Apply (5) modulo \(d=qpp'\), use the \(q-1\) marked classes at \(q\), and use the exact zero means at \(p,p'\) by CRT. There are at most \((q-1)p^2(p')^2\) classes to charge for the boundary error. It follows that the absolute Gram entry is
\[
 \ll (q-1)p^2(p')^2(\sqrt X/(qpp')+1)
 \ll \sqrt X\,pp',
 \tag{6}
\]
since \(qpp'\ll\sqrt X\). Entries within one prime block are at most \(O(H/q)\) in absolute value, with two orientations. The row sum of off-block absolute errors is \(O(X^{1/2+3b})\), using just \(O(X^b)\) prime choices. Compared with \(H/q\) this is \(O(X^{-1/6+4b})\), a power saving in the entire inherited \(b\)-range. Therefore for every array of complex coefficients \(B\),
\[
 \sum_{v\in\mathcal V}\left|\sum_{p,\tau} B_{p,\tau}\Psi_{p,\tau}^{\delta}(v)\right|^2
       \ll \frac Hq\sum_{p,\tau}|B_{p,\tau}|^2 .
 \tag{7}
\]
This estimate completes vector residue classes, with no approximation of the lattice determinant rows or of their time-dependent weights.

## 3. Transference to the actual weighted mixed-source form

The key step is to take the positive square over the combined partner coefficients before enlarging the source set to \(\mathcal V\). For a given marked vector \(v\), every true source row is recovered uniquely from \(v\) and its other leg, at the fixed anchor and branch. The other leg is an integer representation of \(|v|^2+24-2\delta\). Thus its multiplicity is at most \(r_2(|v|^2+24-2\delta)\ll_\epsilon X^\epsilon\); the latter is the usual \(r_2(n)\le4d(n)\) divisor bound. Consequently the actual sum of weights over source rows with that \(v\) is at most \(O_\epsilon(WX^\epsilon/L)\), regardless of any additional restriction on the source rows themselves. This is a majorant of a nonnegative square; in the covariance the actual coefficients and multiplicities remain in use.

Source-dependent exclusions of a bounded number of anchor primes per row are allowed. More precisely, for any set \(S_i\) of \(O_b(1)\) primes excluded on row \(i\), the square of the omitted sum is at most \(O_b(1)\sum_{p\in S_i,\tau}|B_{p,\tau}|^2\) at that row. Summing with its actual \(f_i(Z)\), and using \(\sum_i f_i(Z)\le F_q(Z)\) within the fixed group, bounds the error operator by \(O(HW/(qL))\sum_{p,\tau}|B_{p,\tau}|^2\). The source pivot exclusion in (4) is of this form since a nonzero pivot has only \(O_b(1)\) dyadic prime divisors. Source exclusions such as \(p\mid A_i\) can be kept in exactly the same way.

Let \(T_Z\) be the actual weighted source operator with those exclusions, where its squared norm is \(\|T_Z B\|^2=\sum_i f_i(Z)|\sum_{p,\tau}{\bf1}_{p\notin S_i} B_{p,\tau}\Psi_{p,\tau}^\delta(v_i)|^2\) in the fixed group. Equations (7) and the two majorants give
\[
 \|T_Z B\|^2 \ll_\epsilon \frac{HWX^\epsilon}{qL}\|B\|_2^2.
 \tag{8}
\]
For mixed arrays \(B,D\), the original weighted form \(\langle T_Z B,T_Z D\rangle\) is bounded by the same constant times \(\|B\|_2\|D\|_2\). This remains true, up to a factor two, after retaining only distinct partner prime blocks. Indeed the Gram matrix \(T_Z^*T_Z\) is positive semidefinite, and its block diagonal compression to the two orientations at each prime has operator norm no larger than the full Gram norm. Subtract the compression. This is a bound on the actual weighted mixed source form, with primes and orientations kept throughout.

To deduce (1), use \(B=B(Z')\), \(D=B(Z'')\) from (3). The same source scalar in (4) cancels in their product. Uniformly in each real partner start,
\[
 \sum_{p,\tau}|B_{p,\tau}|^2
       \ll \frac{H^2W^2}{L^2}\sum_{p\in[X^b,2X^b)}p^{-2}
       \ll \frac{H^2W^2X^{-b}}{L^3}.
\]
This uses the usual upper count for primes in the dyad. Sum (8) over the source branch, orientation, and \(q\), using \(\sum_q q^{-1}\ll L^{-1}\). The bound is \(O_\epsilon(H^3 W^3 L^{-5} X^{-b+\epsilon})=O_\epsilon(\mu^3 LW^3 X^{-b+\epsilon})\). The exponent is sufficient with any fixed \(\epsilon<b\). The argument handles separate starts for both partner profiles and the source, so the exact real same-start integral follows without regularizing its endpoints. Cauchy–Schwarz against the source first mass also gives the centered two-point fixed Legendre bound \(O_\epsilon(\mu^2 L^{1/2}W^{3/2}X^{-b/2+\epsilon})\) on the same pair masks.

## 4. Scope of the transference

The exact factorization allows the stated source, partner, and sparse per-source exclusions. An additional dense source-dependent pair mask cannot be inserted arbitrarily into (3). There is a separate endpoint-exact transport for a mask of **positively paid** discarded pairs \(\mathcal P\). Let \(P_{\rm sh}=\mathbb E_J\sum_{\mathcal P} f_i(Z)f_j(Z)\) and \(P_{\rm ind}=\sum_{\mathcal P}\bar f_i\bar f_j\). Then
\[
 \mathbb E_J\sum_i f_i(Z)
    \left|\sum_{j:(i,j)\in\mathcal P} s_{ij}c_j(Z)\right|^2
       \ll \mu W(P_{\rm sh}+P_{\rm ind}).
\]
Bound one factor of the square by \(\sup(F+\mu)\) and use the actual two nonnegative terms of the other. Thus a polynomially small sharp and independent positive pair budget transfers into the centered energy. For a positively paid additional partner-partner mask in the triple, the analogous direct bound is \(O(\mu W(P_{\rm sh}+3P_{\rm ind}))\), expanding \(|c_jc_k|\le(f_j+\bar f_j)(f_k+\bar f_k)\) before using \(\sup F\).

The retained private coprime-pivot correlation is the one in the preceding three-anchor CRT result. Subtracting any fixed finite collection of its priced components from (1) gives \(o(\mu^3)\) for the corresponding complementary unit-frequency correlation. No claim is made for all character modes in a different unsigned counting problem or for natural sequence density.

Run `python3 -I -B verify.py` for the exact native controls. It checks all three distinct private anchors in both phases, exact Legendre factorization for centered partner profiles, the complete private-vector mean and its CRT cross product, the same-prime orientation block, sparse pivot deletion, and the half-open lattice count. The proof supplies the uniform analytic bounds.

Local source pins

- [Native split factorization and previous same-start character scope](https://github.com/Samsen879/a303656/pull/3290) · e7ce8f943d00cbd3221c0be710507f6472f4500a3604a874882182d08dc04b6f
- [Original Brun envelope and critical positive short counts](../a303656-gap24-private-anchor-phases/PROOF.md) · 4302914a8411f5255017fcf2bd1dad8e3b82ab8c233c87a054aa84d29a3a6c00
- [Exact three-distinct-anchor correlation and CRT scope](https://github.com/Samsen879/a303656/pull/3325) · 2d2020993f8e5f691eb9aab8c4c7f0825462ede22048c3bf518a8086af6c031e
