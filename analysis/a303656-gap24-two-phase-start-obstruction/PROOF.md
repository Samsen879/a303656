# Simultaneous Gap-24 starts require cross-phase information

Fix \(C>0\) and \(\beta/2<b<\beta<1/87\). Use \(L=1+\log X,\ W=1+\log L,\ G=\log\log X,\ H=CX^{2/3}\) and let \(B=H/G\). The phases are \(73\) and \(181\bmod216\). The start intervals \(J=[U,V]\subset[X/3,X]\) satisfy
\[
\Delta=V-U\ge C_B X^{5/6+b}L^{46/3}
\]
with fixed \(C_B>0\). We exhibit one deterministic selection for each sufficiently large \(X\) that works for **all** such \(J\), keeps the original signs, weights and labels of its surviving rows, and has a fixed positive fraction of favorable starts in each phase separately. In this selection the simultaneous proportion is \(O(X^{-b}+H/\Delta)\). The selection also has the inherited sharp first and squared thick-count errors relative to half the original densities, uniformly in the original real endpoints. It therefore tests inference from the existing phasewise data. The unselected Boolean problem is unaffected by the construction.

## 1. Original rows and the coupled selection

Each address \(i\) has a primitive top \((Q,u)\equiv(659,656)\bmod1080\), \(0<u<Q\), \(A=Q^2+u^2\in[X/10^6,X/1000]\), bottom \(Qw-uz=6\), first norm \(m_i\), mate norm \(m_i+24\), and genuine split anchor \(q\in[X^b,2X^b)\) with \(q\mid m_i(m_i+24)\). Its original positive hit weight is \(w_q(A)=-y(q)P_q(A)(1-R_q(A)/q)\). The physical support at width \(H\) is
\[
 I_i(J)=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty),
 \qquad a_{0,i}=A+36/A-12 .
\]
The bulk atom is automatic in the given range. We retain it in the exact formulas. First profiles \(F_{\alpha,r}\) use \(r=m_i\bmod5\in\{0,1,3\}\), and square-weight profiles use \(w_i^2\). The ordered comparison uses the original different-top, different-anchor middle band \(B<|m_i-m_j|<H-B\) and \(S_{\alpha,h}-4S_{\alpha,m}=S_{\alpha,0}+S_{\alpha,1}-4S_{\alpha,3}\).

Set \(P=X^{2/3+b}\) and \(C_j=(jP,(j+1)P]\). Choose independent fair bits \(\varepsilon_j\) for the finitely many blocks meeting the norm range. In \(C_j\), retain **every** address of phase \(73\) if \(\varepsilon_j=1\), and **every** address of phase \(181\) if \(\varepsilon_j=0\). All other addresses are absent. The decision uses the first norm and phase only. It keeps together the rows and all anchor labels at the same norm. It does not use a determinant sign or the sign of a Brun expansion term.

If \(jP\le Z\le (j+1)P-H\), the entire norm window \((Z,Z+H]\) lies in \(C_j\), even at equality at either end. At such starts only the assigned phase has retained rows. Thus simultaneous positive retained counts can occur only for
\[
 Z\in \bigcup_j ((j+1)P-H,(j+1)P).
\]
The intersection of this set with any \(J\) has measure \(O(H(\Delta/P+1))\). Since \(H/P=CX^{-b}\), its normalized measure tends to zero uniformly on the stated start intervals.

## 2. The original phasewise inputs survive

For a fixed phase, residue \(r\), anchor \(q\), power \(k=1,2\) and literal interval \(I\subset[X/4,2X]\), let \(N_j\) be the full norm mass in \(I\cap C_j\) with weight \(w_q(A)^k\). Cover a block by \(O(P/H+1)\) intervals of length \(H\) at the native scale. The original unweighted hit count \(O(H/q)\) and \(w_q(A)\ll W/L\) give
\[
0\le N_j\ll P W^k/(qL^k).
\]
The retained sum has expectation \(\frac12\sum_j N_j\), and the sum of squared ranges of its independent block contributions is \(O(XP W^{2k}/(q^2L^{2k}))\). Hoeffding with threshold \(X^{5/6-b/4}/L^k\) bounds the two-sided failure probability by \(2\exp(-c X^{b/2}/W^{2k})\), since \(q\ge X^b\). Interval membership is determined by integer norm cuts, with \(O(X^2)\) distinct choices. Summing the failure probability over both phases, the three residues, the two powers, the literal prime dyad and those cuts is \(o(1)\).

Consequently there are deterministic selections for which the retained norm mass differs from half the full mass by \(O(X^{5/6-b/4}/L^k)\) simultaneously on this entire family. The retained masses have main densities \(\lambda_{\alpha,k,q}/2\), and the extra error is smaller by a power of \(X\) than the inherited balanced error. This proves phasewise thick control also at the new log scales. In particular the anchored \(H\)-moment and all positive short-count upper bounds remain valid under selection by termwise domination. The smaller mean, fixed positivity and original pruning proof are sufficient to recover a favorable fraction phase by phase. The direct longer-interval implication also keeps its order in each phase because the first main coefficient is only halved.

