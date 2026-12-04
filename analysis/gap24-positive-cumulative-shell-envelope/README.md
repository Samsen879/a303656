# Positive Gap-24 shell envelope via a cumulative level count

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Addresses the missing positive envelope in [#3681](https://github.com/Samsen879/a303656/blob/f33a18ac1e67a66451713723a754421c27222a49/analysis/gap24-positive-atom-persistence-barrier/README.md). This proof uses positive geometry and original absolute word weights, not the signed RMS bound. No individual-start power saving or Boolean existence result is asserted.

The following gives a **separate nonnegative envelope** for the original fixed-\(13\) residual. It uses no signed RMS input. On the primitive-row shell \(B=X^{2/5}\), it gives power-saving mean and RMS bounds on original start intervals of length \(U\ge X^{7/10+\eta}\). It also gives a separate estimate for recovering the literal endpoints from the original smoothing.

### Positive arithmetic majorant

Let \(P_\alpha(Z)\) be the original smoothed sum with the absolute values of the actual Brun word weights. Write \(P_\alpha^\sharp(Z)\) for the corresponding literal count, with \(Z<m\le Z+H\). Either dominates the absolute value of its signed sum. For \(Y=\sqrt X\), every real interval \(I\subset[X/3,X]\) of length \(U\ge H\) satisfies
\[
\begin{aligned}
 \frac1U\int_I P_\alpha(Z)\,dZ
 &\ll_\xi Ha_vX^\xi\left(\frac BY+\frac{X^{7/10}}U\right),\\
 \left(\frac1U\int_I P_\alpha(Z)^2\,dZ\right)^{1/2}
 &\ll_\xi Ha_vX^\xi\left(\frac BY+\frac{X^{7/10}}U\right)^{1/2}.
\end{aligned}
\]
The same bounds hold for \(P_\alpha^\sharp\), separately for both original phases.

The arithmetic input is a **cumulative level count**. For an original real level interval \(J\) of length \(L\) in \(m\asymp X\), the number of determinant-\(24\) matrices on the shell is bounded by
\[
 N(J)\ll_\xi X^\xi\left(\frac{LB}{Y}+X^{7/10}\right).
\]
The first term is the sum of the literal progression lengths. To bound the floor discrepancy, rotate columns only in the positive count so the longer primitive coordinate is \(q\asymp B\). The other coordinate \(c\) gives \(bc\equiv-k\bmod q\), \(k=24/d\). The exact quadratic endpoints have third \(c\)-derivative \(O(Y/B^3)\). One differencing step, completion on the squarefree part of \(q\), and trivial completion at its repeated prime powers give the discrepancy budget
\[
 \frac{B^2}{K}+\frac{B^2}{\sqrt S}
 +B^{7/4}\left(1+\left(\frac{KYS}{B^2}\right)^{1/4}\right)
\]
up to \(X^\xi\). The repeated-prime part enters to the fourth root, whose mean over the moduli is bounded. Taking \(K\asymp X^{1/10}\), \(S\asymp X^{1/5}\) gives \(X^{7/10}\). Both literal floor remainders, including equality atoms, are included in this positive count. [Pinned short-lag proof #3629](https://github.com/Samsen879/a303656/blob/74095f57a0d9edd2a633903f39c5fac0a8294822/analysis/gap24-fixed13-critical-paired-shell/README.md)

Each atom contributes to at most \(O(H)\) real starts, including under the original four-disk average. Thus the first-moment bound follows by counting matrices in the enlarged level interval of length \(U+O(H)\). For the second moment, the two exact norm identities bound the number of matrices at an individual level by \(r_2(4m)r_2(4m+96)\ll_\xi X^\xi\). The original absolute Brun envelope is \(\ll_\xi a_vX^\xi\) per matrix, giving \(P_\alpha(Z),P_\alpha^\sharp(Z)\ll_\xi Ha_vX^\xi\). Multiplying this pointwise upper bound by the first moment proves the second.

For \(U\ge X^{7/10+\eta}\) the envelope RMS saves \(X^{-\min(1/20,\eta/2)+\xi}\). This is an independent positive-count result, so it also makes the packing bound unconditional on this shell. For example, \(2H\)-separated starts with \(|\mathcal G_\alpha(Z)|>\tau Ha_v\) in an interval of length \(U\ge H\) number at most
\[
 O_\xi\!\left(\tau^{-1}X^\xi\frac{UB/Y+X^{7/10}}H\right).
\]
The \(X^{7/10}\) discrepancy is still larger than \(H\), so the argument does not give a saving at every start.

### Literal edge estimate

Let \(E_{\alpha,s}(Z)\) be the absolute Brun mass within distance \(s\) of either literal physical endpoint, \(0<s\le H\). The same count gives
\[
 \left(\frac1U\int_I E_{\alpha,s}(Z)^2\,dZ\right)^{1/2}
 \ll_\xi a_vX^\xi\sqrt{s(s+1)}
             \left(\frac BY+\frac{X^{7/10}}U\right)^{1/2}.
\]
Here s comes from the real-start measure of one atom’s edge band, and \(s+1\) from the uniform atom count. The difference between the original smoothed and sharp sums is bounded by this envelope with \(s=3\epsilon H\), keeping both actual endpoints. For integer starts the corresponding factor is \(s+1\), since an equality atom can contribute even as \(s\) tends to zero.



### Uniform completion and envelope details

The short-lag #3629 estimate applies for a fixed primitive long coordinate q and every partial short-coordinate interval. The determinant shift residues after differencing give the usual rational simple-pole prime-field sums. For q=q1*q2 (squarefree and powerful parts with disjoint supports), the per-modulus bound before summing the endpoint harmonics is B/sqrt(S) plus
```text
B^(3/4) q2^(1/4) gcd(h,q1)^(1/4) (1+(h Y S/B^2)^(1/4))
```
up to divisor/log factors. The weights 1/h absorb gcd via a divisor sum. Over q comparable to B, the sum of q2^(1/4) is O(B): bound the number of multiples of each powerful t by O(B/t), then use the convergent sum of t^(-3/4) over powerful t since their counting function is O(sqrt(T)). This avoids a worst-case powerful-part cutoff. At K=X^(1/10), S=X^(1/5), all three discrepancy pieces are O(X^(7/10+xi)). Rotation to the longer primitive row coordinate is used only in the unweighted count; fixed original masks and phases are reinstated by domination. Both phases can use the same comparison. An irrational or equality endpoint in a floor is bounded by the same discrepancy bound using its circle atom (limit of arbitrarily short enclosing intervals). The cumulative count holds with m in any fixed positive compact multiple of X, allowing the O(H) padding needed in #3681 without extending any signed estimate.

The original fixed-13 absolute coefficient bound used in #3629 follows from the true pointwise Brun product, controlled by X^xi using the divisor bound for m(m+24). The factor a_v can be retained since it is bounded below by an inverse logarithm, absorbed in X^xi. If the geometric convention subtracts the literal orbit mean, add the same proof's deterministic mean bound O(H a_v X^xi B/Y) to the positive envelope; it fits its first and second moments and the separated-start packing statement. At edges a separate mean-change term, if needed, is O(s a_v X^xi B/Y) and is dominated by the stated L² estimate. Packing follows by summing the integral over the disjoint padded radius-H intervals using the positive first moment, not from signed RMS. This is a shell statement at B=X^(2/5); the X^(7/10) discrepancy is larger than H=X^(2/3).

Run `python3 -I -B replay.py | cmp - replay.out`. The finite replay checks both original phases, separate native radial branches on two prime norm rows, and the exact original complete top-row residue progressions, including the integer equality-atom counts 0,1,1,0.
