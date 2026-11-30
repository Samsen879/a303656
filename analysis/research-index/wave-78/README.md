# A303656 theorem index Wave 78

Fixed #787 anchor 13d079b8d85570d1beeb217bd709d3d25f0b73f5. The immutable PR sources and their Git blob IDs are in [source-map.json](source-map.json). [scope.json](scope.json) distinguishes mathematical dependencies, comparisons and Git ancestry. The lattice and finite signed checks were replayed locally. The asymptotic moment results were audited independently of those finite controls.

## #1329 Exact signed-divisor and Boolean mixed energy

Use the actual window \(X<n\le2X\) in mod 216 cell 11 and a fixed mod 7 child \(a\). The two families are \(3^{c_0+6i}+5^d\), \(d=5,23\), with \(0\le i<\lfloor L/(12\log3)\rfloor\), \(L=\log X\), choosing the fixed residue of the labels to avoid \(a\bmod7\). Let \(V_X=(\sum_s b(m_s))/\sqrt L\), where \(m_s=(n-s)/9\) and \(b\) is the actual two-square indicator. For \(\mathcal D\) supported on inert primes \(p\ge11\), \(\lambda(d)=(-1)^{\Omega(d)}\) on that support. With ramp \(\log(D/d)/\log D\), the signed count's normalization is \(Z_X=(\sqrt{\log D}/L)\sum_s w_D(m_s)\). The denominator of each expectation is the actual number of targets in the cell.

### Pair moment without a cancellation hypothesis

For any divisor pair \(d,e\), the actual CRT main term is \((d,e)1_{(d,e)\mid h}/(de)\) for \(h=(t-s)/9\). The endpoint error is \(O_{\mathcal C}(1/X)\) per pair. Summing absolute logarithmic weights uses \(\sum_{d\le D}\log(D/d)=O(D)\). After all label pairs and normalization the endpoint error is \(O(D^2/(X\log D))\), hence \(O(1/L)\) even when \(D=\sqrt X\) and \(D\ge X^{\theta_0}\). No divisor-sign cancellation is needed here.

Möbius inversion of \(g1_{g\mid h}\) gives \(a_h(g)=\sum_{k\mid(g,h)}k\mu(g/k)\). Substitution \(d=gu,e=gv\) gives the exact main form \(\sum_g a_h(g)B_D(g)^2/g^2\), since \(\lambda(g)^2=1\). The independent checker kept \(\log11,\log19\) as formal variables to compare all polynomial coefficients, including diagonal and shared prime-power shifts.

For the full inert Euler product \(F(s)=\prod_{p\equiv3(4)}(1+p^{-s})^{-1}\),
\[
 F(s)^2\zeta(s)=(1-2^{-s})^{-1}L(s,\chi_{-4})\prod_{p\equiv3(4)}(1-p^{-2s})^{-1}.
\]
The limit of the right side at 1 is \(\pi K^2\). Deleting 3 and 7 multiplies the unsquared regular factor by \(32/21\), so it is \(\sqrt\pi C_0\) with \(C_0=32K/21\). The Selberg–Delange exponent is \(-1/2\), so the ordinary sum of restricted \(\lambda(d)\) is \(-C_0 x/(2(\log x)^{3/2})+O(x/(\log x)^{5/2})\) by \(\Gamma(-1/2)=-2\sqrt\pi\). The harmonic series at 1 converges by partial summation and has sum zero by the Euler product's limit. Its *negative tail* gives \(A(x)=C_0/\sqrt{\log x}+O((\log x)^{-3/2})\). Integrating the ramp yields \(\sqrt{\log D}B_D(g)\to2C_0\) for fixed \(g\), with a uniform bound for every \(g\le D\). [Selberg–Delange reference](https://arxiv.org/abs/2010.12929)

