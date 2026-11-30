# A303656 audit · Wave 107

## #1484 · Verified seven-marker true-integer limsup

| Limsup of the actual exception fraction on \(X<n\le2X\) | Verified cap |
|---|---:|
| Overall | **224.448233498001 ppm** |
| Each fixed mod-216 slice | **227.140728090878 ppm** |

The worst slices are **35 and 143**. The exact numerators at denominator \(10^{18}\) are 224448233498001 and 227140728090878. This is a uniform deduction against the pinned #1464 ledger. The analytic transfer retains its fixed-residue scope and yields no effective finite threshold. [Pinned #1484](https://github.com/Samsen879/a303656/tree/07fae0785f49e42c7834d71d8e4ace1ab4853c81/analysis/a303656-zero-event-paid-seven-marker-capacity)

### Fibre proof and factor accounting

The immutable #166 move ledger gives the two original triangular blocks \((271,2971)\) on \(v\) with \(q=(3,2)\) and \((379,4159)\) on \(u\) with \(q=(3,2)\). Independent order reduction rebuilt the physical source periods and their least common multiples. The complete 1,805-step factor recurrence, including the four block costs, reproduced the integer at scale \(10^{40}\). The resulting \(K_5\) is exactly the frozen #367 constant after its five marker divisions. Only the old 271 factor \(73575/73441\) and the old 379 factor \(143829/143641\) are removed in the seven-marker proof. [Pinned #166 factor input](https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/sf35803_extension_certificate.json.gz) · [Pinned #238 factor and tail proof](https://github.com/Samsen879/a303656/tree/2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a/analysis/r12_joint_phase_228ppm)

| Stage | Original CRT read scope \((u,v)\) |
|---|---|
| Five markers paid | \((315,35)\) |
| After the 34651 and seven crossed 11-block rows | \((3465,385)\) |
| After 271 and 2971 | \((3465,1155)\) |
| After 379 and 4159 | \((10395,1155)\) |

The two extra coordinates at the advanced payment are the \(v\bmod3\) digit used by 271 and the lift from \(u\bmod9\) to \(u\bmod27\) used by 379. Their other read coordinates are already in the paid prefix. The paid six- and seven-marker scopes are \((315,105)\) and \((945,105)\). Each new CRT digit is uniform on its refinements before its own gate. The eight rows crossed by 271 ignore the \(v\bmod3\) digit. All nine rows crossed by 379, including 2971, ignore the \(u\) lift to 27. Neither advanced row reads the crossed private 11-digits. Conditioning on early target outcomes therefore leaves the original 11-fibres available with the same injective labels and the same lower bounds on available values. This uses independent CRT coordinates of the original exponent pair.

- **2971.** Its orders are \((495,165)\). Hold \((u\bmod10395,v\bmod385)\) fixed. The 271 gate removes at most one of the three \(v\) lifts, 379 is constant along them, and the 2971 labels are distinct. The atom cap \(1/2\) and the original \(q=2\) factor remain valid.
- **4159.** Its orders are \((2079,3)\). Hold \((u\bmod3465,v\bmod1155)\) fixed. The previously revealed rows other than 379 are constant along the three \(u\) lifts. The 379 gate removes at most one, and 4159 is injective on the lifts. Its \(q=2\) factor remains. At the end of the block the revealed row set and full CRT scope are exactly the old ones, so the remaining continuation is untouched.
- **Controls.** The 379 labels at \((u,v)=(0,0),(315,0),(630,0)\) in phase \((0,5)\) are \(94,41,144\). The 2971 negative control uses \(v=105j\). Both 2971 and 23 read eleven distinct values. Revealing 2971's value 155 first removes one private value from the subsequent 23 fibre, making the surviving 23 atom mass \(1/10\). The old \(1/11\) estimate would fail under that proposed reordering.

An ordinary \(q\)-value fibre gives \(w_t\le1/q\) for every posterior label. For an independent uniform target the normalized survival is \(p(1-w_t)/(p-1)\). The chord bound \(1/(1-w)\le1+qw/(q-1)\) on \(0\le w\le1/q\) gives \(1+(p-q)/(p^2(q-1))\) after averaging. This justifies retaining each crossed factor under the preserved fibre laws.

### Winner and fallback floor, correlated moment and exact subtraction

The instrumented #1464 replay rechecked all 330,480 valid fallback profiles and all 156 scored four-marker replacements against the upward-rounded \(K_5/m\) envelope, and recomputed the winner mass minimum for each of the 114 actual eligibility lists. All 216 slices use the frozen selector and admit at least \(1095\) of \(1575\) sites. This independently validates \(\rho=1095/1575\) for the actual scope of the uniform deduction. The old candidate scores satisfy the floor by the mean-one inverse lower bound, monotonicity of the common envelope and use of minima of complete scores. [Pinned #1464](https://github.com/Samsen879/a303656/tree/e77824bdbf86e2c0d1175545f5f57a15c7c1f218/analysis/a303656-zero-event-four-marker-156-full-projection) · [Pinned #367](https://github.com/Samsen879/a303656/blob/71d8af2349acfc9cd77a1e15d98aafa6a711441b/analysis/.r12_weighted_integration/replay.py)

