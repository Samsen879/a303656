# A303656 Wave 338 independent theorem-index audit

The three frozen scopes replayed. [#2685](https://github.com/Samsen879/a303656/tree/6d340eb41fcb9b970efa89df73203bbc35acbc58) closes the original signed fixed-U low-qp2 ledger. [#2694](https://github.com/Samsen879/a303656/tree/a74a038a02ad03d3c5680544ce689cd680c47123) improves both strict caps at the same real-window onset. [#2692](https://github.com/Samsen879/a303656/tree/ace07147cf8b5ac45e723258b5c1a48510b466ef) checks the finite native 727 row in Lean. These are separate results. The frozen main and historical priority chains #367, #356, #693 and #765–774 are retained. [Pinned sources](indices/blobs.json) · [Dependency graph](index/followup-dependencies-338.json)

The publication baseline is Wave 337 CAS head `f505819d208c35133f47b5d5f2896afbdce1c54e`, tree `27266527a181fcbf8b706a292e91ac27308fb62e`, with 723 byte-read paths reported by the maintainer. The audit fetched the published README at that commit. The previous local seal is `a205d1ef232c43bc6440be5a5168d922d97eae61`. Main stays frozen at `21ca85cc4eb2058ea165ceedabeb60425532a54d`.

## #2685 · Closure of the original fixed-U low-qp2 ledger

Both GMP product paths ran on all **48 windows** across the six literal \((j,\mathrm{side})=(1,2,3)\times(1,17)\) phases of the final pair \((17,31)\). They matched full residues, screened and final counts, the index checksum and any hit list. Independently regenerated exact JSON is byte-identical to the pinned receipt with SHA-256 `1479e613caa58fcd800f8269276aef754c143d3f8cdaafff19489cbc28a47e07`. All 48 residue gcds and the combined gcd are one. The combined residue digest is `b2aed4744de6e8e567acc3a33ba738ce504619c76645b8f046f5acbd9ad58d2c`. The three parent ZIPs byte-match the released #2661 archives. [Full replay](receipts/2685-d13.txt) · [Original proof](sources/2685/PROOF.md)

The worker preserves each immutable origin \(a\) in GMP, checks that \(b(n-1)\) fits a 64-bit unsigned word, and forms each 65-bit factor \(a+bx\) with GMP addition. Forward CRT enumerates the left classes first, applies gates at the integer address, and uses an exact balanced product tree per chunk. Reverse CRT starts with the right classes, converts gates to index classes, and reduces after each factor. These two paths compare implementations of the same coefficient selection, with separate checks here of their literal inputs. The direct nonunit control at \(2^{64}+5\) retains its actual terminal atom and reports three gcd hits. The original seven-row witnesses and qp3 signed nonsquare control replayed.

The independent checker reconstructed the literal 11/41/47/61 and 23/31/37 gates from the integer fixtures. It counted every window's prefilter visits by fractional CRT cycle remainders, checked the full 17- and 19-adic unit conditions, checked the 65-bit phase ranges and both integer endpoint bounds, and multiplied the 48 receipt residues by phase and in total. The native replay additionally checks the exact rational quotient endpoint inequalities. The total **1,319,760,274** prefilter visits and **4,067,910** product factors count the modular test. The **722,071,857,395** addresses removed come from the original all-depth ledger. [Independent controls](receipts/independent.txt)

The starting Wave 337 ledger of \(1,125,170,414,385\) has the following running totals. The five historical rows were checked against their pinned proofs and the archived all-depth ledger. Their large products were outside this wave's three replay scopes.

| Receipt | Pair | Original cut | Remaining |
|---|---|---:|---:|
| #2665 | \(769,35\) | 7,981,288,411 | 1,117,189,125,974 |
| #2669 | \(289,31\) | 42,474,815,142 | 1,074,714,310,832 |
| #2674 | \(769,30\) | 48,331,135,373 | 1,026,383,175,459 |
| #2677 | \(769,29\) | 111,738,037,746 | 914,645,137,713 |
| #2681 | \(193,30\) | 192,573,280,318 | 722,071,857,395 |
| #2685 | \(17,31\) | 722,071,857,395 | 0 |

Zero concerns the original positive-\(R\), negative-\(L\), high-\(t\), low-qp2 ledger at fixed \(U\). Other signed sectors and qp3 families have their own scopes. [Ledger replay](receipts/2685-ledger.txt)

## #2694 · Same-onset 79-million whole-window cap

| Strict cap for every real \(X\ge2^{79000000}\) | Percentage | Numerator at \(10^{-18}\) |
|---|---:|---:|
| Safe \(K_{42}<2/3\) | 57.7943593787326107% | 577943593787326107 |
| Separate physical \(K_{42}<277/1000\) | 57.7833367327244328% | 577833367327244328 |

Both scalers match the pinned receipt byte for byte. They keep the full Gaussian \(Q,Q_I\), the complete tail `375913635795596043` at \(10^{-24}\), label multiplicities, shifted endpoints \(X-\sigma,2X-\sigma\), and true \(\lfloor2X\rfloor-\lfloor X\rfloor\) normalization. #2694 improves #2690 at exactly the same onset. The tighter later #2664 and #2658 rows remain available. [Exact receipt](receipts/2694.txt) · [Frontier](index/best-onsets.md)

**Audit of joint cap.** When both cyclic prefixes are on their first cycle, positive domination \(V\ge st\,U\) combines with Young's inequality. For \(2st\le1\), with \(m=\min(s,rt)\) and \(r=\ell_1/\ell_2\), the scaled squared discrepancy is at most \(1+m-2st\le1+m-2m^2/r\le1+r/8\). For \(2st\ge1\) the nonpositive term can be dropped, leaving the full-cycle squared norm at most \(1/\ell_1\). For a completed cycle the exact within-axis ceiling is \(7/(40\ell_i)\). The coefficient-one inequality combines that with the other axis. Convexity handles padding with the full laws. Substitution of the directed onset lengths and preperiods 16 and 11 gives \(C=1/(A_5-11)+7/[40(A_3-16)]\), also dominating the one-axis and reversed-axis cases. [Proof](sources/2694/PROOF.md)

**Audit of no overlap double pricing.** Put \(c_b=1/A_b\), \(R_b=c_b-E_b\ge0\) and \(\Delta=c_3+c_5-C>0\). The joint estimate and coefficient-one estimate give the single bound \(C-(R_3+R_5-\Delta)_+\). The two paid marginal credits obey \((R_3-\Delta)_+ + (R_5-\Delta)_+\le(R_3+R_5-\Delta)_+\). This follows by cases according to which marginal exceeds \(\Delta\). In the repriced ledger each increment loses exactly \(\min(\Delta,R_b)\); the joint baseline gains \(\Delta\) once per unit of retained mass. The rebate \((c_b-U_\tau-\Delta)_+\) is nonnegative and decreasing in the period ceiling, so Abel summation over each fixed running-maximum group justifies charging the certified increments, including the terminal term. This correction is on \(d>Z,\,8\nmid d\); the short-conductor refunds and the \(8\mid d\) allocations lie outside that correction. Weighted high mass is bounded below by the literal \(q_Z\) classes with \(v_2=0,2\). Weight \(4\) at \(v_2=2\) makes their combined reciprocal product twice the odd product before removing the two short-conductor sums.

The independent lower mass check gives floor `13498440271` at \(10^{-9}\). The baseline and repayment floors are `451479697471` and `150669196976` at \(10^{-18}\). Directed rounding of their **difference once** gives `300810500494`. The outward raw sum is `573514406411769030` and the signed mixed charge is `3868747583488028`. For the literal \(d=3^{16}\cdot67108837\mid q_Z\), independent order and length checks recover periods \(33554418,320979482214084\), preperiods \(16,0\), and lengths \(49345015,33683213\). Since \(R_3>\Delta/2>R_5\), splitting into two half-thresholds overclaims, with strict excess greater than `8345678551` ticks. [Rank antecedent](sources/2690/PROOF.md) · [Independent controls](receipts/independent.txt)

## #2692 · Cold Lean proof on the native 727 row

Official Lean Std 4.28.0 at commit `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b` built from an empty temporary directory. All 23 audited declarations use only subsets of the standard axioms `propext`, `Classical.choice` and `Quot.sound`. The finite truncation modules byte-match #2684. The literal row from #2671 is \(j=99,\ n=581+550341792k\), with \(d=31^{198}\). The modular kernel checks use the actual integer formulas, with \(25V\) a unit rescaling at 727. Separate modular exponentiation checked stride \((1,668\cdot727)\bmod727^2\), slope 50, lift digits \(21,169\), cap index \(122884\), native cap \(n=67628200768709\), and normalized quotient digits \(249,446,294\). The cap in the canonical block has exact valuation three. [Kernel replay](receipts/2692-lean.txt) · [Independent controls](receipts/independent.txt)

Each complete block of 528,529 stride indices has 527,802 valuation-one addresses, 726 valuation-two addresses, and one cap address of valuation at least three. The canonical block has exactly 527,803 odd-valuation addresses, with prefix counts 122,715 at endpoint 122884 and 122,716 at 122885. For any finite interval on this row, the theorem gives the valuation-one count with literal endpoint corrections and tolerance equal to the exact number of cap addresses. The cap valuation at other blocks, joint 223/727 counts and natural sequence density are outside this result. [Formal scope](sources/2692/README.md)

## Portable replay

Unzip the seal and run `python3 -IB verify_bundle.py` from the extracted directory. It checks all manifest hashes, the exact Git pins, receipts and graph. Add `--run` for the whole-window replays and independent arithmetic, `--lean /absolute/path/to/lean` for the native 727 kernel, and `--d13` for fresh LP64/GMP compilation and both complete 48-window product paths. GitHub was used read-only.
