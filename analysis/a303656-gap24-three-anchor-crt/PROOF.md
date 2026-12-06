# Three distinct Gap-24 anchors: an exact CRT packet in the centered correlation

Use either original phase 73 or 181 modulo 216 with \(m=3\bmod5\). Keep the native primitive high top
\(a=(Q,u)\equiv(659,656)\bmod1080\), \(0<u<Q\),
\(A=Q^2+u^2\in[X/10^6,X/1000]\), and determinant \(Qw-uz=6\).
The actual marked leg \(v_i\) is one of \(v_\sigma=(Q-\sigma w,u+\sigma z)\), \(\sigma=\pm1\), with norms \(m,m+24\). Let \(q,p,p'\) be three distinct original split anchors in \([X^b,2X^b)\), \(\beta/2<b<\beta<1/87\). Use the retained coprime-pivot chart, in particular \((Q,qpp')=1\) on the source. The source and each partner have nonzero own marks, and each source-partner pair is private. For each label use the original weight \(w_i=-y(q_i)P_{q_i}(A_i)(1-R_{q_i}(A_i)/q_i)\) and real support
\[
 I_i=J\cap[m_i-H,m_i)\cap[A_i+36/A_i-12+H,\infty),\quad
 H=CX^{2/3},\quad J=[U,V]\subset[X/3,X],\quad \Delta=V-U.
\]
Keep the pinned short-start range \((\log\log X)X^{17/20}\le\Delta\le X^{7/8}\).
Write \(f_i=w_i{\bf1}_{I_i}\), \(c_i=f_i-\mathbb E_Jf_i\), \(F=\sum_i f_i\), and \(F_s=\sum_{q_i=s}f_i\). Set \(L=1+\log X,\ W=1+\log L\). The pinned positive inputs are
\(\mu=\mathbb E_JF\asymp H/L^2\), \(\sup F\ll\mu W\), and \(\sup F_s\ll HW/(sL)\).

