**The \(s=98\) gate does not pass with the certified \(s=99\) modulus and allowance formulas.** Even at the largest admissible soft threshold, the payment is **1,300,309,350** ticks against a budget of **876,159,341**. I obtained a new projection bound that preserves the actual sign on a chosen divisor of the reference modulus and gives an asymptotic saving on the signed mixed term. It does not yet close \(s=98\). [#2057](https://github.com/Samsen879/a303656/pull/2057)

### What blocks the explicit \(s=98\) gate

At \(s=98\), the same parameter formulas pass the subgroup-size, Euler, lattice and threshold checks. Keeping \(C_{\rm sp}=123/10\), the largest threshold certified by the \(23/4\) soft bound is \(t_*=(8/225)(23/4)\beta/C_{\rm sp}\). The payment in this fixed ledger decreases with \(t\), so the \(t_*\) result rules out the entire admissible threshold range for this choice of modulus and allowances.

| Threshold | Squared-error charge | Signed mixed charge | Total payment |
|---|---:|---:|---:|
| \(75/2^{24}\) | 843,634,120 | 473,071,126 | 1,316,705,246 |
| \(t_*\) | 830,839,303 | 469,470,048 | 1,300,309,350 |

All entries are upward-rounded at probability scale \(10^{-18}\). At \(t_*\), the squared-error charge by itself leaves **45,320,038** ticks. Holding that charge fixed, a signed estimate would have to pay less than \(9.66\%\) of the current mixed allowance. This calculation is specific to the certified ledger and gives no lower bound on the true exception proportion.

### Keep the exact sign on a small divisor

Let \(Q\) be the reference modulus, \(m\mid Q\), and \(P_m\) conditional averaging over target residues modulo \(m\). Write \(H\) for the eventual profile, \(J\) for the profile of the literal finite exponent rectangle, and \(e=J-H\). Put
\[
H_m=P_mH,\quad e_m=P_me,\quad g=(1-H/t)_+,\quad
G=\|g\|_2^2,\quad \Psi=\|H-H_m\|_2^2,\quad \Phi_m=\|e_m\|_2^2.
\]
The two native exponent laws project exactly from \(Q\) to \(m\), so \(e_m=J_m-H_m\) uses the actual finite prefixes modulo \(m\).

The following bound keeps the sign of the part that can be computed on \(m\):
\[
\boxed{
-\langle e,g\rangle
\le
-\langle e_m,(1-H_m/t)_+\rangle
+\frac{\|(e_m)_-\|_2}{2t}\sqrt{\Psi}
+\sqrt{\|e\|_2^2-\Phi_m}\,
 \min\{\sqrt G,\sqrt{\Psi}/t\}.
}
\tag{1}
\]
Indeed, orthogonality separates the \(m\)-measurable and complementary terms. In the first term, the conditional Jensen gap
\[
0\le P_mg-(1-H_m/t)_+
\le \frac{P_m|H-H_m|}{2t}
\]
follows by writing \(H-H_m\) as a conditionally centered variable. The positive and negative parts have equal conditional means. Only the negative part of \(e_m\) can turn this lifting gap into a cost for \(-\langle e,g\rangle\). In the complementary term, \(P_mg\) is the best squared-error approximation to \(g\) on the divisor, and \(h\mapsto(1-h/t)_+\) is \(1/t\)-Lipschitz. This proves (1).

The physical mixed term still uses the **same** \(Q\)-periodic test on \(X<n\le2X\). Apply (1) to its periodic main term and retain the original two lattice endpoint errors and actual integer denominator. Use the existing #2057 physical finite-window transfer, §5.

### A complementary conductor bound for the projection

Primitive Gauss Parseval gives the exact spectral support of the loss:
\[
\Psi
=\sum_{\substack{d\mid Q\\d\nmid m}}\frac{w(d)}{d^2}
      \sum_{\substack{a\bmod d\\(a,d)=1}}
      |\widehat P_d(a)|^2
\le
\sum_{\substack{d\mid Q\\d\nmid m}}\frac{w(d)}d\,\operatorname{col}(P_d),
\]
where \(w(d)=1,0,4\) for odd \(d\), \(d\equiv2\bmod4\), and \(4\mid d\), respectively. This only removes frequencies with conductor dividing \(m\).

For a smaller reference modulus \(m\) built by the \(s=99\) selection rule at scale \(y\), write \(Z_m=\lfloor y/16\rfloor\) and \(W_m=\lfloor Z_m^{4/5}\rfloor\). The same whole-cofactor argument gives, once its subgroup and logarithm gates apply,
\[
\Psi\le\frac92\left(90y^{-3/4}+\frac5{W_m}+\frac5{4Z_m}\right)
       +\frac{1353}{50Z_m}.
\tag{2}
\]
For this eventual-period calculation, an offending prime \(p\) gives \(\operatorname{col}(P_d)\le\rho_p\) by reduction modulo \(p\). Fixing the other exponent also gives \(\operatorname{col}(P_d)\le1/k_3(r)\) for the odd cofactor \(r\) coprime to 3. Thus the full mixed-cofactor bound applies without the finite-prefix multiplier. Summing the binary and ternary weights gives \(9/2\), with the separate overflow payment displayed in (2). Use the full cofactor Gaussian weights and the overflow term from #2057 and #2109.

This gives an asymptotic improvement with **nested actual moduli**. For outer scale \(x=2^s\), choose the inner scale \(y\asymp\log x\) so that \(m\le x^{1/2}\). The prime powers of \(m\) are bounded by a fixed power of \(y\), so \(m\mid Q\) for all sufficiently large \(s\). The exact single-orbit remainder formula, using \(b(k-b)/k\le k/4\le m/4\), gives \(\Phi_m\ll S_m(m+(\log m)^2)/(\log X)^2\). Combining this with (2) gives a signed charge of order
\[
O_t\!\left(x^{-1/2}(\log x)^{1/8}\right)
\]
uniformly for \(X\ge2^x\), compared with the old \(O_t(x^{-1/2}(\log x)^{1/2})\). This is a saving on the signed mixed term. At \(s=98\), the resulting inner scale is too small to use the subgroup-energy packing gate, so I did not substitute the asymptotic estimate into the finite proof.

### Exact controls

For a small arithmetic control, take \(Q=91,\ m=7,\ t=1\) and the literal inner rectangles for \(X=61/2\) and \(201/2\). The signed low-mode contribution \(\langle e_m,g(H_m)\rangle\) is respectively \(1/1764\) and \(-1/5292\). The full periodic signed terms have the same respective signs. Equation (1) retains the favorable sign in the first window and charges the unfavorable one in the second.

Run `python3 verify.py` for the exact finite sign controls and `bash verify_gate.sh` for the scoped s=98 diagnostic.


