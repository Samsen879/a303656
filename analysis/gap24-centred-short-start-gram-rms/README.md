# Gap-24: centred exact-norm Gram estimates on shorter real start intervals

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Localizes [the original two-coordinate norm estimate #3653](https://github.com/Samsen879/a303656/blob/dec6fd498e7bef3fb41318271643febc726e7bdb/analysis/gap24-exact-norm-two-coordinate-start-rms/README.md). The conclusion is RMS over the stated start intervals, not uniform at individual starts.

The centred norm Gram estimate gives a shorter start RMS for the full geometric block. At \(B=X^{39/100}\), it pays every real start interval of length at least \(X^{67/75+\eta}\), for any fixed \(\eta>0\) in that range. In particular, on any interval \(I\subset[X/3,X]\) of length \(U\ge X^{9/10}\),
\[
 \boxed{\left(\frac1U\int_I|\mathcal G_\alpha(X,Z)|^2\,dZ\right)^{1/2}
 \ll_{C,\epsilon,\xi}Ha_v X^{-1/300+\xi}.}
\]
Here \(\mathcal G_\alpha\) is the original fixed-\(13\) residual geometric sum on \(1/2\le c/q\le3/4\), \(B\le\sqrt{c^2+q^2}\le2B\), with fixed row masks. One may impose squarefree \(q\). The bound holds separately for both original phases.

### Centring the phase on the short interval

Write \(Q=c^2+q^2\), \(Y=\sqrt X\), and \(\lambda=U/X\). The original row residue stays modulo \(MQ\), \(M=216\cdot13^2\). Explicitly, for \(u_1c+v_1q=1\) and top residues \((a_0,b_0)\bmod M\), the dot-product residue is
\[
 D_*\equiv u_1(Qa_0-kq)+v_1(Qb_0+kc)\pmod{MQ},
 \qquad k=24/d.
\]
The signed coefficients from both row coordinates are combined at each \(Q\) with this full inverse phase. There is no reduction at shared primes.

For \(h\asymp F\), put \(s=\sqrt{4m+48}/Y\). The remaining branch phase is \(\omega\sqrt{s^2-\beta_Q}\), where
\[
 \omega=\frac{Yh}{M\sqrt Q},\qquad \beta_Q=\frac{d^2Q+k^2/Q}{Y^2}.
\]
Compare **first derivatives at the centre** of the \(s\)-interval. Across that interval, the difference after normalizing by the central derivatives varies by \(O(\lambda(FY/B)|\Delta\beta|)\). If the central derivative gap dominates this variation, the first-derivative test applies. Otherwise the second derivative of the phase difference has size \((FY/B)|\Delta\beta|\).

For the latter pairs, on \(|Q-Q'|\asymp D\), the central derivative gate permits
\[
 O(1+FD/B^2)\ \text{values of }h',\qquad
 O(1+\lambda B^2D/Y^2)\ \text{values of }Q'\text{ per }h'.
\]
The normalized integral costs \(O(\min\{1,(\lambda^2 FD/(BY))^{-1/2}\})\). In the first-derivative region, the central derivatives for fixed \(h'\) are spaced by \(\asymp FY/B^3\). Summing those reciprocal gaps and applying the Gram row-sum bound gives the following local RMS for coefficients of size \(O(1/F)\):
\[
 \boxed{\displaystyle
 X^\xi\left[
 B+\frac{B^{5/2}}{\sqrt{\lambda FY}}
 +\frac{B^3\sqrt\lambda}{Y}
       \min\{1,(\lambda^2 FB/Y)^{-1/4}\}
 \right].}
\]
The \(\lambda\) in the near-pair count is what improves on restricting the previous full-length RMS estimate to a shorter interval. [Elementary derivative estimates](https://assets.cambridge.org/97805213/39278/excerpt/9780521339278_excerpt.pdf#page=6)


### Details of the local Gram count

Work within a single fixed gcd fibre and a single sign. On the image of the start interval let \(s_0\) be its centre and set
\[
 D_0=\omega s_0(s_0^2-\beta_Q)^{-1/2}
       -\omega' s_0(s_0^2-\beta_{Q'})^{-1/2}.
\]
The ratios of the first-derivative profiles to their values at \(s_0\) differ by \(O(\lambda|\Delta\beta|)\), by differentiating the profiles with respect to \(\beta\) and using that the ratios agree at \(s_0\). Thus on the far region the first derivative after one-profile normalization is bounded away from zero at scale \(|D_0|\) and has variation \(O(\lambda(FY/B)|\Delta\beta|)\); one integration by parts gives the normalized bound \(O(\min(1,(\lambda|D_0|)^{-1}))\). A pair in the near region has an exact second derivative dominated by its \(\Delta\beta\) term because \(\beta_Q=o(1)\). For fixed \(h'\), the central derivative varies monotonically with \(Q'\), at rate \(\asymp FY/B^3\), including the \(\beta_{Q'}\) correction. Hence the near strip has the asserted width in \(Q'\) and the far reciprocal sum is \(O_\xi(X^\xi(F+B^3/(\lambda Y)))\) per first term. When \(Q'=Q\), the near region consists only of its diagonal \(h'=h\). For the other near dyads, expand \((1+FD/B^2)(1+\lambda B^2D/Y^2)\); positive powers of \(D\) are maximized at \(D\asymp B^2\) with the displayed oscillatory saving. The term linear in \(\lambda B^2D/Y^2\) is dominated by the far row budget after normalization, while the cross term yields the stated \(B^3\sqrt\lambda/Y\) contribution. Weighing the row sum by \(O(B^2/F)\) gives the squared normalized RMS.

### Length thresholds and exceptional starts

The nonzero Fejér guard uses the displayed bound at \(F=K=\lfloor X^{1/4}\rfloor\), after dyadic summation with coefficients \(O(1/K)\). The guard zero mode costs \(O(B^2/K)\), and the value \(1\) at an integer includes the literal endpoint atoms.

For the paired principal modes, the exact endpoint difference supplies the separate factor \(\min(1,FW/B)\), where \(W=H/Y\). The differentiated amplitude has uniformly bounded variation after normalization, so the same local Gram estimate applies. Its largest scale is \(F\asymp B/W\). On each ray of the original four-disk average, the physical level has derivative comparable to one as a function of start. Thus a start interval of length \(U\) maps to one of comparable length, and the local estimates integrate over the original smoothing and both endpoints.

In particular, for \(B=X^\beta\), \(3/8\le\beta<2/5\), the full geometric RMS on \(U\ge X^{4\beta-2/3+\eta}\) is
\[
 \ll Ha_vX^{-\min\{\eta/2,\ 1-5\beta/2\}+\xi}.
\]
For the concrete \(U\ge X^{9/10}\) case, Chebyshev gives, in each phase,
\[
 \operatorname{meas}\{Z\in I:|\mathcal G_\alpha(X,Z)|>Ha_vX^{-1/600}\}
 \ll U X^{-1/300+2\xi}.
\]
This is a Lebesgue-measure assertion for real starts.

At \(B=X^{2/5}\), the **guard alone** still saves on \(U\ge X^{11/12+\eta}\). The full principal budget does not. For \(U=X^{1-\delta}\), its far term has exponent \(19/30+\delta/2\). Its near term has exponent \(2/3\) through \(\delta=1/15\), then \(7/10-\delta/2\). The two meet at \(U=X^{14/15}\) at the \(H\) scale. Raising \(K\) retains the principal scale \(B/W\); lowering it makes the guard estimate at least as costly. This is a boundary of the present Gram budget, not a lower bound for the signed geometric sum.

### Exact crossing control

I verified a first-derivative crossing on native rows with squarefree
\[
 q=7337305=5\cdot43\cdot34127,\qquad
 (c,c')=(3723409,3759913),\qquad (h,h')=(4466,4475),
\]
at \(X=314633186894048625\). Both rows lie in the angular and norm block above and admit both original phase sheets. To replay the crossing, set \(Q=c^2+q^2\), \(Q'=c'^2+q^2\), and
\[
 x=\frac{h^2(Q'^2+576)-h'^2(Q^2+576)}
         {h^2Q'-h'^2Q},\qquad m=(x-48)/4 .
\]
Exact rational arithmetic gives \(m\in[X/3,X]\). The two endpoint derivatives agree there, while their second derivatives differ. The phase sheets can be checked with top residues \((223,199)\) and \((61,37)\) modulo \(M\) using the full \(D_*\) congruence above.

Run `set -o pipefail; python3 -I -B replay.py | cmp - replay.out` for exact native and power-budget checks.

