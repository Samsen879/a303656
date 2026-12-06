# A303656 degree-one affine pairing in the #2646 safe row

For every real \(2^{290000000}\le X\le2^{293000000}\), in the original #2646 safe calculation,
\[
   |C_1|<\frac{15559390726488}{10^{18}} .
\]
This is the undoubled degree-one bound. The \(144/10^7\) high-degree bound from #2761 remains a separate input. The remaining combined allowance in that ledger is \(6911483782151/10^{18}\) for the negative part of \(C_1+C_{\rm clip}\). Even with \(C_{\rm clip}=0\), the present degree-one bound exceeds the allowance by \(8647906944337/10^{18}\). This increment carries no new cap.

All cited inputs are included under inputs/, with immutable repository paths, revisions or audit-source identification, and exact byte hashes in SOURCES.json. The replay verifies the new arithmetic and controls. The original analytic moments and #2646 physical transfer are frozen inputs.

## 1. Original normalization, with the two physical endpoints

Work on the full #2646 \(Q\), with uniform target residue and its original signed factor \(Q_I\). Put
\[
   Z=2^{26},\qquad
   q_0=64\cdot27\cdot5\cdot17\!
           \prod_{\substack{7\le r\le Z\\r\equiv3\bmod4\\r\ {\rm prime}}}r,\qquad
   {\cal P}=\{p\mid Q_I:p>Z,\ p\ {\rm prime}\}.
\]
Let \(\omega\) be the target modulo \(q_0\). The original adaptive parameters \(a=1/T\), \(z=T/(\lambda\kappa)\), the chosen phase, and the mark \(b=b_5b_{17}\in[0,1]\) are measurable at that address. Let \(\mu_\omega\) be the unmasked uniform law of the genuine shared phase \(3^{c_0+2u}+5^{d_0+18v}\). Its posterior given the original low survivor mask is \(\pi_\omega\); write \(\pi_{\omega,p}(t)\) for its residue masses at \(p\). Let \(Y(t)\) be the posterior fresh survival probability, \(c_{\cal P}=\prod_{p\in{\cal P}}(1-1/p)\), and \(\gamma=S_Z/(zc_{\cal P})\). At zero posterior mass set \(\gamma=0\). The frozen affine score is \(g_0=1-\gamma Y\).

Check the sign and normalization directly from #2761. Conditional on one shared phase label \(h\), the normalized fresh factor at \(p\) is \(1+(1-p\mathbf1_{t=h})/(p-1)\). Its linear contribution to \(g_0\) is
\[
   \frac{\gamma c_{\cal P}p}{p-1}\bigl(\pi_{\omega,p}(t)-1/p\bigr).
\]
With \(D=J-H\) for the original Gaussian modular profiles, define
\[
 D_p=P_{q_0p}D-P_{q_0}D,\qquad
 G_p=ab\,\frac{\gamma c_{\cal P}p}{p-1}
                   \bigl(\pi_{\omega,p}(t)-1/p\bigr).
\]
Here \(P_d\) is uniform conditional expectation onto the target modulo \(d\). Both \(G_p\) and \(D_p\) are functions on \(q_0p\) of zero conditional mean in \(t\bmod p\). This gives the exact equality
\[
   C_1=\sum_{p\in{\cal P}}\langle D_p,G_p\rangle_Q .
\]
It retains the same marks and posterior as #2761. It uses only the affine term, so the original clipping switch and low pairing keep their existing allocations.

For a literal Gaussian shift \(\sigma\), projection of the full \(p^e\)-density to \(p\) yields \(\nu_p(t-\sigma)=1+1/p-\mathbf1_{t=\sigma}\). Its centered value pairs with \(p(\pi_{\omega,p}(t)-1/p)\), under the uniform mean in \(t\), as
\[
 \frac1p\sum_t\bigl(1/p-\mathbf1_{t=\sigma}\bigr)
                 p\bigl(\pi_{\omega,p}(t)-1/p\bigr)
 =-\bigl(\pi_{\omega,p}(\sigma)-1/p\bigr).
\]
Multiplication by \(\gamma c_{\cal P}/(p-1)\), and summing the actual low weighted difference of shift laws, recovers exactly the negative shift-side formula of #2761. The factor \(p\) on the target side cancels with the uniform \(1/p\); no factor of two enters \(C_1\). The physical square retains cross term \(-2C_1\).

For the literal rectangle,
\[
 L_j(X)=\left\lfloor\frac{(99/100)\log X-\log4}{\log j}\right\rfloor+1,\quad j=3,5.
\]
Every occurrence of \(\sigma=3^c+5^d\) is used. The physical norm count is in \((X-\sigma,2X-\sigma]\); subtracting the two closed disk counts excludes equality at the lower endpoint and includes it at the upper endpoint. Both shifted floors differ by \(N_X=\lfloor2X\rfloor-\lfloor X\rfloor\), since \(\sigma\) is integral. The physical transfer of #2646 keeps those endpoints, that denominator and the full moduli. The present estimate concerns a term of its modular pairing, with no change to physical errors, raw or head payments.

