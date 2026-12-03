# A303656 priority index delta — #331 to #356 shared-stripe deletion

This is a bounded independent replay of the 31/271 union at the actual phase (1,0), targets 34, 109, and 130 modulo 133, and one original legal x-mod-9 domain for each target. The shared x-mod-5 coordinate and literal deletion by row 163 are both material. This audits a different charge from #356's 5/29 opposing-sign example, its three exact ordinary readers, and the inherited #3431 wing-release check.

## Exact compatibility

The literal label at an inert row p is 3^(1+2x)+5^(18y) modulo p. A mixed-grid cell in the 405-by-3 grid and a guard cell in the h-by-h grid, h=25 or 125, have a common lift if and only if their x residues agree modulo 5. The y moduli are coprime. Each compatible pair lifts once in the common period rectangle. For each mixed cell there are h^2/5 guard cells in the original denominator, including the cells that fail a guard. The restriction x mod 9 in D is already fixed by the mixed cell. The checker also verifies the literal mod-7 and mod-19 constraints on each D.

Let G_s count live guard cells in stripe s, C_s count the 31/271 union in that stripe before deletion, and C'_s count the same union after deleting the *actual* 163 target. The exact mixed charge is
    sum_s G_s C'_s / (405 h^2/5).
For h=25 this is the #356 at() calculation: q5() returns 25G, and at() divides the dot product by 3125 times 405. For h=125 the checker also retains the literal targets of rows 251 and 2251. That four-row measurement is a control on the actual event and is not an extra debit or refund in the frozen proof.

Two mutations:
1. Erase x-mod-5 compatibility and average the guard and mixed masks independently. The resulting product is (sum G_s/h^2)(sum C'_s/405).
2. Keep the stripe join but multiply the pre-deletion charge by 1 minus the fraction of mixed cells that hit row 163. Each 163 deletion count is the same across stripes in every tested state, yet the deletion remains correlated with the 31/271 event *inside* a stripe.

## Independent arithmetic

The two-row guard vector is (120,95,95,95,120); the four-row vector is (2960,2345,2345,2345,2955). The checker computes the frozen inert row periods and the exact target residues. It assembles the quotient-grid counts and independently counts the corresponding uncompressed common rectangle using literal modular powers.

For 34, the two-row exact charge is 682/3375. Mutation 1 undercharges by 59/3375. Mutation 2 undercharges by 14/91125. For 109 and 130 the exact charge is 2003/10125; mutation 1 undercharges by 176/10125, and mutation 2 overcharges by 143/91125. The four-row versions preserve all signs. For 34 their respective undercharges are 4319/253125 and 349/2278125. At 130 the full-guard intersection has 246805 cells, matching #323's inherited native control. The other two states use their own distinct original representatives and domains.

These are exact finite mixed charges before the other frozen score terms and rounding. The replay does not infer a sign change of an entire score, cover every domain or target, rerun the 4,788 corners, prove an exponent height bound, or certify an integer norm. The prior fixed-wing release and #693 q=4 transfer remain inherited.

## Replay

    python3 -B verify.py | diff -u EXPECTED.txt -
    sha256sum -c SHA256SUMS.txt

Source provenance is in ANCHORS.json. For source authentication as well as arithmetic, place the exact pinned public files under their listed source_filename names in one local directory and run:

    python3 -B verify.py --source-dir /path/to/flat/source/files

This verifies eight Git blob hashes without executing the historical producer checkers, then reads the original phase, grid constants, targets, and legal menu directly from their pinned Python literals. A real SHA-1 mismatch is fatal; the native signatures and three common-rectangle audits are also independent of the historical score checker.
