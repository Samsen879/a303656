# A303656 independent audit — Wave 318

Both fractional-onset whole-window certificates and the separate H91 relative-order slice passed. Each strict density cap applies to every real \(X\ge2^{L\cdot2^{50}}\) and uses the original denominator \(N_X=\lfloor2X\rfloor-\lfloor X\rfloor\). The physical column uses the separate \(K_{42}<277/1000\) certificate. [Current Pareto table](index/best-onsets.md)

| \(L\) | Safe \(K_{42}<2/3\), ppm | Physical, ppm | Source |
|---:|---:|---:|---:|
| \(1/256\) | 286.711967409575 | 286.385807575439 | #2494 |
| \(11/1024\) | 246.986385225694 | 246.802315142148 | #2490 |
| \(1\) | 224.617400530436 | 224.602960745765 | #2487 |

## Exact readbacks and package correction

| Draft | Initially read Base64 head | Corrected UTF-8 head | Mathematical executable SHA-256 |
|---|---|---|---|
| #2490 | c12df200919262266391639e12c8a817a282f5de | 4ae6bbf26b0931ebb69f97dd40c19e7ef0f44cc1 | 931e48bef6733bb1856d6e0cdd0d1fe2a23bc72563884effff5fe6d1ed275577 |
| #2494 | dc4ccb86df2476b7aa8678b02ce56e85f38f8ebe | 27c3d02b2f092f92af3135e89b62e49ed4288865 | 86cd1e44b41d1d82ecc75e637308ea12f6b0813d38946a0b1541eae6b2b7a8d3 |
| #2492 | 78a96cb214ea2288d38c2da9855f1592b7cf2390 | ac90cf8812f6580a39dccd65deb4dd8aa9a80460 | c5a85e7f56a7526a804ea1f9322c9acf04003edd6a5f808a67a0d27a92f47d8b |

The corrected heads' 12 Git payloads equal the initial decoded bytes, including all proof texts, manifests, executable inputs and receipts. All subsequent replay claims therefore apply to both readbacks. Each numerical certificate was run once, independently of the packaging comparison. [Initial Git blobs](indices/blobs.json) · [Corrected Git blobs and actual SHA-256](indices/utf8-readback.json) · [Exact public analytic prerequisites](indices/analytic-pins.json)

## Extending the base Euler domain (#2490)

For \(Z\ge8\cdot10^9\), let \(\lambda=\log Z\). On each odd class modulo 4, write \(\theta(t;4,j)=t/2+E_j(t)\), with \(|E_j(t)|<t/(840\log t)\). In the partial summation for reciprocal primes the remainder relative to the limiting constant is
\[
  \frac{E_j(Z)}{Z\lambda}
  -\int_Z^\infty E_j(t)\frac{\log t+1}{t^2\log^2t}\,dt.
\]
Its absolute value is bounded by \(1/(840\lambda)+3/(1680\lambda^2)\). The extra Euler terms past the first prime reciprocal are positive, so their omission above \(Z\) improves the upper bound. Squaring the class Euler products costs at most \(e^{u}\le(1-u)^{-1}\), where \(u=1/(420\lambda)+1/(280\lambda^2)\). Both actual \(Z\) and the common domain's left endpoint satisfy these hypotheses. [BMOR primary theorem](https://arxiv.org/pdf/1802.00085#page=5) · [Pinned earlier split-product calculation](sources/antecedents/AP_MERTENS_REFINEMENT.md)

The class product and ratio limits follow from ordinary Mertens, \(L(1,\chi_4)=\pi/4\), and the positive square factors. In particular, \(C_1^2/\lambda\) has limiting coefficient \(e^\gamma(\pi/8)\prod_{p\equiv3(4)}(1-p^{-2})\); \(C_3^2/\lambda\) has coefficient \(e^\gamma(\pi/4)\prod_{p\equiv1(4)}(1-p^{-2})\), using the product over all odd primes. The low Gaussian weights at \(2^3,3^3\) are \(5/2,40/27\). Extracting their contribution gives \(W_0=(25/9)C_3\prod_{p\equiv3(4),p\le Z}(1-p^{-2})\). Keeping the first five inert square factors and first three split square factors certifies the three bounds \(301\lambda/500,\ 4\lambda/3,\ 38\lambda/5\); the physical scalers retain the weaker existing \(761\lambda/100\) for the third. [Inert divisor weights](sources/antecedents/INERT_SIGNED_PROJECTION.md) · [Independent directed checks](receipts/independent.txt)

