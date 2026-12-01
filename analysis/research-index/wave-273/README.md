# Wave 273 · Independent A303656 audit for #787

| Result | Verified scope |
|---|---|
| #2300 | Lean 4.28.0 checks all-depth \(D=13\) rational-minus descent with the exact product, sign and unit guards. Both deliberately false denominator assertions were rejected. |
| #2299 | The common-ratio collision split pays 4,846,834 limiting primitive ticks within the previously unpaid Wave 272 branch. The sufficient bound still to prove is 125,842,296 ticks. |
| #2303 | The determinant-24 insertion identity and the switched far-tail bounds hold in the stated physical phases. The normalized bounds require the positive first moment. |

## #2300 · Exact rational-minus descent

The sources were independently fetched at these immutable heads and their Git blob IDs verified.

| Dependency | Commit | Files |
|---|---|---:|
| #2254 | b903914f5120be4b8b58143d221d12e69020d4ed | 7 |
| #2260 | dd41e70b09bc88daff4786f93bf47e6ab58260e8 | 1 |
| #2265 | 7b67c78d4a3b08cf8b1a46478410799dce9fa880 | 1 |
| #2271 | df79d5ce84903e20077ee32fe9f92de9cb771e84 | 1 |
| #2286 | f39252136fd93e758dc3cbb6f15f77775a9f562c | 1 |

The build directory began empty. Its 15 published SHA-256 checks passed. The Std-only rebuild used Lean 4.28.0, commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b. The main theorem and literal swap report only \(\mathrm{propext}\), \(\mathrm{Classical.choice}\) and \(\mathrm{Quot.sound}\). Exactly the two expected false mutations produced kernel-checked decide errors. [Lean build transcript](receipts/2300-lean.txt)

The theorem takes arbitrary \(a,s\in\mathbb Q\) and \(A,S,d,t\in\mathbb Z\) with \(a>0,\ as=A,\ dt=S,\ A\) even, \(S\) odd and \(13\nmid S\). Its orientation is \(z=3-2i\), \(W=(s-13a+i(t-13d))/(2\bar z)\), \(P_-=2W(W+za+izd)\), and \(P_+=2(W+za)(W+izd)\). Simultaneous Gaussian integrality is equivalent to \(a,s\in\mathbb Z\) and \(W\in\mathbb Z[i]\). [Lean proof](sources/2300/Descent.lean) · [Original O6 algebra, §4](sources/2282/O6_D13_report.md)

1. \(N(P_-)=U^2-(A+S)^2\) forces integral \(U\) from integral \(P_-\), by passing to the reduced denominator of \(U\).
2. \((13a+s)^2=26U-169d^2-t^2+26A\) is integral, so \(13a+s\) is integral. The rational numbers \(13a,s\) are roots of the monic quadratic with that sum and integral product \(13A\). Their reduced denominators must divide the square of their coprime numerators and hence equal 1.
3. \(P_+-P_-=(24+10i)ad\). Five times the imaginary difference minus twice the real difference gives \(2ad\in\mathbb Z\). The guarded plus product gives \(13\nmid2d\), so this forces \(a\in\mathbb Z\). Positivity and \(as=A\) yield a genuine positive divisor.
4. The integral trace and product parities make \(a,s\) even and \(d,t\) odd. The real-coordinate identities of \(P_-\) give \(13\mid(s+5t)^2\), so \(s\equiv8t\pmod{13}\). This and the parity joins give integral \(W\) via the original mod-26 criterion. The reverse implication is immediate by multiplication in \(\mathbb Z[i]\).

