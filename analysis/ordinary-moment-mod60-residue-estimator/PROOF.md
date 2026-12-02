# Conditioning the ordinary A303656 witnesses on represented residues

Conditioning on \(n\bmod60\) gives a lower support limit greater than **86.370224%** in both \([1,X]\) and \((X,2X]\). The proof uses exact conditional first moments and the total second-moment upper certificate. It obtains valid upper bounds on conditional second moments by subtracting lower bounds for the other classes. The optimization keeps the shared budget for all classes. It requires no estimate for a mod-\(60\) twisted correlation.

For a label \(\lambda=(c,d)\) with nonnegative integer coordinates, use the shift \(s_\lambda=3^c+5^d\). Write \(r(k)\) for the number of canonical two-square pairs \(0\le a\le b\) with \(a^2+b^2=k\), including \(r(0)=1\) and setting \(r(k)=0\) for \(k<0\). Then \(a(n)=\sum_\lambda r(n-s_\lambda)\) is the original count. Every sum below runs over the actual labels. In particular \((1,2)\) and \((3,0)\) both contribute at shift \(28\). [Public OEIS definition](https://github.com/oeis/oeisdata/blob/main/seq/A303/A303656.seq#L5)

## Finite windows, exact first moments and class sizes

Let \(I_X=(X,2X]\cap\mathbb Z\) for real \(X\), with \(\mathcal L_{2X}=\{\lambda:s_\lambda\le2X\}\) and \(N=N_{2X}=|\mathcal L_{2X}|\). Write \(D_j=|I_X\cap(j\bmod m)|\) and
\[
 A_j=\sum_{\substack{n\in I_X\\ n\equiv j\bmod m}}a(n),\quad
 B_j=\sum_{\substack{n\in I_X\\ n\equiv j\bmod m}}a(n)^2,\quad
 P_j=\#\{n\in I_X:n\equiv j\bmod m,\ a(n)>0\}.
\]
These have the exact finite identities
\[
 D_j=\lfloor(2X-j)/m\rfloor-\lfloor(X-j)/m\rfloor,
 \qquad
 A_j=\sum_{\lambda\in\mathcal L_{2X}}\!
 \big[H_{m,j-s_\lambda}(2X-s_\lambda)-H_{m,j-s_\lambda}(X-s_\lambda)\big],
\]
where \(H_{m,u}(Y)\) counts the canonical pairs of squared norm at most \(Y\) and congruent to \(u\bmod m\). Explicitly, for \(Y\ge0\), sum the indicator \(\mathbf1_{a^2+b^2\equiv u\bmod m}\) over \(0\le b\le \lfloor\sqrt Y\rfloor,\ 0\le a\le\min(b,\lfloor\sqrt{Y-b^2}\rfloor)\). For negative \(Y\) the count is zero.

Define \(\rho_m(u)=m^{-2}\#\{(a,b)\bmod m:a^2+b^2\equiv u\bmod m\}\). At fixed \(m\), counting signed lattice points in each coset in the disk and then dividing by eight gives
\[
 H_{m,u}(Y)=\frac{\pi}{8}Y\rho_m(u)+O_m(\sqrt{Y+1})\quad(Y\ge0).
\]
A tiling by squares of side \(m\) bounds the disk error by a boundary strip. The axes, diagonal and origin cost \(O(\sqrt{Y+1})\) in converting to canonical pairs. Let \(\nu_m\) be the eventual shift distribution from the two exponent cycles, and put \(f_j=\sum_u\nu_m(u)\rho_m(j-u)\). Then, with \(\mu=\pi/8\),
\[
 \frac{A_j}{XN}\longrightarrow\mu f_j,\qquad
 \frac{D_j}{X}\longrightarrow\frac1m.
\]
Indeed the exponent rectangle differs from \(\mathcal L_{2X}\) by \(O(\log X)\) labels on the top edges, and cycles and preperiods have relative error \(O_m(1/\log X)\) in that rectangle. The difference of the nonnegative disk areas for any retained shift is \(X-\max(0,s_\lambda-X)\). Its aggregate correction is at most \(\sum_\lambda s_\lambda=O(X\log X)\), by geometric sums in both axes. All errors are \(o(XN)\). The same proof on \([1,X]\cap\mathbb Z\) uses \(N_X\) and the exact difference of floors for this interval.

## An exact and useful first profile

Modulo \(3\) the eventual shift is uniform on \(1,2\); the norms in \(\mathbb Z/3\) have counts \(1,4,4\). Modulo \(5\) the eventual shift is uniform on the four units; the norm counts are \(9\) at zero and \(4\) elsewhere. Thus the first-profile factors are
\[
 A_3(j)=\begin{cases}4/9&3\mid j\\5/18&3\nmid j,\end{cases}
 \qquad
 A_5(j)=\begin{cases}4/25&5\mid j\\21/100&5\nmid j.\end{cases}
\]
For modulus \(15\), the eventual shift mod \(3\) depends on \(d\), and mod \(5\) on \(c\). They are independent, and the two norm coordinates are independent by CRT, so \(f_j=A_3(j)A_5(j)\). The top four classes are \(3,6,9,12\bmod15\), each with first-profile value \(7/75\). This is already a useful change from modulus \(8\), where the shift is uniform on the even residues and the first profile is uniform. At modulus \(9\), splitting solely by the first moment gives three equal subdivisions of each modulus-\(3\) first-profile value.

Modulus \(60\) is a targeted refinement of modulus \(15\). It retains the dependence of the shift modulo \(4\) and modulo \(5\) on the same \(c\). For even \(c\), the shift is \(2\bmod4\), and it is uniform on \(\{1,4\}\bmod5\). For odd \(c\), it is \(0\bmod4\) and uniform on \(\{2,3\}\bmod5\). Put
\[
 \rho_4=(1/4,1/2,1/4,0),\quad
 A_{5,e}(j)=4/25+\tfrac1{10}\mathbf1_{j\bmod5\in\{1,4\}},\quad
 A_{5,o}(j)=4/25+\tfrac1{10}\mathbf1_{j\bmod5\in\{2,3\}}.
\]
The mod-\(3\) projection is independent of these \(c\)-classes, and the norm coordinates themselves are independent on the CRT factors. Hence the exact conditional first profile at \(60\) is
\[
 f_j=\frac{A_3(j)}2
 \big[\rho_4(j-2)A_{5,e}(j)+\rho_4(j)A_{5,o}(j)\big].
\]

| \(f_j\) | Number of classes |
| ---: | ---: |
| \(1/90\) | 16 |
| \(7/480\) | 16 |
| \(4/225\) | 8 |
| \(13/720\) | 8 |
| \(7/300\) | 8 |
| \(13/450\) | 4 |

The script checks this formula by direct norms and actual exponent cycles modulo \(60\), without multiplying independent shift probabilities at \(4\) and \(5\).

## Rigorous conditional second-moment upper bounds

For any finite upper bound \(U_I\) on \(\sum_j B_j\), the following is an exact per-class bound on the physical integer window:
\[
 B_j\le U_I-\sum_{i\ne j}\frac{A_i^2}{D_i}.
\]
An empty class contributes zero. The same argument subtracts all terms outside any union of classes. It uses \(B_i\ge A_i^2/D_i\), with the full class size \(D_i\) as the maximum possible support.

For the asymptotic application use
\[
 U=\frac{184361195934}{10^{12}},\qquad
 \limsup_{X\to\infty}\frac{\sum_j B_j}{X N^2}\le U.
\]
This input is the paired ordinary second-moment upper certificate. The bundled optional replay recomputes the rational certificate. The constant before taking the upper bound is \(\sum_q a_q\kappa_q\), where \(\kappa_q=\sum_r\nu_q(r)^2\) and \(a_q\) is \(1/(16q)\), \(0\), or \(3/(8q)\) for \(q\) odd, \(q\equiv2\bmod4\), or \(4\mid q\), respectively. Chamizo's signed correlation gives the main term for each nonzero gap with error \(O_\epsilon(X^{71/96+\epsilon})\) uniformly for either cut endpoint and all shifts up to \(2X\); division by \(64\) is valid up to \(O_\epsilon(X^{1/2+\epsilon})\) axes, diagonal and zero-norm errors by the Gaussian divisor bound. The leading gap coefficient has a divisor expansion and \(\kappa_{2d}=\kappa_d\) for odd \(d\), giving the coefficients \(a_q\) above. The one-axis bound \(\kappa_q\le1/\operatorname{ord}_{q/3^{v_3(q)}}(3)\) gives a summable envelope by the public order certificate. For the finite-to-limit transfer, split \(T<q\le X^\delta\) and \(q>X^\delta\). The first part is bounded by the summable envelope tail plus \(O(\delta)\) from finite rectangles. The second contributes \(O_\delta(X^{-\delta/2})\) per normalized pair by the elementary divisor bound. Identical numeric shifts contribute \(O(X(\log X)^3(1+\log\log X))\), using the exact valuation constraint on \(c\) for coincident distinct labels and the elementary equal-norm correlation bound \(O(X\log X)\). Replacing the available length by the cut endpoint costs \(O(X(\log X)^3(1+\log\log X))\) by the geometric shift sum and \(\sup_{h\le2X}\sigma_{-1}(h)=O(1+\log\log X)\), which follows by splitting the Euler factors at the logarithm of the endpoint. Differencing the endpoint moments gives the same constant in \(I_X\) because \(N_X/N_{2X}\to1\). [Uniform signed theorem](https://doi.org/10.1007/s00009-021-01959-3) · [Public order certificate used in the total tail bound](https://github.com/Samsen879/a303656/pull/2743/files)

Consequently for each fixed class we have the conditional second-moment upper coefficient
\[
 \limsup_{X\to\infty}\frac{B_j}{XN^2}
 \le U-\mu^2 m\sum_{i\ne j} f_i^2 .
\]
The bounds are valid jointly with the common budget \(\sum_j B_j\). For example, modulo \(15\) the four possible multipliers of \(\mu^2\) subtracted from \(U\) are \(8419/9000,26737/27000,14617/14400,5597/5400\) for \(f_j=7/75,16/225,7/120,2/45\), respectively. For modulus \(60\) the first-profile table gives the upper coefficient of every class by the same formula.

## Minimizing the sum of class Cauchy–Schwarz bounds

Finite Cauchy–Schwarz also gives \(P_j\ge A_j^2/B_j\). To take limits, write \(m_j=\mu f_j\) and \(\rho=1/m\). All subsequential limits \(z_j\) of the normalized second moments \(B_j/(XN^2)\) obey \(z_j\ge m_j^2/\rho\) and \(\sum_j z_j\le U\). The normalized support is thus bounded below in the limit by the minimum of \(\sum_j m_j^2/z_j\) under those constraints. This argument requires no conditional moment limit. All \(m_j\) here are positive, and the second sums are bounded, so compactness makes the subsequence argument valid.

For a chosen set \(H\) of large first-profile classes define
\[
 L=\sum_{j\in H}m_j^2/\rho,\qquad b=\sum_{j\notin H}m_j,\qquad
 \lambda=(U-L)/b .
\]
If \(m_j/\rho\ge\lambda\) on \(H\) and \(m_j/\rho\le\lambda\) off \(H\), the minimum uses \(z_j=m_j^2/\rho\) on \(H\) and \(z_j=\lambda m_j\) off \(H\). To prove this, take the supporting tangents of the convex functions \(m_j^2/z_j\) at the displayed allocation. Off \(H\), their derivatives are \(-1/\lambda^2\). On \(H\) their derivatives are at least \(-1/\lambda^2\), and displacements there can only be nonnegative. Thus no feasible change of allocation decreases the objective. The value is
\[
 |H|\rho+\frac{b^2}{U-L}.
\]
This optimization is sharp as a consequence of these first moments, capacities and total budget alone. At the level of real moment data, each class can attain its assigned pair by a constant nonzero height \(z_j/m_j\) on a fraction \(m_j^2/z_j\) of the window, with zeros elsewhere.

For \(m=15\) take the four largest classes, giving a lower support fraction greater than \(85.033401\%\). For \(m=60\) take the four largest profile types, so \(H\) contains 28 classes and
\[
 |H|\rho=7/15,\qquad b=(37/90)\mu,\qquad L=(4157/5400)\mu^2.
\]
The value \(\lambda/\mu\) is between \(7/8\) (the largest cold normalized mean) and \(16/15\) (the smallest hot one), as checked by rational comparisons. The resulting bound is
\[
 \frac{7}{15}
 +\frac{(37/90)^2(\pi/8)^2}{\,U-(4157/5400)(\pi/8)^2\,}
 > 0.86370224.
\]
Directed rational bounds on \(\pi\) come from 12 and 13 alternating terms of \(\arctan(1/2)+\arctan(1/3)=\pi/4\). The bound uses the true physical denominator \(\lfloor2X\rfloor-\lfloor X\rfloor=X+O(1)\), and the same asymptotic argument applies to the initial interval. The scalar unconditional bound using the same certificate is about \(83.64698\%\). The improvement is a lower limit, without a certified explicit onset.

## Exact parity reductions and the additional analytic input for finer moments

There is also an exact positive route for some conditional second moments. The canonical map \((a,b)\mapsto(b-a,b+a)\) gives \(r(2k)=r(k)\); its inverse is integral because an even squared norm requires the two coordinates to have the same parity. It preserves the zero norm. Since every shift is even, the contribution of even \(n\) to the second moment on \(I_X\) is exactly that of the half-shifts on \((X/2,X]\), keeping every label. For a distinct numerical gap \(h>0\), the even and odd leading coefficients per unit length follow from this exact identity as \(F(h/2)/2\) and \(F(h)-F(h/2)/2\), respectively, where \(F(h)\) is the canonical coefficient from Chamizo. The latter equals
\[
 \frac18\mathbf1_{4\mid h}\,\sigma_{-1}(h_{\rm odd}),
\]
with \(h_{\rm odd}\) the odd part. This agrees with the exact absence of odd-odd norm pairs when \(h\equiv2\bmod4\).

For odd \(n\equiv j\bmod4\), each contributing shift satisfies \(s_\lambda\equiv j-1\bmod4\), since odd sums of squares are \(1\bmod4\). Restrict to those labels, take their total second moment, and subtract their exact even moment on the halved interval. The difference is the conditional moment for \(j=1\) or \(3\). These are identities before applying any analytic theorem, including at both endpoints. They do not identify the individual mod-\(60\) square moments.

For an actual residue-specific asymptotic at \(m=60\), the missing input can be stated as control of
\[
 S_{m,u}(y,h)=\sum_{\substack{0\le k\le y\\ k\equiv u\bmod m}}R(k)R(k+h),
\]
where \(R\) is the signed ordered two-square count, \(h=t-s\), and \(u=j-t\bmod m\) for ordered shifts \(s<t\). It suffices to control the combined nonzero additive Fourier modes over the original distinct label pairs with aggregate error \(o(XN^2)\), including the lower endpoint of each window; a uniform power-saving formula for each relevant twist is stronger than needed. The unrestricted theorem supplies the zero mode. The certified upper bounds and constrained minimum above are a fallback using that zero mode and the exact first profiles.

## Replay

Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. Optionally run `python3 -B certify_moment_upper.py` to reproduce the earlier total-moment upper input. The new replay checks both shift-\(28\) labels and its zero-norm atom, finite class bounds on a fractional-endpoint window and on an integer window, the exact parity reductions, the CRT profile, and the rational optimization inequalities.
