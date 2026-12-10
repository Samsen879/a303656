# CORE-X135 | A short-interval bound for large exact witnesses

A303656 remains open in this round. This bound tests a scheme in which witnesses with large prime powers have small cofactors and the cover relies heavily on odd valuations greater than one. It applies at the prescribed candidate, including a least positive CRT representative.

## A physical subgrid

Fix an integer n > 2. Put U = floor((n²/32)^(1/3)) and W = 2U. For U >= 1 let C and D be the largest exponents with 3^C <= U and 5^D <= U, respectively. Set L = 2 + floor(log_3(max(1,D))). Use the cells

    L <= c <= C, 0 <= d <= D, n != 5^d (mod 3).

The subgrid is empty when U = 0 or C < L. Each residual R = n - 3^c - 5^d lies in [n-W,n), where W³ <= n²/4 and W < n/2. Also 3 does not divide R. At least floor((D+1)/2) of the d exponents survive, since 5^d alternates between 1 and -1 modulo 3.

The residuals are distinct. If two sums are equal and either coordinate agrees, both agree. Otherwise, with j the positive difference of the d exponents, equality of power gaps implies min(c,c') = v_3(5^j-1). This is zero for odd j and 1+v_3(j) for even j by lifting from 5²-1 = 24. In either case it is less than L. The selected physical subgrid therefore has order (log n)² distinct residuals for large n.

## Capacity at the same target

Let K >= 1 be an integer with KW <= n. Call an exact odd inert witness large if its prime power p^e is at least n/K. Take any M selected cells that a proposed cover must handle using large witnesses. Write P(n) for the number of odd primes at most log_7 n. Then at least max(0,M-K P(n)) distinct primes must be assigned with exact valuation one.

For a witness with e >= 3, write R = k p^e with 1 <= k <= K, and choose an odd prime ell dividing e. Thus R = k x^ell with x = p^(e/ell), and ell <= log_7 n because the selected residual is prime to 3 and all other inert primes are at least 7. For a fixed (k,ell), if k x^ell lies in [n-W,n), the next value differs by at least ell k x^(ell-1), by the binomial theorem. This is at least 3 (n-W)^(2/3), which exceeds W. Hence there is at most one selected residual per (k,ell), and at most K P(n) such cells altogether.

At an exact valuation-one assignment, p >= n/K >= W. If p appeared at two distinct cells with any positive valuation, it would divide a nonzero difference of absolute value less than W. Thus each required valuation-one prime is distinct, even when the other witness assignments are adaptive. Every progression step preserving all these assignments is divisible by the square of each such prime. With m = max(0,M-K P(n)), it follows that H >= (n/K)^(2m) for any such step H.

In particular, a scheme that leaves a fixed positive proportion of the selected cells to large witnesses, chooses K = o(log n), and permits only o((log n)²) distinct valuation-one primes among those witnesses cannot give a full cover for sufficiently large n. Indeed P(n) <= log_7 n. This obstruction uses the actual residuals before making any comparison between n and H. Cells handled with p^e < n/K are outside the capacity bound. In the remaining case with many valuation-one primes, H may be very large and the inequality does not exclude a small CRT representative.

## Least-representative control

At n=345, the cell (0,0) has R=343=7³, with exact valuation three. The class n = 345 mod 7⁴ preserves it and 345 is its least positive representative. The same candidate has R(1,1)=337=9²+16², so the CRT-compatible assignment certifies only a subgrid. A counterexample would require separately excluding zero on the entire legal menu and checking an exact odd inert valuation on every positive residual.
