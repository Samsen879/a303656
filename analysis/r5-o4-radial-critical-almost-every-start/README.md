**The centered first-insertion sum is \(o(S_\alpha)\) for almost every start, uniformly over a fixed band of critical window lengths.** This holds simultaneously in both native phases and for every subset of the split primes up to \(X^{1/6}(\log X)^{1/8}\). The same radial argument gives a mean-square bound directly on the arithmetic even newspace. The every-window bound remains open.

### Quantified result

Fix \(v\ge5\) and \(0<F_-<F_+<\infty\). Use the literal window \((Z,Z+H]\), phase \(\alpha=73\) or \(181\bmod216\), and actual mass \(S_\alpha(Z,H)\). Put
\[
C_{\alpha,p}=I^{(1)}_{p,0}+I^{(1)}_{p,24}-\frac{2S_\alpha}{p+1},
\qquad
D_\alpha=S_\alpha-M_\alpha(H),
\]
where \(M_\alpha(H)=c_{\alpha,v}H>0\) is the constant-spectrum mass on the fixed base cover. Set
\[
P=X^{1/6}(\log X)^{1/8}.
\]
There is one exceptional set of starts \(Z\in[X/3,X]\) of measure
\[
O_{v,F_-,F_+}\!\left(X\frac{\log\log X}{(\log X)^{3/8}}\right)
\]
outside which, **for both phases and every real** \(F_-X^{2/3}\le H\le F_+X^{2/3}\),
\[
|D_\alpha(Z,H)|+
\sum_{\substack{v<p\le P\\p\equiv1\bmod4}} |C_{\alpha,p}(Z,H)|
\ll_{v,F_-,F_+}\frac{X^{2/3}}{(\log X)^{1/8}}.
\tag{1}
\]
In particular \(S_\alpha\asymp_{v,F_-,F_+}H\) on these starts. This also gives the original weighted first-moment target there, in the two-sided form \(\mathbb E_{U}[\omega_{>v}(m(m+24))]=2\log R+O_v(1)\), where \(R=\log X/\log v\). Indeed \(S_p=2(I^{(1)}_{p,0}+I^{(1)}_{p,24})-I^{(2)}_{p,0}-I^{(2)}_{p,24}\). The second insertions summed through \(P\) cost \(O_v(H)\) by the prime-square substitution, primes above \(P\) contribute \(O(1)\) pointwise, and the remaining main sum is \(4\sum_{v<p\le P,\ p\equiv1(4)}1/(p+1)=2\log R+O_v(1)\). [Williams, Mertens’ theorem for arithmetic progressions](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf)

### Signed radial estimate

The key estimate for **each fixed \(H\)** in the stated band is
\[
\left(\frac1X\int_{X/3}^{X}
  \left[|D_\alpha|+\sum_{\substack{v<p\le P\\p\equiv1(4)}}|C_{\alpha,p}|\right]^2\,dZ
\right)^{1/2}
\ll_v (1+\pi(P))\sqrt{X\log X}.
\tag{2}
\]
Here \(\pi(P)\) is the ordinary prime-counting function. The same estimate holds for the sum of absolute even-newspace annulus pairings for the ray primes, when smoothed at radius \(X^{-1/2}\).