For any surviving subset of prior mass at least \(\rho\), the label posterior obeys the normalized capacity bound \(w_t\le h_t/\rho\). The sum of its \(j\) largest coordinates is at most the smaller of 1 and the sum of the \(j\) largest capacities. The filled capacity vector realizes this bound for every \(j\), so it majorizes the posterior. Its largest coordinate gives the atom bound and its squared norm gives the collision bound. These yield the support lower bound \(\ell=U(1-\sum B_i)\) by the union bound.

For two independent draws of the **complete** posterior exponent pair, the seven collision indicators can be correlated. Integrating each independent uniform target gives the factor \(p_i(p_i-2+I_i)/(p_i-1)^2\). Expanding the product gives positive coefficients, and each subset collision probability is bounded by \(\min_{i\in I}e_i\). The independent calculation explicitly summed every nonempty subset for all 36 phases and matched the published sorted formula. The maximum upward correction is \(926977884/10^{12}\) at \((1,0)\), strictly below \(188/143641\). It gives the inverse input \(a_1=K_7(1+926977884/10^{12})<K_6\). The sharp correction \(V(1-\ell)/[\ell(1-\ell+V)]\) is increasing in \(V\) and decreasing in \(\ell\), so the directions of both bounds are valid. [Pinned #1174 envelope](https://github.com/Samsen879/a303656/tree/4cdf769f052c159a84baeed12cc673a5a8f04725/analysis/zero-event-conditional-marker-43)

The actual two-point envelope and the closed difference were compared independently over all **481** possible winner masses \(k/(1575d_0)\) with \(1095\le k\le1575\). Taking \(m\le1/d_0\) and \(r\le\beta d_0/(A\rho)\) in the positive denominator gives a uniform lower gap. For a gap \(x-y\), upward integer scores satisfy \(\lceil Qx\rceil-\lceil Qy\rceil\ge\lfloor Q(x-y)\rfloor\). The certified deductions at \(Q=10^{20}\) are **43552679229342** from \(K_5\), and **7528989729041** from \(K_6\) for comparison. The published seven-marker overlay uses only the former against #1464. Its uniform per-slice deduction is **140242370937272688546**. The independent ledger gives total **15611128965409093306832463** and maximum **73140745431849499443360**, followed by the documented exact ceilings.

## #1482 · Paid 271 and the native fixed progression

The independent replay reselected the actual winner of each of the three distinct physical seed addresses in every low slice and independently computed the six-row support and correlated moments. Applying its \(D=0\) complete score once at each address reproduced all 216 deductions, total deduction **24660368756839258**, old-to-new total **15641421292871175450719141**, and maximum **73280987689027847178456** at 35 and 143. The caps from this separate overlay are **224.883759935741 ppm** overall and **227.576254529890 ppm** per fixed slice. [Pinned #1482](https://github.com/Samsen879/a303656/tree/8d09e58f9e8f091f3a61c77affbb75620ca06fca/analysis/a303656-zero-event-paid-six-marker-271-transfer)

The paid 271 factor is removed once. For the stronger local certificate, seed 566731091 has residue 11 mod 216, winner \((0,5)\), and a fixed CRT progression \(n\equiv566731091\bmod695533608\). The signed correction from the same six-row variable was replayed in the pinned tool and independently inserted after downward rounding. This gives the progression-specific cap **23233606479743827/10^{20}**. The signed local correction is outside the uniform ledger of either global overlay. The fixed-progression and fixed-slice limits inherit the same #208/#212 transfer with unchanged continuation and tail inputs. [Pinned #208](https://github.com/Samsen879/a303656/tree/44bbb5b97bad5ff75649cb48895be9ed92d0f390) · [Pinned #212](https://github.com/Samsen879/a303656/tree/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60)

**Ledger boundary.** Both frozen overlay transcripts matched their pinned logs byte for byte. Both overlays start at the exact same published Wave 103 #1464 rows. The seven-marker deduction pays for 271 and 379 together. The three-address paid-271 deductions are only in their own ledger. No combined overlay is reported.

## Retained scope and replay

The original #367, #356, #693 and #765–774 evidence keeps its prior scope. The verified #1484 cap is the current global record in this bundle. Run `python3 -I -B check.py` to validate pinned sources, ledger arithmetic and receipts. Add `--full` to rerun the four archived jobs, including the complete instrumented #1464 contract. Everything stayed local.
