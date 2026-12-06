# Gap-24 fixed-13 longer primitive-row shells

Frozen main is 21ca85cc4eb2058ea165ceedabeb60425532a54d. The original kernels and coefficient formula are those of [#3539 at 4013e990f32da8448badf6bc0c9c74fcaa89aec9](https://github.com/Samsen879/a303656/blob/4013e990f32da8448badf6bc0c9c74fcaa89aec9/analysis/r10-04-negative-discrete-support-tail/README.md). The analytic inputs for the count are the [composite-modulus Weil bound](https://link.springer.com/article/10.1007/s40687-025-00544-4) (Lemma 4.13 there, citing Iwaniec–Kowalski Corollary 11.12) and the [Erdős–Turán interval discrepancy inequality](https://users.renyi.hu/~p_erdos/1948-02.pdf). The linear-frequency completion and the choice of tangent length are derived below.

## Result and scope

Fix \(C>0,\ 0<\epsilon\le1/100\), \(H=CX^{2/3}\), \(v=\lfloor X^{1/128}\rfloor\), \(D=v^{29}\), and \(\delta=\epsilon H/X\). Keep the original residual \(b=13\) weights, with a positive prime in box 2, no positive prime in \((v/4,v]\), and all other allowed positive choices. A bottom row is \(d\mathbf u\), \(d\mid24\), \(\mathbf u\) primitive. The estimate below concerns the nonisotropic geometric row slice \(\|\mathbf u\|\asymp B\) at 13; the same physical support count works without the residue restriction. Both literal endpoints \(Z,Z+H\) in the original four-disk radial kernel are kept.

For every \(\xi>0\), all sufficiently large real \(X\), every real \(Z\in[X/3,X]\), both \(\alpha=73,181\bmod216\), and each dyadic scale \(X^{1/5}\le B\le X^{3/8}\), the geometric contribution satisfies
\[
\frac{|\mathcal G_{13,\alpha,\mathrm{shell}}(X,Z)|}{Ha_v}
\ll_{C,\epsilon,\xi}
X^\xi\left(\frac{B}{\sqrt X}
       +\min\left\{\frac{B^2}{H},\,X^{-1/2}B^{4/3}\right\}\right).
\tag{1}
\]
The first alternative in the minimum also holds for smaller \(B\ge1\). At the former incomplete-period boundary \(B\asymp X^{169/768}\), it saves \(29/128\) before \(X^\xi\). The two bounds cross at \(B\asymp X^{1/4}\). For every fixed \(0<\eta<1/8\), summing dyadic shells through \(B\le X^{3/8-\eta}\) gives
\[
O_{C,\epsilon,\eta,\xi}(Ha_v X^{-4\eta/3+\xi}).
\]
For example, \(B=X^{11/30}\) gives power margin \(1/90\) before \(X^\xi\). The exponent \(3/8\) is the boundary of this tangent-strip upper bound; no lower obstruction at that exponent is claimed.

The argument keeps the exact positive local means and all gcd fibres. It replaces the old error obtained by charging every row for all residue remainders. Only the genuinely longer shells need this new charge if the short rows are already entered in the ledger. This is a geometric row estimate, with no spectral localization claim.

## 1. Exact means and the support-limited discrepancy

Parametrize each primitive bottom row and phase slot by the literal \(216\)-step shear. For every original positive support \(a\), the local kernel product at \(t\) has period \(13a\). Its exact period mean on a nonisotropic row is \(\chi_d(\mathbf u)\prod_{p\mid a}\beta_p(\mathbf u)\), where
\[
\chi_d(\mathbf u)=\frac1{13}
 \left(\frac{2}{12}-1_{d^2\|\mathbf u\|^2\equiv\pm24\ (13)}\right),
\qquad
\beta_p(\mathbf u)=\frac1p\sum_{t\bmod p}k_p^+(M(t)).
\]
Here the shear makes four line incidences over one period when \(\|\mathbf u\|^2\not\equiv0\bmod p\), and two when it is zero. In either case the full positive \(S=2\) state is counted with multiplicity two. Thus these are exactly the previous CRT means for every gcd fibre. Their absolute bounds are \(|\chi_d|\ll1\) and \(|\beta_p|\le8/p\).

The real \(t\) volume \(\mathcal L_d(\rho)\) with \(\rho=\|\mathbf u\|\) stays exactly
\[
 \mathcal L_d(\rho)=\frac1{108\rho}\int_{J_d(\rho)}^\infty
       \frac{K_{X,Z}(m)}{\sqrt{m-J_d(\rho)}}\,dm,\qquad
 J_d(\rho)=\tfrac14(d\rho-(24/d)/\rho)^2 .
\]
It is independent of the choice of phase slot; \(K_{X,Z}(m)\) is the original physical kernel. Its support is in \(m\asymp X\) in a real interval of length \(O_{C,\epsilon}(H)\), because the four-disk radius \(\delta\) expands the original two radius cutoffs only by \(O_{C,\epsilon}(H)\) in the \(m\) coordinate. It is nonnegative and at most one. For \(\rho\le2X^{3/8}\), \(J_d=O(\rho^2)\ll X^{3/4}=o(X)\); thus \(|\mathcal L_d|\ll H/(\sqrt X\,\rho)\) and \(|\mathcal L_d'|\ll H/(\sqrt X\,\rho^2)\) using this same literal \(K_{X,Z}\). The earlier short-row \(13\times13\) cancellation of the mean term extends analytically to this longer range: its Möbius blocks use exactly those derivative bounds, and the dyadic cutoff has two boundary circles of the same type instead of one.

For the present estimate the absolute value of the **already separated exact mean term** is at most
\[
 \ll \frac{HB}{\sqrt X}\sum_a \frac{|B_{13a}|8^{\omega(a)}}{a}
 \ll \frac{HB}{\sqrt X}(1+\log v)^4.
\tag{2}
\]
There are \(O(B^2)\) primitive rows and only boundedly many phase slots and gcds. The coefficient bound follows by expanding the literal \(B_d\) coefficients, \(|\rho_v(n)|\le1\) and \(y_pG_p=2/p\). The resulting product is bounded by \(\prod_{p\le v,\ {\rm split}}(1+(8y_p+2)/p)\) and \(8y_p+2<8\).

Instead of summing a uniform discrepancy for every positive residue class on every row, use that the difference between the physical sum and its exact mean term is bounded by the physical **absolute mass on supported matrices** plus (2). The positive means are unchanged by this estimate. For a native supported matrix the full single-negative word envelope is
\[
 \sum_a |B_{13a}|\prod_{p\mid a}|k_p^+|
 \ll \prod_{p\le v,\ {\rm split}}(1+2/p+y_p|k_p^+|)
 \ll_\xi X^\xi .
\tag{3}
\]
The first inequality is the same exact expansion of \(B_d\), with cutoffs dropped only in the upper bound. The second follows from \(y_p|k_p^+|\le2/p+1_{p\mid m(m+24)}\) and \(2^{\omega(m(m+24))}\ll_\xi X^\xi\), absorbing the fixed log powers. The full fixed-13 kernel is bounded. Thus the needed input is an **unweighted count of determinant-24 matrices in the actual support shell**. In that count we may drop phase and positive gates for an upper bound; they are retained in the original sum and in (2).

## 2. An inverse congruence in an affine strip

Let \(q\ge2\), \(1\le k\le24\), \(I\) an integer interval of at most \(q\) elements, \(\alpha_0,\beta_0\in\mathbb R\), and \(J\) an interval of real length \(L\ge0\). The count of
\[
 c\in I,\quad(c,q)=1,\quad bc\equiv-k\bmod q,\qquad b-\alpha_0 c-\beta_0\in J
\]
is
\[
 O_\xi\bigl(|I|L/q+q^{1/2+\xi}\bigr).
 \tag{4}
\]
Write the residue of \(b\) as \(-k\bar c\bmod q\). Separate \(\lfloor L/q\rfloor\) complete periods of the \(b\)-interval for each \(c\); the residual count is an arc test with length \(\{L/q\}\) for the fractional part of \((-k\bar c-\alpha_0 c-\beta_0-\inf J)/q\). A closed interval may include a residual endpoint, including a singleton when the residual length is zero. Erdős–Turán applies by taking enclosing arcs and letting their lengths tend to the stated length. This preserves literal endpoint atoms.

For a nonzero arc frequency \(h\), the affine term gives a **real** linear twist \(\lambda=-h\alpha_0\). Completing the sequence \(1_I(c)e(\lambda c/q)\) modulo \(q\) has normalized Fourier \(\ell^1\) norm \(O(1+\log q)\) uniformly in real \(\lambda\). Indeed each coefficient is a geometric series bounded by the minimum of \(|I|/q\) and a constant over the cyclic distance of its index to \(\lambda\bmod q\); the nearest index is bounded by \(|I|/q\le1\). The completed sums are \(S(j,-hk;q)\). The composite-modulus Weil bound gives \(\tau(q)q^{1/2}\gcd(j,hk,q)^{1/2}\); using \(k\le24\) bounds its gcd factor by \(O(\gcd(h,q)^{1/2})\). With frequency cutoff \(q\), the Erdős–Turán sum costs at most \(q^{1/2+\xi}\), since
\[
 \sum_{h\le q}\frac{\gcd(h,q)^{1/2}}{h}
 \le\sum_{d\mid q}d^{-1/2}(1+\log(q/d))\ll_\xi q^\xi .
\]
The initial discrepancy term \(|I|/q\) is bounded. This proves (4). The real linear twist is essential for taking a tangent to a moving window boundary.

## 3. Tangent strips for the two physical ends

Let \(W=H/\sqrt X\). For primitive row length \(\asymp B\), let \(N(B)\) count all determinant-24 matrices in any real \(m\)-interval of length \(O(H)\) in \(m\asymp X\). The count can ignore the phase gate for this upper bound. The elementary fixed-row estimate gives \(N(B)\ll WB+B^2\): each row has finitely many phase-free affine integer progressions of top rows with step the primitive row, whose physical \(m\)-shell \(O(H)\) has total length \(O(W/B)\) in the progression parameter. This estimate is uniform for \(B\le X^{3/8}\), since the minimum of the row quadratic is \(O(B^2)=o(X)\).

For the sharper estimate, a signed rotation of the columns (determinant one) puts the primitive bottom row in the form \((c,q)\), \(q>0,\ |c|\le q,\ q\asymp B\), \((c,q)=1\), up to four choices. Frobenius norm and determinant are preserved. With actual bottom row \(d(c,q)\), \(d\mid24\), \(k=24/d\), the top row \((A,b)\) has \(A=(k+cb)/q\) and the congruence from (4). The exact completion of the norm is
\[
 4m+48 = d^2(q^2+c^2)+\frac{k^2}{q^2+c^2}
       +\frac{q^2+c^2}{q^2}\left(b+\frac{kc}{q^2+c^2}\right)^2 .
\]
In particular the outer and inner physical levels \(m_\pm\) give the two branches of endpoints
\[
 F_\pm(c;m)=-\frac{kc}{q^2+c^2}
 \ \pm\ \frac{q}{\sqrt{q^2+c^2}}
   \sqrt{4m+48-d^2(q^2+c^2)-k^2/(q^2+c^2)} .
\]
The expression under the last root is \(\asymp X\) uniformly. Using \(c/q\) as variable gives \(|\partial_c^2 F_\pm|\ll \sqrt X/B^2\) and \(|\partial_m F_\pm|\ll X^{-1/2}\) uniformly. For example derivatives of the root argument in \(c/q\) are \(O(B^2+B^{-2})\), and the prefactor and its derivatives are bounded. These bounds apply to each original endpoint and both signs.

Partition the integer \(c\)-range into intervals of length at most \(T\), \(1\le T\ll B\). Take a tangent to one endpoint on each branch at the left of the interval. The region for \(b\) is contained in a strip about that affine line of width \(O(W+\sqrt X T^2/B^2)\). For any fixed \(q\), summing the main terms in (4) costs that width, with error \(O_\xi((B/T+1)B^{1/2+\xi})\). Summing over \(q\asymp B\) and the finitely many gcds and branches yields
\[
 N(B)\ll_\xi WB+\frac{\sqrt X T^2}{B}+\frac{B^{5/2+\xi}}{T}.
\]
For \(X^{1/5}\le B\le X^{3/8}\), take \(T\asymp B^{7/6}X^{-1/6}\). This is at least one and eventually smaller than every relevant \(q\). Balancing the tangent-width and discrepancy terms gives \(N(B)\ll_\xi X^\xi(WB+X^{1/6}B^{4/3})\). The hard comparison includes exact endpoints. For the original smoothed annulus it is applied only to the containing support interval, while the actual physical weights and both defining radii stay in (2)–(3).

Combining the better count with (2)–(3), and \(a_v\gg(1+\log v)^{-1}\), proves (1). The first longer-shell margin at \(169/768\) is \(2/3-2(169/768)=29/128\), and the optimized error exponent relative to \(H\) is \(X^{-1/2}B^{4/3}\) above the crossover. Both comparisons are uniform in real starts. The original projection's remaining longer rows and its whole fixed-13 spectrum are open.

## Exact independent controls

Run python3 -I -B replay.py. It checks the exact affine-strip congruence/arc identity, including endpoint atoms, negative slopes, nonunit determinant constants and composite moduli. Separately it constructs genuine determinant-24 matrices at primitive length \(\asymp X^{11/30}\), well beyond the old boundary, in both phases, on both signs of the curved norm branches, and with \(d=1,3,4\). It checks the exact completed-square endpoint equation and fractional-start physical margins. The asymptotic shell count uses the stated Weil and discrepancy bounds, not a finite lattice scan.


Earlier exact short-row block comparison: [#3619](https://github.com/Samsen879/a303656/blob/b5fcaf2ee58141804a147ea7d0116760f45dbe4c/analysis/gap24-fixed13-complete-short-row-blocks/README.md).
