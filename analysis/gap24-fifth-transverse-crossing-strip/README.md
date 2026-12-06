# Fifth-transverse-derivative saving for the exact prime-norm crossing strip

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. This addresses the signed block corresponding to [#3661 absolute comparison](https://github.com/Samsen879/a303656/blob/dfb83b9b3512e77bf84b1c21252cd0271922e328/analysis/gap24-endpoint-paired-absolute-gram-crossings/README.md). No proportional-harmonic or residue restriction in the transverse variable. Scope: the stated interior-crossing block of the original fixed-13 principal modes in the full start integral, not the full spectrum, all Brun words, or a pointwise estimate.

The generic prime-norm strip admits a signed power saving. At \(B=X^{2/5}\), take \(Q=2p\) and \(R=2p'\) in separated norm ranges, say \([1.1,1.2]B^2\) and \([2,2.2]B^2\), in the original angular block \(1/2\le c/q\le3/4\). Keep every integer transverse harmonic whose crossing lies in \([X/2,3X/4]\). The signed contribution of this off-diagonal block to the normalized principal Gram sum is
\[
 \boxed{O_{C,\epsilon,\xi}\!\left(H^2X^{-1/1200+\xi}\right).}
\]
This holds separately for phases \(73\) and \(181\), with both radial branches, the literal endpoint difference, and the original four-disk average. The saving is uniform in the native inverse-dot phases. The strip uses all its integer harmonics, without a proportional-harmonic restriction.

### Exact strip and transverse cancellation

Put \(Y=\sqrt X\), \(F_0=BY/H\), \(D=F_0B^2/X\asymp X^{1/30}\), and \(\Lambda=F_0B/Y\asymp X^{2/15}\). For \(h\asymp F_0\), set \(c_Q=Q+576/Q\) and
\[
 \rho(m)=\sqrt{\frac{R(4m+48-c_R)}{Q(4m+48-c_Q)}}.
\]
The exact transverse strip has endpoints
\[
 L_h=\lceil h\rho(X/2)\rceil,\qquad U_h=\lfloor h\rho(3X/4)\rfloor,
\]
intersected with the actual harmonic cutoff. Its unclipped length is \(\asymp D\).

Take the endpoint difference on each smoothing ray first. Factoring out the literal lower-endpoint exponential leaves a smooth amplitude with bounded derivatives in \(Z/X\). For \(n\in[L_h,U_h]\), stationary phase for the paired Gram integral gives a main term with exact crossing phase
\[
 \Omega_h(n)=\frac1M
 \sqrt{\frac{(h^2R-n^2Q)(c_R-c_Q)}{QR}},\qquad M=216\cdot13^2.
\]
The inverse-dot factor in \(n\) is a linear twist with the original residue modulo \(MR\). Combining the real branches gives finitely many signed terms of this form. The sum-phase terms have no stationary point.

The stationary amplitude, including both principal Fourier coefficients, has supremum plus total variation
\[
 O(F_0^{-2}\Lambda^{-1/2})
\]
across the hard strip. The crossing point moves by \(O(D^{-1})\) per unit change in \(n\) in the \(Z/X\) coordinate, and the stationary curvature is \(\asymp\Lambda\). The normalized stationary-phase error before the Fourier coefficients is \(O(\Lambda^{-1})\), uniformly up to both strip edges.

The gain comes from the **fifth derivative in the transverse harmonic**. Write \(z=h\sqrt{R/Q}-n\asymp D\). Then
\[
 \Omega_h(n)=\frac1M
 \sqrt{\frac{c_R-c_Q}{R}}\sqrt{z(2h\sqrt{R/Q}-z)},
 \qquad
 |\Omega_h^{(5)}(n)|\asymp D^{-1}.
\]
The fifth derivative has fixed sign: the leading derivative is that of \(\sqrt z\), and the relative error from the other factor is \(O(D/F_0)\). Three van der Corput differences with shifts at most \(D^{1/5}\) leave a second derivative of size \(\asymp s_1s_2s_3/D\). The second-derivative test gives \(O(D^{4/5}+D^{1/2})\) at that step. Taking the three square roots back gives
\[
 \sup_{\eta\in\mathbb R}\left|
 \sum_{n\in I}e\bigl(\pm\Omega_h(n)+\eta n\bigr)
 \right|\ll D^{1-1/40}
\]
for every subinterval \(I\) of the hard strip. The native inverse-dot twist is included in this uniform estimate.

For clarity, the exact finite completion on \([L,U]\), of length \(N\), is
\[
 \sum_{n=L}^U f(n)e(n\eta)
 =\frac1N\sum_{r\bmod N}\widehat f(r)
 \frac{e(L(\eta+r/N))-e((U+1)(\eta+r/N))}
      {1-e(\eta+r/N)}.
\]
Here \(\widehat f(r)=\sum_{n=L}^U f(n)e(-rn/N)\), and the quotient is \(N\) at an integer argument. Both signed Dirichlet endpoint terms are retained. Their normalized absolute sum is \(O(\log(2N))\), even at a resonance. Applying the derivative bound to the completed coefficients therefore saves \(D^{-1/40}\), up to logarithms, on the actual signed strip.

Summing over \(h,Q,R\) gives the boxed result. The stationary-phase errors save \(\Lambda^{-1/2}\) against the absolute budget, so they are smaller. This controls the interior-crossing block of the principal Gram sum; crossings near the start-interval edges and the other principal blocks remain open.

### Exact replay

I verified two certified Gaussian prime norms, **293,223** harmonics in the exact hard strip, and eight native phase-and-branch endpoint atoms. Run the packaged standard-library replay for the prime, hard floor, crossing and physical phase/branch checks.



### Details of the uniform normalized saving

To benchmark the differencing, use three shift lengths floor(D^(1/5)). Normalize by the original D after each step; intervals shortened by shifts stay intervals and the integral formula for three mixed finite differences makes the last second derivative a fixed-sign average of the fifth derivative. Its scale is between constant multiples of s1*s2*s3/D. The second derivative bound divided by D is at most O(D^(-1/5)), even on truncated subintervals, and the diagonal shift error is O(D^(-1/5)) at each step. Taking three square roots gives D^(-1/40). Tiny intervals may also be bounded trivially. The modified endpoint amplitudes may be based at the unshifted Z: the actual endpoint offsets are O(H), and their phase corrections and fixed-order Z/X derivatives are bounded since F0*H/(B*sqrt(X))=1. The slowly varying correction then has the same transverse derivative budget. The normalization across Q,R is O(B^4 D/F0 Lambda^(-1/2)) before the saving, which is O(H^2) at B=X^(2/5). Counting prime pairs trivially suffices. The signed comparison has uniform sheet multiplicity bounded by the fixed M; a positive representative is unique in the stated angular block for each 2p.

The second derivative and shift-difference estimates are the elementary van der Corput tools of [Graham–Kolesnik](https://assets.cambridge.org/97805213/39278/excerpt/9780521339278_excerpt.pdf#page=6), as in [the exact-norm predecessor #3653](https://github.com/Samsen879/a303656/blob/dec6fd498e7bef3fb41318271643febc726e7bdb/analysis/gap24-exact-norm-two-coordinate-start-rms/README.md).

Run `python3 -I -B replay.py | cmp - replay.out`. The replay is a finite arithmetic control, not a numerical evaluation of the asymptotic Gram integral.
