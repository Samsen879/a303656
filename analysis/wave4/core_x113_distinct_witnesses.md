# CORE-X113. Distinct inert witnesses on a growing legal row

Let L >= 2 and let M be the least common multiple of 5^(18k)-1 for 1 <= k < L, with all factors 2 and 3 removed. Impose n = 91 mod 108 and n = 0 mod M. These conditions give one progression because gcd(M,108)=1. Take n >= max(324,4*5^(18(L-1))).

In the X110 interior take the L cells (4,18j), 0 <= j < L. Each residual R_j = n-81-5^(18j) is at least n/2. Since 5^18 = 1 mod 27 and n = 10 mod 27, v_3(R_j)=2 exactly. Also R_j = 1 mod 4. A positive integer congruent to 1 mod 4 has an even number of primes congruent to 3 mod 4 with odd valuation. Thus every blocked R_j requires at least two distinct odd-valuation inert primes other than 3.

If one inert p other than 3 divides both R_i and R_j, i<j, subtracting gives p | 5^(18(j-i))-1 because p differs from 5. Hence p | M, so p | n. But p | 81+5^(18j) would then give (5^(9j)/9)^2 = -1 mod p, impossible. The witness sets on this row are therefore pairwise disjoint. Any full interior certificate on the stated progression must use at least 2L distinct inert primes. The argument applies to all odd valuations, without a bound on their size.

For explicit height control choose the least positive representative of the progression at or above the stated threshold. It lies less than 108M above that threshold. Since M <= product over k of 5^(18k)-1, its logarithm is at most 9L(L-1) log 5. The selected targets are unbounded and satisfy log n = O(L^2), giving a conditional Omega(sqrt(log n)) distinct-prime bound on this family. The progression statement itself holds for every target above threshold, with bound 2L at fixed L.

Independent arithmetic check: for L=2 through 20 construct the CRT targets directly, verify the height and residues of each selected cell, and compute all pairwise residual gcds. After removing factors 3 and 5, the integer gcd g is odd and coprime to 9. For g>1 the check verifies that (5^(9j)*9^(-1))^2+1 vanishes modulo g. This certifies the pairwise conclusion on those test rows without factoring residuals.

This is a necessary bound for full interior closure on the stated targets. The argument does not classify targets that lack a certificate from a selected palette, and it does not resolve A303656.