Independent fractions give \(W=2-3i,\ P_-=16-28i,\ P_+=(256-344i)/13\) for the one-output control. In the unit-guard control they give \(P_-=444-608i\) and \(P_+=492-588i\) with nonintegral \(a=2/13\). For the literal anchor \(U\bmod2^{32}=3368738971\), we reconstructed \(S\bmod13=9\) and \(s\bmod13=3\). The literal swap preserves the trace and product and gives reduced denominator 13 in both coordinates of both outputs. The theorem has no bound on rational denominator depth. Its scope ends at the algebraic reduction to divisors, before any divisor search, height enumeration or sixth-row conclusion. [Independent controls](receipts/independent.txt) · [Literal swap theorem](sources/2300/LiteralDescent.lean)

## #2299 · Common-ratio collision and disjoint charges

Restrict to the \(17\)-free primitive conductors still unpaid after #2291. An omitted conductor with all its primes retained would be handled by the regular or irregular omitted-power gates. Choose one unretained prime \(p>Z\) per unpaid conductor and write \(d=p^\nu r\). Freeze the actual increment \((h,k)\) in the paired exponents, with \(a=3^h-1,\ b=5^k-1\). Conditional on the increment, the initial exponents are independent uniform points on their complete periods. Their \(p\)-coordinate and cofactor coordinate use those same exponents. [Pinned #2299](sources/2299/README.md) · [Wave 272 input](sources/2291/README.md)

A hit requires equal truncated valuations of \(a,b\) at each prime power. Cancel their common \(g=\gcd(r,a,b)\) on the cofactor and put \(r_*=r/g\). The cofactor specifies \(3^c5^{-e}=-(b/g)(a/g)^{-1}\bmod r_*\), with the trivial test for \(r_*=1\). The joint ratio is uniform on \(\Gamma_{pr_*}=\langle3,5\rangle\), so conditioning on an attained cofactor ratio leaves a coset of size \(D_p(r_*)\) at \(p\). A unit hit at \(p^\nu\) specifies one ratio at \(p\) and has probability at most \(1/D_p(r_*)\). On the full modulus, the corresponding exact probability is \(1/|\Gamma_{d/\gcd(d,a,b)}|\) for an attainable ratio and zero otherwise.

For the signed check, apply Ramanujan inversion on the primitive frequencies and orthogonality on both tag groups. Equality of the dyadic sum tag combines with the divisor-\(b\) residue to give modulus \(bm\) since \((b,m)=1\). Equality of the exponent tags restricts \(h\) by \(n\mid h\). The direct ratio-shift enumeration gives the four tagged collisions \(1/8,7/288,2/343,1/882\) and signed value \(6655/37241568\). Independent primary-group enumeration gives the native ratio kernels \(53228958846077073059\) and \(29780193989\), and constructs the mixed low-image collision with nontrivial matching powers at every prime. This is an actual collision before primitive subtraction.

Apply the existing \(A(d)/d\le\beta\rho(d)\) once on the complete unpaid family. Partition its positive collision majorant into disjoint shift classes.

