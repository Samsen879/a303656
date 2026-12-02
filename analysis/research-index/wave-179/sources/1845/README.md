# Bound the entire true-axis single-mark subtraction budget

A size-resolved half-dimensional prime sieve envelope gives a candidate ceiling below 0.543 of the native Gram budget even for both orientations; the original lower-sieve switch sector is at most 8/45. Thus if independently confirmed, this whole class cannot meet the 0.5705 hurdle. Fixtures and exact numerical inequalities replayed, analytic audit queued. No global rate change.

**The entire single-mark branch with one true \(\kappa\) axis is too small to meet the \(226.89\) ppm second-moment requirement.** Even perfect subtraction of its original Selberg weight, in both orientations, can recover less than \(0.543\,\mathcal G_{\lambda\lambda}\). The required deduction exceeds \(0.5705\,\mathcal G_{\lambda\lambda}\). At least \(0.0275\,\mathcal G_{\lambda\lambda}\) must therefore come from other events or a different inequality.

The existing lower-sieve switch has a stronger size restriction. Its \(k\le X^{1/3}\) sector carries at most \((8/45)\mathcal G_{\lambda\lambda}\) across both orientations, leaving more than \(0.3927\,\mathcal G_{\lambda\lambda}\) to find. These are upper bounds on the **actual available subtraction**, independent of how well the lower count is optimized.

### The available subtraction as a function of size

Keep the original native label rectangles, \(L=\log X\), \(I=(x,x+Y]\subset[X/2,X]\), \(Y\ge X/L^A\), and a fixed open physical cell \(C\bmod M\), where \(M=216Q\) and \(Q\) has only inert prime factors at least \(7\). Write \(T=|I\cap C|\) and \(D=\lfloor\sqrt T/(\log T)^5\rfloor\). Use the original optimal Selberg square \(W(n)\) and its local pair constant \(\mathcal C_{h,Q}\), with \(h=t-s\).

For a pair of labels, consider points with exactly one true \(\kappa\) remainder and exactly one distinct inert prime \(p\le D\) dividing the other remainder. In one orientation, the contribution with a simple mark has the form
\[
n-s=mpP,\qquad \kappa(m)=\kappa(n-t)=1,\qquad
m\text{ odd},\quad p\le D<P,
\]
where \(p,P\) are inert primes. Put \(k=mp\). If the simple-mark branch is restricted to \(k\le X^\alpha\), its weighted mass, normalized by \(T/L\) and averaged over the original labels, is at most
\[
B(\alpha)\mathcal G_{ij}(C),\qquad
B(\alpha)=\frac{4\sqrt2}{3}\int_0^\alpha
                \left(\frac{u}{1-u}\right)^{3/2}\,du.
\tag{1}
\]
Repeated marks have zero limiting weighted mass in this normalization. The unrestricted simple-mark branch has \(k\le X/D=X^{1/2+o(1)}\), so its ceiling is \(B(1/2)\). All these statements concern the genuine integer points and the original square weight.

### Proof of the envelope

**Retain the local factors in the prime-axis upper sieve.** Let
\[
E=\{3\}\cup\{q:q\mid Q\},\qquad
R_E=\prod_{q\in E}(1-1/q)^{-1},\qquad
P_2=\prod_{q\equiv3(4)}(1-q^{-2}).
\]
Write \(K_h=\prod_{q\equiv3(4),\,q\notin E}k_q(h)\), where \(k_q(h)=[1-(2-\mathbf1_{q\mid h})/q]/(1-1/q)^2\). Thus the previous pair normalization is \(\mathcal C_{h,Q}=2R_E^2P_2K_h\).

For fixed \(m,p\), use the actual interval \(((x-s)/k,(x+Y-s)/k]\) for \(P\), in the unique unit class mod \(M\). Apply the half-dimensional **upper** sieve on \(kP-h\) to depth and level \((X/k)^{1/2}/L^B\), with \(B\) fixed sufficiently large. The reference forbidden density is \(1/(q-1)\). Primes dividing \(h\) remove that forbidden root. Their exact correction is \((q-1)/(q-2)\), precisely the collision ratio in \(k_q(h)\). The only additional removed inert prime can be \(p\). If \(p\mid h\), there are no true right-axis hits. Shared **split** divisors of \(m\) and \(h\) do not affect this sieve, so there is no need for the earlier lower bound’s coprimality restriction on \(m\).

