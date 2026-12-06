# Exact shared-fiber refinement for a 66-row common parent

**66 rows are certified on one common parent across all 180 original branches.** The fixed set is the certified 65 plus row **167**. The corrected full replay checked 342 outer leaves, retained the joint 5/29 condition, and found a minimum margin of **757,557** in units of \(10^{-12}\). This supersedes the provisional margin of 3,776,245. A fallback loop had reused the frozen anchor-mask variable for a margin. The corrected loop keeps the mask immutable and checks containment for every child.

For every one of the 36 phases and every independently specified native row-target vector, the certificate supplies one common parent satisfying the inherited panel and all 66 selected rows. The inherited finite-wing restoration still applies because the selected rows’ periods divide the frozen parent moduli. The certificate concerns finite-panel CRT existence. Height relative to a prescribed \(n\) and a genuine two-square remainder remain open.

| Branch | Old margin for this set | Certified margin |
|---|---:|---:|
| Direct \((0,15)\), worst of all 133 native target pairs | −4,187,787,239 | 56,982,057,595 |
| \((1,6), E=(2,4,5,8)\), all targets in the branch | −3,057,621,949 | 11,240,114,077 |
| \((1,6), E=(1,5,8),\nu_{151}=0\) | −1,219,762,335 | **757,557** |
| \((1,6), E=(1,2,7,8),\nu_{151}=0\) | −380,984,781 | 349,748,499 |
| \((1,14), E=(1,2,4,7)\) | −3,383,384,604 | 13,335,116,037 |

The first two refinements work for **all 27** sets in the prior native scope. Their minimum margins across those sets are 44,917,595,998 and 2,084,470,857. The full certificate uses the single set specified above. Its three new \((1,0)\) fiber margins at \(E=(1,5,7,8)\) are 12,542,162,630 for the light row-11 class, 1,826,732,354 for the pooled heavy class, and 3,167,538,106 for the literal target \(\nu_{11}=10\). In that literal class the same ledger still excludes 67 rows by 2,490,976,681 units.

### Shared-fiber refinement

For \((0,15)\), the actual mod-7 and mod-19 targets determine which of 18 five-residue domains are legal. For \((1,6), E=(2,4,5,8)\), the weights \(3,2,3,3\) on those four residues give a positive margin uniformly over the branch.

The extra zero-target leaves use a reusable conditional count. Freeze \(\nu_{11},\nu_{151}=0,\nu_{251}\), and let \(g_i\) count the remaining points in the \(125\times125\) anchor grid with \(x\equiv i\pmod5\). For a fixed pair of targets on rows 31 and 271, let \(h_i\) count the union of their hits in stripe \(i\) on the weighted \(x\bmod45,y\bmod3\) grid. The two grids share exactly the stripe coordinate. CRT gives the joint hit charge
\[
\frac{\sum_i h_i g_i}{15|D|\cdot3125},
\]
where \(|D|\) counts weight copies. The ledger maximizes the dot product over the *actual* pair of targets. It keeps the 5/29 charge in its original place.

When a bound is insufficient, the checker freezes \(\nu_{2251}\), then \(\nu_{163}\) if needed. Row 163 shares \(y\bmod3\) and reads \(x\bmod81\). Each point in the pair grid has nine compatible \(x\bmod81\) lifts, so the checker removes its actual row-163 hits and multiplies the denominator by nine. In the 3-block it also replaces the maximum row-163 hit count with the count at that fixed target. Each bound applies to the same target vector and the same CRT box.

The corrected replay covers all \(11\cdot251=2,761\) initial states in each of the two zero-target leaves. The tight state has \((\nu_{11},\nu_{251},\nu_{2251})=(6,11,1399)\). Disabling the row-163 refinement leaves 48 states uncertified in \(E=(1,5,8)\), with worst margin −415,982,725. A separate integer control at \(n=15421407121388153\) gives the exact pair-cap numerators 699,066 before the row-163 filter and 681,162 after it.


The independent full root replay in `replay_log.txt` verifies 66 restored rows, hence 348,497 of the 348,511 panel rows. It leaves 14 gaps, largest 523. Recreate the frozen inputs and dependencies per [#302](https://github.com/Samsen879/a303656/pull/302) and [#307](https://github.com/Samsen879/a303656/pull/307), then add these three files and run `python3 joint66.py`. This does not give exponent height or a prescribed integer representation.