We study only the three-distinct-anchor contribution
\[
 \mathcal T=\mathbb E_{Z\in J}
 \sum_{i,j,k}^{q,p,p'\ {\rm distinct}} f_i(Z)c_j(Z)c_k(Z)\,s_{ij}s_{ik}
 \tag{1}
\]
on that pool, where \(s_{ij}=\chi_q(\det(v_i,v_j))\chi_p(\det(v_i,v_j))\) uses the prescribed Legendre characters. Other native ordered masks independent of the start may be carried as factors of magnitude at most one outside the CRT functions; no separability of these masks is used in the bounds. The original two pair privacy requirements remain exact. Any additional partner-to-partner mark test can likewise stay outside the expansion. This scope does not include coprime-pivot failures.

**Result.** In the exact CRT expansion in the source bottom digit modulo \(M=pp'\), the zero-zero component of (1) is
\(O(\mu^3 L^2W^2 X^{-2b})\), and the two disjoint components with exactly one frequency zero at its prime are \(O(\mu^3 LW^2 X^{-b})\). In the complementary unit-frequency component, every translated interval of at most \(\lfloor M^{13/24}\rfloor\) consecutive combined frequencies is \(O_\epsilon(\mu^3 W^2 X^{-b/48+\epsilon})\). One may choose the interval separately for the native source progression and anchored partner types, or use a fixed finite union of such intervals. This joint packet goes beyond the \(\sqrt M\) length available from individual Gauss coefficient magnitudes. The unrestricted remaining unit-frequency sum stays open.

## 1. Exact local functions with the original private masks

Fix the source top \(Q,u\), its branch \(\sigma\), its own orientation \(\varepsilon\), the anchor \(q\), and its allowed native bottom residue modulo 1080. The determinant gives one \(z\) class modulo \(Q\). The own split line adds one class modulo \(q\), or none: if its affine slope vanishes modulo \(q\), its constant is \(\pm 6/Q\ne0\). Thus the actual admissible progressions are
\[
       z=z_0+1080 Qq\,n,\qquad w=(6+uz)/Q,\qquad n\in\mathbb Z .
\]
The nonzero own mark is constant as an admissibility condition along this progression. The original \(I_i\) and \(w_i\) are evaluated at its actual native entries. In particular the Brun weight depends on the top and its own anchor.

At \(q\), writing \(v_i=x_i(1,\varepsilon\omega_q)\) with \(\omega_q^2=-1\), the source scalar in the product of determinants becomes a nonzero square. Its remaining factor is exactly
\[
 \chi_q\big((v_{j,1}+\varepsilon\omega_qv_{j,2})
            (v_{k,1}+\varepsilon\omega_qv_{k,2})\big).
\]
It is independent of \(n\). In particular the two partner coordinates at \(q\) are still tested jointly, without a distribution assumption. The partners' privacy at \(q\) stays outside the expansion.

At \(s=p\) or \(p'\), let \(\tau\) be that partner's own orientation. Its nonzero scalar and the unit orientation give a factor in \(\{\pm1\}\) independent of \(n\). The source factor, **including** privacy at \(s\), is
\[
 F_s(n)
  =\chi_s(L_s(z)){\bf1}_{s\nmid m(m+24)},\qquad
 L_s(z)=Q-\sigma6/Q+\tau\omega_s u+
                         \sigma(\tau\omega_s-u/Q)z .
 \tag{2}
\]
Here (2) is in \(\mathbb F_s\). For the complete local function, it includes zero at all the forbidden source residues. Thus one expands (1) over the original own-anchored source rows before the two source privacy gates, representing those gates as the exact zeros of the local functions. No physical row is added to (1). Each spectral component uses this same expansion and the original weights and time intervals.

Each of the two norms splits into its two affine factors. At most four \(n\) classes are removed. When one affine slope vanishes, \(u=\pm\omega_s Q\) and the corresponding affine constant is \(\pm6/Q\ne0\), so the same bound applies. Write \(C_s(n)=\chi_s(L_s(z))\) and \(D_s=C_s-F_s\), a correction supported on at most four classes with values bounded by one.

For \(A\not\equiv0,\pm6\bmod s\), put \(a_s=u-\tau\omega_sQ\). The four affine roots are distinct. The removed root of \(L_s\) contributes zero. At the other three roots the values of \(L_s\) are
\[
 2\tau\omega_s a_s,\quad
 2\tau\omega_s a_s(1-6\sigma/A),\quad
 2\tau\omega_s a_s(-6\sigma/A).
\]
Indeed the two same-orientation legs sum to \(2(Q+\tau\omega_su)=2\tau\omega_s a_s\). At the opposite-orientation zero of the source leg its first coordinate is \(\tau\omega_s(A-6\sigma)/(u+\tau\omega_s Q)\); at the companion-leg zero use \(-\sigma\) in this relation and subtract from the common sum. Therefore the exact local mean is
\[
 Z_s:=\frac1s\sum_n F_s(n)
 =-\frac{\chi_s(2\tau\omega_s a_s)}s
    \left[1+\chi_s(1-6\sigma/A)+\chi_s(-6\sigma/A)\right].
 \tag{3}
\]
The bracket has magnitude 1 or 3, so there is no generic exact zero. For all \(A\), the weaker bound \(|Z_s|\le4/s+{\bf1}_{s\mid A}\) holds using the Gauss zero mean of a nonconstant affine character and the four holes. This is a finite complete average, with no endpoint smoothing.

## 2. The zero axes at the exact centered cuts

In CRT the components on the two axes are \(Z_pZ_{p'}\), \(Z_p(F_{p'}-Z_{p'})\), and \((F_p-Z_p)Z_{p'}\), where all functions are evaluated at the source's true digit. At a fixed source and real \(Z\), \(\sum_{q_j=p}|c_j(Z)|\le F_p(Z)+\mathbb E F_p\), regardless of its marked type. The \(4/p\) terms in the bound for \(Z_p\) sum to at most \(O(X^{-b}(F(Z)+\mu))\). Each actual \(A_i>0\) has \(O_b(1)\) large prime divisors in the dyad, so the exceptional summands in this same estimate are at most \(O(\mu L W X^{-b})\) by the pinned one-anchor supremum. This is a bound for the mean coefficient in the three-anchor CRT expansion; it is not a deletion of source rows. Thus one zero factor costs \(O(\mu LW X^{-b})\) in the partner sum, and an unprojected or mean-free factor costs \(O(F(Z)+\mu)\). Multiplying by the source weight, integrating at the original \(Z\), and using \(\mathbb E F=\mu\) proves the zero-axis estimates. At no point is \(c_j\) replaced by a sharp indicator or a new time average.

## 3. A joint primitive spectral interval larger than the individual-coefficient range

Write \(e_M(t)=e^{2\pi it/M}\) and use normalized Fourier coefficients. If both affine slopes of \(C_p,C_{p'}\) are nonzero, CRT gives the exact identity
\[
 C_p(n)C_{p'}(n)=c\,\chi_M(n-n_0),\qquad
 \chi_M=\chi_p\chi_{p'},\quad c\in\{\pm1\}.
\]
The root \(n_0\) is the CRT lift of the two affine roots. The character is primitive modulo the squarefree \(M\). Its Fourier coefficient is
\(c\,\tau(\chi_M)M^{-1}\chi_M(-h)e_M(-h n_0)\), where \(|\tau(\chi_M)|=\sqrt M\). The combined frequency \(h\) gives local Fourier indices \(h(p')^{-1}\bmod p\) and \(hp^{-1}\bmod p'\). In particular exactly the units have both local indices nonzero. If either affine slope vanishes, the pure product has no unit coefficients at all.

At all unit frequencies the **retained** kernel \(F_pF_{p'}\) differs from \(C_pC_{p'}\) by \(O(M^{-3/4})\) per coefficient. In fact the Fourier norms of the individual coefficients of \(D_s\) are at most \(4/s\); nonzero coefficients of \(C_s\) are at most \(s^{-1/2}\), also in the zero-slope case. Expand the exact difference of the products and use \(p\asymp p'\). This accounts for the original private residue holes inside the packet.

For a cyclic interval of at most \(N\le M^{13/24}\) consecutive combined frequencies, the pure part of the projection at the actual \(n\), up to unit constants, is
\[
 \frac1{\sqrt M}\sum_{h\in I}\chi_M(h)e_M(h(n-n_0)).
\]
A cyclic interval may be lifted to any actual interval of consecutive integers, since the summand is periodic. Apply Kerr's squarefree mixed Burgess estimate, Theorem 2 with \(d=1,D=1,s=2,r=4\). Here \(r_1=1\) because fixing \(2r-1\) entries determines the final entry in the degree-one moment. The theorem allows \(N\le M^{7/12}\) and any real linear additive phase, including the actual dual shift. It bounds the unnormalized sum by \(N^{3/4}M^{1/12+\epsilon}\). Dividing by \(\sqrt M\) at the chosen cutoff gives \(M^{-1/96+\epsilon}\). Unit restrictions hold automatically because the primitive character is extended by zero. The exact-hole error over this packet is \(O(NM^{-3/4})=O(M^{-5/24})\). [Kerr, Some mixed character sums, Theorem 2](https://arxiv.org/pdf/1410.3587#page=7)

This is a joint signed estimate in the combined CRT frequency, uniform at every genuine source digit; it does not rely on sampling local phases independently. Summing the partner magnitudes at \(Z\) gives at most \((F(Z)+\mu)^2\). Use the source first mean and \(M\asymp X^{2b}\) to obtain the claimed \(\mu^3W^2 X^{-b/48+\epsilon}\) estimate. The test can pick a translated interval per source progression and partner type because the mixed bound is uniform in both the translation and the phase. The weighted time atom throughout is exactly
\[
 \mathbb E_J[{\bf1}_{I_i}({\bf1}_{I_j}-|I_j|/\Delta)
                         ({\bf1}_{I_k}-|I_k|/\Delta)]
 =\frac{|I_i\cap I_j\cap I_k|}{\Delta}
  -\frac{|I_j|\,|I_i\cap I_k|+|I_k|\,|I_i\cap I_j|}{\Delta^2}
  +\frac{|I_i||I_j||I_k|}{\Delta^3}.
\]
All three original marks and Brun weights multiply this exact expression.

## Remaining term and verification

For two generic local slopes, the pure coefficients at the unit frequencies all have magnitude \(M^{-1/2}\), with the retained-hole corrections \(O(M^{-3/4})\). Thus the bulk of the local squared Fourier mass stays in the complementary unit modes even after the packet above is paid. Adding the interval bounds over a partition of the whole circle would cost on the order of \(M^{11/24}\) intervals, which exceeds the saving. The remaining centered sum requires signed cancellation across those intervals or across true source progressions. The proof gives no unrestricted \(o(\mu^3)\) estimate or unsigned Boolean conclusion.

Run the adjacent `python3 -I -B verify.py` for exact finite arithmetic. It checks genuine triples with distinct private anchors in both phases, the nonzero local means and their signs, the primitive Gauss/CRT identity on a combined interval exceeding \(\sqrt M\), the complete reconstruction with the true private holes, and both real endpoint atoms and the centered time expression with exact original weights.

Local source pins

- [Previous three-anchor centered remainder](https://github.com/Samsen879/a303656/pull/3319) · 5b228466654929128540ccb03fd79b0bc08da98092063e52e5ab9fd1dcc407a8
- [Original private split-leg coordinates and pivot restrictions](https://github.com/Samsen879/a303656/pull/3288) · 192153145c67fef2abac5f79c32a65c00b41a08f087af5791d3bf4b30fd49ba5
- [Positive original short-count and Brun envelope](../a303656-gap24-private-anchor-phases/PROOF.md) · 4302914a8411f5255017fcf2bd1dad8e3b82ab8c233c87a054aa84d29a3a6c00
