# All nonzero frequencies in the balanced bulk block

Fix \(H=CX^{2/3}\) with \(C>0\) fixed, \(G=\log\log X\), \(B=H/G\), \(L=1+\log X\), \(v=X^\beta\) with \(0<\beta<1/87\), and \(P=X^{\beta/2}\). Use the original window \((Z,Z+H]\) for any real \(Z\in[X/3,X]\), the bulk rows \(a_0\le Z-H\), and each phase \(73,181\bmod216\) separately. The denominator block consists of all \(D=pq\) for distinct split primes \(P\le p<q\le2P\). The original frequencies in this block are \(k/(108D)\) with \((k,D)=1\). [The natural-scale predecessor, exact #3062 head](https://github.com/Samsen879/a303656/commit/6b060c3cdd301d9a0aef3e6f5158d8e5b915f388)

**Theorem.** The signed contribution in either open sign of frequency, within any clipped magnitude interval \([a,b)\), \(0\le a<b\le\infty\), is
\[
 O_{C,\beta}\bigl(H(1+\log L)/L^2\bigr)=o(H/\log v).
\]
In particular one may include all nonzero original harmonics of this balanced bulk block. The theorem uses the original optional Brun factors, projected signs and two literal physical endpoint profiles. It gives no estimate for other denominator blocks, turning rows, or the full pointwise Boolean target.

## The period bound starts at the first projected harmonic

Use the native variables \(A=s^2+t^2\), \(g=1,3\), \(n=6/g\), \(sb-tc=n\), \(x=(sc+tb)/A\), \(a_0=g^2A+n^2/A-12\) and \(m(j)=a_0+A(x+j)^2\). At \(Y_i=Z+iH\) put \(R_i=Y_i-a_0\), \(F_i=\sqrt{R_i/A}\), \(S=\sqrt{AR_0}\), and \(\lambda_i=\sqrt{A/B}+\sqrt{AR_i}/B\). In the bulk \(H\le R_0\le R_1\le2R_0\). Thus
\[
 \lambda_i\asymp S/B,\qquad
 \lambda_1\le\sqrt2\lambda_0,\qquad
 \Delta=F_1-F_0=\frac{H}{S(1+\sqrt{R_1/R_0})},\qquad
 \lambda_0\Delta\ll G.
 \tag{1}
\]

Keep the original Möbius projections. A removed divisor \(\ell\mid D\) gives \(r=D/\ell\) and projected period \(M=108r\), with coefficient \(\mu(\ell)y(D)P_D(A)\prod_{\pi\mid\ell}R_\pi(A)/\pi\). The projected marks retain the literal phase and the actual gates of \(r\). A projected term contains only nonzero \(u/M\) for \(u\in\mathbb Z\) in the fixed sign interval, since the original numerator sum is first restricted to that open sign and only then expanded by Möbius. If such a term is active at either endpoint, its lowest possible magnitude \(1/M\) is within the support \(|\xi|<20\lambda_i\). It follows from (1) that
\[
 S\gg_C B/r \gg_C X^{2/3-\beta}/G .
 \tag{2}
\]
This does not use a supplied lower frequency cutoff. In particular even in the small-norm branch all active largest top pivots are \(\gg_C X^{1/6-\beta}/G\). [Original projected signs and marks](https://github.com/Samsen879/a303656/commit/a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8)

For an exponential sign \(\epsilon=\pm1\), on the common plateau \(|\xi|<4\lambda_0\) use the exact signed upper-minus-lower expression of #3058:
\[
 \frac1M\sum_{\xi}e(\xi\theta_0)
          \frac{e(\epsilon\xi\Delta)-1}{2\pi i\,\xi}
   =\epsilon\int_0^\Delta \frac1M
                   \sum_{\xi}e(\xi(\theta_0+\epsilon t))\,dt .
 \tag{3}
\]
Here \(\theta_0=x+j_0+\epsilon F_0\) with \(j_0\) the chosen nearest representative of the true projected mark. Each sum is clipped to the actual interval in the fixed open frequency sign. The normalized geometric sum on the right is periodic in its argument with period \(M\), and its integral over any full period is exactly zero, term by term since all \(u\ne0\). Thus (3) can discard \(\lfloor\Delta/M\rfloor\) complete periods **before** taking absolute values. The remaining segment has length \(t_0<M\), \(t_0\le\Delta\). The geometric sum is \(O(\min(\lambda_0,\operatorname{dist}(\theta_0+\epsilon t,M\mathbb Z)^{-1}))\) on a nonempty plateau interval, as \(M\lambda_0\gg1\). The integral on the residual segment is \(O(\log(2+\lambda_0t_0))=O(\log(2+G))\), by splitting at the lattice point and the distance midpoints if necessary. If \(\delta_0=|\theta_0|\ge2\Delta\) and \(\delta_0>0\), one also has \(O(H/(S\delta_0))\) directly by staying away from the lattice. The multi-period cancellation is valid for every real endpoint and clipped numerator set, including a set with a single harmonic.

For the remainder \(|\xi|\ge4\lambda_0\), keep each literal profile separately on its actual support. Its sup norm plus variation after division by \(\xi\) is \(O(1/\lambda_0)\), since the magnitude interval is within \([4\lambda_0,20\sqrt2\lambda_0]\). The resulting separate kernel at \(Y_i\) costs \(O(\min(1,B/(S\delta_i)))\). The original disk sign and the minus sign of the lower endpoint remain in this decomposition. [Exact whole-interval predecessor](https://github.com/Samsen879/a303656/commit/e0357cd5461c5734fddc17a440846d15025556fb) · [Literal profile and physical window](https://github.com/Samsen879/a303656/pull/2353)

## Pooled physical displacement with multiple crossings

On the common plateau route every mark with \(\delta_0\le2\Delta\) into the central physical slab, even if it lies outside a geometric near range. At its original lower representative,
\[
 |m(j_0)-Z|\le4S\Delta+4A\Delta^2\ll H .
\]
The inequality holds without a bound on \(\Delta\) itself, since \(A\Delta^2\le H^2/(4R_0)\) and \(R_0\ge H\). Thus a segment that crosses multiple periods still contributes to the same central physical slab, with the \(O(\log(2+G))\) kernel from (3). One actual projected mark gives one chosen lower representative. Complete periods in the integral introduce no additional rows or shifts.

As before let \(U\le S<2U\) and split at \(A=(Z+12)/(2g^2)\) into small and large top norms. Use the geometric near range \(\delta_i\le c\) on the small-norm branch and \(\delta_i\le\min(c,U/X)\) on the large-norm branch for a fixed small \(c>0\). In those ranges the displacement \(d_i=|m(j_i)-Y_i|\ll_C S\delta_i\). The near envelope is therefore \(O(\log(2+G))\) for \(d_i\ll H\) and \(O(H/d_i)\) on outer physical shells, just as in #3058. This includes the central marks extracted above. For fixed \(r\) and endpoint, the signed ordered representation pairs give the same injection from actual selected marks. Each physical interval of length \(Y\gg H\) has gated count \(O_C(Y/r)\) by the fixed-resultant divided forms with the true prime assignments. An equality point is included in this upper count by a one-unit enlargement. The original signed polynomial allowance \(W_g(A)/L\ll_C(1+\log L)/L\), and the reciprocal sums of surviving and removed primes, give \(O_{C,\beta}(H(1+\log L)/L^2)\) after the central slab and \(O(L)\) outer shells. This bound uses no count of frequency bands or repetitions in \(U\). [Pooled physical estimate](https://github.com/Samsen879/a303656/commit/e0357cd5461c5734fddc17a440846d15025556fb) · [Fixed-resultant progression estimate](https://github.com/Samsen879/a303656/commit/ac0d2d706367cb8e181bb64ebb42244d54df0749)

## Completing at the actual small top scale

In the small-norm branch \(A\asymp_C U^2/X\) and \(F_i\ll_C X/U\), including when \(U\) is at the smaller scale in (2). For the remaining marks, \(w\gg_C1\) and the kernel costs \(O(H/(Uw))\) on a distance bin of upper width \(w\). All such true marked rows can be enlarged to a pivot-bottom box of width \(O(Q(w+X/U))\) in its pivot coordinate. Use the actual signed largest top pivot \(\sigma Q\), with \(Q\asymp_C U/\sqrt X\) on this branch. The other primitive coordinate \(u\) satisfies \(|u|\le Q\) and \((u,Q)=1\).

For fixed \(r\) keep the genuine shared-pivot modulus. If \(d=(Q,r)\), \(e=r/d\), and the local marks prescribe the pivot bottom coordinate \(z_*\bmod e\) and companion \(t_0\bmod d\), the other determinant equation is \(\sigma Q t_*-u z=n'\) with \(n'=\pm n\). The coordinate \(z=z_*+e z'\) has
\[
 z'\equiv\bar e\big((\sigma Q t_0-n')\bar u-z_*\big)\pmod{dQ}.
 \tag{4}
\]
This is the same complete marked conductor as in #3062. In particular the larger radius is an interval width, not an increase in \(Q\) or in the completed modulus.

Use the \(V_g\) cutoff from #3054, keeping the signed Brun extraction \(W_g/L\ll_C V_g/L\). The weighted top count is \(O_C(U^2/X)\) at this actual scale. Indeed the top box has side \(O_C(U/\sqrt X)\); in the squarefree expansion of \(V_g\) every modulus \(b\le X^{o(1)}\) is smaller than this side by (2). The at most \(6^{\omega(b)}b\) zero-test residue pairs each cost \(O_C(U^2/(Xb^2))\) in the box. The main product \(\prod_\pi(1+12/[\pi(\pi-2)])\) converges. This proof avoids the boundary error of a box at scale \(\sqrt X\). The zero term per mark is \(O((w+X/U)/r+1/Q)\); the last summand is absorbed since \(QX/U\gg_C\sqrt X\) and \(r\le4P^2\).

For the nonzero term the Fourier coefficients of the integer interval count, normalized modulo \(dQ\), satisfy the same inverse-frequency bound as in #3039. Its potentially long width affects only the zero coefficient. At most \(4^{\omega(r)}r\) local branches and the shared-pivot sum
\[
 \sum_{\substack{Q\le Y\\(Q,r)=d}}\sqrt{dQ}
 \le Y^{3/2}/\sqrt d,\qquad Y\asymp_C U/\sqrt X,
\]
give total completion error \(O_{C,\varepsilon}(X^\varepsilon r(U/\sqrt X)^{3/2})\) at fixed \(r\), using the pinned Kloosterman estimate and the polylogarithmic \(V_g\) coefficient sum. Only a bounded number of divisors \(d\mid r\) occur. After the reciprocal-prime sums and signed extraction, the main term is \(O(U^2(w+X/U)/(XL^3))\). The errors across all surviving moduli cost \(O_\varepsilon(X^\varepsilon P^4(U/\sqrt X)^{3/2})\), even without coefficient savings on the error. Multiplication by \(H/(Uw)\) bounds this by \(O_{C,\varepsilon}(H X^{-1/4+\varepsilon}P^4)\) per group and bin. All errors are negligible after the polylogarithmic counts of groups and bins. The main terms on the small-norm branch total \(O(H/L^2)\): per group the \(w\)-term costs \(O(HU/(XL^2))\), and the \(X/U\)-term costs \(O(H/L^3)\) by the geometric sum in \(1/w\). There are \(O(L)\) groups and \(\sum U/X\ll1\). [Pinned determinant and Fourier completion](https://github.com/Samsen879/a303656/commit/ac0d2d706367cb8e181bb64ebb42244d54df0749) · [Shared-pivot summation](https://github.com/Samsen879/a303656/commit/6b060c3cdd301d9a0aef3e6f5158d8e5b915f388)

On the large-norm branch \(A\asymp_C X\) and \(U\gg_C X^{5/6}\) already follow from \(R_0\ge H\). The remaining bins satisfy \(w\ge\min(c,U/X)\) and the same \(H/(Uw)\) kernel bound. Consequently the top/affine-bottom split and all its errors from #3062 still apply verbatim on this branch. Those estimates depend on \(U\), \(w\), and \(R_0\ge H\), with no use of a lower cutoff in the frequency interval. They contribute \(O_{C,\beta}(H(1+\log L)/L^2)\). This completes the proof.

All frequency clipping is on the original sign interval and on the two profile pieces, with a half-open magnitude convention at any join. Both physical endpoints remain closed upper disk minus closed lower disk. The inherited equality-atom allowance, when separated in the physical formula, is charged once. The replay checks exact swept-period cancellation in a clipped signed numerator sum, native many-period and noncrossing rows at the first projected harmonics, and a false mark when a genuine shared top-pivot digit is dropped.
