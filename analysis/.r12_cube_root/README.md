# Integrate split-kernel tails for a cube-root transfer bound

### A cube-root finite-window error bound uses a conditional inverse moment

In #374’s setting use $\mathcal B_r,\mathcal J_r,\kappa,D_{X,r}(q)$, and $\mathrm{TV}_{q,r}$ as defined there. Let $S=S_A$, $W=H_q/H_q^-$ on $H_q^->0$, and $H_q^-\ge\kappa S$. #374 proves $\Pr(S\le s)\le\mathcal B_r+2\mathcal J_r s$ under the uniform target law in the slice. For any $h>1$, let $A_h$ be the product of uniform-target inverse $h$-moments of the split-prime norm kernels at their exact powers in $q$. Conditional on the non-split target coordinates, Jensen on the reweighted common label proves $\mathbb E(W^{-h}\mid\text{non-split targets})\le A_h$, just as for #374's first moment. Each fixed label has the same split-prime target law after translating its targets. Thus
$
\Pr(H_q\le\tau\mid\text{non-split targets})
\le \min\!\left(1,\left(\frac{A_h^{1/h}\tau}{\kappa S}\right)^h\right),
$
with right side one at $S=0$. Put $a=A_h^{1/h}\tau/\kappa$. Layer cake writes the expectation of this bound as $\int_0^1\Pr(S\le a u^{-1/h})\,du$. Integrating the available linear tail gives $\Pr(H_q\le\tau)\le\mathcal B_r+2\mathcal J_r a h/(h-1)$. Combining with actual-window TV and the squared-error tail, then optimizing $\tau$, gives
$
\Pr_{X,r}(V_X=0)
\le \mathcal B_r+\mathrm{TV}_{q,r}
+ 3\left[\frac{D_{X,r}(q)}{\pi^2}
\left(\frac{\mathcal J_r C}{\kappa}\right)^2\right]^{1/3},
\qquad
C=\min\!\left\{\prod_{p\mid q,\,p\equiv1(4)}(1-1/p)^{-1},
\,\frac{h}{h-1}A_h^{1/h}\right\}.
$
The first option follows by inserting the uniform floor for $W$ in the $S$ tail. Take the smaller of this bound and #374's fifth-root bound.

For replay, writing $c=1-1/p$ and $p^j\Vert q$, the exact split factor in $A_h$ is
$
c^{1-h}\sum_{v=0}^{j-1} p^{-v}(v+1)^{-h}+p^{-j}(1+jc)^{-h}.
$
At nonzero target valuation $v<j$, the normalized multiplicative norm kernel is $(v+1)c$, since each of the $v+1$ possible first-factor valuations contributes $c$. At the zero target it is $1+jc$, including the term for zero first factor. Pair enumeration reproduced the second moments at $5,25,125,13,169,17$. A convenient bound at $h=2$ is $A_2\le\prod_p (1-3/(4p))/(1-1/p)^2$. The finite bound still depends on the actual squared error. The omitted-energy bound is now explicit in #376. A numerical shifted-correlation multiplier is still missing. [Finite-slice setup](https://github.com/Samsen879/a303656/pull/374) [Shifted two-square correlation input](https://link.springer.com/article/10.1007/s00009-021-01959-3)


Replay with `python3 -B replay.py`. Optimize a tau + b/tau^2 at tau=(2b/a)^(1/3), with a=2*J_r*C/kappa and b=D/pi^2. A minimizer is not needed when either nonnegative coefficient is zero, by taking the corresponding limit. The p≥5 split kernel at any nonunit has density at least 2c (also at zero, since 1+jc≥2c), so the stated h=2 product inequality uses only the uniform probability 1/p of hitting a nonunit.
