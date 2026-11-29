# Sharp 2573-point height for the exact native 746-row panel

For the 746 rows of [#226](https://github.com/Samsen879/a303656/pull/226), at every fixed phase, y>=1 and arbitrary forbidden targets, every 2573 consecutive nonnegative x has a survivor. This length is sharp: one actual fixed target covers all 2572 points of [40,2612) for phase (0,0), y=1, with positive remainders. The older 4620-point uniform survivor lower bound also increases from 336 to 593. At length 3750 there are at least 337, and a coarse check already guarantees at least one at 2582.

For example at window origin A and y=B>=1, n>3^(c+2(A+2572))+5^(d+18B) ensures the chosen x gives a positive remainder simultaneously passing these rows at the assigned targets n mod m_p. For A=0,B=1 the uniform upper threshold is 3^5145+5^35. This does not imply passage against every prime or actual two-square representation.

## Transferable coverage proof

Fix y. A row with true first-axis period a_p has at most one forbidden x class mod a_p; actual labels realize any such class. Begin with six periods 3,21,5,10,11,11. A redundant condition can be strengthened by moving a forbidden small class so that it kills extra points; this is harmless for a lower survivor bound. Via CRT in the three coprime coordinate blocks 21,10,11, normalize the classes modulo 21 and 10 to zero and the pair modulo 11 to 0,k with 1<=k<=5. The classes modulo 3 and 5 then range over 1..2 and 1..4. This leaves 40 canonical masks mod 2310, each with 819 allowed residues. The origin runs over 2310 positions for each mask. Moving an origin by a full 2310 translates all bins of each later period by the same shift, including when that later period does not divide 2310.

Group the remaining rows by exact period a. On a shared core-survivor set, k rows of period a can remove at most the sum of the k largest residue-bin counts, since their classes are disjoint or repeated. At periods at least the window width each row removes at most one. The coarse replay uses exact sliding histograms across origins and independent literal bin counts on selected starts.

At length 2573 the unconditioned group budget leaves only 1308 candidate states. On each, enumerate the two different mod-39 bins (allowing both distinct only strengthens a possible cover); subtract their actual union and recompute all other group budgets from the same remaining points. Only four states still permit a cover by this relaxation. Now enumerate the single mod-65 bin on the residual points of these surviving selections and recompute all remaining budgets. None can cover; no solver impossibility assertion is needed. Independently recomputed survivor-state counts are 1308,4,0.

For sharpness use the explicit forbidden classes in sharp.py. The core and the short-period groups leave exactly 718 points; one of the 718 single-point rows is assigned to each. Resolve each assigned x-class to the actual label modulo the native prime or prime-square modulus. Coprime moduli give one fixed CRT integer covering all points; all remainders are positive by choosing the representative above the maximal label. The checked 15436-bit target has shortest big-endian SHA-256 `cd97413b80f79942da63b42e1c30f76d8f15be5c58161bf62cef6725bf1236cb`.

## Replay

Save the validator from [frozen #226](https://github.com/Samsen879/a303656/blob/8762434e0cf0f7f7ae33ae20beb479b657cc266c/analysis/r11_short_window_native_height/verify.py) as base_226.py beside the new scripts; its standard-library regeneration reconstructs the exact table. Run `python3 coarse.py` and `python3 sharp.py` with assertions enabled. The true sorted row-table SHA-256, columns p,m,a,b, is `023b2feb438d7046ea7ffcc765dce12ae00e8bf651412251fb79bb2f1f7f604f`.
