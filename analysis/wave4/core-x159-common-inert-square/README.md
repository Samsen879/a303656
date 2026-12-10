# CORE-X159 — Common inert squares on physical rectangles

A303656 remains unresolved. This note gives a sharp height bound for a specified two-direction selector and a separate obstruction for the square-extraction route to a power-saving cutoff on any fixed progression. It uses the signed-score scaling in X157 (merged PR #3971).

## A sharp bound for the 3/7 rectangle selector

Write R(c,d) = n - 3^c - 5^d. The selector chooses three corners (c,d), (c+h,d), (c,d+j), with h,j positive, all having positive residuals divisible by Q = 3^k 7^l, where k,l are positive even integers. The upper bound holds with divisibility alone, and the lower bound realizes exact valuations k,l at all four corners.

Subtract horizontally and vertically. The horizontal difference gives c >= k and ord_(7^l)(3) | h. The vertical difference gives ord_Q(5) | j. The orders of 3 and 5 modulo 7 are 6, and both sixth powers differ from 1 by numbers of 7-adic valuation one. The order of 5 modulo 3 is 2 and v_3(5^2-1)=1. Lifting the orders gives

    U = ord_(7^l)(3) = 6*7^(l-1)
    T = ord_Q(5) = lcm(2*3^(k-1), 6*7^(l-1)) = 2Q/21.

In particular Q <= 21j/2, hence Q < (21/2) log_5 n. These constraints hold for every target, even if the exponents and valuations depend on n. They also hold if the fourth corner is absent from the selector.

For the reverse bound, fix the progression n = 37 mod 63 and set B = floor(log_5(n/4)). For sufficiently large B take 3^k and 7^l to be the largest powers of 9 and 49, respectively, each at most sqrt(B/4). Both exponents grow and B/1764 < Q <= B/4.

Since 5 generates the units modulo 3^k, solve 5^d0 = n mod 3^k with 0 <= d0 < 2*3^(k-1). Reduction modulo 9 gives 6 | d0. Thus 5^d0 = 1 mod 7. Since 3 generates the units modulo 7^l, solve 3^c = n - 5^d0 mod 7^l and take the least such c >= k+1. This gives c <= k+U. Both congruences for Q now hold. They persist when d is increased by tT.

Take t in [0,20]. For p=3,7 with e=k,l respectively, v_p(5^T-1)=e by lifting. Consequently

    R(c,d0+tT)/p^e = R(c,d0)/p^e - 5^d0 * ((5^T-1)/p^e) * t mod p.

The slope is a unit. Avoid one residue class modulo each prime and use CRT to choose t. Put d=d0+tT, h=7U and j=21T. The horizontal difference is divisible by 3^(k+1)7^(l+1) because c >= k+1 and 7U is the order of 3 modulo 7^(l+1). The vertical difference is divisible by the same modulus because 21T is the order of 5 modulo that modulus. Hence all four residuals have exact valuations k,l. For legality, d+j < 42T = 4Q <= B, and c+h <= k+8U <= 2Q <= B. In the last inequality use k <= Q and 8U <= Q for k>=2. At each corner both powers are at most n/4. All four residuals therefore lie in [n/2,n).

## What this scale permits

Write chi for the real character modulo four. For any positive integer R, its signed score is sum_(q|R) chi(q) = r_2(R)/4. Removal of an even power of an inert prime leaves the score unchanged, by the local alternating sum. Thus for the four selected cells we can compute their exact aggregate score from R/Q, including the folded midpoint term when the odd part is square. All four quotient residuals are of order n/log n. Their odd parts are at most their full values, so the folded divisor calculation has a uniform cutoff O(sqrt(n/log n)). This argument determines a cutoff, with the sign of the resulting scalar still to be determined. For any bulk selector restricted to this 3/7 rectangle, even the full quotients cannot be smaller than order n/log n. Additional compression by powers of 2 or by other inert squares is outside that particular height bound.

## A progression-wide obstruction for arbitrary square extraction

Fix any progression a mod M. For X <= n <= 2X the exact physical menu lies in the rectangle c <= floor(log_3(2X)), d <= floor(log_5(2X)). Suppose some positive residual is m^2 u with 1 <= u <= Y, for any positive integer m. For one offset the number of targets satisfying this is at most

    sum_(1<=u<=Y) floor(sqrt(2X/u)) <= 2 sqrt(2XY),

by comparison with the integral of x^(-1/2). For the entire exact menu the number is O((log X)^2 sqrt(XY)), also an upper bound within the progression. This counts even square factors that would not be valid for inert scaling, so the bound applies to any adaptive inert-square removal. It also applies to the odd part of the reduced residual: absorb its even power of 2 into m and leave a factor 1 or 2 in the reduced integer. In particular, for every A>4 the fraction of progression targets with any positive residual whose square-reduced odd part is at most X/(log X)^A tends to zero, at rate O_M((log X)^(2-A/2)). Zero residuals account for at most O((log X)^2) additional targets.

This rules out a progression-wide power-saving cutoff justified by bounding the odd reduced residual itself by the square of that cutoff. Tail identities, midpoint corrections, and estimates of the aggregate signed score are separate questions. Failure to compress is not evidence of an odd inert valuation.
