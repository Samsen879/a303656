# Full-pivot audit of the source-first Gap-24 Legendre theorem

Use the original primitive determinant-six high-top chart in either phase \(73,181\bmod216\), with \(m=3\bmod5\). The top is \(a=(Q,u)\equiv(659,656)\bmod1080\), \(0<u<Q\), \(A=|a|^2\in[X/10^6,X/1000]\), and the bottom is \(R=(z,w)\) with \(\det(a,R)=6\). Put \(J_0(x,y)=(-y,x)\) and \(v_\sigma=a+\sigma J_0R\), \(\sigma=\pm1\). Its norm is \(m+\delta\), \(\delta=12(1-\sigma)\); the other norm is \(|v_\sigma|^2+24-2\delta\). Keep every true anchor label \(s\) in the original split-prime dyad \([X^b,2X^b)\), \(\beta/2<b<\beta<1/87\). Keep the exact original weight \(w_i=-y(s)P_s(A_i)(1-R_s(A_i)/s)\) and
\[
 I_i=J\cap[m_i-H,m_i)\cap[A_i+36/A_i-12+H,\infty),\quad
 H=CX^{2/3},\quad J=[U,V]\subset[X/3,X],\quad \Delta=V-U>0 .
\]
Write \(f_i=w_i{\bf1}_{I_i}\), \(c_i=f_i-\bar f_i\), \(\bar f_i=w_i|I_i|/\Delta\), \(F_s=\sum_{q_i=s}f_i\), and \(F=\sum_i f_i\). Set \(L=1+\log X\) and \(W=1+\log L\). Use the original positive per-row Brun envelope \(0<w_i\ll W/L\), which is stated for the weight as a function of the true \(A_i,s\). [Native Brun normalization and first mean](../a303656-gap24-native-f3-variance/PROOF.md)

For distinct private anchors define
\[
 s_{ij}=\chi_{q_i}(\det(v_i,v_j))\,\chi_{q_j}(\det(v_i,v_j)),
 \qquad g_{i,p}(Z')=\sum_{\substack{j:q_j=p\\(i,j)\ {\rm private}}}s_{ij}c_j(Z').
\]
The tested three-start form is
\[
 \mathcal T(Z,Z',Z'')=
 \sum_i f_i(Z)\!
 \sum_{\substack{p,p'\ne q_i\\p\ne p'}}
            g_{i,p}(Z')\,\overline{g_{i,p'}(Z'')}.
\]

**Audit result.** The source-first fixed Legendre bound holds on the **full private pool of this chart**, with every own or cross anchor-pivot divisibility allowed. Its unnormalized version is
\[
 O_\epsilon(H^3 L^{-5}W^3X^{-b+\epsilon})
 \tag{1}
\]
for the centered distinct-anchor term at any three separate real starts in \(J\). On the original \(J\)-range this is \(O_\epsilon(\mu^3 LW^3X^{-b+\epsilon})\), where \(\mu\asymp H/L^2\). The zero eigendigits or complementary packets of the source-bottom CRT expansion also make sense on the full pivot pool. The required coordinate is the integer bottom translation \((z,w)\mapsto(z,w)+t(Q,u)\), whose local formulas have no division by \(Q\). Using \(z\bmod s\) alone when \(s\mid Q\) would have lost a genuine live digit.

The same estimate permits additional partner-to-partner privacy and coprime-pivot requirements, by the explicit positive three-start error below. An arbitrary dense pair or triple mask is a separate obligation. All conclusions concern the fixed signed character, with both true endpoints.

## 1. The entire three-start large sieve survives shared pivots

Fix the source anchor \(q\), branch \(\delta\) and nonzero own orientation \(\varepsilon_q\). For a partner at prime \(p\ne q\) with orientation \(\tau\), the factor depending on the source vector is exactly
\[
 \Psi_{p,\tau}^{\delta}(v)=
 \chi_p(v_1+\tau\omega_p v_2)
      {\bf1}_{p\nmid |v|^2(|v|^2+24-2\delta)} .
 \tag{2}
\]
Indeed the pair determinant at \(q\) splits into the source own scalar and the partner opposite coordinate. At \(p\) it splits into the partner own scalar and (2). The two determinant factors, the source-partner privacy tests and the branch labels are therefore captured without any restriction on \(Q_i,Q_j\bmod p,q\). If a marked vector is zero at its own anchor the pair sign is identically zero, even when the partner is private; this is an exact termwise zero. An anchor larger than 3 cannot divide both norm branches. In particular no genuine sign is removed by using the two nonzero orientations.

