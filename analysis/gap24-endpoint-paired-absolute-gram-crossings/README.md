# Endpoint-first absolute Gram barrier for native Gap-24 modes

Frozen main: `21ca85cc4eb2058ea165ceedabeb60425532a54d`. The target is the **entrywise-absolute** normalized start Gram of the principal Fourier modes, not the signed start second moment. Use the fixed-13 residual geometry and Fourier degree `floor(X^(1/4))` from the exact-norm method in [#3653](https://github.com/Samsen879/a303656/blob/dec6fd498e7bef3fb41318271643febc726e7bdb/analysis/gap24-exact-norm-two-coordinate-start-rms/README.md). The principal saturation in [#3656](https://github.com/Samsen879/a303656/pull/3656) alone was an upper-comparison limit; the following gives a matching power-scale lower obstruction to this specific absolute-value comparison.

Taking the endpoint difference first still leaves an **absolute Gram obstruction at \(B=X^{2/5}\)**. On the native block \(1/2\le c/q\le3/4\), for either original phase, the entrywise-absolute principal Gram sum is
\[
 \boxed{\displaystyle \gg \frac{H^2}{(\log X)^2}.}
\]
This holds on the original start interval \([X/3,X]\), after combining both radial branches and both Fourier signs, with the four-disk average inside each paired mode. It is a lower bound for the comparison that takes absolute values of Gram entries. Cancellation in the signed Gram sum remains open.

### Native modes and exact crossings

Use the \(d=1\) fibre and squared norms \(Q=2p\), where \(p\) is an odd prime. Choose the unique positive row in the angular block with \(c\equiv q\equiv1\bmod M\), \(M=216\cdot13^2\). The fixed-ray-class, fixed-sector Hecke prime ideal theorem gives \(\gg B^2/\log X\) such norms in each of
\[
 [1.1B^2,1.2B^2],\qquad [2B^2,2.2B^2].
\]
Indeed, take Gaussian primes \(\pi\equiv1\bmod M\) in the sector for \((1+i)\pi=c+iq\). Unique factorization gives the uniqueness in the chosen angular block. The top seeds \((223,199)\) and \((61,37)\) admit the original phases \(73\) and \(181\), respectively. No squarefree condition on the coordinate \(q\) is needed for this subfamily. [Coleman, Relative norms of prime ideals in small regions](https://www.cambridge.org/core/journals/mathematika/article/abs/relative-norms-of-prime-ideals-in-small-regions/542D3713FA7DDCB69FD486662D43E548), specialized to a fixed angular sector and the principal fixed ray class. The degree-one prime ideals supply the main term; norm-square prime ideals contribute at most the square-root scale.

For \(h\in M\mathbb Z\), the full inverse phase \(e(-hD_*/(MQ))\) agrees across all admissible top sheets of that row, because \(D_*\equiv-24q\bar c\bmod Q\). Put
\[
 c_Q=Q+576/Q,\qquad
 \phi_{h,Q}(Z)=\frac{h}{M\sqrt Q}\sqrt{4Z+48-c_Q},
 \qquad F_0=\frac{B\sqrt X}{H}.
\]
For \(Q\) in the lower norm range and \(Q'\) in the upper one, an exact first-derivative crossing at \(Z_*\) occurs when
\[
 \frac{h'}h
 =\sqrt{\frac{Q'(4Z_*+48-c_{Q'})}{Q(4Z_*+48-c_Q)}}.
\]
As \(Z_*\) varies over \([X/2,3X/4]\), the allowed \(h'\) interval has length \(\asymp F_0B^2/X\) for \(h\) in a fixed narrow band about \(\theta F_0\), with \(\theta>0\) small and fixed. This length grows as \(X^{1/30}\). Thus, for each norm pair, there are \(\gg F_0^2B^2/X\) crossing pairs with both harmonics multiples of \(M\).

### The paired kernel survives the crossing

Let \(\Psi_{h,Q}\) be the exact four-disk average of
\[
 e(\phi_{h,Q}(m_\zeta(Z+H)))-e(\phi_{h,Q}(m_\zeta(Z))),
\]
where \(m_\zeta\) is the physical level on the smoothing ray. Write \(\Psi_{h,Q}=i e(\phi_{h,Q}(Z))b_{h,Q}(Z)\). Integrating the radial derivative between the two literal endpoints shows that \(|b_{h,Q}|\asymp1\) and its argument is uniformly small, with constants depending on the fixed \(\theta\) and \(M\). After rescaling \(Z/X\), its derivatives are bounded. This follows from \(m_\zeta(Z)-Z=O(\epsilon H)\) with the same bound for its fixed-order derivatives in the rescaled variable. The integrand giving \(b_{h,Q}\) has positive radial derivative and lies in a small complex sector.

For the crossing pairs, stationary phase on \([X/3,X]\) gives a leading difference-phase term of size \(\Lambda^{-1/2}\), where
\[
 \Lambda=F_0B/\sqrt X\asymp X^{2/15}.
\]
Its phase in turns is
\[
 \phi_{h,Q}(Z_*)-\phi_{h',Q'}(Z_*)+\frac18
 =\frac{\phi'_{h,Q}(Z_*)}{2}(c_{Q'}-c_Q)+\frac18.
\]
The sum-phase integral is \(O((F_0\sqrt X/B)^{-1})\). The stationary-phase error is \(O(\Lambda^{-1})\).

Combining the two radial branches and both Fourier signs makes the real principal mode a constant multiple of
\[
 \gamma_h\cos\!\left(\frac{2\pi hD_*}{MQ}\right)\operatorname{Im}\Psi_{h,Q},
 \qquad |\gamma_h|\asymp F_0^{-1}.
\]
There is a simple way to retain the real stationary contribution and both arithmetic cosines. Multiply \(h,h'\) together by one of \(1,2,4,8\). Each arithmetic cosine excludes at most one choice at a fixed small threshold: a phase close to a quarter-turn moves close to a half-turn and then to an integer. The stationary cosine with the \(1/8\) shift also excludes at most one choice: its bad unshifted phases are near \(1/8\) or \(5/8\), whose next three doublings stay away from the shifted zeros. One choice therefore keeps all three cosines bounded away from zero. The small amplitude arguments do not change that conclusion. The crossing stays at the same \(Z_*\), and this mapping loses at most a factor four in the pair count.

Consequently the real, paired Gram entries on these pairs contribute at least
\[
 \left(\frac{B^2}{\log X}\right)^2
 \frac{F_0^2B^2}{X}\,F_0^{-2}\Lambda^{-1/2}
 \asymp \frac{H^2}{(\log X)^2}
\]
to the absolute comparison. The signed estimate must use cancellation between the native inverse phases and the stationary phases displayed above. Sharpening the endpoint-pair estimate without signed averaging cannot give a power saving in this comparison.

### Exact finite control

I checked a native pair at \(X=60000000000000000\):
\[
 (c,q)=(3139345,4489993),\qquad
 (c',q')=(3540889,6461209).
\]
Their squared norms are twice the primes \(15007762084537\) and \(27142558326001\). Take \(h/M=1024\), \(h'/M=1377\). The crossing is obtained exactly from
\[
 4Z_*+48=
 \frac{1024^2(Q'^2+576)-1377^2(Q^2+576)}
      {1024^2Q'-1377^2Q},
 \qquad X/2<Z_*<3X/4.
\]
The reduced dot residues are \(8923000859254\bmod Q\) and \(48856158856734\bmod Q'\). Exact rational bounds on the square root at the crossing verify the cosine tests. Both rows admit actual determinant-\(24\) matrices at both phases in the physical range. For the first row, examples for phases \(73\) and \(181\) have top rows \((-225099577,-321944713)\) and \((-256493027,-366844643)\). With \(H=10^9\) in this finite control, the starts \(m-H\) and \(m\) realize the literal upper and lower atoms.

This obstruction concerns the native principal support comparison. It gives neither a signed Brun lower bound nor a pointwise conclusion. GitHub remained read-only.

### Scope and normalization

The start integral is divided by the length of `[X/3,X]`. The absolute comparison is for the original principal modes of the exact-norm geometrical decomposition before multiplying by any outer sieve weights, and uses the full composite sheet formula. For a fixed `Q=2p` there is at most one positive row in this angular block, since unordered positive representations of twice an odd split prime are unique. Restricting to the displayed ray class gives both coordinates 1 modulo `M`; its octant sector for the Gaussian generator is away from unit boundaries. At a multiple of `M`, all admissible top sheets for this row give the same phase, and the fixed seed proves that the multiplicity is positive. For either original phase separately, neither the other gcd fibres nor exterior angular blocks enter this matrix. For Vaaler's principal terms the coefficient is bounded below by a constant times `1/h` in these bands: `8 F0/K -> 0`, since `7/30<1/4`. This lower bound describes the prescribed comparison, not a counterexample to pointwise or start-RMS saving for the signed geometric sum.

Writing `Z=Xz`, the normalized difference phase divided by `Lambda` has bounded derivatives on the compact start interval, and curvature separated from zero near the crossing, uniformly across the selected separated norm ranges. The derivative is bounded away from zero off any fixed neighborhood of the crossing after the same normalization. This follows by factoring the derivative difference as a nonvanishing smooth factor times `(z-z*)`: square the two derivatives and use their affine radicands, then divide by their positive sum. Thus a uniform one-stationary-point expansion applies, with the `+1/8` signature for taking the lower-norm mode first and an `O(Lambda^-1)` integration-by-parts remainder outside the stationary neighborhood. Multiplication by a factor 1, 2, 4 or 8 gives only bounded multiplicity on ordered pairs and preserves the crossing. The elementary separation of the three cosine bad sets is made with a sufficiently small fixed arc radius; then choose the fixed harmonic scale small so the amplitudes shift the cosine phase by less than that radius.

Reproduce the finite arithmetic fixture with `python3 -I -B replay.py | cmp - replay.out`. It checks the exact crossing, primality, angle, arithmetic dot residues, cosine neighborhoods using rational intervals, and physical top rows for both phases. It is a crossing-and-sheets fixture, not a claim that these particular finite indices are below the Vaaler cutoff at the recorded X.