## 2. Posterior bound and cancellation of complete cycles

For each fresh \(p\), use
\[
 m_p=\max(\operatorname{ord}_p9,\operatorname{ord}_p(5^{18})).
\]
After freezing the other exponent, prescribing the actual sum residue fixes at most one class on the chosen axis. Its unmasked atom is at most \(1/m_p\). The #2761 domination
\(\gamma\,d\pi_\omega\le(C_*/z)\,d\mu_\omega\), together with \(C_*<25/7\), \(\gamma<10/7\) and \(c_{\cal P}p/(p-1)\le1\), implies
\[
 \|G_p\|_2^2
 \le \mathbb E_\omega[a^2\gamma^2 p^{-1}(\textstyle\sum_t\pi_{\omega,p}(t)^2-1/p)]
 \le \frac{M}{p\,m_p},\qquad
 M=\frac{250}{49}\frac{31}{100}\lambda^{-2},\quad
 \lambda=\frac{320000}{31734567}.
\]
Indeed \(\gamma^2\sum_t\pi_{\omega,p}(t)^2\le(250/49)/(zm_p)\) and
\(a^2/z=1/(\lambda^2\kappa^2z^3)\le1/(\lambda^2\kappa^2S_Y^3)\). The frozen safe input \(K_{32}=\mathbb E[\kappa^{-2}S_Y^{-3}]<31/100\) is the moment used here. This is distinct from \(K_{42}\) in the preceding increment.

Let \(\delta_d\) be the finite-minus-eventual **counting** shift law modulo \(d\). The only denominators in \(D_p\) are \(kp\) for \(k\mid q_0\). At primitive denominator \(kp\), the Gaussian squared Fourier multiplier is \(w(k)/(kp)^2\), with \(w(k)=1,0,4\) according as \(k\) is odd, is \(2\bmod4\), or is divisible by \(4\). The additive probability law uses its unnormalized Fourier sum, so its squared Fourier mass at denominator \(kp\) is at most \(kp\|\delta_{kp}\|_{\ell^2}^2\). Consequently
\[
     \|D_p\|_2^2\le\frac1p\sum_{k\mid q_0}\frac{w(k)}k
                                      \|\delta_{kp}\|_{\ell^2}^2.
\]
The outer \(p^{-1}\) is the only fresh-prime normalization in this inequality.

On \(kp\), axis \(j\) has actual eventually distinct cycle of size \(s\) after \(e_j\) preperiod entries. Replace those entries by the eventual law of the same weight \(e_j/L_j(X)\). The resulting probability law is a two-level mixture as in #2529. Complete cycles cancel exactly against the eventual law. Writing \(r=(L_j(X)-e_j)\bmod s\), the cyclic counting energy is
\[
                  \frac{r(1-r/s)}{L_j(X)^2}.
\]
The #2529 convolution theorem adds the two cyclic energies with coefficient one. The replaced entries contribute at most \(\sqrt2(e_3/L_3(X)+e_5/L_5(X))\) to the norm by the triangle inequality and convolution with probability laws. Here \(e_3\le3,e_5\le1\), since \(v_3(q_0)=3,v_5(q_0)=1\) and \(p>Z\).

## 3. Directed reciprocal-order allocation

The code verifies \(\ell_3=180000000,\ell_5=123000000\) as lower bounds on \(L_j(X)\) throughout the interval. Put \(B=2350/119\), the #2761 upper bound for \(\sum_{k\mid q_0}w(k)/k\). For each \(k\mid q_0\) up to 4096, let \(s_j(k)\) be the exact eventual period of base \(j\) modulo \(k\). The period on \(kp\) is an LCM and is at most \(s_j(k)v_jm_p\), where \(v_3=2,v_5=18\), since the raw orders divide these multiples of the two phase orders. Define
\[
 E_j(m)=\frac1{\ell_j}\left[B-
       \sum_{\substack{k\mid q_0\\k\le4096}}\frac{w(k)}k
       \left(1-\frac{s_j(k)v_jm}{4\ell_j}\right)_+\right],\qquad
 \epsilon=\sqrt{2B}\left(\frac3{\ell_3}+\frac1{\ell_5}\right).
\]
The exact cyclic energy is at most the minimum of \(1/L_j(X)\) and \(s/(4L_j(X)^2)\). Apply that minimum on the included 1883 divisors and pay \(1/\ell_j\) on the rest. Then take the weighted counting-norm triangle inequality for the single transient allowance. It follows that
\[
   \|D_p\|_2\le p^{-1/2}(\sqrt{E_3(m_p)+E_5(m_p)}+\epsilon)
\]
and
\[
   |C_1|\le\sum_p\frac{R(m_p)}p,\qquad
   R(m)=\sqrt{M/m}\,(\sqrt{E_3(m)+E_5(m)}+\epsilon).
\]
Indeed \(E_j(m)/m\) is a sum of a nonnegative multiple of \(1/m\) and positive multiples of \(\min(1/m,\text{constant})\), so \(R\) is nonincreasing. For an odd order \(g=\operatorname{ord}_p9\), each such prime divides \(9^g-1\) and exceeds \(Z\). Therefore the reciprocal mass in that \(g\) is at most
\[
     \frac{g\log 9}{Z\log Z}<\frac{11g}{90Z}.
\]
Since \(m_p\ge g\), bound the sum by filling capacities \(11g/(90Z)\) in increasing odd \(g\) until the frozen total reciprocal budget \(1/50\) is exhausted. This uses an upper allocation over all allowed prime orders. It assumes no independence of the two orders. The last partially filled order is 6627. Floors on the positive rebates and ceilings on the square roots give the final integer upper bound \(15559390726488\) in \(10^{-18}\) units. All operations in the replay are directed exact rational operations.

