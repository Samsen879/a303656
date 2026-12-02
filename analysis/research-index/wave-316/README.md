# A303656 independent audit — Wave 316

Verified #2485 at **fca0f3d31af9a43bb4e709f089752aec8c670666** and #2486 at **a76615a1291b3ec2643b3cdf9d13b218b736dd11**. The strict bounds apply to the original positive integers without a representation \(a^2+b^2+3^u+5^v\), on \((X,2X]\) for every real \(X\ge 2^{L\cdot2^{50}}\), with \(N_X=\lfloor2X\rfloor-\lfloor X\rfloor\).

| \(L\) | Safe \(K_{42}<2/3\) (ppm) | With physical \(K_{42}<277/1000\) (ppm) |
|---:|---:|---:|
| 2 | 224.426685865578 | 224.416924055231 |
| 93 | 224.211827790019 | 224.210709441201 |
| 604, #2481 | 224.204412266320 | 224.204023823403 |
| 1500, #2478 | 224.202812592282 | 224.202580241489 |
| 1700, #2478 | 224.202692724034 | 224.202475985529 |

## Physical projection and posterior anchors

For \(L=2\) freeze \(Z=5\cdot2^{47}\), \(H_3=3600^2,H_5=2300^2\), full \(Q=\operatorname{lcm}(q_Z,L_3(H_3),L_5(H_5))\), and \(Q_I=216\prod_{p\mid Q,\ p\ge7,\ p\equiv3\bmod4}p\). The prime mass between \(Z\) and \(2^{50}\) exceeds what both reservoirs could retain by more than \(141{,}230{,}787{,}951{,}317\) in log units. This follows by subtracting the progression bounds at the two endpoints and comparing with the complete reservoir log bound \(K\). The signed filtration closes at \(P'=2^{49}<Z\), where every inert prime required by the physical projection is present.

The complementary primitive-mode mass fraction is at most \(1-\prod_{p>P',\,p\mid Q_I}(1+1/p)^{-1}\le\sum_{p>P',\,p\mid Q_I}1/p\). Abel summation on \((P',Z]\) and \(K/(Z\log Z)\) above \(Z\) give a directed upper bound of \(6179/10^6<47/500\). The terminal projection and the two separately charged marked transients remain in both scalers. For the posterior, \(A_{50}\) still bounds the positive anchor sum above \(2^{50}\). If \(J(x)=\sum_{p>x,\,p\mid Q_I}w_p\) uses the actual nonnegative anchor weights, a group factor \(g\) valid on \((x,2^{50}]\) gives \(gJ(x)+(1-g)J(2^{50})\). This inequality permits gaps in the anchor support. The band-dependent group tests use the fully retained prefixes through \(2^{20}\) and \(2^{24}\), with the original collision and shared clocks for each anchor. The scalers therefore use \(2^{49}\) for the physical projection and \(2^{50}\) for the positive anchor cutoff.

For \(L=93\) the parameters are \(Z=2^{55},H_3=4850^2,H_5=2700^2\). The full physical projection through \(2^{50}\) is present and the anchor cutoff stays there. The directed terminal mass upper bound is \(47814/10^6\), and the envelope tags \((1727,783,729)\) satisfy \((1887,960,904)\). The corresponding tags for \(L=2\) are \((1546,756,714)\). The full-set prime slope uses the modulus-4 entries of BMOR or the weaker absolute modulus-4 error directly at either actual \(Z\), together with the finite adjustments for ordinary and reduced supports. The proper class sets use the \(5040\) bound. [Primary progression estimates](https://arxiv.org/pdf/1802.00085#page=5) · [Actual anchor group](sources/antecedents/posterior-group-wave295.md)

## Complete tails and literal window transfer

Both analytic tail ledgers preserve the original unretained-prime event and all mixed cofactor powers. The linked and large order cases are disjoint before adding their positive envelopes. The directed log-log layer correction bounds the adjoined product of the 11,472 marked primes, with 213,993 bits. Proper progression subsets use the same residues at both endpoints. The same-layer quantile controls preserve the actual order constraints, and positive integration extends each remaining kernel beyond the finite cutoff. In the fifth kernel Abel summation retains the lower endpoint to give \((2u-\ell)/Z\). The cofactor factor is less than \(1/2\), giving \(19/(4Z)\). The lifted retained-power charge is carried separately. [Pinned \(L=2\) proof](sources/2485/README.md) · [Pinned \(L=93\) proof](sources/2486/README.md) · [Full low-prime powers](sources/antecedents/LOW_PRIME_DEEP_TAIL.md)

| \(L\) | Atanh / power tail ceilings, \(10^{-24}\) | Tail charged, \(10^{-24}\) | Exact low signed ticks, safe / physical | Once-rounded window ticks, safe / physical |
|---:|---:|---:|---:|---:|
| 2 | 639833137094 / 638419522328 | 639833137095 | 10755578423 / 6933277541 | 225100859168 / 215339048821 |
| 93 | 31405524961 / 31326436893 | 31405524962 | 985105320 / 635014928 | 10242783609 / 9124434791 |

The raw bridge keeps complete primary parts. Recomputing every primary part on the 1,917-prime low panel gives marked depths \((21,12)\) and \((23,13)\). For an odd prime and a unit base \(b\), the first omitted clock is \(\operatorname{ord}_p b\cdot p^{\max(0,e+1-v_p(b^{\operatorname{ord}_p b}-1))}\). A nonunit base contributes no power. The check includes the extra lift of 3 at 11 and verifies the separate 2-adic orders. The full modulus is specified by its lcm and bounded analytically. Both rows use the full lattice inequality plus \(230\log2\), with directed strict slack greater than \(6{,}211{,}630{,}109{,}666\) and \(13{,}586{,}337{,}792{,}767\). The \(L=2\) coefficient-7 repeated-label bound holds at \(c\ge2^{50}\). The weighted AP margins, low-prime deep-power range, and true axis lengths and transients were checked at both onsets. The raw terms decrease on the real half-line and the admissible signed envelopes freeze at the onset. [Weighted physical bridge](sources/antecedents/WEIGHTED_RAW_BRIDGE_CANDIDATE.md)

The literal multiset selected at \(X\) is used at both \(X-\sigma,2X-\sigma\). Each floor difference is exactly \(N_X\), including repeated \(\sigma\). A fractional-window control retains both copies of \(28=3+25=27+1\) and gives \(X/N_X=401/400\) at \(X=401/4\). The endpoint reserves cover the normalization uniformly. Each scaler ceilings the sum once before adding the frozen head and the two reserve ticks.

The \(L=1\) obstruction concerns \(Z\ge3^{31}\), \(q_Z\mid Q\) and \(Q<\sqrt X\). The \(L=92\) obstruction concerns the separate \(Z\ge 2^{55}\) architecture with the same lattice requirement. The original pointwise conjecture remains open.

## Replay and index

Run **python3 -IB verify_bundle.py --full** here. It checks the byte-pinned dependencies, two meshes and two directed scalers per row, the independent physical checks, both producer low scans and an independent segmented \(2^{28}\) scan. The latter recomputes the orders of 9 and \(5^{18}\) on all 7,313,707 primes and reproduces stream SHA-256 **d960a6be4e98a2045404d7720aaf3d35e5422a216f9ca844839c0f1dd7692b6a**. Both full draft receipts match byte-for-byte. The archived official index checks all 13 historical priority claims and 56 typed edges. [Exact cap map](index/certificates.json) · [Best-onset table](index/best-onsets.md) · [Dependency map](index/followup-dependencies-316.json) · [Immutable inputs](indices/dependencies.json)
