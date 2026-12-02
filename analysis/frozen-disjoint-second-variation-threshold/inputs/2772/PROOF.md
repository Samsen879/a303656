# A303656 clipping decomposition in the frozen #2646 safe row

For every real \(2^{290000000}\le X\le2^{293000000}\), the exact modular clipping term of #2761 splits into its first variation, a common-label remainder, and a disjoint-label threshold-crossing remainder. The common-label contribution has
\[
              |C_{\rm common}|<72/10^7 .
\]
This is an undoubled bound for one part of \(C_{\rm clip}\). The first variation and disjoint-label remainder remain unpaid by this increment. The included marked \(7\times19\) check shows both signs for the disjoint term with the switch active, as well as an inactive control. No new whole-window cap follows.

The source pins and exact byte hashes are in SOURCES.json. #2761 is pinned at 5b10bd057c51dcbfc0fe87fe9ffe247f73ba025c and #2767 at 7fd8b698f2bde28bc2878f742ce936a6373f1f6f. The full #2646 physical transfer is an inherited input.

## 1. Frozen normalization and physical scope

Use the full \(Q,Q_I\) and the augmented low modulus
\[
 q_0=64\cdot27\cdot5\cdot17
     \prod_{\substack{7\le p\le Z,\ p\ {\rm prime}\\p\equiv3\bmod4}}p,
 \quad Z=2^{26},\qquad
 \mathcal P=\{p\mid Q_I:p>Z,\ p\ {\rm prime}\}.
\]
The uniform expectation on \(Q\) is \(\mathbb E_Q\). Write \(\omega=n\bmod q_0\) and let \(P_0\) be uniform conditional expectation at \(\omega\). Also keep \(Q^\star=680Q_I\), the unaugmented low projection \(P_Z\), and
\[
 a=1/T,\quad z=T/(\lambda\kappa),\quad b=b_5b_{17}\in[0,1],\quad
 V_Q=ab(J-H),\quad d_Z=P_Z(bP_{Q^\star}(J-H)),\quad
 \chi=\mathbf1_{d_Z\ge0}.
\]
In particular the marks are inside the original low switch projection. The chosen phase, the marks, and the switch are all fixed when \(\omega\) is fixed.

Let \(\mu_\omega\) be the unmasked common-exponent phase law and \(\pi_\omega\) its exact posterior on labels surviving the old history. A label reads its simultaneous residues at every fresh prime. Put \(c_{\cal P}=\prod_{p\in{\cal P}}(1-1/p)\), \(\gamma=S_Z/(z c_{\cal P})\), and let \(Y(t)\) be the posterior mass surviving the remaining fresh reads. At zero posterior mass use \(\gamma=0\). The score is \(g_0+\chi(\gamma Y-1)_+\) with \(g_0=1-\gamma Y\). Thus
\[
 C_{\rm clip}=\langle V_Q-P_0V_Q,\chi(\gamma Y-1)_+\rangle_Q .
\]
The clipping contribution vanishes at \(\gamma\le1\) or \(\chi=0\). Where \(\gamma>1\), put \(d=1-1/\gamma\). If \(A_p(t_p)\) is the subset of labels whose shift equals \(t_p\bmod p\), the normalized hinge is
\[
 h_\omega(t)=\bigl(d-\pi_\omega(\textstyle\bigcup_{p\in{\cal P}}A_p(t_p))\bigr)_+ .
\]
The clipping score is \(\chi\gamma h_\omega\).

Every literal occurrence of the shift \(\sigma=3^c+5^d\) is retained. In the physical transfer the two closed-disc counts produce the original half-open remainder window \((X-\sigma,2X-\sigma]\). The individual shift is integral, so the difference of floors is
\[
       N_X=\lfloor2X-\sigma\rfloor-\lfloor X-\sigma\rfloor
           =\lfloor2X\rfloor-\lfloor X\rfloor .
\]
The physical weighted term uses \(V_X=ab(Y_X-H)\) on that denominator, with \(Y_X\) the literal Gaussian representation average. The #2646 mixed transfer and all head, raw, and low payments keep their original values. The signed physical square uses the negative cross term, so \(C_{\rm clip}\) enters with multiplier \(-2\). The affine \(C_1\) bound \(15559390726488/10^{18}\) in #2767 and the affine high-degree bound \(144/10^7\) in #2761 refer to \(g_0\). This proof does not reuse either as a clipping payment.

## 2. Exact interpolation