- At \(p\), two vanishing increments can contribute at most \(\min\{1/(k_3(p)k_5(p)),\rho(r)\}\). A lone vanishing increment cannot contribute. The frozen selection implies \(k_3(p)>57500^2,\ k_5(p)>52200^2\). Dyadic packing in \(k_3(p)\), using the \(167/500\) log-LCM coefficient and exact geometric moments \(2,2,6\), pays **40,895** ticks including the full cofactor and all omitted exponents. [Cofactor estimate](sources/2138/ENERGY_COMPLETE_TAIL.md) · [Order packing](sources/2284/A303656_round4_report_zh.md)
- For unit increments with \(D_p(r_*)\ge p/2^{16}\), the cofactor-weighted probability is at most \(2^{16}\rho(r)/p\). The full cofactor sum is \(<41/25\). The prime sum is \(<1.0003/(Z\log Z)\) by BMOR and partial summation. In the theta error check we use \(2/Z\) to pay the full \((\log3)/Z\) contribution. For \(f(y)=1/[y(y-1)\log y]\) the error uses the endpoint-inclusive factor \(2Zf(Z)+\int_Z^\infty f\). The more conservative check preserves the **4,805,939**-tick upper charge. [Bennett–Martin–O’Bryant–Rechnitzer, Theorem 1.2](https://arxiv.org/pdf/1802.00085)

The combined charge is **4,846,834**, taken once from **130,689,130**, with **125,842,296** ticks left for attainable unit shifts with smaller ratio image. These are charges to the collision majorant on the earlier unpaid family. The finite-prefix charge remains once on the full primitive measure, with both physical endpoints, the adaptive weight and \(\lfloor2X\rfloor-\lfloor X\rfloor\) unchanged. The remainder estimate is open, so this leaves \(s=67\) unproved. [Independent ledger and collision replay](receipts/independent.txt)

## #2303 · Determinant-24 insertion and far tail

The exact first/second-power identity follows from \(j+1=2j-(j-1)\) at a split \(p>v\) of valuation \(j\ge2\), with the second strip absent at \(j=1\). Only one side can be divisible by \(p\), since the difference is 24. In split product coordinates the complete local determinant-24 fiber has \(p(p^2-1)\) norm-vector pairs. An oriented isotropic line contributes \(p(p-1)\) on one side and the zero vector contributes \(p-1\). Gaussian multiplication realizes both insertions and preserves the small-prime penalties. Therefore the exact local centers per side are \(1/(p+1)\) and \(1/[p(p+1)]\). These ratios persist on complete coprime CRT fibers. The physical intervals retain a discrepancy. [Pinned proof](sources/2303/README.md)

The prime-power bound uses the two forms \(a,p^ja\pm24\) for \(p^j\le X^{1/3}\), with product discriminant 576 and no fixed prime divisor. At \(x\asymp X/p^j\) and \(y\asymp H/p^j\), the shape and coefficient requirements are uniform for \(H\ge X^{2/3}\). Larger powers contribute \(o(H/\log v)\) even with the logarithmic factor, by the reciprocal prime-power sum and the elementary divisor bound. These facts give the log-weighted balance and its tapered identity. They leave the centered first-power sum for \(v<p\le X^{1/3}\) open.

The far switch for \(P\ge X^{2/3}\) keeps both physical endpoints and the congruence \(p\equiv(\alpha+\sigma)a^{-1}\bmod216\) with shifts \(\sigma=0,24\). No repeated \(p>P\) is possible for sufficiently large \(X\). For the analytic upper bound, apply Nair–Tenenbaum Theorem 3 to the prime-input form \(ap\pm24\) after enlarging the interval by positivity. Its constant is nonzero, \((a,6)=1\), \(a\ll X^{1/3}\) and both coefficient and length conditions hold. Its local sieve costs \(a/\varphi(a)\), which changes the cofactor Euler factors only at order \(p^{-2}\). With \(T=\lfloor(2X+24)/P\rfloor\) and \(u=\log(2T)/\log X\), this gives a normalized absolute bound \(O(u\sqrt{\log(2v)/\log(2\min(v,T))})\) and the tapered bound with \(u^2\). They use the explicit same-window lower bound \(S\gg H/\log v\). The earlier O4 theorem supplies that lower bound for \(F\ge F_0\) and its prescribed \(v=F^{3/232}\). Both physical switches and the independent local counts passed. The entropy bound and the \(H/\log X\) conclusion at exact critical length remain open. [Nair–Tenenbaum, Theorems 1 and 3](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf) · [Prior O4 first moment](sources/2276/positive_moment_lemma.md)

## Reproduction and index status

This bundle contains 32 pinned source files. To check the seal and rerun exact arithmetic plus the clean Lean build, run the following in this directory.

~~~sh
python3 -I -B verify.py
python3 -I -B verify.py --full --lean /path/to/lean-4.28.0-linux/bin/lean
~~~

The earliest verified onset remains #2219, \(s=68\), at 224.202340770387 ppm. The historical scopes #367, #356, #693 and #765–774 and the separate #2060 asymptotic record are preserved. Literal C/T, the H91 tenth and the global zero rate remain open. GitHub was read only.
