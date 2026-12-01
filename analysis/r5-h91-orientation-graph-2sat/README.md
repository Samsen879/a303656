The finite three-row problem is exactly **2-SAT** under a useful hypothesis: each row has two advertised orientations, and each physical prime has at most one row imposing a free valuation condition. On the original H91 ladder, I verified a three-row path whose unpinned truth table is \(\{+++ , ---\}\). Pinning the two ends to opposite signs makes the triple impossible even though every pair remains feasible.

### Exact graph rule

An orientation selects a hard residue \(j\equiv a_i^\pm\pmod{m_i}\). The modulus can include prescribed lift digits. Once the phase is selected, a remaining valuation condition at physical prime \(r_i\) depends only on the \(r_i\)-adic coordinate.

For each prime \(\ell\), select a reader with maximal \(\nu_\ell(m_i)\). Compare its chosen residue with each shallower reader at the shallower depth. If \(\ell\) has a valuation condition, also check whether the deepest prescribed prefix extends to an allowed valuation on the owner’s chosen orientation. At a simple Hensel zero, the first differing digit fixes the valuation; a matching prefix leaves the deeper digits free. A valuation already locked below the step depth is tested directly.

Every comparison forbids a set of sign pairs, so it gives 2-CNF clauses. A satisfying assignment leaves one consistent deepest prefix at each prime. Extend each prefix through any required valuation digits and apply CRT to obtain an infinite integer progression. Each row uses **one sign across all its primary coordinates**, including unequal composite overlaps.

When an edge is invariant under simultaneous sign reversal, its only nontrivial possibilities are equality or inequality. These are XOR edges. Propagation fails on an odd-XOR cycle or when two pins disagree after transport along a path. As a separate arithmetic cycle control, take moduli \(9\cdot25,9\cdot49,25\cdot49\) and pairs \(\pm1,\pm1,\pm1126\). The three overlaps \(9,25,49\) force equality, equality, and inequality, respectively. Every pair is feasible; the cycle is impossible. This control uses CRT residues and makes no claim about a frozen H91 cycle.

### Three authentic rows on the frozen ladder

Keep \(t\equiv43494\pmod{811\cdot1621}\).

| Row | Constraint | Plus and minus residues before adjoining the ladder |
|---|---|---|
| A | Complete Pell read at \(5039^2\), or its inverse | \(3043,9014\bmod229\cdot5039\) |
| B | \(W\equiv2760\cdot10079\bmod10079^2\) | \(305383,33850938\bmod5039\cdot10079\) |
| C | \(v_{161263}(W)=2\) | \(3013,5656\bmod10079\), with private \(161263\)-adic lifts |

A is an authentic complete read whose own \(W\) is a unit. Its lifted \(5039\)-digit selects B’s base orientation. B’s leading \(10079\)-digit is then read by C’s base phase. Both edges force equality. The active overlap factors are \(5039\) and \(10079\); the full adjacent gcds also include the pinned, composite ladder modulus.

The unpinned panel passes on both signs. For example, \(+++\) is realized at \(t=176683916979441981423023745\) modulo \(397622200587208609104453811\). Pinning **A+ and C−** makes the triple impossible: A+B requires B+, B+C requires B−, and A+C is independently feasible. Changing only B’s leading digit to \(9473\) crosses the B–C edge, and the same pinned slice passes at \(t=181414477044092081903259303\) modulo the same period.


### Independent replay and precise boundary

`python3 -B verify.py` checks all three native branches, both repaired controls, exact full periods and the separate composite-cycle fixture. One finite witness of every reachable local valuation is needed to obtain an infinite progression; requiring an exact p-adic zero without a finite accepting cylinder is outside the rule. The prescribed pinned reads are ruled out, not the entire ladder. The attained slices have an actual odd valuation at 10079 and are not evidence for a tenth integer.
