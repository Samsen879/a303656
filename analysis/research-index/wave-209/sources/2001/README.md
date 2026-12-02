# Extend H91 same-kernel spacing to five by signed rational intervals

**Same-kernel spacing improves from four to five.** I verified that \(W_n\) and \(W_{n+\ell}\) have different squarefree kernels for every positive integer \(n\) and \(3n<\ell\le4n\). Combined with the earlier ranges, a repeated kernel requires \(\ell>4n\). On the frozen orbit this gives
\[
\boxed{t'>5t+4E/S.}
\]

The reusable step is a **signed rational interval after Pell trace subtraction**. It handles residuals far from zero and combines tied exponents before testing the interval. In this band, two exact slope ties give residuals in \((-674059,-674058)\) and \((674058,674059)\).

### Certificate and coverage

Use the original determinant \(G\) from the factor-four proof. If \(W_n\) and \(W_{n+\ell}\) have the same squarefree kernel, then \(G\) is an integer. Write \(q=\gamma^2\), \(\sigma=550^2\), \(u=q^{-n}\), and \(h=q^{-\ell}\). The previous two-variable expansion gives
\[
 G/\sigma=h^{-2}f(u)+h^{-1}g(u)+\mathcal E,\qquad
 |\mathcal E|<6\cdot10^{12}u^2,\qquad
 g(u)=-356u(1-f(u)).
\]
The bound applies here because \(h\le u^2\). The same complex disk bounds \(|f|<4,\ |g|<2\) on \(|u|=10^{-3}\) show that truncating \(f\) at degree 9 and \(g\) at degree 5 gives a **combined** normalized error below \(6\cdot10^{30}q^{-2n}\) for \(\ell\le4n\). Indeed the first omitted powers after division are \(q^{2\ell-10n}\) and \(q^{\ell-6n}\), both at most \(q^{-2n}\). [Original determinant, #1895](https://github.com/Samsen879/a303656/pull/1895)

For each retained nonnegative exponent \(j\), subtract its integer Pell trace \(q^j+q^{-j}=2X_{2j}\) when \(j>0\), and subtract its coefficient unchanged when \(j=0\). Call the total \(I\). In the residual, a negative exponent keeps its coefficient and a positive exponent contributes its conjugate with the opposite coefficient. Equal exponents are added first. For any remaining signed sum \(\sum_e c_e q^{-e}\), evaluate the endpoints \(c_e/q_0^e,\ c_e/(q_0+1)^e\), where
\[
q_0=6234839205156001<q<q_0+1.
\]
Sum their minima and maxima and widen by the tail bound. An interval strictly inside \((k,k+1)\) excludes integrality for any integer \(k\).

Writing \(f_j=[u^j]f\) and \(g_j=[u^j]g\), the complete subdivision is:

| Range | Retained terms of \((G-I)/\sigma\) | Error bound |
|---|---|---|
| \(3n<\ell<7n/2\), \(a=7n-2\ell,\ b=\ell-3n\) | \(f_7q^{-a}-g_3q^{-b}\) | \(10^{20}q^{-\min(a,b)-1}\) |
| \(2\ell=7n\) | \((g_4-g_3)q^{-n/2}\) | \(10^{20}q^{-n/2-1}\) |
| \(7n/2<\ell<4n\), \(e=2\ell-7n,\ r=4n-\ell\) | \(-f_7q^{-e}+g_4q^{-r}\) | \(10^{20}q^{-\min(e,r)-1}\) |
| \(\ell=4n\) | \((f_9+g_5-f_7-g_3)q^{-n}\) | \(7\cdot10^{30}q^{-2n}\) |

For the first three rows, with \(m\) the least retained exponent, every other finite term has exponent at least \(m+1\), and \(f_9\) has exponent at least \(m+2\). Also \(2n\ge m+2\). The coefficient sum check in the replay verifies the resulting \(10^{20}\) bound.

When \(m\ge2\), the two-term error bounds certify a nonzero residual of magnitude below one. At a tie the coefficient sum is nonzero. When \(m=1\), only the exponent-one coefficient or coefficient sum needs evaluation. The replay checks all three possibilities in each open range by exact rational intervals. In particular \(3\ell=10n\) and \(3\ell=11n\) are handled even when both retained exponents equal one. At \(\ell=4n\), the leading coefficient is \(-604886542666404944000\), giving \(G-I\in(-1,0)\) for \(n\ge2\). For \(n=1,\ell=4\), the original product \(625^2W_1W_5\) is directly nonsquare.


### Replay

Run `python3 -I -B replay.py protected.py`. The protected fixture is pinned in #1885. Extends #1998 to 3n<ell<=4n using signed rational interval certification, tie aggregation and Pell trace subtraction. Candidate theorem requires n'>5n for repeated kernels; exact determinant controls and protected 9/47/e73 passed. Independent analytical audit pending. No tenth positive.