At \(Z=3\cdot2^{40}\) the ordinary reservation of new support \(K/((Z-1)\lambda)\) stays below \(1/100\). The separate-size obstruction at \(L\le9/1024\) and the actual lattice obstruction at \(L\le7/1024\) both retain that inflation budget and the \(10^6\) order floor. Their numerical direction and separation were checked.

## Real added-prime support and integrated payment (#2494)

For a unit base \(a\), \(v_p(a^j-1)=\sum_\nu 1_{\operatorname{ord}_{p^\nu}(a)\mid j}\). Möbius inversion gives the exact cyclotomic valuation, also for \(p=2\). Summing over \(j\le H\) in the cyclotomic product includes each primary layer if and only if its order is at most \(H\); hence it is the true reservoir lcm including lift plateaus. For inert \(p\), all those orders divide \(p^{\nu-1}(p-1)\), which has 2-adic valuation one. The inert subinvoice may therefore keep only indices not divisible by 4. The logarithmic cyclotomic correction is bounded by \(\sum_{j\ge1}-\log(1-a^{-j})<1\) for \(a\ge3\). The independent linear sieve reproduces both totient sums and the two complete log budgets. At \(Z=37,H_3=H_5=35\), the overlapping split \(41\) and inert \(71\) have depths \((0,1,1,1)\) in \((q_Z,L_3,L_5,Q)\). The actual union counts each once. [Frozen weighted interface](sources/antecedents/ORDER_FILTERED_WEIGHTED_INTERFACE.md)

If \(\mathcal M(t)\) is added distinct prime log mass up to \(t\) in a single class, its upper envelope is bounded by \(2\epsilon Z+\min(K',(d+\epsilon)(t-Z))\) using the same prime class at both endpoints. Its integral against \(t^{-2}dt\) is \(2\epsilon+(d+\epsilon)\log(1+K'/((d+\epsilon)Z))\). Since \(p>Z\), the multiplier \(Z/((Z-1)\lambda)\) converts that to a bound on \(\sum1/(p-1)\). At \(Z=2^{39}\) this proves the directed ordinary, split and inert caps \(339,257,232\) over \(10^4\). The ordinary upper starting product already allows **all powers of all primes through \(Z\)**, so extra depth on those primes incurs no new Euler-support charge. The two split powers contribute the \(1/(1-2\omega)\) bound on the squared split product. The signed mass uses its own unsquared inert bound. The points retain full primary powers in the moduli themselves. [Exact point guard](receipts/2494-guards.txt)

Replacing just the split and inert caps by the common ordinary cap gives 287.799494599178 and 287.471932703574 ppm in both scalers at the same point. The exact smaller caps save 1.087527189603 and 1.086125128135 ppm. The \(L\le1/512\) excess of more than \(69{,}322{,}977{,}660\) is a lower bound on the required deduction in the specified separate lattice upper budget. The exact gcd formula for the union can change that budget. [Uniform comparator receipt](receipts/uniform-comparator.txt)

## Full real window, both points

Both calculations retain \(Q=\operatorname{lcm}(q_Z,L_3(H_3),L_5(H_5))\), \(H_3=H_5=10^6\), and \(Q_I=216\prod_{p\mid Q,\ p\ge7,\ p\equiv3(4)}p\). Independent lifted orders give \((v_5,v_{17})=(17,10)\) for \(11/1024\) and \((16,9)\) for \(1/256\). The physical terminal supports end at \(2^{41}<Z\) and \(2^{39}=Z\), while the positive posterior anchor breakpoint stays \(2^{50}\) on actual support. Both terminal estimates fit \(47/500\). The signed lower mark is the actual \(2^{28}\) order scan with 7,313,707 inert primes. Formula-specific Euler ceilings, true log domain, both axis floors, both marked transients, finite lower deep-tail allowance, coefficient-7 repeated-label estimate and enlarged AP reserve were checked at both fixed onsets. The full lattice log slacks exceed \(65{,}844{,}106{,}046\) and \(150{,}501{,}539{,}223\), respectively. [Frozen physical transfer](sources/wave-309/README.md) · [Independent guards](receipts/independent.txt)