**Why the spectral bound is uniform in \(p\).** Each endpoint lift on a \(p\)-neighbor cover is an integral modular translate of \(i\) or of one of the finite determinant-\(24\) HNF anchors. There is an absolute positive lower bound on nonzero displacements of those points by the full modular group. The covers under consideration are torsion-free. At any such lift \(z\), take a nonnegative spectral test at frequency \(T\) with geometric support strictly inside that displacement bound. For example, take
\[
h_T(t)=(u(t-T)^2+u(t+T)^2)^2,
\]
where \(u\) is the Fourier transform of a sufficiently small, even, nonnegative smooth bump. Then \(h_T\gg1\) for \(|t-T|\le1\) and is nonnegative on the imaginary axis as well. In the diagonal pretrace formula only the geometric identity contributes. Spherical inversion bounds that contribution by \(O(1+T)\). This gives a **unit-width** spectral mass bound, with a constant independent of \(p\) and of the chosen lift. By Cauchy–Schwarz the cross spectral measure has total variation \(O(1+T)\) on each unit band. The same bound holds after projecting onto the actual even newspace, since its diagonal spectral measure is dominated by the full one. The normalization here is hyperbolic volume, as in the periodized kernel. [Petridis–Risager, §§4–5](https://arxiv.org/pdf/1408.5743)

**Where cancellation enters.** For \(t\ge1\), the disk transform has leading term proportional to
\(\sqrt{\sinh r}\,t^{-3/2}\cos(rt-3\pi/4)\), with remainder \(O(e^{r/2}t^{-5/2})\). After normalized disk smoothing at radius \(\delta=X^{-1/2}\), the leading Fourier measure has total variation
\[
b_j\ll j^{-1/2}\min(1,(\delta j)^{-3/2})
\]
on the \(j\)-th unit frequency bin, with the factor \(\sqrt{\sinh r}\) taken outside the measure. For a smooth majorant of an interval of \(r\)-length \(O(1)\), integrating the **square of the signed Fourier sum** gives an upper bound
\[
\ll \sum_{j,k}\frac{b_jb_k}{(1+|j-k|)^2}
\ll \sum_j b_j^2
\ll\log(2/\delta).
\]
This follows by Fourier transforming the majorant. The bound is uniform in its translate, and applies equally to the discrete and continuous spectral measures. The transform remainder costs \(O(\sqrt X)\) by the unit-bin bound. Since \(dr/dZ\asymp X^{-1}\), the real high-frequency root mean square is \(O(\sqrt{X\log X})\) at each endpoint. For bounded and exceptional parameters we use the annulus difference directly. Its transform is \(O(HX^{-25/64}\log X)\), by integrating \(2\pi\sinh r\,\varphi_t(r)\) over the two literal radii and using the congruence gap \(|\operatorname{Im}t|\le7/64\) off constants. The gap on the neighbor cover follows by lifting to the principal cover. [Petridis–Risager, (5.1)–(5.2)](https://arxiv.org/pdf/1408.5743), [Sarnak, congruence spectral gap](https://web.math.princeton.edu/sarnak/baltimore.pdf)

Apply these estimates to the exact orbit decomposition of the first insertion. Its two-by-two line pairing on the neighbor cover and its base subtraction have matching constant terms, so (2) uses the actual \(S_\alpha\). There are only \(v\)-dependent finitely many coarse anchors. The argument applies before any ray restriction and also applies to the even projection by itself. The prior positive boundary comparison at the narrower smoothing radius \(X^{-1/2}\) costs \(O_v(\sqrt X/p)\) per first insertion and \(O_v(\sqrt X)\) on the base. The substitution \(m+\sigma=pa\) leaves length \(\asymp\sqrt X/p\) and discriminant \(576\), within the short-sum theorem uniformly through \(P\). This gives (2) for the literal endpoints. [Nair–Tenenbaum, Theorem 1](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf)

To pass from fixed \(H\) to all critical \(H\), test a grid with spacing
\[
\Delta=\frac{X^{2/3}}{(\log X)^{1/8}(1+\log\log X)}.
\]
The positive mass on an interval of length \(O(\Delta)\) gives deterministic interpolation cost \(O_v(\Delta(1+\log\log X))\) for the left side of (1). The same short-sum bound applies to that interval. Chebyshev applied to (2) gives exceptional fraction \(O_v((\log X)^{-1/2})\) per grid width, using \(\pi(P)\ll P/\log P\). The grid has \(O_{F_-,F_+}((\log X)^{1/8}(1+\log\log X))\) widths. Taking the union for both phases proves (1).

For the **even pairing used in the previous transfer**, with radius \(X^{-1/3}(\log\log X)^{-2}\), the same good set controls all widths and all ray subsets above \((\log\log X)^8\). The prior transferred coefficient and endpoint estimates extend through this \(P\), since the transformed endpoint strips still satisfy the short-sum length condition. In that identity the common term costs at most \(O_v(|D_\alpha|\log\log X)\). Thus the summed even pairing is \(o(S_\alpha)\) on the good set. This uses radial averaging on actual congruence spectra. An estimate that controls the signed pairing at the exceptional starts is still needed for the every-window theorem.


### Independent finite replay and scope

`python3 -B verify.py` reconstructs the original phases and strip counts, exact weighted masses, signed insertion centers and endpoint interpolation. The measure bound is for starts in the stated real interval, uniformly in the fixed band of lengths, not for every start. At fixed v, #2295 entropy gives a Boolean lower bound of order at least H/(log X)^(2 log 2) on this good set, not H/log X. The analytic estimate remains a draft until a second complete analytical replay.
