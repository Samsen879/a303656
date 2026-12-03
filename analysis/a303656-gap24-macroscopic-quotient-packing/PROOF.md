# Macroscopic Gaussian quotient packing at the original Gap-24 start

Use the original unselected phases \(73,181\bmod216\), \(H=CX^{2/3}\), \(L=1+\log X\), \(B=H/\log\log X\), \(\beta/2<b<\beta<1/87\), and the original real start intervals \(J=[U,V]\subset[X/3,X]\) of length \(\Delta\ge C_BX^{5/6+b}L^{46/3}\). The weights \(w_i\) and anchors are the original ones. Use the canonical least primitive half-determinant origin \(s_i\) of each top \(\rho_i=(Q,u)\), with the actual bottom written \(2s_i+j_i\rho_i\). Keep only \(c_*\sqrt X\le\|s_i\|\le\sqrt X\) for fixed \(c_*>0\). One may additionally keep any separated-pivot and anchor masks.

Put \(\theta_i=(\rho_i\cdot s_i)/\|s_i\|^2\). For \(0\le K\le H\) and any measurable common real translation \(d=d(Z)\) of the quotient test, the mixed sector
\[
 |\theta_j-\theta_i-d|\le K/X
\]
has absolute normalized start mean \(O_{c_*}((K+1)H/L^3)\), including the true adverse residue-\(3\) coefficients. Here “absolute” bounds the sum of absolute term weights, so arbitrary signed submasks of this sector obey it as well. It pays every \(K=o(H/L)\) at the mixed scale \((H/L^2)^2\) and uses the literal same-window intersection, without a short-window equidistribution input.

There is also an exact microscopic exclusion. For equal actual translate integers \(j_i=j_j\), distinct pivots, and \(d=0\), the band \(|\theta_j-\theta_i|\le1/(4X)\) has no live pairs for sufficiently large \(X\). Explicit original rows below show the \(1/X\) power is sharp, even with macroscopically separated pivots, three distinct true anchors and both a positive and an adverse phase-\(181\) row. This does not give a lower bound for the total clipped margins.

## 1. Gaussian fractions and the same-start packing bound

Write vectors as Gaussian integers with their usual real and imaginary coordinates. The native canonical origin satisfies \(\det(\rho,s)=3\). Write \(a=|s|^2\). In particular
\[
 \frac{\rho}{s}=\theta-\frac{3i}{a}.
\]
The two Gaussian integers \(\rho,s\) are coprime. A common Gaussian factor would have norm dividing the determinant 3, since multiplication of both vectors by that factor scales the determinant by its norm. No Gaussian integer has norm 3. Therefore two representations of the same quotient differ only by a common Gaussian unit. In the original positive top wedge only the identity unit is possible. Distinct quotients are separated in the complex plane by at least \(1/(|s||s'|)\ge1/X\).

For a fixed translate \(j\), the first norm is exactly
\[
 m+12 = a\,P_j(\theta)+9(1+j^2)/a,\qquad
 P_j(\theta)=\theta^2+(j\theta+2)^2 .
 \tag{1}
\]
This comes from \(m=|\rho|^2+|2s+j\rho|^2-12\) and \(a|\rho|^2=(\rho\cdot s)^2+9\). On the macroscopic region the quotient \(\theta\) is bounded uniformly and there are \(O(1)\) possible \(j\)'s, since the top has \(|\rho|\gg\sqrt X\) and the bottom has norm \(O(\sqrt X)\). For each \(j\), \(P_j\) is bounded below by \(4/(1+j^2)>0\), and \(P_j'\) is uniformly bounded on the quotient range.

Fix a real start \(Z\), one active first row, and a candidate partner translate \(j'\). Fix also a quotient interval of length \(2K/X\), with arbitrary center. All partners have \(Z<m'\le Z+H\). For any two such partners, subtract (1). It gives
\[
 |a'_1-a'_2|\ll_{c_*}H+K
\]
by the lower bound for \(P_{j'}\) and the term \(O(X|\theta'_1-\theta'_2|)\). Thus their Gaussian quotients fit in a rectangle of real width \(2K/X\) and imaginary height \(O_{c_*}((H+K)/X^2)=o(1/X)\). Packing points at mutual distance at least \(1/X\) bounds the number of distinct quotients by \(O_{c_*}(K+1)\). Every quotient has at most one native top and origin, at each \(j'\) one bottom, and \(O_b(1)\) genuine labels because they divide \(m'(m'+24)=O(X^2)\). Summing the bounded translate integers proves the degree bound \(O_{c_*}(K+1)\) for the actual anchored rows.

For the stated translation mask this bound holds in either direction on the same \(Z\), using \(-d(Z)\) in reverse. Use \(2w_iw_j\le w_i^2+w_j^2\) and the degree bound at each real start. If the coefficient is signed, for example \(1,1,-3\) on the three residue classes, its product is bounded by \(9w_iw_j\). The inherited exact first-mean calculation for squared weights gives
\[
 \mathbb E_J\sum_{i\text{ live in }\alpha} w_i^2\ll H/L^3 .
\]
The start mean of the absolute mixed sector is therefore \(O_{c_*}((K+1)H/L^3)\). All membership in this argument is at the actual physical atoms \(I_i(J)=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty)\). A strict inequality at a norm boundary is not replaced by a phase-average convention.