The complete window weights use the literal multiset selected at \(X\). For every integer label \(\sigma\), both \(X-\sigma,2X-\sigma\) are kept, with floor difference exactly \(N_X\). Repeated labels and the separate diagonal remain accounted for. Analytic envelopes freeze at the indicated real onset, and their raw terms decrease at fixed moduli. Independently checked fractional examples preserve both copies of \(28\) and the exact \(X/N_X=401/400\) normalization at \(X=401/4\). Both directed window scalers round only their total before adding the frozen head and two reserves.

| \(L\) | Directed complete tails at \(10^{-24}\) | Charged | Direct signed ticks, safe / physical | Whole payment ticks, safe / physical |
|---:|---:|---:|---:|---:|
| \(11/1024\) | 51811090888618 / 51709875183364 | 51811090888619 | 260729295887 / 168074281863 | 22784800219284 / 22600730135738 |
| \(1/256\) | 169033779469587 / 168760823191335 | 169033779469588 | 480804795258 / 309942986080 | 62510382403165 / 62184222569029 |

The two enclosures retain the joint event, inherited positive linked/large split and complete mixed tail, including retained-prime omitted powers. The limiting \(Z\) restrictions from the older \(L=1\) theorem were removed only where the verified Euler and low-tail bounds supply replacement domains. The pointwise conjecture stays open. [Exact certificate map](index/certificates.json)

## Relative-direction eliminant \(J_h\) (#2492)

The two trace values of \(w=\alpha_1\alpha_2\) and \(w'=\alpha_1/\alpha_2\) have elementary symmetric sums \(49284,28164\), yielding \(G(Y)=Y^2-49284Y+28164\). For odd \(n\), the trace polynomial identity \(D_n(Y)-2=(Y-2)(1+\sum_{j=1}^{(n-1)/2}D_j(Y))^2\) and \(G(2)=-70400\) give the exact norm-square construction. Inclusion–exclusion on the positive product over numerical divisors \(m>1\) of \(2475h\) removes the norms with \(5\nmid m\) or \(11\nmid m\). Thus the quotient \(J_h\) is an integer carrying both exclusive labels and their full depth. The trace-root distance bound gives \(\log_2J_h<19440h\). [Pinned H91 proof](sources/2492/README.md)

At an admitted prime, both spectral exponents and \(2475h\) are prime to that prime by the signed guard. A relative direction whose reduction has order \(m\mid2475h\) maintains the same depth after passing from the spectral lcm to \(m\) and \(2475h\): the geometric factors have unit residues. The other cyclotomic factors at that order test are also units. The homogeneous \(\Phi_m/\Psi_m\) relation removes a unit power, so the depth reaches the trace factor, and integrality preserves it in the quadratic norm. Each direction contains the exclusive \(5^a\) and \(11\) factors because the opposite axis orders lack them. GMP reproduces \(J_1,J_{13}\) with 16,838 and 218,865 bits and unit gcd with each signed read. An independent implementation uses the Dickson norm-square identity and binary multiplication for the signed traces. Abstract CRT controls show that under all-top spectral orders a relative direction can hit the restricted stock while both can also miss. They give no actual native existence statement. The remaining all-top phases, full stock, \(G_9\) and \(H_B\) remain open. [GMP receipt](receipts/2492-gmp.txt) · [Independent controls](receipts/independent.txt)

Run **python3 -IB verify_bundle.py** for the sealed hashes and receipt comparisons. Its optional **--run** mode reproduces the scoped executable checks with Python and GMP. The independent audit ran the mathematical payloads once and verified the encoding correction by byte comparison. [Exact dependencies](index/followup-dependencies-318.json) · [Updated onset table](index/best-onsets.md)
