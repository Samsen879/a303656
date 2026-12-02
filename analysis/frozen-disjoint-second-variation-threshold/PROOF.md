# Leave-two-out threshold control for the disjoint clipping remainder

The disjoint term of #2772 is governed by a simultaneous threshold straddle of two realized survivor masses. The identity below uses the actual shared label law and leaves the two differentiated primes out of the other survival reads. It yields a support test and a separate moment bound. Two exact finite marked controls give zero crossing on every remaining read and persistent crossing on every remaining read, respectively.

The frozen #2646 ledger has a deficit of \(15847906944337/10^{18}\) even with a zero disjoint allowance, when the three other centered terms are charged at their existing absolute bounds. There is no new cap.

## 1. Exact straddle of realized masses

Keep #2772's \(Q,Q_I,q_0\), old address \(\omega\), posterior \(\pi_\omega\), and switch \(\chi=\mathbf1_{d_Z\ge0}\) with \(d_Z=P_Z(bP_{680Q_I}(J-H))\). The split marks \(b=b_5 b_{17}\) remain inside that projection. Write \(\gamma=S_Z/(z c_{\cal P})\) for the original normalization on a nonempty posterior. All labels read their simultaneous residues under the same phase law. Work on \(\chi=1,\gamma>1\) and set \(\tau=1/\gamma\). On the other branch the clipping contribution vanishes.

