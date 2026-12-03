# Joint difference multiplicity for separated Gap-24 quotient bands

Use the unselected original phases \(73,181\bmod216\), \(H=CX^{2/3}\), \(L=1+\log X\), and exact real-start interval \(J=[U,V]\subset[X/3,X]\) with \(\Delta\ge C_BX^{5/6+b}L^{46/3}\), where \(\beta/2<b<\beta<1/87\). Write \(\mu=H/L^2\). In each phase use the original hit weights and anchors, the exact same-start support \(J\cap[m-H,m)\cap[a_0+H,\infty)\), and the macroscopic least primitive half-determinant origins of #3390, \(c_*\sqrt X\le\|s\|\le\sqrt X\) with fixed \(c_*>0\). Denote their quotient by \(\theta=\rho\cdot s/\|s\|^2\). Coefficients may be signed, including \(1,1,-3\) in residues \(0,1,3\bmod5\). Additional masks can require separated pivots and distinct anchors.

The new input below is combinatorial and uses #3390 only for its single-cell energy. It does not estimate a signed Fourier spectrum.

## 1. The joint bound

Let \(h=H/X\). For a finite offset set \(\mathcal D\subset\mathbb Z\) and a measurable common displacement \(d(Z)\), keep every pair satisfying
\[
 |\theta_2-\theta_1-d(Z)-rh|\le h\quad\hbox{for some }r\in\mathcal D .
\]
For a real \(Z\) these bands are tested on the two rows at the **same** \(Z\). Write \(M=|\mathcal D|\) and
\[
 \rho_{\mathcal D}(\ell)=\#\{(r,r')\in\mathcal D^2:r'-r=\ell\},
 \qquad D_*=\max_{\ell\ne0}\rho_{\mathcal D}(\ell).
\]
If \(\eta=X^{-1/9+\varepsilon}L\), the absolute mixed start mean of the entire band family is
\[
 \ll_\varepsilon \mu^2\sqrt{M\eta^2+D_*\eta}.
 \tag{1}
\]
For a singleton take \(D_*=0\). The result also holds for a measurable family of offset sets with uniform upper bounds \(M,D_*\). It even bounds the version that counts a pair twice if it satisfies two bands.

To prove (1), grid \(\theta\) into half-open cells \([nh,(n+1)h)\). Let \(A_n=A_n(Z)\) and \(B_n=B_n(Z)\) be total **original positive** hit weights in the two phases respectively, with all genuine anchor labels retained. All arrays have finite support. Let \(p=\lfloor d(Z)/h\rfloor\). For each kept pair, the second cell index minus the first belongs to \(p+r+\{-1,0,1,2\}\). This follows by writing each quotient and \(d\) as an integer cell offset and a fractional part in \([0,1)\). The four-cell padding handles equality at the original band endpoints, and does not change the literal time membership. Bound the absolute weights of adverse signs by three times the original weight. Sum the following bound over the four fixed paddings \(e\):
\[
 \sum_n A_n\sum_{r\in\mathcal D} B_{n+p+r+e}
 \le \|A\|_2\left\|\sum_{r\in\mathcal D} B_{\cdot+r}\right\|_2 .
\]
The common displacement at this very same start disappears from the norm by reindexing, without averaging the starts or the shifts. The exact square on the right is
\[
 \left\|\sum_{r\in\mathcal D} B_{\cdot+r}\right\|_2^2
   =M\|B\|_2^2
     +\sum_{\ell\ne0}\rho_{\mathcal D}(\ell)
                     \sum_n B_nB_{n+\ell}.
 \tag{2}
\]
Thus the off-diagonal term is \(\le D_*\|B\|_1^2\). The original unweighted short count and squared-weight start mean imply \(\mathbb E_J\|B\|_1^2\ll\mu^2\). The genuine-cell result of #3390 gives
\[
 \mathbb E_J\|A\|_2^2,\ \mathbb E_J\|B\|_2^2
       \ll_\varepsilon X^{5/9+\varepsilon}H/L^3=\eta\mu^2
\]
up to a fixed constant. Cauchy–Schwarz in the common start integral gives (1). All inequalities were made after taking absolute values of the original coefficients; no assumption of favorable sign or independent anchors enters.

