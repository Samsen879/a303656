# A precise 5-adic pruning rate for the bounded H91 scalar norm test

Use the exact positive orientation and original frozen E+St from [#3164](https://github.com/Samsen879/a303656/pull/3164) and the height bound in [#3168](https://github.com/Samsen879/a303656/pull/3168). For any fixed literal Z=Z_(E+St) and interval of N consecutive coordinates j with R=2+8j in scope, the number rejected by the 5-adic square condition differs from 23N/150 by at most 7+4 floor(K/2), where K is the least nonnegative integer with 5^(K+2)≥N. This is a count of R candidates, not of frozen Z, Gaussian norm witnesses, or integers satisfying the overall conjecture.

With A=50Z²+9, W=100Z⁴+36Z²+5, and F=11R²+4AR−16, the four classes R≠2 mod5 are nonzero square units since F=(R−2)² mod5. In the remaining class write U=(A+11R/2)/5. The exact identity 11F=100(U²−W) and W≡4 mod5 give immediate success at U=0 mod5 and immediate failure at U=±1 mod5. At U=±2 mod5, choose the matching Hensel root of W. The other factor is a square unit. Hence at positive depth a square occurs exactly at even e=v5(U−rho) with leading digit 1 or 4. Equality with the root is included in the 5-adic statement, but W lies strictly between consecutive squares (10Z²+1)² and (10Z²+2)² for positive integer Z. The transform in the progression is unit-linear after the first 5 digit, so the two sign branches together have four accepted R classes modulo 5^(e+2) at each positive even depth. Their total measure gives 127/150 acceptance and 23/150 rejection. Count the four regular and one immediate success class plus the finite accepted depth classes through K, whose integer counts each differ by less than one from measure times N. The two still ambiguous classes modulo 5^(K+2) contribute at most two to the discrepancy.

The source checks the original R=442 on t=0 and t=2: both have exact depth four, with leading digits 3 and 1 respectively, yielding opposite local verdicts. It retains the genuine nonfrozen norm at Z=12 and R=10 divisible by five, plus the original nine positive, 47 negative and e=73 controls. A separate brute-force audit compares 176 original-progression modular windows and both strict boundary-adjacent lengths. Local success is never counted as an actual frozen norm.

Replay:
```sh
sha256sum -c SHA256SUMS.txt
python3 -I -B h91_five_adic_R_pruning.py | cmp ROOT_REPLAY.txt -
python3 -I -B root_check.py | cmp ROOT_CHECK.txt -
```
