# Bound the true square-stratum budget and rule out a nonprimitive-only improvement

A direct nonnegative stratum bound controls the actual b₂−κ raw moment difference and two-sided centered difference. Deleting all nonprimitive raw mass would still require >0.442 Gram at the base benchmark and >0.514 in mod-7 refinements. No global-rate result. Root exact Euler-product enclosure passed; independent analytic audit queued.

**There is a stopping theorem for work confined to nonprimitive square strata.** In the original \(71/179\bmod216\) cells, even assigning zero raw second moment to every nonprimitive \(b_2\) stratum leaves more than \(0.442\) of the true \(b_2\) Gram to remove from the primitive sieve bound. In the \(n\equiv0\bmod7\) refinements, the remaining requirement exceeds \(0.514\). These are necessary reductions for the direct second-moment comparison with the \(226.89\) ppm benchmark.

I also obtained a two-sided comparison of the **actual** centered covariances. It quantifies how much the true square contributions can change the primitive residual. It gives no new exception bound.

### Actual covariance comparison

Keep the [native label rectangles](https://github.com/Samsen879/a303656/pull/1819), their original multiplicities, and the literal window \(I=(x,x+Y]\subset[X/2,X]\), \(Y\ge X/(\log X)^A\). Use either base cell of modulus \(M=216\) or its \(n\equiv0\bmod7\) refinement of modulus \(1512\). Every label is open in these four cells.

For each nonnegative combination of the rectangles, write \(\mathcal M_f\) for the normalized raw second moment of the true count for \(f=\kappa,b_2\), and \(\mathcal G_f\) for its full shared-period Gram. The comparison also holds entrywise for the cross moment. Set \(\Delta=\mathcal G_{b_2}-\mathcal G_\kappa\). Then, uniformly in the actual windows,
\[
 0\le \mathcal M_{b_2}-\mathcal M_\kappa
       \le \frac{\pi}{2}\Delta+o(1).
 \tag{1}
\]
Consequently, if \(\mathcal R_f\) is the physical covariance after subtracting the matching conductor proxy,
\[
 -\Delta-o(1)\ \le\ \mathcal R_{b_2}-\mathcal R_\kappa
       \ \le\ \left(\frac{\pi}{2}-1\right)\Delta+o(1).
 \tag{2}
\]
The existing physical mixed-moment transfer gives \(\mathcal R_f=\mathcal M_f-\mathcal G_f+o(1)\). The new input to (2) is a single nonnegative upper bound for the **difference** of the actual raw moments.

To prove (1), use the unique inert-square decomposition of each true \(b_2\) hit. The difference is exactly the sum over square-root pairs \((u,v)\ne(1,1)\). On each fixed pair of strata, impose both exact valuations at every prime dividing \(uv\), using the corresponding CRT classes and the two original window endpoints. Outside the fixed primes, the two primitive quotient forms have \(2-\mathbf1_{p\mid(t-s)}\) roots at \(p\). Their original near-square-root Selberg cutoff gives the common factor \(\pi/2\). Summing their local kernels over \((u,v)\ne(1,1)\) gives exactly \(\Delta\), with every stratum counted once.

For the passage to all strata, first discard \(u\) or \(v>(\log X)^B\) by square-multiple counting, at cost \(o(T/\log X)\) for sufficiently large fixed \(B\). For the retained strata beyond a fixed \(R\), use the compatible lattice density \((u,v)^2/(u^2v^2)\) and the upper sieve with primes dividing \(uv\) omitted. The resulting lattice weights have finite \(u^\eta\) and \(v^\eta\) moments for \(0<\eta<1\), since the Euler factors are \(1+O(p^{-2+\eta})\). The tail therefore costs \(O(R^{-\eta})\) of the averaged primitive budget. The logarithmic sieve denominator is uniform for the polylogarithmic strata by the fixed Euler-factor perturbation argument. Take \(X\to\infty\) and then \(R\to\infty\). Equal numerical labels use the true first-moment bound and contribute \(o(1)\). The lower bound in (1) is pointwise monotonicity of the true indicators. [De la Bretèche and Tenenbaum, *Remarks on the Selberg–Delange method*](https://arxiv.org/abs/2010.12929)

### Exact benchmark obstruction

For a distinct pair \(h=t-s\), at each inert \(p\nmid M\), put \(j=v_p(h)\). The exact local proportions for both zero valuations and both even valuations are
\[
 A_{00}=1-\frac{2-\mathbf1_{j\ge1}}p,\qquad
 A_{ee}=\frac p{p+1}(1-p^{-j-1}).
\]
For the second expression, below depth \(j\) the valuations agree. At depth \(j\), the divided difference is a unit. If \(j\) is odd, both divided valuations would have to be odd and the contribution is zero. If \(j\) is even, the conditional contribution is \((p-1)/(p+1)\). Summing these terms gives the formula.

Thus \(A_{ee}/A_{00}\) is at most \(p(p-1)/[(p+1)(p-2)]\). This is equality for \(j=0\); when \(j\ge1\) the ratio is at most \(p^2/(p^2-1)\). Multiplying the factors gives the pointwise kernel inequality before averaging,
\[
 \mathcal C_{b_2}(h)\le R_M\mathcal C_\kappa(h),\qquad
 R_M=\prod_{\substack{p\equiv3(4)\\p\nmid M}}
                \left(1+\frac2{(p+1)(p-2)}\right).
\]
It therefore preserves the literal shared label phases and gives \(\mathcal G_{b_2}\le R_M\mathcal G_\kappa\). The exact replay below certifies \(R_{216}<1.089\) and \(R_{1512}<1.0371\). In particular (2), in units of \(\mathcal G_{b_2}\), lies within \([-0.082,0.047]+o(1)\) on the base cells and \([-0.036,0.021]+o(1)\) on the refinements.

Let \(\epsilon=226.89/10^6\). The direct second-moment certificate requires a raw upper bound of at most \(\mu_{b_2}^2/(1-\epsilon)\), which is at most \(\mathcal G_{b_2}/(1-\epsilon)\). If the primitive term is left at its present upper bound \((\pi/2)\mathcal G_\kappa\), even the optimistic deletion of **all** other raw terms leaves an excess of at least
\[
 \left(\frac{\pi}{2R_M}-\frac1{1-\epsilon}\right)\mathcal G_{b_2}.
\]
This is the \(0.442\) or \(0.514\) requirement above. Equivalently, the primitive bound itself must improve by more than \(0.4815\) or \(0.5334\) in units of its own Gram. These are bounds on the certificate’s required improvement. They do not assert that the actual primitive covariance is positive.

The original-cutoff work that can affect this benchmark must therefore reduce the primitive \((u,v)=(1,1)\) budget, or replace the direct second-moment comparison.

### Exact replay

The prime product uses trial division through \(10^4\). For the tail, put \(x=9999\). The sum of the omitted increments is at most \(2/x^2+1/(2x)\) by summing over all remaining integers \(3\bmod4\) and integrating the decreasing bound. The tail product is at most the reciprocal of one minus that sum. Every comparison below uses integers.

Run `node check.js` in this directory.

The exact integer checks give the following scaled floors for the product upper bound, the excess in \(b_2\) Gram units, and the required reduction in primitive Gram units:

```text
1088872875 442192 481547
1037021786 514376 533459
```
