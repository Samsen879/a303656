# Wave 275 · Independent A303656 audit for #787

| Pinned result | Verified scope |
|---|---|
| #2321 | The large joint-order payment is 72,311,185 limiting primitive ticks. It applies within the previously unpaid #2299 active low-image branch. The remaining sufficient target is 53,531,111 ticks. |
| #2319 | Clean Lean 4.28.0 rebuild of the two-rational-axis denominator coupling and oriented phase test. Both false assertions were rejected. |
| #2316 | The arithmetic ray-edge swap and oldspace scalar check. The fixed-\(v\) comparison leaves the even neighbor newspace and the critical-window common base discrepancy unpaid. |

## #2321 · Complete cofactor bound and disjoint ledger

Keep \(Z=19\cdot2^{61}\), the original smooth support, the existing deterministic assignment of an unretained prime \(p>Z\), and \(d=p^\nu r\). The shift is \(p\)-active when \(3^h-1\) and \(5^k-1\) are both units. For any such shift, the ratio of the two initial exponent values is uniform in the group of order \(N_p=|\langle3,5\rangle\bmod p|\). A hit at \(p\) specifies one value of this ratio. A simultaneous hit at \(p^je\), \(e\mid r\), is also an ordinary collision modulo \(e\), so the same event has probability at most \(\min\{1/N_p,1/\operatorname{ord}_e3\}\). The inequality uses the shared exponent law without conditioning on independent prime and cofactor coordinates. [Pinned #2321](sources/2321/README.md)

**Whole-cofactor exclusions.** The original low exclusion is \(P_0=2\prod_{p\le35801,\,p\equiv3(4)}p\). In the \(17\)-free and \(5\)-free conductor branch the appropriate product is \(P=5\cdot17\cdot P_0\). For real \(t\ge35801\), use \(h=\lfloor t\rfloor\) and \(n=6\,\operatorname{oddpart}(\operatorname{lcm}_{j\le h}(3^j-1))\). Every counted cofactor divides \(n\). Every prime of \(P_0\) divides \(n\), and 5 and 17 occur because their base-3 orders are 4 and 16. If \(F_P(t)\) is the reciprocal sum of the admitted cofactors with order at most \(t\), enlarging their divisor product at each remaining prime gives
\[
F_P(t)\le \frac{n/\varphi(n)}{E_{\rm low}(5/4)(17/16)},
\qquad E_{\rm low}=2\prod_{p\le35801,\ p\equiv3(4)}(1-1/p)^{-1}.
\]
The independent trial sieve and exact rational product give \(E_{\rm low}>1200/161\) over 1,914 inert primes. The factors \(4/5\) and \(16/17\) remove full Euler factors from the enlarged total. They do not discount the actual finite divisor product by those same ratios. [Authenticated O1 cofactor proof](archive-excerpts/COFACTOR_SELF_CONTAINED.md) · [Stronger low Euler bound](archive-excerpts/JOINT_ORDER_COFACTOR.md)

The exact cyclotomic LCM follows prime by prime. For odd primes the base order and its successive prime-power multiples give the valuation tower. For 2, the first two factors contribute 1 and 2, and each higher power-of-two index contributes one. Bounding \(\log\Phi_j(3)\le\varphi(j)\log3+3/4\) and using the Möbius summatory-totient estimate gives \(\log n<(9/25)t^2\). For the lower logarithmic range take an odd \(j\ge999\). Then \(6<\log\log n<2\log t-1\). The Rosser–Schoenfeld bound, with the exceptional constant safely increased to 2.51 and \(e^\gamma<891/500\), gives \(n/(3\varphi(n))<(297/250)\log t-1/2\). The independent rational check also verifies the elementary constants behind these comparisons. Tonelli on \(1/\max(K,\operatorname{ord}_e3)\) now yields
\[
I_P(K)\le\frac{644}{2125}\frac{(297/250)\log K+86/125}{K}\qquad(K\ge35801).
\]
This is a bound on the whole cofactor sum, including all admitted mixed prime powers. The separate 17-tower payment is retained. [Rosser–Schoenfeld, equations (3.41)–(3.42)](https://doi.org/10.1215/ijm/1255631807)

**Payment and endpoints.** Use \(B=2^{17}\) and \(N_p\ge p/B\). The smaller possible \(K=p/B\) still exceeds 35801. The extension to all \(p>Z\) and all exponents costs \(\sum_{\nu\ge1}p^{-\nu}=1/(p-1)\), hence the positive majorant \(\sum_{p>Z}I_P(p/B)/(p-1)\). For \(a=297/250,\ b=86/125,\ c=a\log B-b,\ L=\log Z,\ g=a-c/L\), the Abel kernel is \(f(y)=(a-c/\log y)/[y(y-1)]\). The verified \(g>c/L^2>0\) makes it positive decreasing. The two mod-3 errors and the prime 3 give \(|\vartheta(y)-y|<\epsilon y\) with \(\epsilon=9/100000\) for \(y\ge Z\). The Stieltjes upper bound keeps the negative lower endpoint and gives
\[
(1+\epsilon)\int_Z^\infty f(y)\,dy + 2\epsilon Zf(Z).
\]
Use \(a-c/\log y\le g+c\log(y/Z)/L^2\), and integrate \(y^{-2}\) and \(y^{-2}\log(y/Z)\), both giving \(1/Z\). This reproduces the published \((1+3\epsilon)g+(1+\epsilon)c/L^2\) bracket with prefactor \(Z/(Z-1)\cdot(644/2125)B/Z\). [Bennett–Martin–O’Bryant–Rechnitzer, Theorem 1.2](https://arxiv.org/pdf/1802.00085)

The independent atanh log enclosures give **72,311,185** after the centered coefficient \(\beta=5/4-\Theta\) and the frozen tick scale. This is charged only to the remaining \(p\)-active shifts with private image \(D_p(r_*)<p/2^{16}\). Earlier #2299 diagonal shifts have both increments zero modulo \(p\). Earlier large-private-image shifts meet the complementary image inequality. This keeps both prior charges in their original compartments, including their treatment of conductors with multiple possible assigned primes. The remaining allocation is \(125842296-72311185=\mathbf{53531111}\). It is the sufficient upper bound still to prove on the low-image shifts with \(N_p<p/2^{17}\). [Wave 273 compartment and remaining ledger](sources/2299/README.md) · [Independent tick receipt](receipts/independent.txt)

The **73,203,317** signed estimate is an alternative. Ramanujan inversion retains the full-hit coefficient \(\beta\). The proper cofactor terms in the positive \(p^\nu\) factor cost \(\Theta(J_2-1)\) times the envelope on summing \(r=es\) with \(s>1\). The \(p^{-1}\) subtraction may lose the prime condition for \(\nu=1\); its all-cofactor bound uses \(\Theta J_2 I(1)\sum_{p>Z}1/[p(p-1)]\). Both parts are upper bounds on the same class. The ledger uses the positive 72,311,185-tick charge once. This is a limiting primitive step. The prefix error is charged once to the complete quantity and the adaptive weight, the two physical endpoints and \(\lfloor2X\rfloor-\lfloor X\rfloor\) stay in the inherited comparison. The \(s=67\) gate remains open.

## #2319 · General two-rational-axis coupling

I fetched the exact D13.lean, Descent.lean and GaussianExtract.lean dependencies from #2271, #2300 and #2310. The clean build checked the three published checksums and used Lean 4.28.0, commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b, with Std only. It rejected the deliberate false assertions \(17\mid65\) and \(8450\mid88777814728\). [Lean receipt](receipts/2319-lean.txt)

For \(N=u^2+v^2\ne0\), the coupling theorem uses rational \(a,s,d,t\), integral \(as,dt\) and just integral \(P_-\). The two diagonal square sums of \((Na,t)\) and \((Nd,s)\) have integral sum and difference. Thus each doubled sum is integral. For a rational pair \(x/D,y/E\) in reduced terms, integrality of \(2((x/D)^2+(y/E)^2)\) forces \(D^2\mid2E^2\) and reciprocally \(E^2\mid2D^2\), so \(D=E\). This synchronizes the denominators inside each diagonal. The opposite axis products then give coprime diagonal denominators \(D,E\) and the cross-numerator divisibilities. Since the diagonal square sums have integral difference, each is integral, and the two numerator square sums vanish modulo \(D^2,E^2\). In particular, both denominators are odd and each of their prime factors supports a square root of \(-1\).

Inside the coupled chart the extra test \(2((Na)^2+s^2)\in\mathbb Z\) synchronizes the two coprime denominators, forcing both to 1. Equivalently, both \(\operatorname{den}(a)\) and \(\operatorname{den}(d)\) divide \(N\), with the two partners integral. For the oriented output gate, let \(C+iI=(s+it)^2-(Na+iNd)^2\). The coupling makes its coordinates integral and
\[
2N^2P_-=z^2(C+iI).
\]
Thus integral \(P_-\) is the pair of divisibilities modulo \(2N^2\) in the pinned criterion. For primitive odd \(z\), \(P_+-P_-=2iz^2ad\) makes \(2ad\) integral when both outputs are integral. Conversely, that cross-product gate with the two phase divisibilities gives both outputs. [Pinned Lean source](sources/2319/GaussianCoupled.lean)

At \(z=8+i\) the positive fixture has both coupled denominators 17 and 29, products 124752 and 27 coprime to 65, and outputs \(9961574+2556522i\), \(9961510+2556774i\). Independent fractions verify the exact square-level divisibilities and the two opposite-numerator divisions. Changing only \(s\) as specified preserves the coupling and \(2ad=4\) but gives phase residues \((2228,2846)\) modulo 8450, with trace \(705074241/65\). The negative fixture remains outside the integral outputs. This verifies an algebraic gate for supplied data, with no new D13 search or row. [Independent phase receipt](receipts/independent.txt)

## #2316 · Ray-edge arithmetic and remaining analytic inputs

I enumerated the insertion events independently in the determinant-24 fibers at 13, 17 and 37. For the original coordinates \(M=(x+u,y+w,w-y,x-u)\), an isotropic source line of slope \(r\) maps to slope \(r\) precisely when \(w=ru\), and to slope \(-r\) precisely when \(y=rx\). The four incidences give the two orientation counts for each insertion. The physical \(1/8\) factor combines two SL signs per projective matrix with \(r_2/4\) on each side. In a single coarse coset the incidence expression naturally gives the symmetrized insertion. Conjugation justifies the physical equality after summing the retained cosets. It need not preserve an arbitrary individual coset.

At the literal ray prime \(40982371201\) and \(K=1080\), a distinct determinant-\(p\) matrix \(W\) with stabilized slope 7 gives the same edge swap on all 60 HNF anchors, the left anchor and both physical phase points. The conjugate \(B=A R_\pi A^{-1}\) is integral and congruent to identity modulo \(K\) because the ray condition clears the denominator 24. The exact integral quotient \(Wg_\lambda^{-1}=\gamma B\) shows that the paired lifts exchange, while both degeneracy maps take each lift to the base point. The odd evaluation vanishes. The projective involution is consistent with \(W^2/p\in\Lambda'\). [Pinned ray argument](sources/2316/README.md) · [Independent ray receipt](receipts/independent.txt)

The degeneracy Gram identity gives the exact oldspace multiplier \(2(1-\theta)/[(p+1)(1+\theta)]\). The arithmetic tests and this scalar do not supply an upper bound on the even neighbor newspace. For fixed \(v\), the proposed error accounting treats both endpoints separately. The \(p^{-1-25/64}\) deviation in the multiplier is summable with a saving from \(p>(\log\log X)^8\). At smoothing width \(\delta=X^{-1/3}(\log\log X)^{-2}\), the strips of length \(O(X\delta)\) and the per-prime \(1/p\) factor give the stated summed error scale. The common base-window discrepancy still needs control at fixed critical length, and the even newspace pairing remains unpaid. No growing-\(v\) or critical \(H/\log X\) result follows. [Petridis–Risager, §5](https://arxiv.org/pdf/1408.5743) · [Nair–Tenenbaum, Theorem 1](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf)

## Reproduction and index status

The 19 Git source blobs and the two authenticated O1 archive excerpts are included. The portable checker verifies the seal and optionally reruns the published sources, independent arithmetic and clean Lean build.

~~~sh
python3 -I -B verify.py
python3 -I -B verify.py --full --lean /path/to/lean-4.28.0-linux/bin/lean
~~~

The earliest verified onset remains #2219 at \(s=68\) and 224.202340770387 ppm. The historical #367, #356, #693 and #765–774 scopes and separate #2060 asymptotic record remain in place. Literal C/T, the H91 tenth and the global zero rate remain open. GitHub was read only.