For distinct actual labels the probability of \(k\mid h\), even for non-squarefree \(k\), is at most \(O(1/\operatorname{ord}_k(3^6)+1/J)\). Freeze the other exponent and both family selectors before using the order. After \(g=kv\), the dyadic order majorant makes the \(1/(kv^2\operatorname{ord}_k)\) part summable. The endpoint part is \(O(\sqrt{\log D}/J)\) by the inert reciprocal Euler product. The diagonal separately uses \(a_0(g)=\varphi(g)\), giving normalized energy \(O(L^{-1/2})\). Thus no extra cancellation in \(a_h\) is assumed when taking the limit. Local prime-power summation produces the same Haar Gram kernel as #1315, including common exponent reads. The factor \(2C_0/(6\log3)=32K/(63\log3)\) is its base mean. This proves \(\mathbb E Z_X^2\to\|F_\infty\|_2^2\).

### Mixed moment and what remains

On a fixed \(p^e\) atom, the signed local sum over prime powers is the alternating finite sum at a visible valuation \(k<e\). On the zero atom the terms through \(e\) have density 1 and the remainder has alternating geometric weights \(p^{e-j}\). Dividing by the unconditioned \(p/(p+1)\) gives exactly the Boolean first-moment factor, including 1 or \(1/p\) on the zero atom for even or odd \(e\). For finitely many conditioned primes, their local geometric tails allow dominated convergence against the ramp; the fixed CRT endpoint error is \(O_q(D/(X\log D))\) per label before scaling. Together with fixed unit/nonunit Boolean first moments, this gives \(P_q Z_X\to F_q\) and \(P_q V_X\to F_q\). The conditional operators use actual finite-window weights. [Fixed-modulus Boolean asymptotic, Gorodetsky §1A](https://arxiv.org/pdf/2111.12662)

For fixed \(q\), \(\|(1-P_q)Z_X\|_2^2\) tends to \(\|F_\infty\|_2^2-\|F_q\|_2^2\), which vanishes when the fixed filtration subsequently tends to completion. The uniform actual \(L^2\) bound on \(V_X\) is supplied by the valuation-one pair upper bound and actual order average from #1305. Cauchy–Schwarz now bounds the mixed orthogonal term, proving \(\mathbb E(V_XZ_X)\to\|F_\infty\|_2^2\) without assuming that the true orthogonal term vanishes. The remaining identity is
\[
\mathbb E(V_X-Z_X)^2=\mathbb E V_X^2-\|F_\infty\|_2^2+o(1).
\]
The near-root and compressed versions require the vanishing normalized error parameters from #1323 and #1327, respectively. The actual excess covariance, convergence to the signed model, and zero-event density remain open. The two positive signed values at false Boolean hits were replayed and give no macroscopic residual lower bound.

## #1333 Complete stated aligned native box

The scope is the fixed six original \(3/5\) heights in the source, exact identities \(F_i-F_0=T^2L_i\) and \(N(F_i)-N(F_0)=T^2D\Delta_i\), \(R=T^2 D\ne0\), the Gaussian cubic coefficient box \(B=2^{18981}\), and \(T=ty+bz+cw\) in the stated box with \(5\nmid t\). The \(y^3\) exclusion first removes the \(y\) term in each \(L_i\), and the \(y^2\) comparison puts \(t^2L_i\) in the \(z,w\) plane with integral real/imaginary coefficients bounded by \(2B\). Degrees in \(y\) remove \(y\) from \(D\); comparing \(y^4\) with \(N([y^2]F_i)-N([y^2]F_0)\) puts \(t^2D\) in the same plane with coefficients bounded by \(8B^2\).

### Split lattice and projection

The two projection equations are \(2\Re(\overline{F_0/z}\ell_i)=\delta\Delta_i-T^2N(\ell_i)\). Taking the norm of the difference after cross-multiplying by the directions gives the stated denominator \(4g^2T^2\delta\). Formally collinear nonzero directions would force \(L_2=\lambda L_1\) over the real rational function field of \(z,w\). The \(v^2\) coefficient in the resulting eliminated equation forces \(D=0\). A zero direction already contradicts its norm-difference identity. After clearing the 5-unit denominator, the nonzero determinant polynomial at \(q_0=5^J\) has low coefficients of absolute value at most \(2^{37966}\); the first nonzero term has lower valuation than any subsequent term. The same block argument applies to \(\delta\), so no exceptional zero of a denominator is missed.

The frozen executable reduced the Gaussian rank-two lattice and returned \(\operatorname{bitlen}(A)=46438\), \(\operatorname{bitlen}(\lfloor5^{40000}/A\rfloor)=46440\), 14,700 swaps. A separate Python verifier used exported integer rows, independently evaluated the square root of \(-1\), both height differences, kernel equations, determinant norm \(5^{40000}\), and the strict inequalities \(A>2^{37966}\), \(5^{40000}>2^{37966}A\). Kernel surjectivity gives the same index as the Gaussian determinant norm. The opposite split kernel follows by conjugating the basis. Orthogonal projection on the first basis vector therefore excludes every nonzero pair in the prescribed box, with the required strict \(v_\sigma<40000\) at each split component.

### Directed valuations in both branches

Let \(J=W/2,\ \zeta=U/2\), and use the paper's \(a,r,k,d_0\). The low nonzero block of \(M_1\) costs less than 40,000 valuation at each split component by the lattice; none of the three nonzero low blocks in \(M_2\) costs 40,000, giving less than 120,000 per component. Because the two directions are not collinear, no factor of \(M_2\) is identically zero. The bounds on \(v_5(g)\) for \(r=0,1,3\) are \(0,J,2J\), respectively. They control the full valuation of the rational quotient.

For the integer linear form, \(2\tau\) is determined by the first nonzero block in \(T\). If \(b=0\), the \(w\) block or the \(y\) block gives the inner region. If \(b\ne0\), \(696150\le2\tau\le738411\); \(k=0\) is inner and \(k=1,2\) are outer. Using \(d_0\le37999\), the minimum integer inner separation is at least 658151, so the bound after two lattice losses is below \(-578151\). In the outer region if \(k+a\le r\) the \(\delta M_1\) term dominates in **each** split component. At equality \(d_0+e_\sigma<2\tau\), leaving a strict margin. If \(k+a>r\), \(J\) is greater than the entire \(2\tau+f_\sigma\) allowance, so \(T^2M_2\) dominates in each component. The four directed outer bounds were independently checked; the largest conservative integer upper bound is \(-578151\). Adding the integer \(H\) preserves the negative valuation.

The published separation uses integer coefficients of \(T\), as in its native model. There is also a checked clarification if \(b,c\) are read as rational. Normalize by the 5-adic unit integer \(t\), and clear denominators in the now monic linear form with a common positive denominator \(a_0\). The cleared form is primitive over \(\mathbb Z[i]\). By Gauss's lemma \(a_0^2\) divides the coefficients of each nonzero \(t^2L_i\), so \(a_0^2\le2B\). The normalized linear coefficients have \(5\)-adic valuations between \(-4100\) and \(13200\) by the magnitude bounds and \(a_0\le2^{9491}\). In this reading use the sharper \(d_0<17000\) from \(5^{17000}>8B^2\). The inner separation is at least 670951 and the largest outer upper bound is \(-590951\). Thus the claimed \(-570000\) inequality also survives this reading. These estimates do not enlarge the cubic box or remove the exact alignment equations.

For the native negative control, the algebraic norm differences follow by cancellation of the \(T^4\) squares after adding \(50zT^2\) and \(2izT^2\), respectively. \(R=(10Tz5^{J/2})^2\) is a square. Comparing real and imaginary parts directly gives \(v_5(N(F_0)/R)=2\zeta-J-2=-78013466376302\). The small exact positive at \(n=780\) was independently checked. The proof covers the stated aligned model, including the high first-direction norm regime. The unaligned native model and general cubics remain open.

## Local replays and inherited scope

Run `python3 -I -S -B check.py` for source pins, local receipts and the independent checks. To rebuild the original lattice executable, create `build/` and run `g++ -O3 sources/1333/verify.cc -lgmpxx -lgmp -o build/lattice` followed by `build/lattice`. The instrumented basis export is in `export-lattice.cc` and the independently verified basis is retained in its receipt. Full commands and output hashes are in [receipt-index.json](receipt-index.json).

The original evidence for #367, #356, #693 and #765–774 is unchanged. Verified #1185 bounds remain \(224883775765992/10^{18}\) overall and \(227576280560369/10^{18}\) on every fixed mod-216 slice.