Equation (2) also retains a usable refinement if the full difference table is known. Put
\[
 \gamma(\ell)=\mu^{-2}\mathbb E_J\sum_n B_nB_{n+\ell}.
\]
For fixed \(\mathcal D\), replace \(D_*\) in (1) by \(\sum_{\ell\ne0}\rho_{\mathcal D}(\ell)\gamma(\ell)\). The inherited information is \(0\le\gamma(\ell)\ll\eta\) and \(\sum_\ell\gamma(\ell)\ll1\). Consequently any threshold \(T\ge0\) gives the upper replacement
\[
 O\left(T+\eta\sum_{\ell\ne0}(\rho_{\mathcal D}(\ell)-T)_+\right).
\]
High difference multiplicity must be charged where it overlaps actual same-start cell correlations. This distinction matters for consecutive-offset families: their triangular \(\rho_{\mathcal D}\) has height \(M-1\), so the max-multiplicity bound alone can lose the saving. It does not settle those families on the original pool.

## 2. An explicit natural family of size \(X^{1/6}\)

Choose an odd prime \(P\asymp\sqrt{X/H}\) with a fixed small constant in that order of magnitude, for example in \([\sqrt{X/H}/16,\sqrt{X/H}/8]\) for large \(X\). This is an auxiliary prime for offset construction and plays no role in the split-anchor labels. Take
\[
 {\cal D}_P=\{\,4(2Pi+(i^2\bmod P)):0\le i<P\,\}.
\]
Its span after multiplication by \(h\) is bounded by a fixed constant, and the band centers have separation greater than \(2h\). Every nonzero ordered difference occurs at most once. Indeed equality of two integer differences first implies equality of \(i-j\) since the remainders of two differences lie between \(-P+1\) and \(P-1\). Then modulo \(P\), \(i-j\ne0\) and equality of the quadratic-residue differences gives equality of \(i+j\). Since \(P\) is odd, the original indices coincide. Thus \(M=P\asymp X^{1/6}\) and \(D_*=1\).

Formula (1) now yields
\[
 \mathbb E_J|\text{mixed band sum}|
   \ll_\varepsilon \mu^2\big(X^{-1/36+\varepsilon}L+
                               X^{-1/18+\varepsilon/2}\sqrt L\big).
 \tag{3}
\]
For fixed sufficiently small \(\varepsilon>0\), this is \(o(\mu^2)\). In contrast, summing the verified single-band upper allowance over these \(P\) bands gives \(P\eta\mu^2\), which is not little-o at this size. The improvement is due to the actual discrete difference count, and keeps the gaps between the bands. The estimate does not claim control of the full unrestricted difference range or of simultaneous favorable starts.

## 3. Exact replay

Place the #3366 verifier at its exact named adjacent directory (SHA-256 checked in code), then run `python3 -I -B verify.py`. The script checks the Sidon difference rule and the exact convolution identity. The native control uses three rank-one determinant pencils at a common integer real start, with quotient limits \(6,7,8\), original phases \(73,181,181\), residues \(0,0,3\), and three genuine split anchors. Two separated bands are live simultaneously, with opposite signed cross terms, and a third covering band is empty in the fixture. The test preserves both literal time atoms and original rational Brun weights. The earlier native fixture is used by SHA-256 pin; the asymptotic statement is proved above.

- [Grid energy and original anchors](https://github.com/Samsen879/a303656/blob/514168aa7404ee5571721fcdc850a6e1ae4ae63b/analysis/a303656-gap24-macroscopic-anchor-grid/PROOF.md), SHA-256 f0c9af97150b1e3f91747d9f4be6647de438a438a9f0c14d38a39d8d8db82a5e.
- [Exact start and squared-weight mean](https://github.com/Samsen879/a303656/blob/19dad4590770741f1e084c2637477cedd0a15218/analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md), SHA-256 9dcef312cd1d38f45789d889dba249ad27c2815713a4f4c9687f0196840d28c2.
