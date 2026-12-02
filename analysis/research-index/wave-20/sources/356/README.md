# Complete fixed-68 common-parent CRT certificate

The fixed set S67 plus row 223 from [#354](https://github.com/Samsen879/a303656/pull/354) now passes all 4,788 native phase/target corners. The same common parent certificate includes 348,499 of the 348,511 physical rows through five million. This restores one more row beyond [#331](https://github.com/Samsen879/a303656/pull/331), leaving 12 gaps {37,41,47,59,83,103,107,139,367,439,499,523}. For each of the 36 phases and every literal row-target assignment, one parent can simultaneously satisfy the retained panel and the joint 5/29 sign guard, with the inherited qualified finite wings. No exponent-height bound relative to prescribed n or true integer representation follows.

The last three states at phase (1,0), n=34,109,130 mod 133, have minimum positive margins 758629527, 186136245, 159624310 (units 10^-12). Legal domains avoid residue 4 mod 9. The first state uses the better of (0,3,7) and (0,1,3) after reading the guard; the second uses (2,5,7); the third uses (5,7,8). These are whole-state lower bounds, not just tests at the displayed earlier failing witnesses.

## Fibre-discount tool

The literal joint live mask of rows 11 and 151 on the 25 by 25 CRT block conditions a reader with periods (a,b) only through K=(gcd(a,25),gcd(b,25)). The reader fixes the shared CRT fibre, and compatible coordinates elsewhere in the block are uniform in that fibre. The maximum live fraction over fibres is therefore max_z h_z*(K_x*K_y)/625, where h_z counts the live mask in the fibre. It safely discounts a charge that previously omitted the block, after preserving its other unread-coordinate discounts. Conditioning on x mod 9 is disjoint from the 5-power coordinates. The positive survivor term still charges all four rows 11,151,251,2251. Correlated pair 31/271 is charged by its actual joint masks and shared stripe range rather than a product of separate probabilities.

The joint 5/29 sign event reads one x mod 5 stripe. At actual 11/151 targets 10 and 0, the total live fraction is 21/25 but the largest conditional stripe fraction is 24/25. The exact sign targets 3 mod 25 and 4 mod 29^2 achieve the largest stripe and all 87 corresponding opposing-orientation hits. Thus one cannot substitute the smaller whole-block density for the typed sign discount. Row 71 has an unchanged joined cap 4/175 at that same literal state, providing a distinct numerical non-independence control.

The generic fibre rule closes targets 34 and 109. It leaves six row-163 states for target 130, all at literal anchor (10,0). There, exact common-rectangle counts reduce joined caps for rows 131 and 491 to 152/21125 and 587/300125; the verifier replaces their rounded ledger entries conservatively without subtracting any other charge. All six then pass. The replay groups every one of the 11*151 anchor target pairs only when its charge data agree, giving 313 profiles, each with all 163 third targets, for 51,019 states per branch.

## Replay

Assemble the frozen source stack in #354 (run its cert74.py to reconstruct all 4,785 earlier cases). Add lift75.py and verify75.py, and run `python3 verify75.py`. The inherited histogram code requires a C++17 compiler. The independent replay log includes the three exact ordinary-reader rectangle controls, prior deficits, and all three whole-state minima.
