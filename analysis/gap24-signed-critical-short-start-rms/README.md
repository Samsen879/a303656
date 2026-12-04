# Signed Gap-24 RMS on shorter original start intervals at the critical norm scale

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Uses the exact stationary phase of [#3670](https://github.com/Samsen879/a303656/blob/e0e457fb64a80d0d09527a3e2f945be66a941e5b/analysis/gap24-fifth-transverse-crossing-strip/README.md), edge handling of [#3674](https://github.com/Samsen879/a303656/blob/638149e93333f1e5ab0dbf280a8c58400069f087/analysis/gap24-edge-and-full-fixed-angular-start-rms/README.md) and the centered localized absolute Gram estimate of [#3656](https://github.com/Samsen879/a303656/blob/bb589845af370f660a8a8860d521b2547c59aab9/analysis/gap24-centred-short-start-gram-rms/README.md). Fixed angular block 1/2 ≤ c/q ≤ 3/4, B ≤ sqrt(Q) ≤ 2B; fixed-13 row masks independent of the start. No statement about the remaining angles or outside the original start interval.

Averaging the differencing shifts gives a power-saving RMS on substantially shorter **original start intervals**, with \(H=CX^{2/3}\) unchanged. At \(B=X^{2/5}\), on the same fixed angular block, for \(0<\eta\le1/600\) and every interval \(I\subset[X/3,X]\) of length \(U\ge X^{73/75+\eta}\),
\[
 \boxed{\left(\frac1U\int_I|\mathcal G_\alpha(X,Z)|^2\,dZ\right)^{1/2}
 \ll_{C,\epsilon,\eta,\xi}Ha_vX^{-\eta/400+\xi}.}
\]
Here \(\mathcal G_\alpha\) is the original fixed-\(13\) residual geometric sum with fixed row masks, separately for phases \(73\) and \(181\). The result keeps the literal endpoint floors, endpoint atoms, and original four-disk kernel.

### Gain from averaging the shifts

Write \(D_0=X^{1/30}\), \(\lambda=U/X\), \(r=F/F_0\), and \(s=|Q-R|/B^2\), where \(F_0=B\sqrt X/H\). For one harmonic dyad, a crossing strip over \(I\) has transverse length and normalized stationary parameter
\[
 N\asymp \lambda rD_0s,\qquad
 \Lambda_I\asymp\lambda^2rD_0^4s.
\]
The crossing phase itself is exact and its fifth derivative in the transverse harmonic has size
\[
 \lambda_5\asymp D_0^{-1}r^{-4}s^{-4}.
\]
The shorter start interval reduces the strip length while leaving this derivative scale unchanged.

For shifts up to \(K_d\le N\), three differences leave second derivative of size \(\lambda_5h_1h_2h_3\). Averaging the second-derivative bounds over all three shifts gives, after dividing by \(N\),
\[
 \ll (\lambda_5K_d^3)^{1/2}
       +\frac{\lambda_5^{-1/2}}{N K_d^{3/2}}.
\]
The factor \(K_d^{-3/2}\) comes from averaging the inverse square roots of the shifts. Three Cauchy–Schwarz steps put this bound, together with \(K_d^{-1}\), under an eighth root. The estimate is uniform on hard prefixes and in the native linear inverse-dot twist. [Graham–Kolesnik, van der Corput's method](https://assets.cambridge.org/97805213/39278/excerpt/9780521339278_excerpt.pdf#page=6)

For a quantitative choice, set \(\delta=30\eta\). In the critical band \(D_0^{-\delta/100}\le r\le D_0^{\delta/100}\), retain separated norms \(s\ge D_0^{-\delta/5}\) and choose \(K_d=\lfloor D_0^{1/5+3\delta/5}\rfloor\). Then \(N\gg D_0^{1/5+79\delta/100}\), and the averaged bound above is \(O(D_0^{-3\delta/2})\). After the eighth root and the smoothed amplitude variation, the squared-RMS budget still saves \(D_0^{-\delta/10}\).

The boundary layer has normalized width \(\Lambda_I^{-1/4}\) in the **local start variable**. Its \(O(1+N\Lambda_I^{-1/4})\) harmonics are kept and bounded by the truncated integral. Outside that layer the hard-edge error is \(O(\Lambda_I^{-3/4})\). Close norms are paid by counting, with the factor \(s(1+\lambda rD_0s)\) for norm-pair density and transverse occupancy. Noncrossing pairs are paid by first derivative. These costs are smaller than the critical signed budget. The noncritical dyads give the displayed RMS exponent \(\eta/400\); the guard and physical zero mode have larger savings.

The minimum length here is a threshold of this derivative comparison. At the central separated scale, \(\lambda_5\asymp D_0^{-1}\). Even with \(K_d=N\), its inverse-curvature term is \(D_0^{1/2}/N^{5/2}\), which gives no power saving at \(N=D_0^{1/5}\), corresponding to \(U=X^{73/75}\). This does not establish a lower bound on the signed sum below that length.

### Bad-start measure

For \(U\ge X^{39/40}\), the RMS saving is \(X^{-1/240000+\xi}\). In each such interval and each phase,
\[
 \operatorname{meas}\{Z\in I:|\mathcal G_\alpha(X,Z)|>Ha_v X^{-1/480000}\}
 \ll U X^{-1/240000+2\xi}.
\]
In particular, any contiguous interval on which that inequality holds throughout has length \(O(X^{39/40-1/240000+2\xi})\). This follows by embedding it in a tested start interval of length \(X^{39/40}\); it gives no bound at an isolated start.



### Uniform error comparison

In the local coordinate of length one the boundary layer proof uses the original interval I, and the enlarged formal strip can be taken with a padding of one interval length at either edge, intersected with a fixed compact extension of the original start region. We only use lengths up to the original total length, and can take a fixed fraction of U as the padding to keep the formal levels positive. The normalized first-derivative coefficient outside that strip is O(B/(lambda Y)) divided by distance to the exact transverse strip. Integral harmonic summation therefore costs a logarithmic term and at most one nearest harmonic with cost min(1, (B/(lambda Y))/(lambda r D0 s)) per norm pair. After the count of pairs by separation, these are below H² by fixed powers.

On a separation dyad the critical stationary squared budget before gain is at most H² r^(-1/2) s^(3/2): the shortening factor lambda multiplying occupancy exactly cancels lambda^(-1) from the normalized stationary integral. The other, single-harmonic part of the absolute comparison (when Lambda_I≥1) is bounded relative to H² by (lambda D0)^(-1) r^(-3/2) s^(1/2). If Lambda_I<1 use the trivial integral, which costs at most O(D0^(-3) lambda^(-2) r^(-2)) after counting. These bounds, and Lambda_I≥D0^(12/5) times mild factors for the retained separations, account for close norms and edge errors. The phase is unchanged by shortening; the bounded derivative costs of the dephased smoothing can be kept below (1+r)^6. Thus the optimum displayed shift average with its eighth root, even allowing those costs and r^(-1/2), exceeds the stated critical saving. For noncritical dyads the local centered estimate retains the displayed r^(-1/4)min(1,r) term; its far and diagonal terms and the Fejér guard are smaller by fixed powers in the present interval range. This gives an RMS rather than a pointwise statement. The consecutive-bad-start claim means an interval wholly inside the original start domain, and follows by taking a subinterval of tested length if the bad interval were longer, then applying the measure estimate.

Run `python3 -I -B replay.py | cmp - replay.out`. It checks eight exact short-interval controls, the 75 real transverse harmonics and adjacent excluded boundaries each time, full composite inverse-dot residues, original two literal starts per matrix, and all scale exponents. The finite control does not evaluate an oscillatory second moment.
