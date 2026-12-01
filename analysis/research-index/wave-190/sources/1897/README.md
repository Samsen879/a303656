# Prove exact native sieve restriction optimality for arbitrary sums of squares

Full near-square-root frequency space including prime powers and two-root contrasts has exact restriction norm G(B). Any sum-of-squares majorant of congruence-avoiding addresses still pays the π/2 main scale. Does not cover arithmetic exclusions on true Boolean addresses. Root exact fixtures passed; independent proof queued.

**The original Selberg main term is optimal within a broader near-square-root class than the earlier signed-test bound covered.** Even if a certificate uses arbitrary sums of squares, distinguishes the two roots at each prime, and reads higher prime powers, it still pays the original \(\pi/2\) main term if it dominates one on the congruence-avoiding addresses. The proof gives the exact restriction norm for this class and a physical-window error bound.

This rules out a new weight architecture at the same cutoff scale. It does not rule out a certificate that uses the actual Boolean arithmetic to exclude some of those addresses, and it gives no new exception bound.

### Exact restriction norm

Keep the native pair \(s,t\) and its actual target row \(n=r+Mj\), with \(T\) consecutive indices in the physical window. At an available inert prime \(p\), let \(I_p\) indicate a hit on either root, \(g_p=(2-\mathbf1_{p\mid t-s})/p\), and
\[
 Z_p=\frac{g_p-I_p}{1-g_p},\qquad w_p=\frac{g_p}{1-g_p}.
\]
Use the squarefree products \(Z_d,w_d\) over available primes, and write \(G(B)=\sum_{d\le B}w_d\). Let \(V_B\) be the span of **all** row characters with exact reduced denominator at most \(B\). Let \(\nu\) average a periodic function over the addresses avoiding the available roots, with uniform higher digits and other prime coordinates. It is an auxiliary functional; the physical mean below still uses the actual integer row.

The exact complete-period restriction inequality is
\[
          \boxed{\ \nu(|H|^2)\le G(B)\,\|H\|_{2,\rm CRT}^2
                      \quad(H\in V_B).\ }
 \tag{1}
\]
The constant is attained by the optimal Selberg polynomial \(\Lambda_B\).

**Proof.** Work on a finite CRT period containing all denominators through \(B\). At an available prime, split the conductor-\(p\) space into the \(Z_p\) direction and two zero-sum contrast spaces supported on the allowed and forbidden residues. For each conductor \(p^k\), \(k\ge2\), split the exact-level space into allowed and forbidden supports. Multiplying by the allowed-residue indicator preserves the exact-level space, because it preserves the vanishing conditional average at level \(k-1\). At other primes use the ordinary exact-level decomposition.

These contrast spaces are mutually orthogonal both before and after restriction. They are also orthogonal to the local span of \(1,Z_p\). An allowed contrast has squared-norm multiplier \((1-g_p)^{-1}\); a forbidden contrast has zero restricted norm. In the span of \(1,Z_p\), restriction is the scalar evaluation \(1\mapsto1,\ Z_p\mapsto w_p\).

Tensor the decomposition, and fix the primes and levels occupied by contrasts. If their product conductor is \(a\), the other coordinates can only use the density terms \(Z_d\) with \(d\le B/a\) and \((d,a)=1\). The squared restriction norm of this block is exactly
\[
 \prod_{\substack{p\mid a\\p\ {\rm available}}}(1-g_p)^{-1}
       \sum_{\substack{d\le B/a\\(d,a)=1}}w_d.
\]
Expand the product as \(\sum_{e\mid\operatorname{rad}(a)}w_e\), restricted to available primes. The terms \(ed\) are distinct and at most \(B\), so the block norm is at most \(G(B)\). The block without contrasts attains \(G(B)\) by taking \(H=\sum_{d\le B}Z_d\). This proves (1).

### Consequence at the hard physical endpoints

Suppose
\[
                   W(n)=\sum_\ell |H_\ell(n)|^2,\qquad H_\ell\in V_B.
\]
All cross terms within each square are allowed; there is no requirement that the summands be divisor polynomials. Distinct frequencies in \(V_B\) are separated by \(B^{-2}\). The literal two-endpoint geometric sums give a Gram operator error \(\eta_B=O(B^2\log(2B)/T)\), by summing the ordered reciprocal frequency distances in each row. Applying this to each square and then using (1) gives
\[
             \frac1T\sum_{n\in I\cap C}W(n)
                \ \ge\ \frac{1-\eta_B}{G(B)}\,\nu(W).
 \tag{2}
\]
If \(W\ge1\) on all avoidance addresses, the right side is at least \((1-\eta_B)/G(B)\).

At the original \(D=\lfloor\sqrt T/(\log X)^5\rfloor\), even allowing \(D\le B\le\sqrt T/(\log X)^2\) leaves this lower bound at
\[
           \left(\frac{\pi}{2}-o(1)\right)
                     \frac{\mathcal C_\kappa(t-s)}{\log X}.
\]
Here \(G(B)=A_h\log B+o(A_h\log X)\) uniformly on the native pairs, with \(A_h^{-1}=\pi\mathcal C_\kappa(h)/4\). The uniformity follows from the fixed Selberg–Delange denominator expansion and the local Euler-factor perturbation at primes dividing \(h\). Splitting the perturbation at \((\log X)^2\) bounds its tilted coefficient norm by a power of \(\log\log X\). [De la Bretèche and Tenenbaum, *Remarks on the Selberg–Delange method*](https://arxiv.org/abs/2010.12929)

The proof applies separately on exact inert-square quotient strata for \(b_2\), with each stratum’s literal row and the two actual quotient forms. It therefore applies to the additive certificate that pays those strata with their nonnegative pair kernels. A meaningful improvement at this conductor scale has to use a majorant whose avoidance average is **below one**. Such a majorant needs an arithmetic justification for where it can fall below one while still covering the actual true/true targets. Equation (2) isolates that requirement without assuming a sign for the post-projection covariance.

### Exact native control

The replay checks an orientation-dependent contrast modulo \(11\), a higher-digit contrast modulo \(11^2\), their exact block multipliers, and the physical endpoint sums. The first contrast uses an additional conductor-\(19\) density term, so its joint conductor is \(209\). The contrast functions are tests of (1), rather than Boolean majorants.

Run `node check.js` in this directory.

Executed output. The final column is the physical sum minus its complete-period reference, multiplied by the period.

```text
71 142956 38 1980 509146 -880194
179 142956 38 1980 509506 -52554
```
