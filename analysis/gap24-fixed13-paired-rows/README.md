# Gap-24 fixed-13 pairing of nonisotropic rows

Frozen main is 21ca85cc4eb2058ea165ceedabeb60425532a54d. The original coefficients, local kernels and radial transform are from [#3539, fixed head 4013e990f32da8448badf6bc0c9c74fcaa89aec9](https://github.com/Samsen879/a303656/blob/4013e990f32da8448badf6bc0c9c74fcaa89aec9/analysis/r10-04-negative-discrete-support-tail/README.md). This is a partition of the original geometric comparison, with the original positive states kept in every period.

## Scope and conclusion

Fix \(C>0,\ 0<\epsilon\le1/100\), \(H=CX^{2/3}\), \(T=X/H\), \(\delta=\epsilon/T\), \(v=\lfloor X^{1/128}\rfloor\), and \(D=v^{29}\). Keep the residual original words with \(b=13\), a positive prime in box 2, no positive prime in \((v/4,v]\), and any other allowed positive primes. Let \(K_{X,Z}\) be the original four-disk smoothed annulus at radii \(R(Z),R(Z+H)\), \(R(y)=\operatorname{arcosh}(1+y/12)\). The same estimates hold for the corresponding hard annulus. The two original phases are \(\alpha=73,181\bmod216\).

For each primitive vector \(\mathbf u=(c,e)\equiv(1,1)\bmod2808\), take the six shear classes described below on the bottom rows \(\mathbf u,3\mathbf u,4\mathbf u\). All three bottom rows are nonisotropic modulo 13. In these classes the six complete-period means for any original positive support cancel after comparing their real window lengths. The discrepancy from the length comparison and the exact endpoint remainder give, together,
\[
|\mathcal G_{\alpha,\mathrm{paired},\,\|\mathbf u\|\le B}(X,Z)|
 \ll_{C,\epsilon} (1+B)^2 D(1+\log D)^5
\]
for \(1\le B\le X^{1/5}\), uniformly for all sufficiently large real \(X\), each real \(Z\in[X/3,X]\), and both phases. In particular at \(B=X^{1/5}\) the bound is \(O_{C,\epsilon}(Ha_v X^{-77/1920}(1+\log X)^6)\). In every original window there are also actual complete periods in all six classes, lying in the physical middle third and giving exact nonzero signed cancellation. The chosen family is geometrically disjoint from the earlier isotropic-row slice.

This result is for a geometric subfamily of the original signed comparison. It does not treat the row cutoff as a spectral projector or claim a bound for the full fixed-13 band.

## 1. Literal phase slots and the fixed-13 drift

Write \(Q=\|\mathbf u\|^2\). Choose an integral row \(\mathbf t_*\) with \(\det(\mathbf t_*,\mathbf u)=1\) and \(\mathbf t_*\equiv(1,0)\bmod216\). Existence follows from primitivity: start with any determinant-one partner, then translate it by \(h\mathbf u\). For \(\mathbf u\equiv(1,1)\) the determinant imposes \(A-B\equiv1\bmod216\) on that partner, and its bottom coordinate in the top row can be set to zero mod 216 by translation.

For \(d\in\{1,3,4\}\) define the row class
\[
M_{d,h}(t)=
\begin{pmatrix}
(24/d)\mathbf t_*+(h+216t)\mathbf u\\[1pt] d\mathbf u
\end{pmatrix},\qquad t\in\mathbb Z .
\]
The determinant is exactly 24. Use these literal slots:
\[
\begin{array}{c|c|c|c}
 \alpha & d=1 & d=3 & d=4\\ \hline
 73 & 47 & 69,85,123,139 & 70\\
181 & 37 & 15,31,177,193 & 16
\end{array}
\]
Indeed mod 216 the top row at \(t=0\) is \((24/d+h,h)\), the bottom row is \((d,d)\), and \(m=((A-E)^2+(B+C_0)^2)/4\) has the indicated phase with valid even differences. The chosen classes are disjoint: the bottom-row gcd identifies \(d\) and the primitive direction, and \(h\) identifies the class.

For a split prime \(p\), the four original line equations are \(C_0+sf B+i(sE-fA)=0\bmod p\), with \(s,f=\pm1,\ i^2=-1\bmod p\). Here the slopes in \(t\) are \(216 f(s e-i c)\). With \(Q\ne0\bmod p\) all four are units. If \(Q=0\bmod p\), two slopes vanish, but then the constant in those equations is \(f(sB-iA)\ne0\), because the determinant is 24 and the bottom row is nonzero modulo \(p\). Thus over one \(p\)-period,
\[
\sum_{t\bmod p} S_p =
\begin{cases}
4 & Q\not\equiv0\pmod p,\\
2 & Q\equiv0\pmod p .
\end{cases}
\]
Coincident hits are counted with their actual multiplicity. In particular the original positive-kernel average
\[
\beta_p(\mathbf u)=\frac{p-2}{p-1}\frac{\sum_t S_p}{p}
                         -\frac{4(p-2)}{p^2-1}
\]
is independent of \(d,h\). This comparison retains every actual positive \(S=0,1,2\) state. A positive prime may have a square-normalizer hit on one row and none on another; linearity in \(S_p\) accounts for the two incidences at that hit exactly. Also the corresponding positive-kernel absolute sum over one period is at most \(8\), by the bound on \(\sum_t S_p\).

At \(r=13\), \(Q\equiv2\), so the bottom-row norms for \(d=1,3,4\) are \(2,5,6\bmod13\), respectively. Only \(d=1\) permits a normalizer hit, since the bottom norm has to be \(24\) or \(-24\bmod13\). When allowed it is unique over \(t\bmod r\): fixing the bottom row, the top row of a normalizer is \((E,-C_0)\) or \((-E,C_0)\), forced by the determinant. With the original \(k^-_r=S_r/(r-1)-N_r-2/[r(r-1)]\), the mean over the \(13\)-period is therefore \(-5/78\) for \(d=1\) and \(+1/78\) for \(d=3,4\). The six slots neutralize those means exactly.

The slot restriction is meaningful. For this same primitive residue class the complete lists of admissible slots at the four admissible bottom gcds \(1,3,4,12\) have four slots each in both phases. At \(d=1,12\) the bottom norm is \(2\bmod13\), and at \(d=3,4\) it is generic. Taking whole gcd-fibres cannot neutralize the mean with this primitive class: each normalizer gcd needs twenty generic slots, while only eight are available. The selected six residue classes instead give one normalizer slot and five generic ones.

## 2. Original positive weights and literal endpoint remainders

For an original positive support \(a\), the signed local function
\[
 W_{a,d,h}(t)=k^-_{13}(M_{d,h}(t))\prod_{p\mid a}k_p^+(M_{d,h}(t))
\]
is periodic modulo \(13a\). Since each positive prime modulus is coprime to 13 and the other primes, its mean factors exactly by CRT into the 13-mean just computed and \(\beta_a(\mathbf u)=\prod_{p\mid a}\beta_p(\mathbf u)\). Its absolute sum over a period is \(O(8^{\omega(a)})\). This uses the full positive values, including the square-normalizer state, before any coefficient absolute values.

For each progression \(t\bmod13a\), the weighted count with \(K_{X,Z}\) differs from \(1/(13a)\) times its real \(t\)-volume by \(O(1)\) with both literal endpoints. Indeed represent the four-disk convolution using a fixed radial geodesic ray and an integration point \(u\) in the probability smoothing kernel. Each of the two literal disks around \(u\) meets that ray in an interval, so their annulus difference has at most two intervals in the radial coordinate. The physical norm as a function of \(t\) is quadratic with at most two monotone pieces. Thus in the \(t\) coordinate the preimage is at most four disjoint intervals, each with lattice count differing from length divided by \(13a\) by a bounded constant, for either endpoint ownership. Integrate this statement in \(u\) with its mass-one kernel. Taking \(u=i\) gives the hard-annulus version directly.

Consequently, while keeping the word coefficient signed,
\[
 \sum_{t\in\mathbb Z} W_{a,d,h}(t)K_{X,Z}(m(t))
 =\kappa_d\beta_a(\mathbf u)\mathcal L_d+O(8^{\omega(a)}),
\]
where \(\kappa_1=-5/78\), \(\kappa_3=\kappa_4=1/78\), and \(\mathcal L_d\) is the exact real \(t\)-integral of the physical kernel in this class.

## 3. Comparing the real volumes on the same physical annulus

Resolve the top row into components parallel and perpendicular to \(\mathbf u\). Its determinant against \(\mathbf u\) is \(24/d\). Thus, with a class-dependent shift \(\theta\),
\[
 m(t)=J_d(Q)+\frac Q4(216t+\theta)^2,\qquad
 J_d(Q)=\frac{d^2Q+(24/d)^2/Q-48}{4}.
\]
In particular \(\mathcal L_d\) is independent of \(h\). The exact two real branches give
\[
 \mathcal L_d=\frac{2}{216\sqrt Q}
    \int_{J_d(Q)}^\infty \frac{K_{X,Z}(m)}{\sqrt{m-J_d(Q)}}\,dm .
\]
There is no change to either physical end of \(K_{X,Z}\) here. On its support, \(m\asymp X\) in an interval of length \(O_{C,\epsilon}(H)\) and \(0\le K_{X,Z}\le1\); the same statements hold for the hard indicator. If \(\sqrt Q\le B\le X^{1/5}\), then \(J_d=O(Q)=o(X)\) and \(|J_d-J_1|\ll Q\). The mean-value bound in the integrand gives
\[
 |\mathcal L_d-\mathcal L_1|\ll_{C,\epsilon} H\sqrt Q\,X^{-3/2}.
\]
For the six slots, the signed leading term is
\[
\frac{\beta_a(\mathbf u)}{78}
 \bigl(4(\mathcal L_3-\mathcal L_1)+(\mathcal L_4-\mathcal L_1)\bigr).
\]
The common part cancels before absolute values of \(B_{13a}\). Thus the error per pair \((\mathbf u,a)\) is bounded by
\[
|B_{13a}|\,O_{C,\epsilon}\!\left(8^{\omega(a)}(1+HB X^{-3/2})\right)
\]
using \(|\beta_a|\le8^{\omega(a)}\).

From the original coefficient formula, \(|\rho_v(n)|\le1\) and \(y_pG_p=2/p\) give
\[
 \sum_a|B_{13a}|\,8^{\omega(a)}
 \le y_{13}\!\sum_{\substack{n\le D\\13\mid n}}
                  \ \prod_{p\mid n/13}(8y_p+2/p)
 \ll D(1+\log D)^5 .
\]
Here the supports are squarefree, \(8y_p+2/p<6\), and the sum of \(\tau_6\) is bounded by \(D(1+\log D)^5\) by the elementary divisor sum. Any restriction on the original positive words is permitted because the six-slot comparison was already made individually per word. Finally the primitive-vector count from \(\|\mathbf u\|\le B\) is \(O((1+B)^2)\), and \(HB X^{-3/2}=o(1)\) in this range. This gives the stated contribution. The exponent difference \(2/3-2/5-29/128=77/1920\) gives the relative bound since \(a_v\gg(1+\log v)^{-1}\).

## 4. Nonempty exact cancellation and scope of a pointwise pairing

The primitive directions in the specified residue class grow quadratically with their norm cutoff, by Möbius inversion for \((c,e)=1\) on \(c,e\equiv1\bmod2808\) (or just take \(c=1\) to get an explicit infinite family). For complete native periods in every window take the fixed \(\mathbf u=(1,1)\). Choose an allowed positive word \(a=q\) with split \(q\in\mathcal B_2\). Its coefficient is nonzero for large \(v\): remove the fixed exact factor \(1-x_{13}\) and differentiate in box 2. If the other boxes give \(\lambda\ge19/20\), the \(q\) derivative has sign from \(-\lambda U_{15}^{(q)}-e_{16}^{(q)}<0\), since \(U_{15}^{(q)}\ge e^{-5}-3^{16}/16!>0\). All \(q\)-averages are nonzero by their explicit formula. At each slot the real \(t\) interval in the physical middle third has length \(\asymp_C H/\sqrt X\) for this fixed direction, while the period \(13q\ll v^{1/4}\) is smaller. Choose one full native period in each slot there. The kernel is one at all these matrices, since the distance to both radial ends exceeds \(\delta\). Their six nonzero signed period sums cancel exactly. The computation holds for every real start and each phase, and all rows in these blocks are nonisotropic at 13.

For comparison, an exact affine reparametrization matching physical norm polynomials on different bottom fibres cannot take a normalizer row to a generic one. For total bottom norm square \(L\) the minimum of the physical quadratic is \((L-24)^2/(4L)\), regardless of primitive step and intercept. Equal minima for two fibres force \(L=L'\) or \(LL'=24^2\). For units at 13 either relation preserves the test \(L\equiv\pm24\bmod13\). This is why the six-class mean comparison uses an explicit, estimated change of real volume and does not require an exact match of every physical norm.

## Exact replay

Run python3 -I -B replay.py. It verifies all six slots in both original phases on the primitive direction \((1,33697)\), using one complete physical period at \(a=85,b=13\) in each slot. This direction has positive-prime \(17\) square-normalizer counts \(1,0,1\) on the three rows, and the exact averages still agree. The replay checks the original nonzero Brun coefficient, all determinant and phase gates, the completed square, the two literal radial endpoint margins, and the exact zero of the six signed sums.

