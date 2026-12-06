# Immutable CRT join tool and an exact phase-local 67-row certificate

**The reusable gate certifies the fixed set \(S_{66}\cup\{191\}\) across all 19 branches of phase \((1,0)\).** For every assignment of native row targets in that phase, one common parent clears the inherited panel and these 67 rows, with the joint 5/29 condition retained. The minimum margin is **977,826,444** in units of \(10^{-12}\). The former \(E=(1,5,7,8)\) bottleneck moves from **−2,490,976,681** to **+2,499,800,284**, uniformly over the remaining guard targets.

The 67-row result is phase-local. At \((1,14)\), the native assignment \(n\equiv3\pmod{133}\) gives \(E=(0,2,3,6)\). The inherited ledger’s best margin over its domains is **−6,128,963,774** for this same set. That is a ledger obstruction. The global certificate remains 66, and the CRT certificate gives no exponent-height bound relative to a prescribed \(n\).

### When the gate is exact

Let two events be defined on rectangles with periods \((a_x,a_y)\) and \((b_x,b_y)\) in the **same** exponent coordinates. Their full shared projection is
\[
s=(\gcd(a_x,b_x),\gcd(a_y,b_y)).
\]
Two local residues have a common lift exactly when they agree on \(s\). Each compatible pair gives one residue in the componentwise LCM rectangle. Thus the exact count is \(\sum_{\sigma}A_\sigma B_\sigma\), where both histograms retain the entire shared residue \(\sigma\). The same formula applies to product weights, with any shared weight inserted once.

Multiple guards on the same rectangle must first be combined as literal masks. On different rectangles, one may form an exact union of supports or eliminate a part while retaining **every** coordinate it shares with the rest. A tree of such eliminations works when every shared digit occurs on a connected subtree. Pairwise existence of compatible choices does not suffice. The replay includes a three-rectangle cycle in which each pair joins and the full join is empty. A native example is sharper for this application. On the \(x\equiv1\pmod5\) stripe, rows 11 and 151 have 625 and 125 disjoint hits. Literal composition leaves **2,375** points. Multiplying their separate survival fractions gives **2,400**.

In the \((1,0)\) application, the \(125\times125\) guard grid and the \(405\times3\) mixed grid share exactly \(x\bmod5\). Rows 11 and 151 produce 297 distinct surviving profiles from all 1,661 target pairs. For each profile and each of 163 row-163 targets, the checker forms the union of rows 31 and 271 *after* the actual row-163 filter. It also raises the 3-block survival bound by replacing the worst row-163 count with that target’s actual count. Rows 251 and 2251 are covered uniformly by an upper bound on their additional loss. This is 48,411 cases per domain, with integer masks and rational ledger arithmetic throughout.

The mandatory regression uses the real \((1,6)\) late child \((\nu_{11},\nu_{151},\nu_{251},\nu_{2251})=(6,0,11,1399)\). Literal enumeration gives **2,560** blocked points. The checker rejects a child produced by substituting a margin for the frozen parent mask. The native positive control at \(n=23045409012775412\) gives pair-hit counts **258,750 → 250,375** after applying row 163, or **255,060 → 246,805** when all four 5-block targets are fixed.


Stage the pinned [#321](https://github.com/Samsen879/a303656/pull/321) dependencies. Add both scripts and run `python3 crt_gate.py` and `python3 native67.py --phase`. The root replay independently passed all 19 phase branches and the genuine other-phase blocker. Global best remains 66.
