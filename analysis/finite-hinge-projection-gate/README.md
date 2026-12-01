**The divisor \(m=16{,}632=8\cdot27\cdot7\cdot11\) gives an exact low-mode certificate at the actual \(s=98\) soft threshold.** Its anchor contribution is identically zero, and its lifted low-mode contribution costs less than \(10^{-4}\) tick for every real \(X\ge2^{2^{98}}\). The obstruction is in the complementary term. With the current certified norm and head bounds, the projection inequality still charges more than **460 million ticks** for every divisor \(m\le2^{80}\). The \(s=98\) ledger has only **45,320,038 ticks** available for that term.

### Exact certificate on the native divisor

The complete power orbits modulo \(16{,}632\) have preperiod and period \((3,30)\) for base 3 and \((0,90)\) for base 5. Using the literal joint label law and the Gaussian kernel, exact enumeration gives
\[
\min H_m=\frac{267}{550},\qquad
\max H_m=\frac{356}{231},\qquad
\|\nu_m\|_\infty=\frac{256}{77}.
\]
Thus \((1-H_m/t)_+=0\) at the certified threshold \(t=t_*\), which is below \(5\cdot10^{-6}\). The anchor \(\langle e_m,(1-H_m/t)_+\rangle\) is exactly zero.

The **lifted** term pairs \(e_m\) with the actual \(P_mg\), where \(g=(1-H_Q/t)_+\). It admits a uniform interval without rounding the finite exponent endpoints. For the literal prefix length \(L=L_a(X)\), write \(L-e=ku+r\), \(0\le r<k\), using the corresponding preperiod \(e\) and period \(k\). The difference from the eventual orbit law has counting \(\ell^1\) norm at most \((2e+k/2)/L\). The preperiod costs \(2e/L\), and the final incomplete cycle costs exactly \(2r(1-r/k)/L\). Consequently, with \(C=\log X\),
\[
\|e_m\|_\infty
\le\frac{256}{77}\left(\frac{21}{L_3}+\frac{45}{L_5}\right)
<\frac{327}{C}.
\]
Using \(0\le P_mg\) and the certified \(G_0=225/10^6\) upper bound for \(\|g\|_2^2\) gives the exact interval
\[
-\frac{981}{200C}
\le \langle e_m,P_mg\rangle
\le \frac{981}{200C}.
\]
The formula holds at each real \(X\) with the original prefix cutoff \(a^j\le X/4\). At the \(s=98\) onset its physical payment is less than \(10^{-4}\) tick. The exact sign of the lifted term inside this interval is unresolved. Baseline physical definitions are from #2057; see also #2113.

### Why moderate divisors cannot improve the current ledger

Let \(\Psi_m=\|H_Q-P_mH_Q\|_2^2\). For any prime \(p\mid Q\) with \(p\nmid m\), the centered \(p\)-profile lies in the complementary subspace, so
\[
\Psi_m\ge \operatorname{Var}(H_p).
\]
For \(p>5\), let \(N=k_3(p)k_5(p)\) and let \(r=N\bmod p\). The two orbit lengths divide \(p-1\), hence \(1\le r\le p-1\). The prime Gaussian kernel gives \(H_p-1=\chi_4(p)(P_p-1/p)\). The profile probabilities \(P_p\) have integer numerator and denominator \(N\). Their squared deviation from uniform is minimized by distributing the counts as evenly as possible, giving
\[
\operatorname{Var}(H_p)\ge
\frac{r(p-r)}{p^2N^2}
\ge \frac1{p^2(p-1)^3}.
\]
For example, the omitted prime 13 has exact variance \(5/1352\) in the \(16{,}632\) control.

At \(t=t_*\), even the general lower bound for an omitted \(5<p\le700\) exceeds \(G_0t_*^2\). **Every prime from 7 through 700 must therefore divide \(m\)** before the \(\sqrt{\Psi_m}/t_*\) branch can improve on the certified \(\sqrt{G_0}\) branch. Their product has 957 bits.

For a uniform quantitative obstruction, take the admissible family \(m\le2^{80}\). Every such \(m\) divides the \(s=98\) reference modulus and omits a prime between 7 and 100. The exact cycle-remainder formula and primitive Gaussian Parseval give
\[
\Phi_m=\|e_m\|_2^2\le
\frac{3\cdot81(2^{78}+6480)}{C_0^2}
\left(\frac{100}{81}+\frac{25}{9}\right)
<\frac{\bar\Phi_Q}{100000},
\qquad C_0=(2/3)2^{98},
\]
where \(\bar\Phi_Q\) is the current squared-period allowance at the gate. Here \(S_m\le1+\log m\le81\), every period is at most \(m\), and a preperiod length is at most 80.

Even allowing the most favorable anchor of magnitude \(\sqrt{\Phi_mG_0}\) and discarding the nonnegative lifting charge, the **upper-bound expression used by the projection certificate** has a mixed allowance at least
\[
\frac{2(1+10^{-18})}{t_*}
\left(\sqrt{\bar\Phi_Q-\Phi_m}-\sqrt{\Phi_m}\right)\sqrt{G_0}.
\]
This exceeds 460 million ticks. The conclusion concerns the certificate with the current \(\bar\Phi_Q,G_0\) inputs. Direct information on \(\|g-P_mg\|_2\), or a sharper bound on the actual complementary prefix error, would bypass it.

### Exact replay

Run `python3 verify.py` from this evidence directory.
