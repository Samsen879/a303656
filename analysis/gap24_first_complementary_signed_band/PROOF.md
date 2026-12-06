# A signed endpoint estimate for the first lower bulk band

Keep the original smoothing \(H=CX^{2/3}\), \(G=\log\log X\), \(B=H/G\), \(L=1+\log X\), \(v=X^\beta\) with \(0<\beta<1/87\), and \(P=X^{\beta/2}\). Let \(N_0=X/(256B)\), and set \(N=N_0/(2L)\). Use the complete balanced block \(D=pq\) of distinct primes \(P\le p<q\le2P\), both \(1\bmod4\), and the original integer numerators
\[
 \xi=\frac{k}{108D},\qquad (k,D)=1,\qquad \frac{N_0}{2L}\le|\xi|<\frac{N_0}{L}.
\]
Use only the original bulk rows \(a_0\le Z-H\), every real \(X/3\le Z\le X\), and each phase \(73,181\bmod216\) separately. The physical window is \((Z,Z+H]\). [Frequency-width baseline, exact #3042 head](https://github.com/Samsen879/a303656/commit/630b01b6423638b0127076440c9d619bb151f595)

**Theorem.** For either sign of \(k\), the signed contribution of this band and balanced denominator block is
\[
 O_{C,\beta}\!\left(\frac{H}{L G}+\frac{H(1+\log L)^2}{L^2}\right)
 =O_{C,\beta}(H/(L G))=o(H/\log v).
\]
The two endpoint transforms at \(Z\) and \(Z+H\) are combined on the common plateau before bounding the sum. Outside that part, each literal endpoint is estimated directly. The same proof covers any clipped subinterval of the indicated band.

## The paired endpoint lemma

For a native row write \(n=6/g\), \(A=s^2+t^2\) for the primitive top, \(sb-tc=n\), \(x=(sc+tb)/A\), and \(a_0=g^2A+n^2/A-12\). Put \(Y_i=Z+iH\), \(R_i=Y_i-a_0\), \(F_i=\sqrt{R_i/A}\), and \(\lambda_i=\sqrt{A/B}+\sqrt{AR_i}/B\). Define
\[
 S=\sqrt{A R_0},\qquad \Delta=F_1-F_0=\frac{H}{S(1+\sqrt{R_1/R_0})}.
\]
In the bulk \(H\le R_0\le R_1\le2R_0\). In particular \(\Delta\le H/(2S)\), and \(\sqrt{A R_i}\le\sqrt{2}S\). The paired norms at integer shift \(j\) are \(m(j)=a_0+A(x+j)^2\) and \(m(j)+24\).

Use the literal shape \(\mathcal P=\widehat J_1\) supported on \([-20,20]\) with plateau \([-4,4]\). Write \(e(t)=e^{2\pi i t}\), and choose a sign \(\epsilon=\pm1\) of the disk exponential, separately from the sign of the frequency. If \(S\ge NH\), then \(4\lambda_i\ge4NH/B>2N\) for large \(X\). Both multipliers are exactly one on the entire band. Factoring out \(e(\epsilon\xi F_0)\) from the upper-minus-lower numerator gives
\[
 \frac{e(\epsilon\xi\Delta)-1}{\xi}
    = 2\pi i\epsilon\int_0^\Delta e(\epsilon\xi u)\,du .
\]
Its sup norm is at most \(2\pi\Delta\) and its total variation on each signed band is \(O(N\Delta^2)=O(\Delta)\). It therefore costs \(O((NH/S)/N)\) in sup norm plus variation. The signed endpoint factor, including the fixed \(2\pi i\) denominator, is preserved in this calculation. Frequency clipping changes the norm by at most two jumps of the same size.

For any projected mark \(j\bmod108r\), partial summation of the geometric numerator series now costs
\[
 O\!\left(\frac{NH}{S}\min\left(1,\frac1{N\delta_0}\right)\right),
 \qquad \delta_i=|x+j_i+\epsilon F_i|,
\]
where \(j_i\) is a nearest representative in the same progression to \(-x-\epsilon F_i\). This uses the projected normalization \(1/(108r)\). Only the lower center is needed when the endpoints are combined. For \(S<NH\) use both original profiles and the individual factors \(O(\min(1,1/(N\delta_i)))\), at each active endpoint \(20\lambda_i>N\). Thus the attenuation on a dyadic group \(s_0\le S<2s_0\) is always \(O(\min(1,NH/s_0))\), using a single center for the paired contribution or two centers for the separate contributions. A group crossing \(S=NH\) can be split. This lemma uses the actual disk-exponential signs and either integer-numerator sign. [Literal profile and window](https://github.com/Samsen879/a303656/pull/2353) · [Original geometric kernel](https://github.com/Samsen879/a303656/commit/0779f9d0d83d06d347dc8846f01b396232f0fdf8)

## Projection weights and physical incidence

Keep precisely the Möbius projections in #3042. If \(\ell\mid D\) is removed then \(r=D/\ell\) survives, the genuine marks modulo \(108r\) retain the phase and \(r\mid m(j)(m(j)+24)\), and the coefficient is
\[
 \mu(\ell)y(D)P_D(A)\prod_{\pi\mid\ell} R_\pi(A)/\pi .
\]
Here \(P_D\) is the signed optional Brun polynomial, and \(R_\pi(A)\le4\) is the local determinant-line root count. The signed polynomial bound \(|y(D)P_D(A)|\ll_\beta W_g(A)/L\), its near cap \(W_g(A)\ll_C1+\log L\), its small-prime envelope \(W_g\ll_C V_g\), and the top average \(\sum V_g\ll_C X\) are exactly those in #3042. An omitted prime gives a reciprocal-prime sum \(O_\beta(1/L)\) after the signed extraction. The sign of each projection stays attached to its kernel, and the endpoint subtraction takes place with that common coefficient. [Original projection](https://github.com/Samsen879/a303656/commit/a5c7544a5d0cf779ea6e2ae7da4ba677259ac7d8) · [Signed coefficient and row weight](https://github.com/Samsen879/a303656/commit/630b01b6423638b0127076440c9d619bb151f595)

If either endpoint is active, use \(B\lambda_i=\sqrt{AB}+\sqrt{AR_i}\), where \(\sqrt{AB}=o(X/L)\) uniformly. This gives \(S\gg_C BN\) because \(BN=X/(512L)\) and \(R_i\le2R_0\). Also \(S\ll_C X\), \(F_i\ll_C L\), and \(\sqrt A\gg_C\sqrt X/L\). There are \(O_C(1+\log L)\) possible dyadic groups of \(S\) among the contributing rows.

For \(1/N\le w\le c\), with \(c>0\) fixed small, \(\delta_i\le w\) in one group puts the actual integer \(m(j_i)\) in an interval at \(Y_i\) of length \(\asymp_C s_0w+Xw^2\). This follows from the exact displacement bound \(2\sqrt{AR_i}w+Aw^2\) and \(A\ll_C X\). All such counting intervals can include equality by a one-unit enlargement and stay comparable with \(X\) in location. For fixed \(r\), the ordered signed representation pairs inject these rows and shifts into the corresponding \(r_2(m)r_2(m+24)\) count with both actual gates. The interval length is \(\gg_C B\) since \(s_0 w\gg_C BN/N\). In the pinned near estimate, divide out each true surviving prime from the form it divides. The divided forms have fixed resultant \(24\), and their interval length is \(\gg_C B/r\gg (X/r)^{1/4}\) in the progression variable at size \(\asymp X/r\). Nair–Tenenbaum therefore bounds the count by \(O_C((s_0w+Xw^2)/r)\), including \(r=1\). Summing over surviving moduli and omitted-prime weights, with the signed coefficient allowance, gives for each projection type
\[
 \ll_{C,\beta} \frac{(s_0w+Xw^2)(1+\log L)}{L^3}.
\]
Here nearby rows where endpoints are paired use the lower-center count alone. [Fixed-resultant progression argument](https://github.com/Samsen879/a303656/commit/ac0d2d706367cb8e181bb64ebb42244d54df0749) · [Nair–Tenenbaum, Corollary 3](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf#page=7)

For far distances \(w\ge c\), either center has \(|x+j_i|\ll_C w+L\). The pinned far incidence applies with this fixed box: the largest top pivot has magnitude at least \(\gg_C \sqrt X/L\), hence still dominates \(r\le4P^2\), and the completion error \(O_\varepsilon(X^{3/4+\varepsilon}r^{3/2})\) is independent of the box width. Thus the summed weighted incidence is \(O_{C,\beta}(X(w+L)/L^3)\). This includes the one-prime term via its actual surviving determinant gate and its reciprocal omitted-prime weight. Full removal uses \(O(1+w)\) shifts at the actual center and the weighted top average. Use this bound on the full set at each used center, with attenuation bounded by a constant, so no extra \(S\)-group count is needed for the far part. The argument is the same completion bound of #3042 used at a constant-factor smaller \(N\). [Far incidence and modulus dependence](https://github.com/Samsen879/a303656/commit/630b01b6423638b0127076440c9d619bb151f595)

## Distance sums

Double the distances from \(1/N\) to the nearest-representative maximum \(54r\), clipping at \(c\) and the final boundary as needed. The first bin includes \(\delta_i=0\). For the near bins, \(\sum 1=O(L)\) and \(\sum w=O_c(1)\). With the paired lemma, the near bill in a group is bounded by
\[
 O_{C,\beta}\!\left(
 \frac{(s_0 L+X)(1+\log L)}{N L^3}
             \min(1,NH/s_0)\right).
\]
The \(Xw^2\) physical displacement has cost \(X\) in this display. Charging it a factor \(L\) would erase the gain. Over all groups, \(s_0\min(1,NH/s_0)\le NH\) and the group count is \(O(1+\log L)\). The attenuation itself sums to \(O(1+\log G)\): groups below \(NH\) occupy a ratio \(O(H/B)=O(G)\) and the rest form a geometric tail. The total near bill is
\[
 O_{C,\beta}\!\left(\frac{H(1+\log L)^2}{L^2}
  +\frac{X(1+\log L)(1+\log G)}{N L^3}\right)
 =O_{C,\beta}(H(1+\log L)^2/L^2).
\]
For far bins use \(O(L)\) bins and \(\sum_{w\ge c}1/w=O_c(1)\), giving \(O(X/(N L^2))=O(H/(L G))\). This proves the theorem. The two literal cuts remain closed upper disk minus closed lower disk. If an equality atom is separated in the physical formula, its inherited \(O_\varepsilon(X^\varepsilon)\) cost is charged once to the full physical count.

## Controls on original rows

The affine native rows \((s,t;c,b)=(11+216z,8+216z;2,2)\) give phase 73 at \(j\equiv46\bmod108\) and phase 181 at \(j\equiv-8\bmod108\). Write \(V=s+t\). Then
\[
 m(j)=\tfrac12(1+j^2)(V^2+9)+4jV-4.
\]
The discriminants of the two norm-zero equations in \(V\) are \(-(3j^2-1)^2\) and \(-(3j^2+7)^2\). For \(j\ll L\) and all sufficiently large \(X\), CRT therefore allows either prime assignment at each prime of \(D\). Place \(s\sim\sqrt X/(2j)\) with the required class modulo \(216D\), and take \(Z=m(j)-1/3\). For positive \(j\) one has \(S\sim X/(2j)\), \(m(j)\sim X/2\), and \(\Delta\sim Hj/X\) when \(j\) grows. For fixed positive \(j\), the corresponding \(S\asymp X\) suffices. Both endpoint plateaus contain the band in the two cases below.

- Fixed positive \(j\) in the appropriate phase gives \( |\xi|\Delta=O(G/L)\) across this band, and hence the signed difference has a vanishing factor.
- Take \(j=128L/G+O(108)\) in the same phase and a reduced harmonic with \(|\xi|/N\longrightarrow5/4\). Now \(|\xi|\Delta\longrightarrow5/16\) on the same native bulk, with both original prime gates. The plateau difference has magnitude bounded away from zero. Thus a uniform vanishing endpoint multiplier on the whole active set cannot replace the stratification.

In either case the literal start can also be set to \(m(j)-H\) or \(m(j)\) to test upper inclusion and lower exclusion. The offline checker uses exact rational bounds for the logs and square roots, verifies both phase cases and all true prime assignments, and checks the projected signs and atom tests at the resulting harmonics.

The result concerns this one complementary balanced bulk band. Smaller frequencies, turning rows and other denominator blocks require separate estimates. The full pointwise Boolean bound remains open.
