# Exact edge crossing control and full start RMS on a fixed angular block

Baseline main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Original geometry and Brun outer coefficient envelope as in [#3653](https://github.com/Samsen879/a303656/blob/dec6fd498e7bef3fb41318271643febc726e7bdb/analysis/gap24-exact-norm-two-coordinate-start-rms/README.md). The fifth-derivative interior estimate is [#3670](https://github.com/Samsen879/a303656/blob/e0e457fb64a80d0d09527a3e2f945be66a941e5b/analysis/gap24-fifth-transverse-crossing-strip/README.md). Keep the fixed angular block 1/2 ≤ c/q ≤ 3/4, B ≤ sqrt(Q) ≤ 2B, and fixed start-independent masks in this block. The complete block estimate concerns the fixed-13 **geometric** term on these rows, not other angular blocks, spectral closure, or the conjecture.

The signed transverse estimate extends through both physical start edges. At \(B=X^{2/5}\), the enlarged crossing block \(m_*\in[X/4,5X/4]\) still has signed Gram contribution \(O(H^2X^{-1/1200+\xi})\) for the separated prime-norm family. The edge terms are included.

The same argument also gives a full principal **start RMS** on the fixed angular block, after treating close norms and the noncrossing complement. For the original fixed-\(13\) residual geometric sum on that block, the resulting bound is
\[
 \boxed{\left(\frac{3}{2X}\int_{X/3}^{X}|\mathcal G_\alpha(X,Z)|^2\,dZ\right)^{1/2}
 \ll_{C,\epsilon,\xi} Ha_v\,X^{-1/120000+\xi}.}
\]
This holds for each original phase. The saving is conservative. It is an average over real starts.

### The edge estimate

Write \(x=Z/X\). For a harmonic dyad \(F\) and distinct squared norms \(Q,R\asymp B^2\), set
\[
 s=\frac{|R-Q|}{B^2},\qquad
 D_s=\frac{FB^2}{X}s,\qquad \Lambda_s=\frac{FB}{\sqrt X}s .
\]
On the formal crossing band, the exact crossing location changes at rate \(\asymp D_s^{-1}\) per transverse harmonic. Use a layer of width \(\Delta=\Lambda_s^{-1/4}\) around each physical edge, when \(\Lambda_s\) is large. All cuts are made with the exact crossing-slope ceilings and floors.

- **Inside either edge layer**, there are \(O(1+D_s\Delta)\) harmonics. The actual truncated integral is \(O(\Lambda_s^{-1/2})\) per harmonic by second derivative near the crossing and first derivative elsewhere.
- **Inside the physical start interval, away from the layers**, the full stationary main term is valid with error \(O(\Lambda_s^{-1}\Delta^{-1})\). The error includes the omitted Fresnel tail at the hard start boundary. The exact stationary phase is the same one used in the fifth-derivative completion.
- **Outside the physical interval, away from the layers**, first derivative gives \(O(\Lambda_s^{-1}\Delta^{-1})\). The original integration endpoints remain \(X/3\) and \(X\).

For separated norms at the original critical scale, \(\Lambda\asymp D^4\), so \(D\Delta\asymp1\). The layer and the errors cost \(O(D\Lambda^{-3/4}+\Lambda^{-1/2})\) before Fourier coefficients. Both are smaller than \(D\Lambda^{-1/2}D^{-1/40}\), the signed interior budget. This argument avoids replacing a truncated stationary integral by a full one at an edge. It works with the original four-disk average inside each paired mode; the dephased endpoint amplitudes have the bounded derivatives needed for the two integral tests.

### Closing the remaining start-RMS budget

Let \(D_0=X^{1/30}\), \(F_0=B\sqrt X/H\), and call a dyad critical when \(D_0^{-1/1000}\le F/F_0\le D_0^{1/1000}\).

For \(s\ge D_0^{-1/10}\) in a critical dyad, the exact transverse fifth derivative has size
\[
 \frac{\Lambda_s}{D_s^5}\asymp D_0^{-1}(F/F_0)^{-4}s^{-4}.
\]
Three differences with shifts at most \(D_0^{1/10}\) give a \(D_0^{-1/80}\) saving on the stationary main term. The edge estimates above still apply. The dephased smoothing amplitudes and their required variation cost at most \((1+F/F_0)^6\); this and the change in \(\Lambda_s\) leave a squared-RMS saving of at least \(D_0^{-1/200}\).

For \(s<D_0^{-1/10}\), a norm-separation dyad has \(O(B^4s)\) pairs and \(O(1+D_s)\) crossing harmonics per longitudinal harmonic. The absolute integral bound \(\min(1,\Lambda_s^{-1/2})\) pays this part. Equal norms cost \(O_\xi(B^2X^\xi)\) in the squared comparison. Outside the enlarged crossing band, summing the first-derivative bounds in transverse distance costs, per longitudinal harmonic,
\[
 O\!\left((B/Y)\log X+\min\{1,(B/Y)/D_s\}\right)
\]
before Fourier coefficients and amplitude variation. This pays the noncrossing complement.

For noncritical dyads, the earlier endpoint-paired norm Gram estimate saves \((F/F_0)^{3/4}\) below the critical band or \((F/F_0)^{-1/4}\) above it. The latter sets the displayed \(X^{-1/120000}\) RMS saving. The squarefree-prime norm restriction can be dropped in this aggregation: split the finitely many CRT sheets and the \(O_\xi(X^\xi)\) row representations of each norm; each inverse-dot factor is still a linear twist in the completed harmonic. The Fejér guard and physical zero mode have larger savings. Applying the original Brun coefficient envelope after the support estimate gives the stated geometric RMS. All row masks in this conclusion are fixed in the start.



### Explicit critical-band budget

Put f=F/F0 and d=D0. Powers below absorb dyadic logarithms and the elementary representation divisor factors into X^xi. For s≥d^(-1/10), D_s=d f s≥d^.899 and the fifth derivative is between constant multiples of d^(-1.004) and d^(-.596). With shifts up to d^.1, the final second-derivative normalized test is bounded by d^(-.148)+d^(-.397). The differencing diagonal costs d^(-.1) at each stage; three square roots give at least d^(-1/80). A stationary main coefficient has size F^(-2) Lambda_s^(-1/2) times the endpoint amplitude. Its total variation costs at most (1+f)^6: the dephased exponentials have O(f) fixed-order normalized derivatives of their phase, and on the transverse band the stationary point moves O(1) overall; fixed-order product differentiation uses at most six such factors. On multiplying by the O(B^4 s) norm pairs and O(F) longitudinal harmonics, the squared total for a separation dyad is bounded by
```text
H^2 f^(-1/2) s^(3/2) (1+f)^6 d^(-1/80),
```
which saves at least d^(-1/200). Edge layers/error cost a relative O(Lambda_s^(-1/4)+1/D_s) before this signed gain and harmless amplitude loss. In this range Lambda_s≥d^3.899. There is no requirement that Q/2 or R/2 be prime for these upper comparisons.

For s<d^(-1/10), use the per-separation bound B^4 s F^(-1)(1+D_s)min(1,Lambda_s^(-1/2)). When Lambda_s≥1 its two terms relative to H^2 are O(d^(-1) f^(-3/2) s^(1/2) + f^(-1/2) s^(3/2)); when Lambda_s<1 their bound is O(d^(-3) f^(-2)) since D_s≤1. These estimates maintain a strict margin under the critical-band amplitude factors. For the noncrossing complement the counted distance to the nearest edge is at least a constant times D_s, since the enlarged formal interval [X/4,5X/4] strictly contains [X/3,X]. The logarithmic part of the first derivative comparison is O(B^4/F * B/Y log X). The exceptional single nearest-integer bound is at most O(B^4/F * (B/Y)/(d f)) on each separation dyad, by using s*min(1,(B/Y)/(d f s))≤(B/Y)/(d f); both save a power versus H². Away from the critical harmonic band use the ordinary Gram estimate of #3653, including the literal endpoint-pair factor min(1,f). Its large near-crossing term after taking the square root is O(H f^(-1/4) min(1,f)); the other two terms are smaller by a power throughout the contributing range. Summation gives the conservative start-RMS exponent 1/120000.

### Exact edges and independent replay

At the two native controls the critical point is exactly at X/3 and X, respectively. The stationary phase is one-sided there: the quadratic Fresnel integral on a half-line gives half the full-line term with the same signature, not zero. The endpoint amplitude is nonzero and the relevant real cosine factors are bounded away from zero on the fixtures below. The proof above does not assume an interior formula in either edge layer.

Run `python3 -I -B replay.py | cmp - replay.out`. The replay checks exact derivative equality, distinct curvatures, physical phases and atoms, scale and frequency cutoff, as well as exact rational enclosures of the arithmetic and stationary cosine addresses. It is not a numeric second-moment integration.

For additional fixed gcd fibres d|24, replace c_Q by d²Q+(24/d)²/Q. The derivative, crossing-width and curvature comparisons used above are unchanged up to constants: the difference of the c_Q values is comparable to R−Q for comparable large Q,R. Apply the proof at each fixed fibre (and each fixed sheet as required for the splitting) and the triangle inequality in normalized L² over the finitely many fibres. No cancellation across fibres or across distinct Brun supports is claimed.
