# CORE-X62 — Simultaneous prime quotients in an actual mixed lift

Use the physical interval and one fixed allowed CRT assignment from [#3883](https://github.com/Samsen879/a303656/pull/3883). Write X for the upper endpoint, H = log X, M for the modulus and K for the number of lifts. Thus M = H^O(1) and K = X^(beta+o(1)). Use distinct shifts s_i = 3^c_i + 5^d_i from the interior survivor grid, so the residuals are positive throughout the interval. The duplication argument of [#3891](https://github.com/Samsen879/a303656/pull/3891) leaves H^(2-o(1)) globally unique shifts. There is no zero residual in the mixed lift since n is odd and all shifts are even.

Fix 0 < theta < 1 and an integer k >= 1, independent of X. Put B = exp(H^theta). Uniformly over every allowed assignment and every choice of k distinct interior shifts, the fraction of lifts at which **each** of the k residuals has a prime divisor p > X/B is

    O(H^(-k(1-theta)) (log H)^O_k(1)).

Every such divisor has valuation exactly one, since (X/B)^2 > X for large X. In particular the estimate applies to inert witnesses. This gives an upper bound O_A(H^-A) for every fixed A on the fraction on which the entire survivor grid admits witnesses in this prime range.

## The simultaneous quotient constraint

At a qualifying lift put a_i = (n-s_i)/p_i, so 1 <= a_i <= B. Fix the cofactor tuple. The conditions n = s_i mod a_i, together with the original lift congruence, are either incompatible or give one residue class modulo L = lcm(M,a_1,...,a_k). Compatibility forces gcd(a_i,a_j) | s_i-s_j. On the remaining class n = n_0+Lt, all the quantities

    F_i(t) = (n_0-s_i)/a_i + (L/a_i)t

must be prime. Their cross determinants are L(s_j-s_i)/(a_i a_j), up to the choice of sign. In particular, outside the primes dividing Q = L product_{i<j}|s_i-s_j|, their roots modulo a prime are distinct. This couples the quotients through the actual target variable even if the witness primes are different. The number of integer t in the physical interval is at most K M/L + 2.

## Uniform sieve bound for a cofactor tuple

For a fixed tuple sieve by primes 2k < p <= z with p not dividing Q, where z = X^(beta/20). The roots above give k forbidden classes per prime, independent of primality or splitting assumptions on the desired witnesses. A qualifying t avoids these classes because p_i > X/B > z. For squarefree d composed of sieve primes the count in the forbidden classes modulo d is N g(d)+O(k^omega(d)), where N is the number of t and g(d) = product_{p|d}(k/p).

For detail, the Selberg upper-bound square with weights supported on d <= z and lambda_1 = 1 gives an upper bound N/G(z)+O(z^6), with G(z) = sum_{d<=z} product_{p|d} g(p)/(1-g(p)) over squarefree products of sieve primes. Indeed the minimizing Selberg weights satisfy |lambda_d| <= product_{p|d}(1-g(p))^-1 <= d (from the formula with the coprime partial sum divided by G(z)). Thus the error in the square is bounded by sum_{d,e<=z} de k^omega(lcm(d,e)) <= z^6.

To lower-bound G(z), expand the full Euler product restricting its primes further to p <= w = z^epsilon, for a sufficiently small fixed epsilon depending on k. Normalize the terms by that product. The resulting distribution of squarefree d selects each prime independently with probability g(p). Its expected log d is at most k sum_{p<=w} (log p)/p = O(k log w) by Chebyshev. At least half of the mass therefore has d <= z. The product over all primes 2k < p <= w of (1-k/p)^-1 is of order (log w)^k by the Mertens product estimate. Omitting primes dividing Q costs a factor at most (log H)^O_k(1). In fact log Q = O_k(H), so the reciprocal sum of its prime factors is at most log log H + O_k(1), by splitting at H^2 and counting the larger factors by log Q. This proves G(z) >= H^k/(log H)^O_k(1).

## Summing over compatible tuples

Put D_0 = product_{i<j}|s_i-s_j| and A = lcm(a_1,...,a_k). Since M/L = gcd(M,A)/A, the weight in the interval main term is K gcd(M,A)/A. One can keep this factor without paying M by first choosing the parts of the a_i supported on primes dividing M. For these primes compatibility with n mod M matters.

For the mixed assignment and survivor shifts, every prime dividing M is coprime to every residual. This holds for 3 and the screened inert primes by #3883 and for 2 by oddness. Hence gcd(M,A)=1 on every compatible tuple. For primes p not dividing D_0 at most one a_i is divisible by p, so the local sum for the weight 1/A is at most 1+k/(p-1). For p dividing D_0, bounding all exponent tuples with maximum e by (e+1)^k-e^k gives local factor 1+O_k(1/p), with constants also covering small primes. Dropping the individual cofactor cutoffs except for the prime bound p<=B gives an upper bound (log B)^k (log H)^O_k(1) for the sum of 1/A. Here the Mertens product estimate controls the unrestricted factors and log D_0 = O_k(H) controls the exceptional reciprocal sum as above.

The sieve main terms therefore sum to at most K H^(-k(1-theta)) (log H)^O_k(1). The additive terms are O(B^k(z^6+2)) = o(K H^-C) for every fixed C, since k is fixed and 6 beta/20 < beta. All estimates count actual lifts inside the original interval.

As a growing survivor statement, the first moment k=1 and Markov show that, except for an O(H^(-(1-theta)/2) (log H)^O(1)) fraction of lifts, at most an H^(-(1-theta)/2) fraction of the survivor shifts have any prime above X/B. Combined with #3891, almost every lift has H^(2-o(1)) globally unique survivors for which a witness above H^(3+delta), if used, must be private and must lie in (H^(3+delta), X/B]. The bound is for a window near the height. It leaves this intermediate range, the primes below the privacy threshold, and rare full covers unresolved.