Use the signed Gaussian shift weights
\[
 \eta_\sigma(\omega)=a(\omega)b(\omega)\nu_{q_0}(\omega-\sigma)
                         (m_J-m_H)(\sigma)
\]
for the literal finite and eventual probability laws \(m_J,m_H\) on \(Q\). The original fresh read is the mod-\(p\) unit-part gate. The marginal of the full \(p^e\) Gaussian density on this target coordinate is \(\nu_p(t_p-\sigma)=1+1/p-\mathbf1_{t_p=\sigma\bmod p}\). This marginal follows by counting the lifts of both square coordinates. The Gaussian target coordinates factor by CRT conditional on \(\sigma\), while the label’s coordinates retain their common posterior.

Put \(u_{p,\sigma}(t_p)=1/p-\mathbf1_{t_p=\sigma\bmod p}\) and define the polynomial
\[
 F_\sigma(\theta)=\mathbb E_t h_\omega(t)
                     \prod_{p\in\mathcal P}(1+\theta u_{p,\sigma}(t_p)).
\]
For \(0\le\theta\le1\) these factors are nonnegative densities of mean one. The exact centered pairing is
\[
 C_{\rm clip}=\mathbb E_\omega\chi\gamma\sum_\sigma\eta_\sigma
                             (F_\sigma(1)-F_\sigma(0)).
\]
Projection onto the variables used by the test gives this equality on the full \(Q\).

