# Signed finite boxes for recursive odd-depth reentry in H91

Keep the original literal Pell orbit and the three named inert primes of [#3146](https://github.com/Samsen879/a303656/pull/3146), including the retained H91 identities and gates. On a forced depth-four chart, write C_(p,d) for the unique class with valuation at least d. The indicator of odd valuation at least five is the signed sum
C_(p,5) − C_(p,6) + C_(p,7) − C_(p,8) + … .
This telescopes pointwise and includes reentry at higher odd depths. If a class does not meet the actual finite interval, its descendants vanish there. If it contains just one physical point, direct literal valuation determines the remaining contribution. Exact modular Pell evaluation terminates at the first nonzero digit; for the present integral quartic the value is strictly positive.

For two rows, multiply their respective signed columns. Intersect each pair of classes using noncoprime CRT, then count its literal integer representatives by floor differences. A genuine nonnegative prefix count follows from the indicator identity, so binary search finds each rank without scanning every coordinate. The exact window is closed and signed, with original t=C+Kz nonnegative in it. The chart retains the fixed 5039² read and original anchor congruence.

In the native window [-374054205127,245603549], the only nonzero box counts are 1525 at (5,5), −2 at (5,6), −1 at (6,5), and +1 at (5,7), for exactly 1,523 matches. The left endpoint has (1,5,6); the next depth-five parent is (1,6,5) and is also vetoed by the conjunction. The first two actual hits are at −373562998029 and −373317394480. At z=0 the literal triple (1,5,7) restores one match at rank 1522. Native terminating depth seven at 161263 and depth eight at 1523 are both empty in the specified window.

The second replay independently evaluates each of the 1,525 necessary intersection points by direct valuation. That is a control on the signed box count; the main method never scans the full interval or depends on this census. The result does not supply a global H91 positive witness.

```sh
set -o pipefail
sha256sum -c SHA256SUMS.txt
python3 -I -B h91_recursive_odd_boxes.py | cmp ROOT_REPLAY.txt -
python3 -I -B direct_parent_control.py | cmp DIRECT_REPLAY.txt -
```