One can preserve the **original favorable thresholds** on a positive fraction of each \(J\) as well. Let \(\mathcal G_\alpha\) be the starts for the unselected pool where \(F_{\alpha,0}+F_{\alpha,1}\ge c_1H/L^2\) and \(S_{\alpha,h}-4S_{\alpha,m}\ge c_2H^2/L^4\), for the uniform fixed constants supplied by the original proof. Thus \(|J\cap\mathcal G_\alpha|\gg\Delta\) for all allowable \(J\). On the interior of a block assigned to \(\alpha\) the selected profiles, comparison, and set of witnessed norms coincide exactly with the unselected ones. To count these starts simultaneously for all \(J\), apply Hoeffding with block ranges
\[
 d_j=|\mathcal G_\alpha\cap J\cap[jP,(j+1)P-H]|,\qquad 0\le d_j\le P,\qquad
 \sum_j d_j^2\le P\Delta .
\]
For error \(\Delta X^{-1/48}\), the failure probability is \(2\exp(-c\Delta X^{-1/24}/P)\). At the shortest permitted scale the exponent grows at least as fast as \(cX^{1/8}\). Union bound over integer endpoint pairs and both phases, then move the real endpoints by at most one each, charging length at most two. One can include integer intervals down to half the stated threshold for this rounding. The same deterministic selection as above can satisfy this event. Since the boundary strips lose \(O(H(\Delta/P+1))\), each phase keeps at least
\[
 \tfrac12|J\cap\mathcal G_\alpha|-O\!\left(\Delta X^{-1/48}+H(\Delta/P+1)+1\right)
 \gg\Delta
\]
at the original thresholds. Positivity and the original anchored moment give the same-order distinct Boolean witnesses on these retained good starts. A pair is counted once per distinct \(m_i\), and the \(O(1)\) norms in the terminal 24 units can be removed when both members are required inside. Simultaneous favorable starts still have the vanishing bound from Section 1.

## 3. Exact cross-phase term and a sufficient missing estimate

For arrays of actual coefficients \(a_i\) in phase \(73\) and \(b_j\) in phase \(181\), including signed ones, define the exact overlap
\[
 \ell_{ij}(J)=
 \big[\min(V,m_i,m_j)-
       \max(U,m_i-H,m_j-H,a_{0,i}+H,a_{0,j}+H)\big]_+ .
\]
The physical mixed integral is \(\sum_{i,j}a_i b_j\ell_{ij}(J)\). Split it into \(T_{\rm same}\) and \(T_{\rm diff}\) depending on whether \(m_i,m_j\) use the same norm block. The complementary assignment of Section 1 gives exact expected mixed integral \(T_{\rm diff}/4\). If both phases use the **same** fair bit at each block, the result is \(T_{\rm same}/2+T_{\rm diff}/4\). Every single-phase marginal law is identical in the two constructions. The difference in mixed integrals is precisely \(T_{\rm same}/2\), with original signed coefficients and physical clipping. This identity is for the specific norm-block selection and does not assert that the full original phases are independent.

For the nonnegative masses \(F_{\alpha,+}=F_{\alpha,0}+F_{\alpha,1}\), the original pointwise upper bound is \(O(HW/L^2)\) by the unweighted short count and the weight bound. In the complementary selection their mixed mean is
\[
 O\!\left((H/L^2)^2W^2(H/P+H/\Delta)\right)=o((H/L^2)^2)
\]
on **every** allowable \(J\), despite the separate positive fractions. A fixed positive simultaneous fraction at the stated two positive-mass thresholds would force this mixed mean to be \(\gg(H/L^2)^2\).

For the actual middle-band comparison, an explicit sufficient additional input is the following mixed positive margin estimate. Write \(\mu_{\alpha,J}\asymp H/L^2\) for the exact unselected first drift of that phase and put
\[
 D_\alpha=F_{\alpha,0}+F_{\alpha,1}-3F_{\alpha,3},\qquad
 U_\alpha(Z)=\min\{1,(D_\alpha(Z)/\mu_{\alpha,J}-1/2)_+\}.
\]
A uniform lower bound \(\mathbb E_J[U_{73}U_{181}]\ge c>0\) in the unselected pool would give a fixed positive fraction of starts with both \(D_\alpha>\mu_{\alpha,J}/2\). Remove the union of the two pruning-exception sets, of total measure \(O(\Delta/G)\). On the remaining common starts the original comparison and Boolean projection apply in each phase. Each marginal \(\mathbb E_J U_\alpha\) is already bounded below by phasewise first and second moments, using \(D_\alpha\ge 3\mu_{\alpha,J}/4\) in the Cauchy–Schwarz argument. In the complementary selection the same marginal lower bound holds with its half-sized drift, while the mixed clipped margin is \(O(H/P+H/\Delta)\). So even at the exact start quantifier the required signed cross-phase dependence is missing from the marginal inputs.

## Replay and scope

Run python3 -I -B verify.py from this directory. The replay uses the standard library and pins the native fixture in the sibling log-scale transfer by SHA-256 0ac039a31eeba75141e099d5df3ce0fa4ef9fc815bbe1511c3cae55f4f78064d. It checks exact mixed integrals by direct time integration and by the overlap identity for all assignments of two adjacent blocks. It also checks genuine simultaneous hits in a crossing window and genuine separate favorable comparisons away from it. These are finite checks of the identities and endpoints. The asymptotic obstruction is the proof above. Neither the selection nor the exact overlap identity decides the full unselected simultaneous-start theorem.

- [Log-scale transfers and original start inputs](https://github.com/Samsen879/a303656/blob/19dad4590770741f1e084c2637477cedd0a15218/analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md), SHA-256 c3004f8dbccd1a1d42cb25f0f8fb1e2f414e370863a29d5634a6fea5f8bf90ca.
- [Original native weight, Boolean moment, and short survivor references](../a303656-gap24-native-boolean-good-starts/PROOF.md), SHA-256 754bad8ba64cc5eb8017e0816663b926606d5a92085e4bd1e310f74c748c1932.
