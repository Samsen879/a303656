# Fixed base conductors in the signed gap-24 packet

Use the exact windows of #2353 and #3000. Thus \(H=CX^{2/3}\), \(v=X^\beta\), \(0<\beta<1/87\), the original interval is \((Z,Z+H]\) for every real \(X/3\le Z\le X\), and the phases \(73,181\bmod216\) are kept separately. Write \(L=1+\log X\). Use the original signed Brun coefficients and, for smoothing, the full permitted \(X^\eta\le B\le H\). [Original coefficients](https://github.com/Samsen879/a303656/pull/2276) · [Endpoint comparison](https://github.com/Samsen879/a303656/pull/2353) · [Exact #3000 head](https://github.com/Samsen879/a303656/commit/a3983935d4ea6410f339b8fdf30ee6ced1f5c912)

**Theorem.** Fix any \(b\mid108\), including \(4,27,108\). Let \(D\) be eligible squarefree split, allowing \(D=1\), and consider the genuinely reduced frequency \(\xi=k/(bD)\), \(k\ne0\), \((k,bD)=1\). With \(1\le K\le X^{1/12}\), \(Y\ge2\), the summed magnitudes over \(D\le Y\), \(1\le |k|\le K\) are
\[
\ll_C X^{7/12}\left(K\sqrt{Y} L^{29}+K^2L^{14}\right)
       +X^{1/6}K L^8+X^{1/3}K^2L^4.
\tag{A}
\]
With \(D\le Y\) and \(0<|\xi|\le\Lambda\le X^{1/12}\) the summed magnitudes are
\[
\ll_C X^{7/12}\Lambda(1+\Lambda)Y^{3/2}L^{29}
       +(X^{1/6}\Lambda+X^{1/3}\Lambda^2)Y L^7 .
\tag{B}
\]
These are uniform for the two real endpoints, both phases and either transform. The constants can be taken uniform in \(b\mid108\). In particular \(K=\lfloor X^{1/30}\rfloor,\ Y=\lfloor X^{1/12}\rfloor\), or \(\Lambda=1,\ Y=\lfloor X^{1/20}\rfloor\), again give \(o(H/\log v)\), with power \(1/120\) before logarithms. One can take the finite union over all \(b\mid108\). Frequencies outside these packets and the critical Boolean count are outside the estimate.

## 1. Keep the base gate marked

Write the determinant-six row as top \((gs,gt)\), bottom \((c,z_b)\), with \(g\in\{1,3\}\), \(n=6/g\), \((s,t)=1\), \(s\) odd and \(t,c,z_b\) even. The relation is \(s z_b-t c=n\). Define \(A=s^2+t^2,\ x=(sc+t z_b)/A,\ a_0=g^2A+n^2/A-12\). At bottom shift \(j(s,t)\) the physical integer is \(m(j)=a_0+A(x+j)^2\); the two norms are \((gs-z_b')^2+(gt+c')^2=m(j)\) and \((gs+z_b')^2+(gt-c')^2=m(j)+24\) for the shifted bottom \((c',z_b')\).

The original period at divisor \(d\) is \(108d\). At the reduced frequency \(k/(bD)\) the original harmonics are exactly \(d=Df,\ h=(108/b)kf\). Indeed \((D,108)=1\) and \((k,bD)=1\). We may enumerate the base bottom residues modulo 216 by using period \(216d\): the phase gate, original divisor gate and exponential are each \(108d\)-periodic, so the double listing cancels with its normalization.

Let \(\mathcal B_\alpha\) be the bottom residues modulo 216 on the determinant line with both coordinates even and \(m\equiv\alpha\bmod216\). The solution line has 216 points because the primitive top is unimodular. On it \(z_b'\) is always even, and \(m\equiv1\bmod4\) forces \(c'\) even, so this retains exactly the original parity. It is the marked mod-108 gate expressed in bottom coordinates. Let \(\mathcal L_D\) be the original determinant and \(m(m+24)=0\bmod D\) bottom marks at the split part. Both sets refer to the same shift \(j\), and each pair of marks lifts by CRT to a unique \(j\bmod216D\). By the base mark this lift is even. Let \(x_{\ell_0,\ell_D}\) be the associated row coordinate. Then the exact row coefficient at the reduced frequency is
\[
\frac{y(D)P_D(A)}{216D}
 \sum_{\ell_0\in\mathcal B_\alpha}
 \sum_{\ell_D\in\mathcal L_D} e(kx_{\ell_0,\ell_D}/(bD)),
\qquad
P_D(A)=\sum_{(f,D)=1}\rho_v(Df)\prod_{p\mid f}\frac{y(p)R_p(A)}p .
\tag{1}
\]
Here \(R_p(A)\) is the original local root count from #3000, at most four, and \(e(u)=\exp(2\pi i u)\). CRT sums only the optional prime coordinates in \(f\). In particular no scalar phase density replaces \(\mathcal B_\alpha\). The lift in (1) is unambiguous for the character since \(bD\mid216D\).