For the microscopic exclusion compare the two rows directly in (1) with their common \(j\). Under \(|\theta_j-\theta_i|\le 1/(4X)\), their \(a\)'s differ by \(O_{c_*}(H)\), so their imaginary separation is \(o(1/X)\). Their complex separation is then below \(1/X\), impossible for distinct quotients. The equal quotient forces the same top in the positive wedge, contradicting distinct pivots. Thus a zero-longitudinal-difference term on this equal-translate sector cannot be replaced by a positive pair main term from independent real center bins.

## 2. Native witnesses at quotient difference of order \(1/X\)

Here are fixed integer pencils that attain the \(1/X\) power while retaining both actual phase marks and one adverse residue. Identify ordered pairs with Gaussian integers and take
\[
 g_1=(296866,24705),\quad g_2=(303346,42849),\quad h_0=(297751,114046).
\]
Use \(h_1=g_1g_2h_0,\ h_2=\bar g_1g_2h_0,\ h_3=g_1\bar g_2h_0\). These are primitive integer vectors of the same squared norm \(D\), with \(0<h_{i,u}<h_{i,Q}\). Their first coordinates are distinct. Direct integer multiplication gives
\[
 (h_1,h_2,h_3)\equiv
 \big(6(1,1)+(6k_i-1)(659,656)\big)_{i=1}^3\bmod6480,
 \qquad (k_1,k_2,k_3)=(405,0,432).
\]
The replay verifies these finite identities. For each \(i\) find \(\rho_{i,0}\equiv(659,656)\bmod6480\) with \(\det(\rho_{i,0},h_i)=18\), which is solvable by the displayed congruence and \(\gcd(h_{i,Q},h_{i,u})=1\). Put \(s_{i,0}=(h_i+\rho_{i,0})/6\). On the common integer parameter \(t\equiv0\bmod1080\), set
\[
 \rho_i=\rho_{i,0}+6t h_i,\qquad s_i=s_{i,0}+t h_i,\qquad
 \text{bottom}_i=2s_i+216\rho_i.
\]
The determinant \(\det(\rho_i,s_i)=3\) is exact and \(s_i\equiv(1,1)+k_i(659,656)\bmod1080\). Since \(k_i\equiv0\bmod3\), \(s_i\) is primitive. For \(t\to+\infty\), \(s_i/\rho_i\to1/6\), so \(s_i\) is the true nearest primitive origin and its length is a fixed positive fraction of \(\sqrt X\) when the norms are at scale \(X\). The phase and residue pairs obtained from \(216+2k_i\) are respectively \((73,0),(181,0),(181,3)\). The signs in the \(D_\alpha\) comparison are \(+,+,-\).

Put \(C_1=36+(6\cdot216+2)^2\), \(C_2=6+216(6\cdot216+2)\) and \(C_3=1+216^2\). Since \(\rho_i=6s_i-h_i\), the norm polynomial is
\[
 m_i=C_1|s_i|^2-2C_2(s_i\cdot h_i)+C_3D-12 .
\]
With \(u_i=s_i\cdot h_i\), \(D|s_i|^2=u_i^2+9\). The discriminants of \(Dm_i\) and \(D(m_i+24)\) in \(u_i\) are \(-4(2D-3C_1)^2\) and \(-4(2D+3C_1)^2\), because \(C_1C_3-C_2^2=4\). Each sufficiently large split anchor in the original dyad, apart from the fixed exceptional prime set, has two simple roots in the actual \(t/1080\) parameter for either norm. Choose three distinct such anchors and impose one true hit per pencil by CRT.