Fix the Gaussian shift \(\sigma\) and differentiated targets \(t_p,t_q\). After applying the other fresh reads, let \((A,x,y,K)\) be the survivor masses in the cells that read neither of \(t_p,t_q\), just \(t_p\), just \(t_q\), and both. Put \(C=A+x+y\). The total leave-two-out mass is \(C+K\). The old insertion capacity from #2772 is \(s=(C+K-\tau)_+\). Hence after the common cell the capacity is \(v=(s-K)_+=(C-\tau)_+\). For the #2772 disjoint term
\[
   B=\min\{v,x,y,(x+y-v)_+\}
    =\bigl[\min\{x,y,\tau-A,C-\tau\}\bigr]_+ .
\]
When \(C\le\tau\) both expressions vanish. Otherwise \(x+y-v=\tau-A\). Equivalently, writing \(\Delta=C+K-\tau\), \(P=x+K\), and \(Q'=y+K\) for the two cell marginal masses,
\[
                 B=[\min(P,Q',\Delta,P+Q'-\Delta)-K]_+ .
\]
Thus the common cell enters the exact crossing test and the joint label reads cannot be replaced by independent bin masses.

For each \(\ell\ge0\), \(B>\ell\) means exactly that
\[
        x>\ell,\quad y>\ell,\quad A<\tau-\ell,\quad C>\tau+\ell .
\]
The last two tests must hold in the same realized survivor state. A support certificate may force \(B=0\) by covering every remaining read by one of \(A\ge\tau\) and \(C\le\tau\).

## 2. Conditional moment bound with the actual correlations

The second-variation integral in #2772 supplies the probability law \(2(1-\theta)\,d\theta\) on \([0,1]\). Given \(\theta\), each other CRT target \(r\) uses the original density \(1+\theta u_{r,\sigma}(t_r)\) relative to uniform, where
\[
    u_{r,\sigma}(t_r)=1/r-\mathbf1_{t_r=\sigma\bmod r}.
\]
Use this mixture to compute the law of \((A,C,x,y)\). Its \(\theta\) moments are \(\mathbb E\theta^j=2/((j+1)(j+2))\). The same mixture applies to all four \(p,q\) target slots for a fixed \(\sigma\).

For a fixed remaining \(r\), let
\[
 \rho_r(h;\theta)=\frac{1+\theta(1/r-\mathbf1_{h_r=\sigma\bmod r})}{r}
\]
be the probability that label \(h\) is rejected at that read, conditional on \(\theta\). The single and ordered-pair survival kernels conditional on \(\theta\) are exactly
\[
 \prod_r (1-\rho_r(h;\theta)),\qquad
 \prod_r\bigl(1-\rho_r(h;\theta)-\rho_r(h';\theta)
             +\mathbf1_{h_r=h'_r}\rho_r(h;\theta)\bigr).
\]
The products range only over the other fresh reads. For the second formula, equal reads share a single excluded target. Distinct reads exclude both targets. The CRT target law factors at fixed \(\theta\) and the label addresses keep their actual correlations. Summing the kernels with the posterior masses in the exact cells gives all first and second moments. Polynomial integration in \(\theta\) is exact. Repeated label values retain their label weights.

For any vector \(\lambda\) of four nonnegative coordinates summing to one, define
\[
 L_\lambda=\lambda\cdot(x,y,\tau-A,C-\tau).
\]
The exact straddle identity gives \(B\le(L_\lambda)_+\). Let \(\mu\) and \(v\) be its mean and variance under the above mixture. Then
\[
 \mathbb E B\le\frac{\mu+\sqrt{\mu^2+v}}2,\qquad
 \Pr(B>\ell)\le \frac{v}{v+(\ell-\mu)^2}\quad(\ell\ge0,\ \ell>\mu).
\]
The first bound follows by writing \(L_+=(L+|L|)/2\) and applying Cauchy–Schwarz. The second follows from \(B>\ell\Rightarrow L_\lambda>\ell\) and the one-sided variance inequality. For completeness, if \(d=\ell-\mu>0\), apply Markov to \((L_\lambda-\mu+v/d)^2\) with threshold \((d+v/d)^2\) to obtain the displayed bound. If \(v=0\), use the deterministic variable. Without a mean separation \(\ell>\mu\), the indicated one-sided argument gives no suppression.

The support test and moment bound also apply after conditioning on any specified other reads. The \(\theta\) density is then multiplied by their actual density factors and renormalized. The remaining kernels still hold conditional on \(\theta\). This operation preserves the target law and accommodates a finite partition into support or moment tests.

## 3. Insertion into the signed contrast and scope

For each \(\sigma,p,q\), let \(\overline B(t_p,t_q)\) denote the exact interpolation average and let \(U(t_p,t_q)\ge\overline B(t_p,t_q)\) be any nonnegative bound from the tests. With the #2772 centered contrast,
\[
\begin{aligned}
 -\mathbb E_{t_q}U(\sigma_p,t_q)-\mathbb E_{t_p}U(t_p,\sigma_q)
 &\le \mathscr C_{\sigma,pq}\overline B\\
 &\le U(\sigma_p,\sigma_q)+\mathbb E_{t_p,t_q}U .
\end{aligned}
\]
The order of the interpolation average and contrast can be exchanged because the other-target law depends on \(\sigma,\theta\) and has neither \(t_p\) nor \(t_q\) as an input. The weight of each pair in the full disjoint term is \(1/(pq)\) after the interpolation average. For a lower signed bound the positive finite shift law uses the lower contrast bound, and the subtracted eventual shift law uses the upper one. The marked weights \(ab\,\nu_{q_0}(\omega-\sigma)\) and switch factor \(\chi\gamma\) stay in place. This is an evaluation tool for the disjoint term only.

The physical labels retain every literal occurrence of \(\sigma=3^c+5^d\). The original half-open remainder window is \((X-\sigma,2X-\sigma]\), with upper closed-disk count minus lower closed-disk count. Since each shift is integral, its denominator is \(\lfloor2X-\sigma\rfloor-\lfloor X-\sigma\rfloor=\lfloor2X\rfloor-\lfloor X\rfloor\). The frozen interval, original physical transfer, head, raw square, and low-history payments remain those of #2646 and #2761.

## 4. Two finite marked controls

Take \(X=457/4\) and the literal \(4\times3\) rectangle, including both occurrences of shift 28. The integer denominator is 114. For shift 28 the actual endpoint floors are 86 and 200. The original #2761 marks at low class \(12\bmod216\), represented by 228 in this window, give \(d_Z=2040961/10404000>0\). Thus the exact switch is active in this finite model.

Use the finite fresh panel \((7,19,43)\) at phase \((0,0)\). The shared exponent law has \(63\times7=441\) phase labels. Both marginal orders are for the product modulus, from bases \(9\) and \(5^{18}\). The replay keeps all label occurrences and evaluates \(1/\gamma\) using the original threshold formula at the control state \(S_Y=S_Z=\kappa=1\). With just one remaining read in either example its interpolated target probability is the exact law at \(\theta=1/3\).

### Zero crossing even though the means straddle

Differentiate the pair \(19,43\) at the literal shift \(\sigma=2\), leaving the mod-7 read. The four prior cell counts in order neither, just \(q\), just \(p\), both are \((380,12,46,3)\). The exact survivor support is

| Mod-7 target | \(441 A\) | \(441 C\) |
|---:|---:|---:|
| 0, 1, 4, 6 | 380 | 438 |
| 2 | 288 | 294 |
| 3 | 233 | 291 |
| 5 | 239 | 291 |

Since \(294/441<\tau<380/441\), each possible read has \(A\ge\tau\) or \(C\le\tau\). This is exact support exclusion for every \(\theta\). Yet the interpolation-averaged means are \(\mathbb E A=16048/21609<\tau<18586/21609=\mathbb E C\), and \(\mathbb E x,\mathbb E y>0\). Every allowed \(\lambda\) thus has \(\mu>0\), so the above Cantelli test at level zero supplies no suppression. The support calculation establishes \(B=0\) directly.

### Persistent crossing under every remaining read

Differentiate the pair \(7,19\) at literal shift \(\sigma=26\), leaving the mod-43 read. The exact prior cell counts in the same order are \((245,49,147,0)\). All 43 remaining reads give \(B=y\in[47/441,1/9]\), and the interpolation-averaged value is \(265519/2446227>97/(100\cdot9)\). Thus an extra remaining read gives no general small crossing probability. These controls are finite and marked. They do not assert a sign for the full disjoint contribution in the frozen large-window ledger.

The replay verifies the active switch, both floors and all literal shifts, the realized support in both cases, and agreement of all 16 ordered-cell second moments with the direct target counts for each case.

## 5. Exact deficit with zero disjoint allowance

The existing undoubled allowances are

| Frozen centered term | Ticks at scale \(10^{-18}\) |
|---|---:|
| Joint affine degree one and clipping first variation, #2775 | 15559390726488 |
| Common-label clipping term, #2772 | 7200000000000 |
| Affine higher degrees, #2761 | 14400000000000 |
| Total | 37159390726488 |
| Safe centered tolerance after the old low and physical transfer charges, #2761 | 21311483782151 |

Even with a zero disjoint allowance, these charges leave an exact deficit of 15847906944337 ticks, before the physical square's factor of two. This is an obstruction to closing the ledger with the displayed absolute charges. It does not give the actual sign of any large-window term. No numerical optimization or cap change enters this package.
