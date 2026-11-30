# Wave 116 · Effective finite-window transfer receipt

**Disposition.** The revised C2 manuscript passes the independent finite-window proof audit. Its symbolic \(X_0=2^K\) works for every real \(X\ge X_0\) in each of the two classes \(r=71,179\bmod216\). In both classes the actual fraction of integers \(X<n\le2X\) without a representation by \(a^2+b^2+3^c+5^d\) is strictly below **226.891950647694 ppm**, the prior #1520 fixed-class benchmark. The proof starts from #1529's **226.886965867679 ppm** fixed-class envelope. The #1529 overall asymptotic cap **224.202027299178 ppm** remains an overall asymptotic record. There is no pointwise representation claim.

The proof below independently derives the mixed-term constants. It uses Wave 115 for the raw shifted estimate and checks the fixed-\(Z\) extension needed here. No alternative enlarged threshold is necessary.

## Which #1529 score transfers

For the frozen selected phase, let \(s=S_Y\) be the survival mass at the original cutoff \(Y=35801\). The conditional tail relative variance is bounded by \(\alpha+\beta/s\) with the original #327 constants. For every finite inert set \(A\) containing the entire original cutoff, \(S_A\) is the conditional expectation of the terminal martingale on those coordinates. The conditional variance at cutoff therefore cannot increase. This works with the actual selector because its phase is measurable in the original seed data and then frozen. [Pinned conditional tail #327](sources/pr-327/README.md)