## 2. Shared base digits and the fixed completion cost

Choose the larger magnitude top coordinate as the signed pivot \(\sigma q\), and let \(u\) be the other coordinate. Put \(a=\gcd(D,q)\), \(m_0=D/a\). Write \(b=b_\parallel b_\perp\), placing the full power of each base prime dividing \(q\) in \(b_\parallel\). Define
\[
Q=b_\parallel a q,\qquad M=b_\perp m_0,\qquad (Q,M)=1.
\]
In the \(s\)-pivot chart let \(z=c'\), and let \(w\) be the residue of the companion \(z_b'\bmod b_\parallel a\) obtained from \(\ell_0,\ell_a\). Set \(J=s w-n\). In the \(t\)-pivot chart take \(z=z_b'\), \(w=c'\bmod b_\parallel a\), \(J=n+t w\). In either chart the determinant gives
\[
z\equiv J\bar u\bmod Q,\qquad
e(kx_{\ell_0,\ell_D}/(bD))
=e_Q(k\sigma\bar M J\bar u)\,e_M(k\sigma\bar Q z)\,e(\gamma(u)).
\tag{2}
\]
Here \(e_r(t)=e(t/r)\), and terms modulo one have value one. The inverse of \(u\bmod Q\) exists from \((u,q)=1\) and the choice of shared primes. The smooth phase \(\gamma\) is \(knu/(bDsA)\) in the \(s\) chart or \(-knu/(bDtA)\) in the \(t\) chart, using the original pivot identities for \(x\). This is the required lift modulo \(b_\parallel a q\), which actually keeps the extra 2- and 3-power digits.

On a fixed base branch, the \(M\) factor in (2) splits by CRT into a constant at \(b_\perp\) from \(\ell_0\) and \(e_{m_0}(k\sigma\bar Q\,\overline{b_\perp}\,z_{m_0})\) on the coprime split marks. Their normalized periodic sum has Fourier coefficient \(\ell^1\) norm at most \(4^{\omega(m_0)}/\sqrt{m_0}\), by the sup bound \(4^{\omega(m_0)}/m_0\) and Parseval. Fixing \(u\bmod216\) and a native base bottom mark has only a fixed cost after \(1/216\) normalization, since there are at most \(216^2\) branches. The \(a\) branches retain the \(a4^{\omega(a)}\) count and \(1/a\) normalization. The joint residue indicator for \(u\bmod216a\) has Fourier norm one. The optional polynomial still has norm \(O(L^{12})\), by the same local root-count and harmonic-divisor bound as #3000.

The gcd in Weil is bounded by
\[
\gcd(k\sigma\bar M J,Q)=\gcd(kJ,b_\parallel q)
 \le b_\parallel\gcd(kn,q)
 \le 108 n\,\gcd(k,q).
\]
The equality discards the *extra* \(a\) in the modulus because its primes divide neither \(k\) nor \(J\), by reducedness and \(J\equiv\pm n\bmod q\). Thus \(\sqrt Q\), the gcd factor and \(\tau(Q)\le\tau(b_\parallel)\tau(aq)\) add only a fixed factor compared with #3000. Completion over any pivot prefix with each of the linear twists, followed by the same Fourier norms, gives
\[
\ll \frac{4^{\omega(D)}}{\sqrt D} L^{13}\,
      a\sqrt q\,\tau(aq)\sqrt{\gcd(k,q)} .
\tag{3}
\]
This also handles the branch that has both 2 and 3 in \(b_\parallel\). No sign or real-part pairing is required. [Weil–Estermann bound, equation (1.4)](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.70291)

## 3. Carry the exact packet and endpoints

Writing \(\lambda=|k|/(bD)\), the cutoff \(A_*=4(1+C)^2\max(1,\lambda^2 X^{1/3})\) of pinned #3000 depends only on the physical reduced frequency. Above this cutoff the transforms are in the flat part of the smoothed multiplier at each nonempty endpoint. The two exact radii are \(\sqrt{(Z-a_0)_+/A}\) and \(\sqrt{(Z+H-a_0)_+/A}\), and their difference is taken before partial summation. Its two variation bounds, including the smooth phase, are \(O_C(H(1+\lambda\sqrt X/q)/(q\sqrt X))\) for \(q\le\sqrt{X/216}\), and \(O_C(\sqrt H(1+\lambda)/q)\) above. The proof in #3000 uses monotone roots and the Lipschitz bound for cosine at this actual \(\lambda\), which is unchanged by (2). Below \(A_*\) the sharp and smoothed differences are \(O_C(\min(1/\lambda,H/\sqrt{AX}))\). The latter smoothed bound uses the \(O(H/X)\) difference of the two multiplier values, since both small-row endpoints are in the bulk. The active mark count in (1), after \(216D\) normalization, is at most \(4^{\omega(D)}/D\), so the entire small-row cost per mode is at most
\[
O_C\!\left(\frac{4^{\omega(D)}L^4}{D}
                (X^{1/6}+\lambda X^{1/3})\right).
\]

