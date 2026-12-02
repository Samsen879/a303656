# Prove a bandwidth stopping theorem for signed native sieve deductions

The root-avoiding functional has exact Selberg Riesz representer. Its near-square-root band leaves only lower-order physical Cauchy–Schwarz deductions for arbitrary signed tests, including overlaps and prime powers. Gives a unified structural stopping rule, not a claim for unrestricted frequencies. Root exact physical fixtures passed; analytic audit queued.

**A congruence-certified false/false test cannot give a main-order subtraction if its joint Fourier conductors stay in the near-square-root range.** This holds for arbitrary signed combinations of tests, including overlapping tests and prime-power conditions. The exact obstruction is the norm of a difference of two optimal Selberg polynomials. It does not depend on the number or sizes of the individual marks.

This closes a class of routes around the hard endpoint barrier. It gives no new covariance sign or exception bound.

### Exact stopping theorem

Keep the [native labels](https://github.com/Samsen879/a303656/pull/1819), their two actual remainders, and the literal progression row \(n=r+Mj\) in the physical window, with \(T\) consecutive indices. Set \(L=\log X\) and \(D=\lfloor\sqrt T/L^5\rfloor\).

For an available inert prime \(p\), write \(I_p(j)\) for the indicator that the row hits either root, \(g_p=(2-\mathbf1_{p\mid t-s})/p\), and \(Z_p=(g_p-I_p)/(1-g_p)\). With squarefree products \(Z_d\), let
\[
 K_U=\sum_{d\le U}Z_d,\qquad
 G(U)=\sum_{d\le U}\prod_{p\mid d}\frac{g_p}{1-g_p},
 \qquad \Lambda_U=K_U/G(U).
\]
Only available inert primes enter these sums. Define \(\nu\) as the linear functional that averages a periodic function over the root-avoiding addresses at those primes. It averages uniformly over higher digits and other primes. This is an auxiliary functional on periodic tests. The physical target count still uses the actual integer row.

Let \(V_B\) be the span of **all** additive characters of exact reduced denominator at most \(B\) on the \(j\)-row, with \(B\ge D\). Prime powers and non-inert denominators are allowed in the tests. For any real \(H\in V_B\) with \(\nu(H)=0\), the physical test deduction satisfies
\[
 \frac{|\langle\Lambda_D,H\rangle_I|^2}{\|H\|_{2,I}^2}
 \le
 \frac{\left(\sqrt{G(D)^{-1}-G(B)^{-1}}
              +\eta_B/\sqrt{G(D)}\right)^2}{1-\eta_B},
 \qquad
 \eta_B=O\!\left(\frac{B^2\log(2B)}{T}\right),
 \tag{1}
\]
when \(\eta_B<1\). Inner products and norms here are normalized by \(T\).

If the support of \(H\) certifies true false/false, its quotient on the left is a valid lower certificate for the original \(\Lambda_D^2\) mass there by Cauchy–Schwarz. A test certified by hitting at least one specified available inert root has \(\nu(H)=0\). In particular this applies to actual odd-valuation witnesses. The same ceiling applies to the best joint certificate from **any number** of such tests: optimize over their linear span in (1). This includes the Gram-matrix combination for overlapping tests.

### Proof and implications

In complete-period inner products, the \(Z_d\) are orthogonal and \(\|K_U\|_2^2=G(U)\). More strongly, \(K_B\) is the representer of \(\nu\) on \(V_B\):
\[
                       \langle K_B,H\rangle_{\rm CRT}=\nu(H).
\]
At an available prime \(p\), the density of its allowed addresses is \(1+Z_p\). Its nonconstant characters are precisely of denominator \(p\). The higher \(p\)-digits and other primes contribute no nonconstant character. Tensoring these identities gives coefficient \(Z_d\) at each eligible squarefree exact denominator \(d\), and zero at every other denominator. This proves the representer identity for the entire space, including tests that distinguish the two literal roots.

The complete-period projection of \(\Lambda_D\) onto \(\ker\nu\cap V_B\) is therefore
\[
                          \Lambda_D-\Lambda_B.
\]
Its squared norm is exactly \(G(D)^{-1}-G(B)^{-1}\), since \(\langle K_D,K_B\rangle_{\rm CRT}=G(D)\). Thus the first term on the right of (1) comes from the **exact optimum over the relaxed test space**. That optimum need not have Boolean-certified support.

For the physical comparison, distinct fractions in \(V_B\) are separated by at least \(B^{-2}\). A literal finite geometric sum bounds each off-diagonal Gram entry by \(1/(2T\|\alpha-\beta\|)\). Summing the distances in order in each row gives the operator error \(\eta_B\). This controls the actual mixed inner product and gives \(\|H\|_{2,I}^2\ge(1-\eta_B)\|H\|_{2,\rm CRT}^2\). Together these prove (1), with both endpoints retained.

For \(D\le B\le\sqrt T/L^2\), the bound becomes
\[
 O\!\left(\mathcal C_\kappa(t-s)\frac{\log L}{L^2}\right).
\]
Indeed the uniform denominator expansion \(G(U)=A_h\log U+B_h+o(A_h)\) at polynomial arguments gives \(G(B)-G(D)=O(A_h\log L)\), and \(A_h^{-1}=\pi\mathcal C_\kappa(h)/4\). The expansion follows by convolving the fixed Selberg–Delange expansion with the factors at primes dividing \(h\) or omitted from the sieve. Their absolute moment tilted by \(d^{1/\log L}\) is only polylogarithmic in \(L\), by splitting at \(L^2\) and using \(\log|h|\le L\) for the upper range. [De la Bretèche and Tenenbaum, *Remarks on the Selberg–Delange method*](https://arxiv.org/abs/2010.12929)

In particular, the most that **any such test span** can deduct on the physical row is \(O(T\mathcal C_\kappa(h)\log L/L^2)\). This also applies on retained exact inert-square quotient strata, using the stratum’s actual row and cutoff. Summing their nonnegative kernels gives the true \(b_2\) budget. The theorem does not restrict a test certified by genuinely nonperiodic information that has nonzero avoidance mean, or one whose larger joint conductors have separate signed physical control.

This identifies the next requirement for a main-order route. Even in the complete-period relaxation, recovering a fixed fraction of \(1/G(D)\) from a test with zero avoidance mean requires \(G(B)/G(D)\) bounded away from one, hence a **fixed power extension** of the joint conductors. Extending the ordinary physical Gram comparison by a few logarithmic factors cannot suffice.

### Exact native control

Here \(H=\mathbf1_{v_{11}(n-s)=v_{19}(n-t)=1}\) certifies that both true \(b_2\) values vanish. Its complete-period mixed moment at \(D=140<11\cdot19\) is exactly \(-\mathbb E H/G(D)\): conditional on the two hits, the only surviving terms in \(K_D\) are \(1,Z_{11},Z_{19}\), giving \(-1\). The hard-window sums differ from that reference and are computed separately below.

Run `node check.js` in this directory.

Executed output. The last two columns are the physical mixed sum and its complete-period reference, scaled by \(10^6\) and truncated toward zero.

```text
71 34 180 -19555040 -20540687
179 34 180 -20201522 -20540687
```