Write \(a=\alpha+\beta/s\). For \(0<t<s\), Cantelli at the positive threshold gives \(a/[a+(1-t/s)^2]\). Its excess over \(a/(1+a)\) is at most \(1-(1-t/s)^2\le2t/s\). For \(t\ge s\), \(1\le a/(1+a)+2t/s\) also suffices. Thus the finite small-mass bound is
\[
\Pr_r(S_A\le t)\le \mathcal B_r+2\mathcal J_rt.
\]
The relevant \(\mathcal B_r\) is the upward-rounded seed average of the original two-point envelope for \(\mathbb E[a/(1+a)\mid\text{seed}]\). This is precisely what #1529 scores, independently of the subsequent asymptotic transfer. The Wave 113 ledger gives both \(r=71,179\) the maximum score sum \(730590323972772871\) on the \(10^{15}\) grid, over \(3220063\) seeds. Its fraction is at most \(226886965867679/10^{18}\); the all-class average cannot replace that fixed-class term. The older #1484 uniform reciprocal input gives
\[
\mathcal J_r\le K_7(1+926977884/10^{12})
               \frac{1575}{1095}\frac{2268000}{3220063}<11/10.
\]
The checked rational inequality uses the same cutoff mass and selector as the score. [Pinned #1529](sources/pr-1529/README.md) · [Wave 113 slice scores](sources/pr-1529/audited-slices.json) · [Pinned two-point envelope #1170](sources/pr-1170/README.md) · [Pinned #1484 uniform bound](sources/pr-1484/README.md)

## Analytic transfer constants

**Nonsplit floor and split moment.** Take \(q=\mathrm{lcm}(1,\dots,T)\) with the declared \(T\). It contains \(64\cdot27\) and all old inert rows. The admitted phase has weight \(1/36\), with a dyadic refinement of mass at least \(1/8\) invisible to the higher inert rows whose orders are odd. On that refinement the dyadic and ternary densities are 2 and \(4/3\). An inert unit residual gives density \(1+1/p\), so the finite nonsplit floor is at least \(S_A/216\), using \(\prod(1-p^{-2})\ge\prod_{n\ge2}(1-n^{-2})=1/2\). [Pinned dyadic refinement #222](sources/pr-222/README.md) · [Finite-slice setup #374](sources/pr-374/TRANSFER.md)

On each nonsplit fiber the split quotient is a reweighted common-label mixture. Jensen bounds its conditional inverse second moment by \(A_2(q)\), the product of the independent uniform **target** moments, with no phase-label independence assumption. At a split prime the unit kernel is \(1-1/p\), the nonunit kernel is at least \(2(1-1/p)\), and the target is nonunit with probability \(1/p\). This gives the factor \((1-3/(4p))/(1-1/p)^2\). Layer cake for the inverse moment integrates \(u^{-1/2}\) over \([0,1]\), giving \(C_{\rm sp}=2\sqrt{A_2(q)}\) as an allowed choice of loss factor. For zero-event transfer, optimize \(2\mathcal J_r C_{\rm sp}\tau/\kappa+[D_{X,r}(q)/\pi^2]\tau^{-2}\) with \(\kappa=1/216\). This is exactly the #380 cube-root constant \(3[D_{X,r}(q)(\mathcal J_r C_{\rm sp}/\kappa)^2/\pi^2]^{1/3}\). [Pinned cube-root proof #380](sources/pr-380/README.md)

**Split budget and omitted Haar energy.** At \(s=1+1/\log T\), positivity of the Euler log of \(\zeta(s)L(s,\chi_4)\), \(L(s,\chi_4)\le1\), and \(\sum_{p\le T}(\log p)/p\le2\log T\) give \(\sum_{p\le T,p\equiv1(4)}1/p\le2+\tfrac12\log(1+\log T)\). The log of each split factor is at most \(5/(4p)+1/[p(p-1)]\), and the second terms add to at most \(1/4\). Thus \(C_{\rm sp}^2\le64(1+\log T)^{5/8}\). For \(T=3^{2^{n+1}}\), \(n=376\), \(1+\log T <(9/4)2^n\), so \(C_{\rm sp}^2<144\cdot 2^{235}\). The #376 bound at the same \(T\) has \(w=2^n,\ T^{-1/2}\le2^{-n}\). Using \(\log 2<3/4,\ \log4<3/2\) in its two numerators proves \(4 R_3^*(T)C_{\rm sp}^2\le45360(n+6)2^{-3n/8}\). This is the omitted Haar energy budget. [Pinned order tail #376](sources/pr-376.md)

**Actual slice normalization.** For real \(X\), \(N_r=\lfloor(2X-r)/216\rfloor-\lfloor(X-r)/216\rfloor\ge X/216-1\). The manuscript uses \(\widetilde D_X=X^{-1}\sum|V_X-\pi H_q|^2\), giving \(D_{X,r}\le(X/N_r)\widetilde D_X\le217\widetilde D_X\) for \(X\ge47088\). With \(m=q/216\) and \(b=N_r\bmod m\), the exact TV is \(b(m-b)/(N_rm)\le q/[4(X-216)]\), at most \(\delta/2\) under the stated gate. These bounds use the actual integer counts in the half-open window.

## Recomputed mixed, lattice and sampling errors

Let \(C=\log X,\ M=C^2/(\log3\log5)\). Use \(N_A\) for the count of powers of base \(A\) up to \(2X\), \(N=N_3N_5\) for the outer rectangle, \(g(s)=[(2X-s)_+-(X-s)_+]/X\) and \(P_q\) for the eventual-cycle label law. The positive measure \(\mu_{X,q}\) gives each rectangle label weight \(g(s)/M\), so \(J_{X,q}=\mu_{X,q}*\nu_q\), \(H_q=P_q*\nu_q\).

- The partial-period TV per axis is bounded by \(2q/N_A\), even for nonunit powers, by removing the preperiod and the incomplete final cycle. Pairing the axes doubles TV to an \(\ell^1\) bound before the factor \(N/M\le4\), giving \(48q/C\) since \(\log15<3\).
- For \(C\ge9\), \(1\le N/M\le(1+3/C)^2\), so the normalization costs at most \(9/C\).
- A rectangle label with \(s>X\) has a power in \((X/2,2X]\), with at most two choices on each axis. Its total possible lost mass is at most \(2(N_3+N_5)/M\le12/C\), also covering labels beyond \(2X\), whose weight is zero.
- Hence \(\|\mu_{X,q}-P_q\|_1\le69q/C\). With normalized residue inner products, \(0\le H_q,\nu_q\le q\) and \(\langle1,H_q\rangle_q=1\), so \(2|\langle J_{X,q},H_q\rangle_q-\|H_q\|_q^2|\le138q^2/C\).

For a fixed coordinate coset mod \(q\) and a closed disk of radius \(R\), tile by half-open squares of side \(q\) centered at coset points. If \(d=q/\sqrt2\), the count times \(q^2\) is between the areas of disks of radii \((R-d)_+\) and \(R+d\), up to null boundaries. Thus the absolute error from \(\pi R^2/q^2\) is at most \(\sqrt2\pi R/q+\pi/2\le5R/q+2\). At \(R=0\), this still counts the actual origin. For a negative endpoint use an empty disk instead. For each \(s\), apply this to the upper and lower endpoints separately. In summing the error, the sum of \(H_q(a^2+b^2+s)\) over the \(q^2\) coordinate cosets is exactly \(q^2\langle H_q,\nu_q(\cdot-s)\rangle_q\). The two errors per coset are bounded by \(10\sqrt{2X}/q+4\). This gives #1534's \(E_{\rm lat}\) as written, and
\[
E_{\rm lat}\le40\sqrt2\,q^2/\sqrt X+16q^3/X
\]
from \(N/M\le4\) and \(\langle H_q,\nu_q(\cdot-s)\rangle_q\le q\).

The empirical average \(X^{-1}\sum H_q(n)^2\) is at most \((1+q/X)P_q^*\), where \(P_q^*=\|H_q\|_q^2\le q\) and each residue count is at most \(X/q+1\). Expanding the square then gives
\[
\widetilde D_X(q)/\pi^2
\le (L/\pi^2-P_q^*)+\eta_{\rm raw}(X)
  +2|\langle J_{X,q},H_q\rangle_q-P_q^*|
  +2 E_{\rm lat}/\pi+qP_q^*/X .
\]
The last two terms are at most \(120q^2/\sqrt X+33q^3/X\), using \(\sqrt2<3/2\) and \(\pi>1\). This confirms the manuscript's constants directly.

## The explicit stopping check

The raw proof works for any fixed integer \(Z\ge1\): the small-divisor total variation bound is valid even when it is larger than one, and the smooth order-tail estimate remains an upper bound for every cutoff. The diagonal budget is at most \(18480/C\), since \(\log3\log5<4,\ \log2<1,\ C\ge9\). Also \(4608Z+1080(1+\log Z)\le6768Z\) and \(1+2\log C\le3\sqrt C\). Thus with \(Q=T^T\ge q\) the six residual terms are bounded by
\[
384R_3^*(Z),\quad 10^{30}D X^{-1/32},\quad
M_0/C,\quad 59904/\sqrt C,\quad120Q^2/\sqrt X,\quad33Q^3/X.
\]
Here \(M_0=18480+6768Z+138Q^2\). [Wave 115 analytic receipt](sources/wave115-proof.md)

Set \(\delta=4984780015/10^{18}\), \(B=((11/10)216)^2\), \(\eta_*=\delta^3/(432\cdot217 B\,144\cdot2^{235})\), and \(\epsilon=\eta_*/8\). At \(Z=3^{2^{513}}\), \(w=2^{512}\) in #376 and \(384R_3^*(Z)\le30240\cdot518/2^{512}<\epsilon\). The five corresponding gates in the manuscript's \(K\) bound the other five terms by \(\epsilon\) for every real \(X\ge2^K\): \(C\ge K/2\), \(X\ge K\), \(\log_2 D=10\cdot2^{257}\), \(10^{30}<2^{100}\), and \(2^{-361}\le\epsilon\). The other two gates ensure the count normalization and TV bounds. No loop or integer expansion is necessary to specify the finite, computable power. The exact manuscript expression for \(K\) is preserved in [combined.md](sources/combined.md).

The two strict budgets are
\[
217B\bigl(4R_3^*(T)C_{\rm sp}^2\bigr)
 <\delta^3/432,\qquad
217B C_{\rm sp}^2\,\eta_X
 \le217B(144\cdot2^{235})\,6\epsilon <\delta^3/432 .
\]
The cube-root loss is strictly below \(\delta/2\), and the TV loss is at most \(\delta/2\). Therefore the actual finite-window proportion in each specified class is strictly below \(\mathcal B_r+\delta\le226891950647694/10^{18}\). This positive slack is essential to the claimed comparison.

## Corrections and receipt boundary

The 1999 source prints \(1/(2\pi\sinh^2(\Delta/2))\) in Proposition 2.3 while its transform and proof require \(1/(4\pi\sinh^2(\Delta/2))\). The literal first factor gives mass two and fails the lower-kernel comparison at the center. The revised mass-one construction avoids it. The dyadic recurrence retains the full even divisor sum, as in Wave 115. No further analytic correction to the declared threshold was required. [Chamizo 1999, Proposition 2.3 and Lemma 2.4](https://www.jstage.jst.go.jp/article/jmath1948/51/1/51_1_237/_pdf/-char/ja#page=6)

The manuscript, #1534 control, and independent rational budget and real-endpoint lattice checks all ran locally. The finite controls validate arithmetic and normalization; the all-real-\(X\) result comes from the proof above. Run `python3 -I -B check.py --full` to verify the files and rerun these controls. The original #367, #356, #693, and #765–774 priority scopes are preserved.