For (3) the shared-pivot average is still #3000's positive divisor expansion of \(\sqrt{\gcd(k,q)}\): if \(q=at\), \((k,a)=1\) and \(\gcd(k,q)=\gcd(k,t)\). The fixed base factor in (3) was already absorbed, so imposing or dropping extra divisibility by a base prime requires no averaging assumption. Write \(G(k)=\sum_{d\mid |k|}\tau(d)J_{1/2}(d)/d\), with \(J_{1/2}(d)=\sqrt d\prod_{p\mid d}(1-p^{-1/2})\). Then \(\sum_{1\le k\le K}G(k)\le K\zeta(3/2)^2\). The same pivot partial summation using \(q\gg_C\max(1,\lambda X^{1/6})\) as in #3000 bounds the large-row mode by \(O_C(X^{7/12} L^{14}16^{\omega(D)}G(k)(1+\lambda)/\sqrt D)\). For (A) use \(\lambda\le |k|/D\). For (B) there are at most \(b\Lambda D\) positive numerators, and \(b\le108\) is fixed. The same two tuple bounds for \(\tau_4,\tau_{16}\) therefore give exactly (A) and (B), including \(D=1\).

The discrete interval remains the closed upper disk minus the closed lower disk. An equality atom at a noninteger endpoint is zero. At an integral endpoint \(Y_i\asymp X\) its magnitude in the physical signed count is bounded by \(16\tau(Y_i)\tau(Y_i+24)\tau(Y_i(Y_i+24))=O_\delta(X^\delta)\) for each \(\delta>0\), using the representation and original signed coefficient bounds. It is counted once in the physical sum, independent of the Fourier packet. The inherited smoothing replacement estimate \(O(B/\log v)\) concerns that full signed sum.

## 4. Exact base amplitudes and a zero stratum

If \(A\equiv1\bmod3\) and a shift passes the native phase gate, then \(r=sc'+tz_b'\equiv0\bmod3\), from
\(r^2=A(m+12-g^2 A)-n^2\) and \(m\equiv1\bmod3\) in either \(g\)-stratum. At \(d=Df\), shifting \(j\) by \(36d\) preserves the gate modulo 27 by the quadratic difference \(72d\,r+(36d)^2A\), modulo 8 by divisibility by four of the shift, and modulo \(d\). For \(27\mid b\) it multiplies the character by \(e(36kf/b)\ne1\) since \((kf,3)=1\). Hence these row coefficients vanish exactly. This includes all primitive-\(27\) modes on pivots divisible by 3. Conversely for \(A\equiv2\bmod3\) the phase equation modulo 27 has two simple roots since its discriminant divided by four is \(A(\alpha+12-g^2 A)-n^2\equiv1\bmod3\) in both \(g\)-strata. The phase modulo 8 selects one even shift class modulo four. Therefore the two orbits in the 108-period have nonzero base amplitude at every reduced conductor divisible by 27, because the sum of two 27th roots cannot vanish and the 4-part is constant on that phase.

For a concrete mixed row take \(g=1,\ (s,t;c,z_b)=(11,1520;8,1106)\), \(D=65\). Its base gates modulo 108 are \(\{16,24\}\) at phase 73 and \(\{70,78\}\) at phase 181. The actual CRT base twist at \(k=1,b=108\) is \(D^{-1}\equiv5\), so its unnormalized amplitude at phase 73 is \(\zeta_{108}^{80}+\zeta_{108}^{12}\ne0\), with its negative in phase 181. At \(b=4\) the two unnormalized amplitudes are \(+2,-2\), whereas their base gate sizes are both two. The active split-prime factors on this row have three roots at 5 and four at 13. Each primitive local character is nonzero: a nonempty proper subset of prime-order roots cannot have zero sum, by the prime cyclotomic polynomial. Thus the mixed coefficient before the optional polynomial has genuine nonzero amplitude. The pivot \(q=1520\) shares \(5\) with \(D\) and the full 4-part with \(b\). Matching the split mark across the two phases changes a digit modulo \(4\cdot5q\) while preserving the residue modulo \(5q\). This rejects either scalarizing the base or reducing the shared lift to the old split modulus.

The native \(s\)-pivot row \((435,2;432,2)\) has a nonzero \(b=9\) shared 3-part at \(D=65\), with unnormalized actual base amplitude \(3(\zeta_9+\zeta_9^7)\) in either phase. In the same phase, fixing a split mark still leaves two distinct lift residues modulo \(9\cdot5q\) that coincide modulo \(5q\). Its primitive 27- and 108-part amplitudes vanish, as predicted. The \(t\)-pivot row \((7,450;4,258)\) checks the exact mixed lift when both base primes are shared. The deterministic replay checks the rational phase identities, their cyclotomic amplitudes, original harmonics and both literal endpoint equalities.