The product for the reference density has coefficient \(\sqrt{(\pi/2)e^{-\gamma}P_2}\,R_E\prod_{q\notin E,\ q\equiv3(4)}k_q(1)\) in front of \(1/\sqrt{\log z}\). Using \(F_{1/2}(1)=2\sqrt{e^\gamma/\pi}\) and \(M/\phi(M)=2R_E\) therefore gives, for \(p\ge X^\delta\) with \(\delta>0\) fixed,
\[
\#\{P\text{ in the actual progression}:\kappa(kP-h)=1\}
\le (1+o(1))\,
\frac{4\sqrt{P_2}\,R_E^2K_h\,T}
     {mp\,[(1-\log(mp)/L)L]^{3/2}}.
\tag{2}
\]
The removed mark factor is \(1+o(1)\) here. Removing any forbidden primes only weakens the reference dimension inequality, so the upper-sieve error constants stay uniform in \(h,k\). Maximal Bombieri–Vinogradov applies at both literal endpoints with moduli \(Md\); the prime scale is \(X/k\ge X^{1/2-o(1)}\). Its remainder can be made smaller than the main scale in (2), uniformly, before summing over \(m,p\). [Semi-linear upper sieve, Lemma 3.3](https://arxiv.org/pdf/2108.09212) · [Bombieri–Vinogradov](https://doi.org/10.1112/S0025579300005313)

**Integrate the original mark weight.** Put \(b=\log p/L\), \(u=\log m/L\). The square is \((2b)^2+o(1)\) on \(b\ge\delta\), from the previous optimal-weight formula. The inert-prime harmonic measure tends to \(db/(2b)\). The odd split-only cofactor measure, divided by \(\sqrt L\), tends to
\[
\frac{\sqrt{P_2/2}}{2\sqrt u}\,du,
\]
by partial summation of its one-variable Selberg–Delange asymptotic. In particular the \(\tfrac12\) for the marked prime, the cofactor constant, and the cell factor in (2) combine to give
\[
\sqrt2\int_{b+u\le\alpha}
       \frac{b}{\sqrt u(1-b-u)^{3/2}}\,db\,du
\]
relative to \(\mathcal C_{h,Q}\). Integrating first over \(b+u\) gives (1). The limiting cofactor measure has no atom at zero, and the numerator cancels the harmonic singularity as \(b\downarrow0\).

**Control microscopic and repeated marks in the actual count.** There is also an exact identity, valid at small \(p\),
\[
1+\lambda_p=\frac{G_p(D)-G_p(D/p)}{G(D)},
\tag{3}
\]
where \(G_p\) omits \(p\). On each dyadic interval the numerator’s coefficients have bounded harmonic mass. To see this, dominate the coefficient at \(d\), multiplied by \(d\), by the fixed multiplicative function supported on squarefree inert products with prime value \(2q/(q-2)\). Its dyadic mean is bounded by Shiu’s theorem, since its prime reciprocal sum is \(\log\log x+O(1)\). Summing the dyads in (3) gives
\[
0\le1+\lambda_p\le1,\qquad
1+\lambda_p\ll\mathcal C_{h,Q}(1+\log p)/L.
\]
For \(p^2\mid n-s\), count at most \(T/p^2+1\) targets. Summing the weighted \(T/p^2\) terms costs \(O(T\mathcal C_{h,Q}^2/L^2)\); the endpoint terms cost at most \(D\). This includes repeated marks with or without extra large factors.

For simple \(p<X^\delta\), the bound (2) still holds with an absolute extra factor for the omitted mark. Combine it with (3), \(\sum_m1/m\ll\sqrt L\) on split-only cofactors, and \(\sum_{p\le X^\delta}(1+\log p)^2/p\ll1+\delta^2L^2\). This costs \(O((\delta^2+o(1))T\mathcal C_{h,Q}^3/L)\). The native collision exponential moments bound the averages of \(\mathcal C_{h,Q}^2\) and \(\mathcal C_{h,Q}^3\). Taking \(X\to\infty\) before \(\delta\downarrow0\) removes both contributions. A remaining simple mark requires exactly one further inert prime \(P>D\), because the remainder is \(1\bmod4\) and \(D^3>X\). [Shiu’s mean-value bound](https://doi.org/10.1515/crll.1980.313.161) · [Native collision averages, #1823](https://github.com/Samsen879/a303656/pull/1823)

### Which size budget matters

The existing switch makes the other remainder free of inert primes up to \(z>X^{1/3}\), so its bad tail has just two inert factors. Its lower prime sieve requires \(z<(X/k)^{1/2-o(1)}\). These requirements force \(\alpha<1/3\), regardless of constants. Even a perfect count there gives
\[
2B(1/3)\le\frac8{45}.
\]
Extending the same subtraction to the entire one-true, single-mark class would give at most
\[
2B(1/2)=\frac{8\sqrt2}{3}\left(\frac52-\frac{3\pi}{4}\right)<0.543 .
\]

For a nonnegative mixture with mean \(m_\lambda\), the second-moment certificate at \(\epsilon_0=226.89\) ppm needs a deduction of at least
\[
\frac{\pi}{2}\mathcal G_{\lambda\lambda}
-\frac{m_\lambda^2}{1-\epsilon_0}
\ \ge\
\left(\frac\pi2-\frac1{1-\epsilon_0}\right)\mathcal G_{\lambda\lambda}
>0.5705\,\mathcal G_{\lambda\lambda}.
\]
Thus the useful next subtraction target is an event outside this class, such as a multi-mark region or a region with both remainders false. The ceiling concerns this deduction from the existing majorant. It gives no sign for the true residual and no new zero-rate bound. [Audited \(226.89\) ppm certificate, #1560](https://github.com/Samsen879/a303656/pull/1560/files)

### Exact replay

The script certifies the numerical separation and checks (3) on two genuine native points in the same physical cell, one with a simple mark and one with a repeated mark. It outputs scaled original weights \(283637\) and \(28784\).

Run `python3 -I -B check.py` in this directory.
