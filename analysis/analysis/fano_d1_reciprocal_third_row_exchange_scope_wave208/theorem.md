**No genuine third-row target survives the exact reciprocal \(p^2\) exchange test in the class below.** The search did recover a new actual factor, \(6529\), from the receiving side of the plus divisor. Splitting it out of the primitive order-816 block and checking the resulting 21-block catalogue still gives only the original target and its reciprocal divisor.

The verified \(D=1\) target remains \(U\equiv2839633499\bmod2^{32}\), with physical rows \(29,956353\), both heads, both integer norm identities, and all six inert checks. The accepted \(D=13\) target is independently verified. Fixed \(\Xi\) is separate.

### Exchange obstruction

Fix the verified \(D=1\) minus divisor \(a\). Write the reference plus divisor as \(d_0=3^{4421}z_0\) and a candidate as \(d=3^kz_0u/v\), with \(u,v\) positive and coprime. An actual exchange needs
\[
u\mid(S/3^{22610})/z_0,\qquad v\mid z_0.
\]
Let \(g\) be any common divisor of the orders \(\operatorname{ord}_r(3)\) for the primes moved in \(uv\), with \(16\mid g\). The replay covers every possible maximal such \(g\), hence arbitrary numbers of factor splits. It uses the literal cyclotomic blocks to verify the allowed support for each \(g\).

Put \(K=29^2\,956353^2=769187901972169\). Preserving the **exact** \(U\) residues gives 16 reciprocal addresses modulo \(K\). For each proposed third row \(p\), attach its base roots modulo \(p\). The resulting obstruction is
\[
\boxed{\quad 2|u-v|\min(u,v)<gKp
\quad\Longrightarrow\quad
\text{no actual exchange adding row }p.\quad}
\]
This holds for each \(p\in\{73,1181,5501,53,5301533\}\) at ordinary height with the original heads. It also applies around the reciprocal reference \(S/d_0\) by reflecting the candidate. Exchanges beyond the inequality, or exchanges that change the two exact \(U\bmod p^2\) residues while still passing the rows, remain open.

The key reduction is \(u\equiv v\equiv1\bmod g\). Orient \(u/v>1\), then reconstruct \(((u-v)/g)/v\) from the combined address. This fraction is reduced and Legendre’s criterion applies under the displayed inequality. Both ratio orientations and all possible depths are included. The exact height interval bounds the phase search because \(\max(u/v,v/u)<1+gKp/2\). The original mod-64 head forces \(k\) odd. In this particular chart the minus term is \(4\bmod128\), and the plus term is \(114\) for even \(k\) and \(50\) for odd \(k\), since every prime of \(S/3^{22610}\) is \(1\bmod16\).

| Added base row | Reconstructed height candidates across the order branches | Actual exchanges |
|---:|---:|---:|
| 73 | 579 | 0 |
| 1181 | 1164 | 0 |
| 5501 | 1248 | 0 |
| 53 | 606 | 0 |
| 5301533 | 625 | 0 |

A row-53 proposal at \(g=48,\ k=4385\) has numerator \(310085718907210273\) and denominator \(1\). Its gcd with the receiving support gives the genuine prime **6529**, with valuation one and order \(816\). The whole proposed numerator fails divisibility. A separate negative control passes the two exact residues, both heads, all inert tests and physical row \(53\) as a formal residue, but has no divisor exchange. The 21-block check after the factor split covers large exchanges within that catalogue too.

### Standalone replay

Run `python3 -I -B check.py`. Root replay passed; independent review pending. Builds on #1971 and only covers the stated exact-residue and size exchange class.
