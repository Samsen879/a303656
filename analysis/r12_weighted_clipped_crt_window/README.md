# Weighted clipped CRT windows at one literal target

For n=63731127280392992509737 from [#361](https://github.com/Samsen879/a303656/pull/361), the same selected late phase and domain D=(5,7,8) has a genuine lower-height witness:
n=107169503234^2+228573456143^2+3^15+5^18.
It uses x=7, y=1, instead of x=8. Since y=1 is forced by total height and every allowed x<7 in the wider phase x!=4 mod 9 has an exact inert prime valuation one, this is the least true-norm x in that wider phase. Its first finite-panel survivor is already x=1, with odd omitted inert prime valuation v_45701923=1. Thus even the best panel survivor need not be a norm.

## Tool

At fixed y the CRT-compatible intersection of a guard residue s mod M and a reader residue r mod a is a single class z mod lcm(M,a). The number in [L,U] is floor((U-z)/lcm)-floor((L-1-z)/lcm). Sum this exact clipped profile, or delete literal guard progressions when the window is short. Lift parity before applying the actual mod 25 and mod 841 readers, and require strictly positive remainders.

For any disjoint cell of surviving window points, take the product V of its positive remainders. A reader modulus p^e can hit at most floor(v_p(V)/e) points, and its hits must be one complete x residue class mod ord_(p^e)(9), or none. Therefore its bad weight is at most the heaviest complete class whose occupancy fits that budget. A gcd with the prime product discards all unexposed readers at once. Subtract these charges by a union bound; this tolerates correlated targets and uses the actual modulus, not just its prime. With geometric weights 2^(U-x), exceeding all possible weight after x0 certifies some survivor at or before x0.

For the literal positive window 0<=x<=23, the tight D bound is 99,008, larger than 65,535 after x=7. In the wider window the bound is 4,301,520, larger than 4,194,303 after x=1. The split prime 53 has product valuation one at x=16, so 53^2 has zero charge. The actual x=7,17 control each has v_5=1, and their product is divisible by 25, but the budget of one hit cannot pay a complete class of size two modulo 10. The x=23 candidate is blocked by mod 25; its opposite-parity representative preserving the odd sign coordinates is x=1038 and has negative remainder, so sign folding cannot be used to save it. The negative fixture from #361 still has zero certified mass in its activated window. These are fixed-target height controls, not a uniform height theorem.

Assemble [#361](https://github.com/Samsen879/a303656/pull/361) and its frozen dependencies, add window77.py and run `python3 window77.py`.
