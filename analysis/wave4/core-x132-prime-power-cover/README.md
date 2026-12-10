# CORE-X132 | A height bound for overlapping prime-power witnesses

A303656 remains unresolved. This bound concerns the physical menu at one prescribed target. It allows any composite orders at the witness primes, arbitrary cross-row overlap, and exact odd valuations above one. In contrast to the order hypothesis in [X127](https://github.com/Samsen879/a303656/pull/3948), the cutoff is on the certifying prime power.

## Local bound

Write R(c,d) = n - 3^c - 5^d. Fix an integer h >= 1, put T = 2 * 15^h, and define B(0) = 1, B(1) = 2, B(2) = 3. For h >= 3 put

    B(h) = 2 + B(1 + floor(log_3 h)).

For every p other than 3 or 5 and every e >= 1 with p^e > T, a translated exponent block of side h+1 contains at most B(h) roots of R = 0 modulo p^e. B(h) = O(1 + log* h). The latter follows by iterating the recurrence, since for h >= 9 its argument is at most log_2 h.

Normalize the coordinates to x = 3^(c-c0) and y = 5^(d-d0), where (c0,d0) is the lower corner. Every root satisfies 3^c0 x + 5^d0 y = n modulo p^e. Since both coefficients are units, the integer determinant of any triple with rows (1,x,y) vanishes modulo p^e. Subtract the first row from the other two. The absolute determinant is at most 2 * (3^h-1) * (5^h-1) < p^e, so it vanishes over the integers. Two distinct roots cannot share a coordinate: the difference in the other normalized coordinate is nonzero and strictly smaller than p^e. Thus if there are at least two roots, all lie on one ordinary line with finite nonzero slope.

Here is the bound for the intersection of such a line with the rectangle of powers. Sort by increasing c. The d values are strictly monotone. Across every consecutive edge the 3-adic valuation of the x difference is its smaller c exponent (using unnormalized x = 3^c). The 3-adic valuation of the y difference is that of 5^j-1 for some 1 <= j <= h. It lies between 0 and 1+floor(log_3 h), as it is 0 for odd j and 1+v_3(j) for even j. Since the slope is constant, the c exponents with the largest removed lie in an interval of that width. Likewise, using the inverse slope and v_5(3^j-1), the d exponents with the largest removed lie in an interval of width at most 1+floor(log_5 h). Here v_5(3^j-1) is 0 unless 4 divides j, in which case it is 1+v_5(j). Both formulas follow by binomial lifting from 5^2-1 = 24 and 3^4-1 = 80. Removing the points with largest c and largest d removes at most two points. The remainder lies in a translated exponent block with span at most 1+floor(log_3 h) in each coordinate. The recurrence follows, with h <= 2 handled by injectivity of c. There is no condition on p dividing n.

## Physical height inequality

For n >= 4 let K = 1 + floor(log_5(n/4)), so all pairs 0 <= c,d < K have R >= n/2. Use h <= K-1 and partition this square into t = ceil(K/(h+1))^2 blocks. Call a cell a hole if 3 does not witness it and it has no odd witness v_p(R) = e at an inert p other than 3 with p^e <= T. Use all available low witnesses in defining holes, including low powers of primes used at high powers elsewhere. Let M be the number of holes.

Consider a certificate that assigns one exact odd witness to every positive legal residual, and let H be any positive progression step that preserves all the assigned valuations on these fixed cells. Then

    log H >= ceil(M / (t * B(h))) * log(T+1).

In fact, each p assigned to a hole has p^e > T there. With e0 the least exponent assigned to that prime on holes, every such assigned hole lies among the roots modulo p^e0. There are at most t * B(h) of them, regardless of overlaps and differing exponents. For E the maximum exponent assigned to p, any preserving step must be divisible by p^(E+1). If its valuation is smaller than E, one shift changes the recorded valuation. If it equals E, a shift cancels the first nonzero digit at the cell having exponent E. Each distinct prime assigned to a hole therefore contributes a coprime factor bigger than T to H.

For example, if at least a fixed positive proportion of the square are holes, then log H is bounded below by a constant times h^3/B(h). This uses t <= 4*K^2/(h+1)^2 and log(T+1) >= h log 15. With h = floor(K^(1/2)) this exceeds log n by a factor tending to infinity. In this case a construction with n >= H cannot cover the physical menu for large n. A least positive CRT representative can have n < H, and the estimate gives a necessary compression for that case. It also gives no lower bound for M. Small prime powers may already cover most cells.

## Exact lifting and edges

For each prime p assigned cells with positive odd prescribed exponents e, choose any anchor sum S* at a cell of maximal exponent E. First require n = S* modulo p^E. For a cell with sum S and e < E, check v_p(S*-S) = e directly, since every lift preserves this value. At exponent E, first check S = S* modulo p^E. In n = S* + p^E u, that cell forbids the one digit u = (S-S*)/p^E modulo p. Thus a target lift exists precisely when the lower-level checks pass and the maximal cells do not forbid every digit. The allowed choices are residues modulo p^(E+1), and ordinary CRT combines choices at different primes. This applies also when the multiplicative orders of 3 and 5 overlap, or have composite factors. As another way to enumerate masks for p other than 3 and 5, a base A in {3,5} of order r modulo p has period r * p^max(0,e+1-v_p(A^r-1)) modulo p^(e+1), by the binomial lifting formula. Exact valuation e uses the roots modulo p^e with the roots modulo p^(e+1) removed.

The prime 3 is counted separately. Put m = n-5^d for a positive legal residual and t = v_3(m). If c differs from t, the valuation is min(c,t). If c = t, it is c + v_3(m/3^c-1). This includes c=0 and d=0. The prime 5 is split and cannot be a witness. For a full-menu certificate, independently enumerate c with 3^c < n and d with 5^d <= n-3^c. Equality of the sum to n gives a representation with a=b=0 and must be excluded. Strict inequality requires one independently verified odd inert valuation. Passing a block check gives no such full-menu certificate.

## Verification

Run `python3 check.py`. The checker uses integer powers and direct repeated division, compares finite-field root masks against exact valuation masks, and compares target lifting against direct enumeration of every possible target lift in the tested cases. These finite checks accompany the symbolic proof.