Apply \(F(1)-F(0)=F'(0)+\int_0^1(1-\theta)F''(\theta)\,d\theta\). The first variation keeps the actual hinge. In its \(p\)-summand fix the other Haar targets. Let \(s\) be the positive part of the capacity left after those reads and \(w_t\) the posterior mass in bin \(t\bmod p\) among labels unaffected by them. The summand is
\[
       \frac1p\mathbb E_{-p}\bigl[
            \min(s,w_{\sigma\bmod p})-\mathbb E_{t\bmod p}\min(s,w_t)\bigr].
\]
Indeed the hinge for that target is \(s-\min(s,w_t)\), and \(u_{p,\sigma}\) has mean zero. This first variation belongs to clipping and is distinct from the affine \(C_1\) of #2767.

For a differentiated pair \(p,q\), fix the other targets under their \(\theta\)-densities. Let \(s=(d-\pi_\omega(U))_+\) where \(U\) is the union of their rejected labels. For the two current rejection bins after excluding \(U\), write \(k\) for their common mass and \(x,y\) for their two private masses. Let \(v=(s-k)_+\). The pair insertion difference is
\[
\begin{aligned}
 (s-k-x-y)_+-(s-k-x)_+-(s-k-y)_++s&=O+B,\\
 O=\min(s,k),\qquad B&=\min\{v,x,y,(x+y-v)_+\}.
\end{aligned}
\]
For \(k\ge s\) only the last \(s\) survives. For \(k<s\) subtract \(k\) from the capacity and use
\((v-x-y)_+-(v-x)_+-(v-y)_++v=\min\{v,x,y,(x+y-v)_+\}\), checked by comparing each of \(x,y,x+y\) to \(v\). The disjoint term is positive exactly when \(v,x,y>0\) and \(x+y>v\). Private labels in the two bins necessarily have different actual shift values, since equal shifts would have identical reads.

Define the uniform centered contrast
\[
 \mathscr C_{\sigma,pq}G=
 G(\sigma_p,\sigma_q)-\mathbb E_{t_q}G(\sigma_p,t_q)
 -\mathbb E_{t_p}G(t_p,\sigma_q)+\mathbb E_{t_p,t_q}G .
\]
Here \(\sigma_p=\sigma\bmod p\). The two factors \(u_{p,\sigma}u_{q,\sigma}\) apply this contrast with coefficient \(1/(pq)\). The contrast kills every term independent of one of the two targets, so it is the same on the hinge and on its pair insertion difference. Thus the terms \(C_{\rm common},C_{\rm disjoint}\) use \(\mathscr C O,\mathscr C B\) respectively, summed over \(p<q\) with coefficient \(2/(pq)\), with the remaining \(\theta\)-densities and integrated against \(1-\theta\). This gives the announced decomposition exactly. A degree \(j\ge2\) has integrated pair multiplicity \(2\binom j2\int_0^1(1-\theta)\theta^{j-2}\,d\theta=1\).

## 3. Common-label bound on both signed parts

Denote the #2761 simultaneous-atom order by
\[
 H(p,q)=\max\bigl([\operatorname{ord}_p9,\operatorname{ord}_q9],
      [\operatorname{ord}_p(5^{18}),\operatorname{ord}_q(5^{18})]\bigr),
\]
where brackets are LCM. Under \(\mu_\omega\) a prescribed pair of residues has mass at most \(1/H(p,q)\), by fixing the other exponent on either axis. The #2761 posterior normalization \(\gamma\,d\pi_\omega\le(C_*/z)\,d\mu_\omega\) holds under the surviving-label mask. Since \(0\le O\le k\), we obtain
\[
 -\frac{C_*}{z}\left(\frac1p+\frac1q\right)
 \le \gamma\mathscr C_{\sigma,pq}O
 \le \frac{C_*}{z}\left(\frac1{H(p,q)}+\frac1{pq}\right).
\]
For the upper direction the two positive slots are the matched atom, bounded by \(1/H(p,q)\), and the fully averaged atom, of mass at most \(1/(pq)\). For the lower direction the two negative slots each average one coordinate, giving at most \(1/p\) and \(1/q\). All bounds are for the same posterior, and are uniform in the other targets and \(\theta\).

To see how the two signs are paid, put
\[
 S_+=\sum_{p<q}\frac1{pq}\left(\frac1{H(p,q)}+\frac1{pq}\right),
 \qquad
 S_-=\sum_{p<q}\frac1{pq}\left(\frac1p+\frac1q\right).
\]
After integration, \(2\int_0^1(1-\theta)d\theta=1\). Write \(J_0=P_0J,\ H_0=P_0H\). The nonnegative \(m_J\) part uses the lower endpoint for a lower bound, and the subtracted \(m_H\) part uses the upper endpoint. For an upper bound their roles reverse. This gives explicitly
\[
 -C_*\mathbb E_\omega\!\left[\frac{\chi ab}{z}(J_0S_-+H_0S_+)\right]
 \le C_{\rm common}\le
 C_*\mathbb E_\omega\!\left[\frac{\chi ab}{z}(J_0S_++H_0S_-)\right].
\]
In each direction both signed measures are included, and each coefficient uses one positive Gaussian profile.

Since \(p,q>Z\) and \(\sum_{p\in{\cal P}}1/p<1/50\), the cited #2761 reciprocal bound gives
\[
 S_++S_-\le
   \sum_{p<q}\frac1{pqH(p,q)}
      +\frac{(1/50)^2}{2}\left(\frac2Z+\frac1{Z^2}\right)
   <553/10^{11}.
\]
The included #2761 proof supplies the order-capacity and layer integral behind this estimate. The exact replay repeats its rational comparison. The same source gives \(\|J_0\|_2,\|H_0\|_2\le\sqrt{20}\), \(C_*<25/7\), and \(\|a/z\|_2\le\lambda^{-1}\sqrt{2/3}\) with \(\lambda=320000/31734567\). Cauchy on each of the two profiles and \(0\le\chi b\le1\) now yield
\[
 |C_{\rm common}|<
     \frac{25}{7\lambda}\sqrt{\frac{40}{3}}\,\frac{553}{10^{11}}
     <\frac{72}{10^7}.
\]
The replay performs the final outward comparison by squaring. This is the common-label term of the clipping remainder, outside the affine budgets.

## 4. Finite marked control and switch

The control has \(X=457/4\), \(N_X=114\), the literal \(4\times3\) rectangle with both copies of shift 28, fresh gates 7 and 19, and exact old marks from #2761. The exponent phase is \((0,0)\). At the control state \(S_Y=S_Z=1,\kappa=1\), the frozen threshold formula gives \(z=A_0+\beta\), hence \(\gamma=1/[c_{\cal P}(A_0+\beta)]>1\). For each low class modulo 216 the replay calculates \(d_Z\) from the same weighted shift difference with both marks and uses \(\chi=\mathbf1_{d_Z\ge0}\). The values below are divided by the positive class factor \(a\gamma\).

| Low class | \(d_Z\) | \(\chi\) | Common-label term | Disjoint-label term |
|---|---:|---:|---:|---:|
| 12 | \(2040961/10404000\) | 1 | \(11161307527/57498215796000\) | \(-857791019/28749107898000\) |
| 116 | \(14993/277440\) | 1 | \(16111610987/201243755286000\) | \(8056596757/201243755286000\) |
| 146 | \(-39802159/374544000\) | 0 | 0 | 0 |

The three classes have representatives \(228,116,146\) in the same physical window. For shift 28 the endpoint floors are 86 and 200. The replay compares the direct Gaussian tilt with the derivative decomposition at all 133 target corners. There are 18 positive disjoint insertion entries. In particular \(\sigma=26=3^0+5^2\) reads \((5,7)\), where the two rejection bins have no common label and \(B=1/9\). The first two table rows show that the centered disjoint contribution can have either sign under the actual switch in this finite control. They do not supply a sign in the frozen large-window problem.
