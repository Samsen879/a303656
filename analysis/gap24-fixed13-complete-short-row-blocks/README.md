# Gap-24 fixed-13 complete short primitive-row blocks

Frozen main is 21ca85cc4eb2058ea165ceedabeb60425532a54d. The original word coefficients, finite kernels and radial smoothing are from [#3539 at 4013e990f32da8448badf6bc0c9c74fcaa89aec9](https://github.com/Samsen879/a303656/blob/4013e990f32da8448badf6bc0c9c74fcaa89aec9/analysis/r10-04-negative-discrete-support-tail/README.md). This is an enlargement of the six-slot geometric comparison.

## Scope and bound

Fix \(C>0\), \(0<\epsilon\le1/100\), \(H=CX^{2/3}\), \(T=X/H\), \(\delta=\epsilon/T\), \(v=\lfloor X^{1/128}\rfloor\), and \(D=v^{29}\). Keep the residual fixed-\(13\) original words with \(b=13\), a positive prime in box 2, no positive prime in \((v/4,v]\), and all other allowed positive choices. The argument is uniform for any fixed subcollection of these positive supports. An integer bottom row is \(d\mathbf u\), \(d=\gcd(C_0,E)\mid24\), and \(\mathbf u=(c,e)\) is primitive. The cut is on the primitive norm \(\|\mathbf u\|\le B\), with the same \(B\) for all \(d\).

Let \(\mathcal G_{\alpha,\mathrm{noniso},\le B}\) be the signed geometric contribution of all such rows with \(c^2+e^2\not\equiv0\bmod13\), for **every** primitive class and **every** gcd fibre \(d\mid24\). For \(1\le B\le X^{1/4}\),
\[
\boxed{
|\mathcal G_{\alpha,\mathrm{noniso},\le B}(X,Z)|
\ll_{C,\epsilon}
D(1+\log D)^5
\left[(1+B)^2+\frac H{\sqrt X}(1+\log(2+B))^2\right].
}
\]
This holds for all sufficiently large real \(X\) and every real \(Z\in[X/3,X]\), separately in phases \(\alpha=73,181\bmod216\). At \(B=X^{1/5}\) the rate is \(O_{C,\epsilon}(Ha_v X^{-77/1920}(1+\log X)^6)\). More generally \(B\le X^{169/768-\eta}\) with fixed \(\eta>0\) gives \(o(Ha_v)\) whenever the range is nonempty.

The kernel keeps the two literal annulus endpoints \(Z,Z+H\), hard or with the original four-disk smoothing. This bound replaces the six-slot short-row payment on its containing row range. The previous six-slot selection is a subset, so it can also be removed by subtracting its previously proved geometric estimate on the same primitive cut. The isotropic rows are outside the current selection. There is no separate spectral projection for this row cut in this argument.

## 1. Exact period means at fixed primitive row

For a fixed \(d,\mathbf u\), the determinant equation makes the top row an affine integral progression parallel to \(\mathbf u\). For each compatible residue class \(h\bmod216\), the exact top rows have the form
\[
 \mathbf t_d+(h+216t)\mathbf u,\qquad t\in\mathbb Z,\qquad
 \det(\mathbf t_d,\mathbf u)=24/d .
\]
The bottom row is \(d\mathbf u\), and the full matrix mod 216 is fixed on a class. Write \(n_{d,\alpha}(\mathbf u\bmod216)\) for the number of compatible classes in phase \(\alpha\). This number depends only on the residue vector: modulo 216 all determinant-\(24/d\) top rows form one affine line with direction \(\mathbf u\) when \(\mathbf u\) is locally primitive. The phase gate is evaluated using the even differences in the original norm \(m=((A-E)^2+(B+C_0)^2)/4\), which is then fixed mod 216. Extend this count by zero on residue vectors that are not locally primitive at 2 or 3. Always \(0\le n_{d,\alpha}\le216\).

Let \(q=c^2+e^2\). For a split prime \(p\), the four incidence slopes along \(t\) are \(216 f(se-ic)\), where \(s,f=\pm1\), \(i^2=-1\bmod p\). If \(q\ne0\bmod p\), all are units and the total of \(S_p\) in one period is 4. If \(q=0\bmod p\), exactly two slopes vanish and their constants are nonzero by the determinant condition; the total is 2. This calculation uses all local states, counting both incidences at \(S_p=2\). Thus the exact positive mean is
\[
 \beta_p(\mathbf u)=
 \begin{cases}
 4(p-2)/[p(p^2-1)] & q\not\equiv0\pmod p,\\
 -2(p-2)/[p(p+1)] & q\equiv0\pmod p .
 \end{cases}
\]
It is independent of \(d\) because \(d\mid24\) is a unit at split primes, and independent of the chosen phase class. The same formula defines an auxiliary extension on all \(\mathbf u\bmod p\), including zero. The period absolute sum of the actual \(k_p^+\) is at most 8. For the auxiliary mean there is also a separate two-dimensional bound
\[
 \sum_{(c,e)\bmod p}|\beta_p(c,e)|\le8.
 \tag{1}
\]
Indeed the \(q=0\) locus has \(2p-1\) vectors, the two magnitudes are at most \(2/p\) and \(4/p^2\), respectively, and the other locus has \((p-1)^2\) vectors.

At \(r=13\) the mean of the original \(k^-_r=S_r/(r-1)-N_r-2/[r(r-1)]\), with the nonisotropic restriction, is
\[
 \chi_d(\mathbf u)=
 \frac1r\left(\frac{2}{r-1}1_{q\not\equiv0\ (r)}
       -1_{d^2q\equiv24\ \mathrm{or}\ -24\ (r)}\right).
 \tag{2}
\]
For nonisotropic rows this follows since the total \(S_r\) is 4 and exactly one normalizer slot occurs if the bottom norm is \(\pm24\). Outside these norm classes the normalizer total is zero. Set \(\chi_d=0\) on the whole isotropic locus, including \(\mathbf u=0\bmod r\), in (2). This implements the restriction in the drift sum, not a new finite kernel. Each nonzero norm class mod 13 has \(r-1\) representations by \((c,e)\), by factoring \(c^2+e^2=(c+ie)(c-ie)\). There are \((r-1)^2\) nonisotropic residue vectors and \(2(r-1)\) in the two distinguished classes. Therefore
\[
\sum_{(c,e)\bmod13}\chi_d(c,e)=0
\qquad\text{for every }d\mid24 .
\tag{3}
\]
For fixed \(d\), the nonzero means in this block have multiplicities 24 with value \(-5/78\) and 120 with value \(1/78\). The cancellation in (3) uses all the nonisotropic residue mass, rather than one preselected ratio of phase slots.

## 2. The original endpoints and extraction of the row main term

For a positive word \(a\) put \(\beta_a=\prod_{p\mid a}\beta_p\). CRT gives the exact period mean \(\chi_d(\mathbf u)\beta_a(\mathbf u)\) on any nonisotropic phase slot. The period absolute sum is \(O(8^{\omega(a)})\), using the individual positive absolute sums and \(r=13\) fixed. This average keeps every genuine original positive local factor and does not identify differing states across rows.

For either kernel let \(K(m)\) denote its value at distance \(R(m)=\operatorname{arcosh}(1+m/12)\). The original smooth kernel is the integral of the hard annulus with its literal radii \(R(Z),R(Z+H)\), against the radial probability kernel of the four disks. In this integral one may always take the point at distance \(R(m)\) along a fixed geodesic ray. Each disk around an averaging point meets the ray in an interval. Their annulus difference is a union of at most two intervals. Since \(m(t)\) is quadratic, the corresponding real \(t\)-set is a union of at most four intervals. In any residue class \(t\bmod13a\), the lattice count on each interval differs from its length divided by \(13a\) by \(O(1)\), including either endpoint convention. Integrating the discrepancy against the same probability kernel gives exactly
\[
 \sum_t k^-_{13}(M(t))\prod_{p\mid a} k_p^+(M(t))K(m(t))
 = \chi_d(\mathbf u)\beta_a(\mathbf u)\mathcal L_d(\|\mathbf u\|)
      + O(8^{\omega(a)})
 \tag{4}
\]
on the nonisotropic slots. The hard-annulus argument is the same with the averaging point fixed at the origin. This does not introduce a surrogate endpoint or move a physical atom.

Here the real volume is independent of the phase slot:
\[
 \mathcal L_d(\rho)=\frac{1}{108\rho}\!
       \int_{J_d(\rho)}^\infty \frac{K(m)}{\sqrt{m-J_d(\rho)}}\,dm,
 \qquad J_d(\rho)=\frac{(d\rho-(24/d)/\rho)^2}{4}.
 \tag{5}
\]
Indeed the perpendicular component of the top row has squared norm \((24/d)^2/\rho^2\), so \(m(t)=J_d(\rho)+\rho^2(216t+\theta)^2/4\). Integrating both real branches gives (5). The physical kernel is bounded by one and supported on an \(O_{C,\epsilon}(H)\) interval in \(m\asymp X\). For \(1\le\rho\le B\le X^{1/4}\), its support lies above \(J_d=O(\rho^2)\) and \(|J_d'(\rho)|\ll\rho\). Differentiation under that fixed support gives
\[
 |\mathcal L_d(\rho)|\ll_{C,\epsilon}\frac{H}{\sqrt X\,\rho},\qquad
 |\mathcal L_d'(\rho)|\ll_{C,\epsilon}\frac{H}{\sqrt X\,\rho^2}.
 \tag{6}
\]
The latter includes the derivative of the prefactor and the term \(O(H/X^{3/2})\) from the denominator. In particular (6) does not differentiate a hard endpoint.

## 3. Complete row-residue blocks with the primitive condition

Fix \(a,d,\alpha\). The main term of (4) over all original primitive rows is
\[
 \sum_{\substack{\mathbf u\ \mathrm{primitive}\\1\le\|\mathbf u\|\le B}}
 n_{d,\alpha}(\mathbf u)\,\beta_a(\mathbf u)\,
 \chi_d(\mathbf u)\,\mathcal L_d(\|\mathbf u\|).
 \tag{7}
\]
Here isotropic rows can be included because of the zero extension of \(\chi_d\). Use \(1_{\mathrm{primitive}}=\sum_{k\mid c,e}\mu(k)\) on nonzero vectors and write \(\mathbf u=k\mathbf z\). Only \((k,216\cdot13)=1\) can contribute, by the zero extensions. Put \(a_k=a/(a,k)\) and \(M_k=216a_k\). For a positive prime dividing \(k\), the associated extended mean is the constant \(\beta_p(0)\), with absolute value at most \(2/p\). At every other positive prime the local mean depends on \(\mathbf z\bmod p\). Thus \(n_{d,\alpha}(k\mathbf z)\beta_a(k\mathbf z)\) is constant mod \(M_k\), and (1) gives
\[
 \sum_{\mathbf z\bmod M_k}|n_{d,\alpha}(k\mathbf z)\beta_a(k\mathbf z)|
       \ll 8^{\omega(a)} .
 \tag{8}
\]
In (8), multiplication by \(k\) permutes residues at the primes of \(a_k\). No loss \(p^2\) is incurred at a positive prime dividing \(k\), since that prime has been removed from the modulus. The factor from mod 216 is bounded by an absolute constant.

In any one residue class, write \(\mathbf z=\mathbf z_0+M_k\mathbf n\) and tile \(\mathbf n\) by complete \(13\times13\) blocks. Inside each block, \(k\mathbf z\) traverses every residue mod 13, since \(kM_k\) is a unit there. Equation (3) cancels the constant part of the real weight on that entire block. This is the cross-row cancellation before coefficient absolute values. The Möbius terms can contain nonprimitive vectors, so (2) and the positive mean formula are used there as extensions; their sums on the genuine primitive set restore the exact original means.

For clarity, the remaining block estimate in one residue class is
\[
 \left|\sum_{\substack{1\le\|\mathbf z\|\le B/k\\\mathbf z\equiv\mathbf z_0\ (M_k)}}
 \chi_d(k\mathbf z)\mathcal L_d(k\|\mathbf z\|)\right|
 \ll_{C,\epsilon}
 \frac H{k\sqrt X}\left(1+\frac{1+\log(2+B/k)}{M_k}\right).
 \tag{9}
\]
To prove (9), the blocks near the origin in a fixed multiple of \(M_k\) are bounded individually, using \(\|\mathbf z\|\ge1\); their number is bounded. A full block at distance comparable to \(2^jM_k\), well away from the origin, has weight oscillation at most \(O(H M_k/(k\sqrt X(2^jM_k)^2))\), by (6), after its constant term cancels. At most \(O(2^{2j})\) blocks occur in that dyadic annulus, giving the right summand \(O(H/(k\sqrt X M_k))\) per annulus. The blocks meeting the cutoff circle at large radius \(B/k\) number \(O(1+B/(kM_k))\) and give the same bound using the first estimate in (6). If that radius is only a bounded multiple of \(M_k\), the central treatment already covers those blocks. The origin, if present, is kept excluded; its extended \(\chi_d\) is zero.

Combining (8) and (9), and summing \(k\) by \(\sum_{k\le B}1/k\ll1+\log(2+B)\), bounds (7) by
\[
 \ll_{C,\epsilon}\frac H{\sqrt X}(1+\log(2+B))^2\,8^{\omega(a)}.
\]
This step includes every original phase slot for every gcd fibre. The CRT cells have common exact positive means, even in Möbius terms sharing primes with \(a\). Complete \(13\times13\) row blocks remove the zero-mean part, and all physical interval dependence remains in the literal volume (5).

## 4. Coefficient sum and coverage

The endpoint errors in (4) sum over \(O((1+B)^2)\) actual primitive rows, finitely many gcd fibres, and at most 216 phase classes in each fibre. Only after the leading comparison do we take the coefficient absolute values:
\[
 \sum_{a:(a,13)=1}|B_{13a}|\,8^{\omega(a)}
 \le y_{13}\sum_{\substack{n\le D\\13\mid n}}
       \prod_{p\mid n/13}(8y_p+2/p)
 \ll D(1+\log D)^5.
\]
This uses the original signed support polynomial, \(y_pG_p=2/p\), \(|\rho_v|\le1\), \(8y_p+2/p<6\), and the divisor bound \(\sum_{n\le D}\tau_6(n)\ll D(1+\log D)^5\). Combining with (7)–(9) proves the asserted geometric bound. At \(B=X^{1/5}\) the exponent margin over \(H\) is \(2/3-2/5-29/128=77/1920\), and \(a_v\gg(1+\log v)^{-1}\) gives the stated normalization.

The previous six-slot packet bundled selected residues along one primitive direction. Equation (3) instead includes every nonisotropic residue of the primitive vector for each fixed \(d\). Equations (8)–(9) show how that modular identity transfers to all actual short primitive rows with the original positive means and both endpoints. This is an all-window geometric comparison. The long-row remainder and the full fixed-13 spectral band remain outside the result.

## Exact replay

Run python3 -I -B replay.py. The replay checks all eight gcd fibres modulo 13, shared-prime cases of the Möbius block, and the positive two-dimensional residue bound at the sample positive primes 5 and 17. It then takes six distinct genuine primitive rows with the same mod-216 and positive residues, places their full periods within each literal window, and verifies exact cancellation for the nonzero original word \(a=85,\ b=13\) in both phases. The finite native periods check the local mechanism; the estimates (5)–(9) control all short rows.