A source with \(\delta\) active at the literal real start \(Z\) satisfies \(Z+\delta<|v|^2\le Z+H+\delta\). Its extra bulk cut is still in the actual weight \(f_i(Z)\). On the enlarged vector annulus and the given nonzero \(q\)-line, completing a cross-prime Gram entry uses just the modulus \(d=qpp'\), irrespective of all native pivots. In split coordinates \(x,y\) at \(p\), the norm is \(xy\); for \(x\ne0\) exactly \(p-2\) values of \(y\) pass the privacy gate. Thus the mean of (2) over \(\mathbb F_p^2\) is exactly zero for each orientation. The closed outer and open inner annular boundaries have residue-class discrepancy \(O(\sqrt X/d+1)\) by thickened circles of width \(O(d)\). The cross-prime Gram entry is consequently \(O(\sqrt X\,pp')\). The within-prime two-orientation Gram block is \(O(H/q)\) in norm by counting the marked \(q\)-line. The off-block absolute row sum \(O(X^{1/2+3b})\) is smaller than \(H/q\) by \(O(X^{-1/6+4b})\). This validates the critical \(H\)-scale on the whole chart, including a shared own pivot.

The positive square is formed **before** grouping source rows by \(v\). For fixed source anchor and branch, each row is determined by its marked vector and mate vector; there are at most \(r_2(|v|^2+24-2\delta)\ll_\eta X^\eta\) mates. With exact Brun weights this gives an upper bound \(O_\eta(X^\eta W/L)\) for the grouped mass of any single vector. Thus the actual weighted mixed Gram norm is \(O_\eta(X^\eta HW/(qL))\). Deleting its partner-prime block diagonal costs at most a factor two in operator norm by positive block compression. This handles precisely the distinct \(p,p'\) expression. Arbitrary coefficient arrays may be used on the two sides, at starts \(Z'\) and \(Z''\) chosen independently of each other and of \(Z\).

