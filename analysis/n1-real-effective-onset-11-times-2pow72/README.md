**The same whole-window target now holds for every real \(X\ge 2^{11\cdot2^{72}}\).** The strict cap is **224.202366534310 ppm**, below the original target of 224.202369437801 ppm. The new onset uses \(11/16\) of the previous \(s=76\) value of \(\log_2 X\). It comes from extending the inert projection for the signed term to smaller cutoffs. No positive refund from the unresolved middle band is used, and \(s=75\) remains uncertified.

### Extend the signed projection to \(\log Z\ge50.8\)

The previous proof used \(\log Z\ge51.5\) to certify that the short inert-divisor mass exceeds \(63/5\). The same mass bound holds for \(\log Z\ge50.8\) if we retain the exact finite sieve result and evaluate the partial-summation endpoints more sharply.

Set \(D=10^6\) and \(U=Z/D\). I reran the staged sieve and recovered the downward-rounded short mass \(W_D>8462460465035/10^{12}\). Each of its divisors can be multiplied by a unique inert prime \(D<p\le U\), with the product still at most \(Z\). Thus
\[
W_{\rm low}\ge W_D\left(1+\sum_{\substack{D<p\le U\\p\equiv3\bmod4}}\frac1p\right).
\]
The explicit AP error and partial summation give the lower bound
\[
\frac12\log\frac{\log U}{\log D}
-\frac3{125}\sum_{v\in\{\log D,\log U\}}\left(\frac1v+\frac3{2v^2}\right)
\]
for the reciprocal prime sum. At \(\log Z\ge50.8\), the exact rational comparison below makes this greater than \(4897/10000\). Therefore \(W_{\rm low}>63/5\) throughout the enlarged range. [N1 inert projection and finite sieve](https://github.com/Samsen879/a303656/pull/2138) (`agent_tail/INERT_SIGNED_PROJECTION.md` in the attached archive) · [BMOR Corollary 1.7](https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf)

This extends the existing bound on \(\Phi_I\), the squared literal-prefix discrepancy on the inert target modulus. The signed test \(ag\) is measurable on that modulus, so its pairing uses \(\Phi_I\) exactly. The raw squared term still pays the **full** prefix norm and full conductor tail. The adaptive weight, shared exponent clocks, and both physical endpoints are unchanged. [N1 weighted integer transfer](https://github.com/Samsen879/a303656/pull/2138) (`FINAL_WINDOW_THEOREM.md` in the attached archive)

### Exact comparison with the original refund requirement

At \(X\ge2^{2^{75}}\), keep the original comparison’s \(Z=21\cdot2^{69}\), \(w=17/100\), split normalization \(c_*=111/20\), and every raw-square and endpoint payment. Changing only the signed discrepancy norm gives:

| Signed norm used | Remaining refund required, in raw-square units |
|---|---:|
| Full modulus, original comparison | \(4.703904064473635\ldots\times10^{-16}\) |
| Inert projection with the extended short-mass bound | \(2.112885019505894\ldots\times10^{-16}\) |

The difference is \(2.591019044967740\ldots\times10^{-16}\) in raw-square-equivalent units. This is a reduction in the signed error allowance. It does not debit any projected energy or assume a lower bound for the unresolved primes.

For the earlier-start theorem, take \(x=11\cdot2^{72}\), \(Z=21x/64\), and \(w=43/250\). Use the audited \(K_{11}<15/2\) and fix this modulus for all real \(X\ge2^x\). The actual \(\log Z\) is between \(51.190131\) and \(51.190132\). At \(C_0=(693147/10^6)x\), the gate pays **781,527,900 ticks** at probability scale \(10^{-18}\), against **784,431,391** available. The full numerator is \(224201585006408+781527900+2=224202366534310\). The lattice conditions hold at this lower endpoint, and all \(X\)-dependent bounds decrease thereafter. The denominator is the actual \(\lfloor2X\rfloor-\lfloor X\rfloor\). [Audited \(K_{11}\) input](https://github.com/Samsen879/a303656/pull/2138) (`candidates/RECTANGLE_CUBE_INDEPENDENT_AUDIT.md` in the attached archive)



This route establishes an earlier real onset while leaving the middle-band lower refund open. No GitHub changes were made.

Run `python3 verify.py`, and independently replay `agent_tail/verify_inert_projection.py` and `candidates/verify_rectangle_cube_independent.py` from the exact [#2138 archive](https://github.com/Samsen879/a303656/pull/2138). The proof uses the K11 bound from those independently replayed rectangle products and changes only the cutoff of the verified signed projection. Freeze Z at the asserted real endpoint and use monotonicity of the positive finite-prefix payment, including `(1+2 log C)/C` for C≥140. The new cap applies on the earlier range, while #2138's smaller numerical cap continues to apply on its later range. No s=75 pure dyadic onset or pointwise conjecture claim.
