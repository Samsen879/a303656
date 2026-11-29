# Exclude rank 14 at the original N0

Fix the literal N0=3^540+5^270+7986363 and rank the ordinary phase shifts 3^(5+18u)+5^(200+9v) in increasing order. The replay checks that the 570 native shifts are distinct, comprise the full ordinary phase, and locate rows 7, 14 and 19 exactly.

At rank 14, R=N0−3^239−5^200 has divisor q=15723313745064646743067, with q=3 mod 4 and gcd(q,R/q)=1. An odd positive integer that is 3 mod 4 necessarily has an odd-valuation inert prime factor, and the coprimality carries that same odd valuation to R. **No primality assumption on q is needed.**

Every rank below 19 other than 7 or 14 has an exact valuation-one witness at 7 or 67. Rank 19 has a literal primitive sum of squares. Rank 7 remains unknown as a general norm; its valuations at 3 and 7 are both 2, so any representation must have both coordinates divisible by 21. The general phase minimum is therefore in {7,19}, and the primitive phase minimum is 19. No assertion about other phases or the unrestricted conjecture.

Run `python3 verify.py` without optimization. It does not factor the whole residual or substitute a modified N0.