For this upgrade one can even avoid a uniform divided-linear-form short-interval input for the partner supremum. Apply the same residue-class annulus bound at the own anchor \(s\) and sum its two isotropic lines, including their shared zero if desired. Each branch has \(O(H/s+\sqrt X+s)=O(H/s)\) candidate marked vectors. The mate bound and actual \(w_i\ll W/L\) give
\[
 F_s(Z)\ll_\eta X^\eta HW/(sL),\qquad
 F(Z)\ll_\eta X^\eta HW/L^2
 \tag{3}
\]
uniformly at real \(Z\). These elementary bounds cost only an arbitrarily small power. In the mixed form the actual centered partner coefficient at \(p\) is bounded by \(F_p(Z')+\bar F_p\), or \(F_p(Z'')+\bar F_p\); \(\bar F_p\) is the average over the real \(J\), so (3) controls it with the same uniform constant. Summing norms uses \(\sum_q q^{-1}\ll L^{-1}\) and \(\sum_p p^{-2}\ll X^{-b}/L\) in the dyad. The factors \(X^{3\eta}\) can be absorbed in \(X^\epsilon\). This proves (1), with no lower bound on \(\Delta\) needed for the unnormalized bound. The original overlap and first mean supply the usual \(\mu\)-normalization on their inherited \(J\)-range.

In particular this proof uses the actual
\(\bar f_j=w_j|I_j|/\Delta\), irrespective of clipping at the two ends of \(J\) or at the bulk atom. At three starts \(Z,Z',Z''\), the weighted factor is \(f_i(Z)c_j(Z')c_k(Z'')\); setting them equal and integrating puts back the exact centered three-window overlap. The only annular enlargement occurred inside a nonnegative source square. For example the same-start factor of any retained triple, divided by its three Brun weights, is exactly
\[
 \frac{|I_i\cap I_j\cap I_k|}{\Delta}
 -\frac{|I_j|\,|I_i\cap I_k|+|I_k|\,|I_i\cap I_j|}{\Delta^2}
 +\frac{|I_i|\,|I_j|\,|I_k|}{\Delta^3}.
\]
This audit needs no assertion that an aggregate centered profile at one real start controls its nearby values.

## 2. Retained pivot flags and optional mutual privacy

All own-pivot flags are labels of one row. The partner flag \(q\mid Q_j\) is a partner-side test after fixing the source anchor \(q\). Requiring, allowing or excluding it retains the same coefficient envelope. For the other direction \(p\mid Q_i\), the source-row-dependent set of eligible primes dividing \(Q_i\) has \(O_b(1)\) elements. Its operator satisfies
\[
 \sum_i f_i(Z)\Big|\sum_{p\mid Q_i,\tau} B_{p,\tau}\Psi_{p,\tau}^{\delta}(v_i)\Big|^2
 \ll_b F_q(Z)\sum_{p,\tau}|B_{p,\tau}|^2.
\]
This follows by Cauchy–Schwarz on the sparse set *at the actual row*. It applies both to the selected failure slice and to its complement by subtraction in operator norm. Thus own and source-partner pivot failure patterns do not require a new weighted incidence estimate. This also explains why removing the restrictions of the previous theorem is a legitimate enlargement of the source/partner factorization, rather than monotonicity of a signed sum.

The three-distinct-anchor term of the centered square enforces the two source-partner privacy tests. If one additionally requires the partners to be private with each other or their pivots to miss each other's anchor, the extra tests are joint between the partners and do not factor into the two coefficients. They are nevertheless power-saving errors at all three starts. For each actual \(k\), at most \(O_b(1)\) dyadic primes divide \(Q_k m_k(m_k+24)\). Reverse the sum over the other partner's anchor on any such forbidden pairs, giving
\[
 \sum_{\substack{j,k:\\ q_j\mid Q_km_k(m_k+24)}} |c_j(Z')c_k(Z'')|
 \ll_b
 \max_p \big(F_p(Z')+\bar F_p\big)\big(F(Z'')+\bar F\big).
\]
The symmetric direction has the same bound. Multiplying by \(F(Z)\) and using (3) gives (1), as an absolute bound for this difference, with the real starts kept separate.

A general dense mask depending jointly on \(i,j,k\), or a row-dependent choice of the coefficient array based on both source and partner, is not supplied by these facts. Such a mask needs its own factorization or a positive bound for the deleted tuples. The unsigned Boolean lower bound is a separate problem.

## 3. Exact repair of the off-chart CRT coordinate

The earlier source-bottom CRT formula used a quotient by \(Q\) in a local field. This is the actual missing step when an anchor divides a pivot; its inverse cannot be used there. The lattice Gram proof above avoids the issue. For comparison with the earlier spectral packets, it can also be repaired exactly in the native lattice.

At fixed primitive \(a\), take any actual bottom \(R_*\) solving \(\det(a,R_*)=6\). Every solution is \(R=R_*+t a\), \(t\in\mathbb Z\), by primitivity. Group the native phase and residue conditions by \(t\bmod E\), \(E=1080\). In any split field write \(L_\vartheta(v)=v_1+\vartheta v_2\), \(\vartheta^2=-1\). The affine slope of \(L_\vartheta(v_\sigma)\) in \(t\) is \(\sigma\vartheta L_\vartheta(a)\). When this slope vanishes, \(L_\vartheta(a)=0\), \(A=0\) in the field, and the constant cannot vanish: otherwise \(a\) and \(v_\sigma\) lie on the same isotropic line and their dot product is zero, contradicting \(a\cdot v_\sigma=A-6\sigma\ne0\). The top is a nonzero vector in every field by primitivity. Thus a source own line at \(q\) gives exactly one residue of \(t\bmod q\) or none. After the phase condition and this line, the exact live progression is
\[
                       R=R_0+Eq\,n\,a,\qquad n\in\mathbb Z.
 \tag{4}
\]
In particular when \(q\mid Q\), the own \(q\)-digit is imposed through the varying companion coordinate \(w\). Nonzero own mark is constant along (4).

At either partner prime \(s=p,p'\), the source test is the actual \(\chi_s(L_\vartheta(v_\sigma(n)))\) times the two norm privacy indicators. Its slope is \(Eq\,\sigma\vartheta L_\vartheta(a)\). If \(s\mid Q\) then \(u\) is a unit, so this slope is nonzero even though \(z\bmod s\) is constant; \(w\bmod s\) varies. The four split affine roots of the two norm forms exclude at most four local classes, including the zero-slope cases just handled. If \(A\not\equiv0,\pm6\bmod s\), the generic local means of the earlier proof are unchanged:
\[
 Z_s=-\frac{\chi_s(2L_\vartheta(a))}{s}
        \left(1+\chi_s(1-6\sigma/A)+\chi_s(-6\sigma/A)\right).
\]
One coordinate-free derivation uses \(L_\vartheta(v_\sigma)+L_\vartheta(v_{-\sigma})=2L_\vartheta(a)\) and the identity
\(2a\cdot v_\sigma=L_\vartheta(a)L_{-\vartheta}(v_\sigma)+L_{-\vartheta}(a)L_\vartheta(v_\sigma)\).
At each opposite-coordinate root this divides by \(L_{-\vartheta}(a)\), whose inverse is \(L_\vartheta(a)/A\), requiring no inverse of \(Q\). The generic formula, the constant-slope allowance, the four-hole coefficient bound and the distinct-prime CRT identities therefore still have precisely the hypotheses used by the previous spectral estimates, with the true digit \(n\) from (4). Those estimates can be subtracted on the full pool with this coordinate. This local repair does not assert a new estimate for an inverse-sum method that chooses some other pivot variable.

## Replay and pins

Run `python3 -I -B verify.py`. It builds genuine triples in both phases and both source marked branches, with all three anchors dividing all three pivots, own nonzero marks and mutual privacy. The checks compare literal determinant signs, split-vector factors, the two endpoint atoms and three separate real starts. They also verify the exceptional CRT coordinate and generic local means at shared pivots. The analytic proof supplies the uniform bounds.

- [Source-first theorem under audit](../a303656-gap24-source-first-legendre/PROOF.md) · f142ebf0d68424eff2ca42c7fe0a8ba6aa5fa39039a72212337be51150645c9e
- [Earlier spectral coordinates and packet hypotheses](../a303656-gap24-three-anchor-crt/PROOF.md) · 2d2020993f8e5f691eb9aab8c4c7f0825462ede22048c3bf518a8086af6c031e
- [Native weights, chart and original first mean](../a303656-gap24-native-f3-variance/PROOF.md) · bd12853cbf2acac63fa43682afea123f5f4575c07c0fbb5f91a7dddd1c23d58a