## 4. Frozen-prime obstruction after convolution

Take \(p=81944351\). The replay proves primality and \(\operatorname{ord}_p3=r=24461=61\cdot401\) by trial division, a modular power and the two proper-prime factor tests. Thus \(p\) divides the original \(L_3(27225)\) of #2591. It is below \(2^{28}\) and \(2^{29}\) and survives the whole-prime cuts of #2597, #2606 and #2623. #2614 inherits the thinned modulus and #2646 uses the frozen #2623 modulus. Since \(p\equiv3\bmod4\) and \(p>Z\), it is fresh. The source chain is included.

Let \(L=7451r=182258911\) and \(X=(4\cdot3^{L-1})^{100/99}\). Exact log brackets put \(\log_2X\) strictly between 290000000 and 293000000. This real point is on the literal base-3 entering boundary and \(L_3(X)=L\). Because \(L\) is divisible by \(r\), its raw base-3 marginal modulo \(p\) exactly equals the eventual marginal.

On \((1\bmod4,3^i\bmod p)\) the finite-minus-eventual base-3 mass is \((-1)^i/(2L)\). On \((3\bmod4,3^i\bmod p)\) it is the opposite. In fact the \(7451\) indices \(i+kr\) alternate parity, and their even-minus-odd count is \((-1)^i\). The difference vanishes for \(t\bmod p\) outside the base-3 orbit. It factors over \(4,p\) as a nonzero old function supported with signs \(+,-\) at \(1,3\), times a rational nonconstant fresh vector. The old factor has nonzero primitive frequency modulo 4. For any rational vector on \(\mathbb Z/p\), vanishing of its Fourier coefficient at a nontrivial frequency forces it to be constant. Indeed its polynomial of degree at most \(p-1\) is divisible by the minimal polynomial \(1+x+\cdots+x^{p-1}\), whose irreducibility follows by the Eisenstein shift. This proves a nonzero primitive \(4p\) coefficient.

The exact telescope \(J-H\) contains the base-3 discrepancy convolved with the eventual base-5 law and the Gaussian kernel. The eventual base-5 law has residue 1 mod 4 and its \(p\)-law has rational unit support, so its multiplier is nonzero at these primitive frequencies by the same polynomial argument. The primitive Gaussian squared multiplier at \(4p\) is \(4/(4p)^2>0\). Thus this branch still has a nonzero \(4p\) mode after both convolutions. The assertion concerns that branch. It gives no sign for its pairing with the full frozen posterior and makes no claim about cancellation with the other telescope branch.

## 5. Finite marked mod-7 pairing check

For \(X=650000000+1/4\), the literal lengths are 18 and 12 and the integer denominator is 650000000. At \(p=7\) the literal law, the corresponding cyclic-prefix law starting at the two preperiods, and the eventual law have the same shift marginal. The augmented old modulus is \(64\cdot27\cdot5\cdot17\). Use phase \((0,0)\) and the exact #2761 mod-5 and mod-17 marks. At low classes 12 and 116 modulo 216, the \(p=7\) pairing values divided by \(a\gamma c_{\cal P}/(p-1)>0\) are

| Class | Literal prefix | Cyclic prefix |
|---|---:|---:|
| 12 | \(-198851/122897250\) | \(586/32531625\) |
| 116 | \(70828801/10112688000\) | \(-6596137/3539440800\) |

The replay checks both representatives are in the same window, the floor difference for each shift, and agreement of the direct target projection with the negative shift-side normalization of #2761. This is a finite marked control. It supplies neither an estimate at a frozen large \(X\) nor the sign of the total \(C_1\).
