# The full 883 odd-prime panel can hide the existence of a norm at all

Fix the 570 distinct shifts 3^(5+18u)+5^(200+9v), 0≤u<30, 0≤v<19, and let N0=3^540+5^270+7986363. Both targets below lie strictly above the largest of these shifts and below the smallest next one, so they have the same entire ordinary domain in this phase. This is the original target and a separate exact constructed control, not two different readings of the same integer.

For each inert prime p≤883 let e_p be the largest exact valuation of N0−w on the 570 shifts, and put G=product p^max(1,e_p). Then take N1=N0+226G. The exact replay recalculates all 44,460 valuations and confirms that they agree. This exact check matters: divisibility by p^e alone would not generally preserve valuation e at the boundary.

N0 admits a genuine primitive norm at rank 19, with explicit square coordinates in the replay. N1 is 3 modulo 8. Every shift in the fixed phase is 0 modulo 4, so every N1−w is 3 modulo 4 and fails the two-square test. Thus its first phase-norm rank is infinite.

This example does not preserve the original N0 class 5 modulo 8, so it cannot be used against a panel that includes that binary condition. It also does not establish failure for the full Sun menu, or decide whether rank 7 or 14 is the actual general minimum at N0. Run `python3 verify.py` without optimization for the complete exact replay.