All three norms have the same leading term \(C_1D t^2\), and their differences are \(O(\sqrt X)\) on the scale in question. To place the witnesses at a given window center one can take \(C_1Dt^2\) in \([Z+2H/5,Z+3H/5]\). The allowed length for \(t/1080\) is \(\asymp H/\sqrt X\), much larger than the product of the three anchors, which is \(O(X^{3b})\). Thus at a shared original real start the three norms and mates lie strictly inside the same physical window. The top heights follow from \(A_i=(36/C_1)(Z+o(X))\), which gives the required high-top range. Their first coordinates differ by \(\gg\sqrt X\) and their anchors are distinct. The original weights are evaluated on these genuine hits. Finally
\[
 \frac{\rho_i}{s_i}=6-\frac1{t+s_{i,0}/h_i}.
\]
The real quotient differences are \(O(t^{-2})=O(1/X)\). Together with the exclusion above this shows the inverse-\(X\) power is sharp in a real native same-start family. It verifies the scale of the microscopic exclusion, without using these few pencils as a surrogate for the full macroscopic mixed mass.

The two positive pencils also show a literal failure of an independent real zero-mode model on the excluded strip. Allow \(t_1,t_2\) to be real on those two lines. For \(t_1\) in a central interval of length \(\asymp H/\sqrt X\), set \(t_2=t_1+\Re(s_{1,0}/h_1)-\Re(s_{2,0}/h_2)\). The real parts of \(t_i+s_{i,0}/h_i\) then agree, so the real quotient difference is \(O(t_1^{-3})\). The real quotient derivative has magnitude \(\asymp t_1^{-2}\) there. An interval of \(t_2\)'s of fixed sufficiently small positive length consequently stays in \(|\theta_2-\theta_1|\le 1/(4X)\). The two norms remain inside the same original cut since these bounded parameter shifts change norms by \(O(\sqrt X)\). This produces real pair area \(\gg H/\sqrt X\). Multiplication by the positive individual root densities on the two native periods would give a strictly positive contribution of order at least \(H/(\sqrt X\,q_1q_2)\) to a model count (the progression factor 1080 is fixed). The corresponding discrete sector has exactly zero live pairs by the Gaussian exclusion, with the same original cutoff and anchors. The two per-line root densities remain valid individually; their use as an independent product inside this microscopic joint cut is the failed step.

## 3. Remaining scale and replay

The bound pays quotient widths \(o(H/(XL))\). It does not buy the remaining logarithm at \(K\asymp H/L\), nor the full natural width \(H/X\). The degree argument uses only the bounded number of anchors per live norm and does not give a reciprocal-log reduction of the degree within these very thin common-time rectangles. Such a reduction, or genuinely signed cancellation outside the paid sector, is still needed. The signed adverse residues were included in the upper bound and do not yield a positive clipped comparison.

Place the exact [pinned upstream verifier](https://github.com/Samsen879/a303656/blob/19dad4590770741f1e084c2637477cedd0a15218/analysis/a303656-gap24-log-scale-transfer-audit/verify.py) in the adjacent sibling directory `a303656-gap24-log-scale-transfer-audit` (the checker verifies its digest). Run `python3 -I -B verify.py` for the fixed integer pencil, exact anchor roots, genuine macroscopic quotient spacing, same real cut and both endpoint atoms. It uses the original rational Brun weight implementation at the pinned sibling digest and checks one actual adverse row separately from the two positive phase rows.

- [Canonical primitive origins](https://github.com/Samsen879/a303656/blob/346505f1d767f72c5d56e10c124d87f16957285b/analysis/a303656-gap24-origin-radius-barrier/PROOF.md), SHA-256 49f1ffa1b3d6e10e42bad1120e3156bc6d9e388f3b35cd8d1b367a90361e910d.
- [Squared-weight start bound and physical endpoints](https://github.com/Samsen879/a303656/blob/19dad4590770741f1e084c2637477cedd0a15218/analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md), SHA-256 9dcef312cd1d38f45789d889dba249ad27c2815713a4f4c9687f0196840d28c2.
