# CORE-X119. Quadratic logarithmic demand for odd inert witnesses

For every sufficiently large integer \(L\), there is a target \(n\), with \(n\equiv91\bmod108\) and \(\log n<40L\), with at least \(L^2/3\) physically legal positive residuals that share no inert divisor other than 3 with any other cell of their selected grid. Each selected cell either gives a representation or requires two distinct odd-valuation inert primes greater than \(L\). Thus on this unbounded target family any full-menu obstruction needs at least \(2L^2/3=\Omega((\log n)^2)\) distinct odd-valuation witnesses, already within this grid.

## Grid and collision count

Use the sums \(S_{ij}=3^{C+2i}+5^{18j}\) for \(0\le i,j<L\), with \(C=4+2\lceil\log_3 L\rceil\), as in [X114](https://github.com/Samsen879/a303656/pull/3940). The sums are distinct. For unequal columns, the difference of the 5-powers has 3-adic valuation \(3+v_3(j-j')<C\), whereas the difference of the 3-powers is divisible by \(3^C\). For equal columns, strict increase in the row index suffices.

Put \(M=\prod_{7\le p\le L,\ p\equiv3\bmod4}p\), \(Q=108M\), and \(B=2\max S_{ij}\). Take the first \(K=L^4\) lifts \(n=n_0+tQ\), \(0\le t<K\), at or above \(B\) with \(n\equiv91\bmod108\) and \(n\equiv0\bmod M\). Since \(\log B=(18\log5+o(1))L\) and \(\log M\le4L\) by Chebyshev's bound, \(n<B+KQ<e^{40L}\) eventually. Also \(n\ge B\to\infty\). Every residual \(R_{ij}=n-S_{ij}\) lies in \([n/2,n)\) and satisfies \(R_{ij}\equiv9\bmod108\), so \(v_3(R_{ij})=2\) and \(R_{ij}\equiv1\bmod4\). Each inert \(p\mid M\) cannot divide \(R_{ij}\) because the two powers are nonzero squares modulo \(p\).

For a fixed cell \(u\), let \(P_u\) consist of inert primes \(p>L\) dividing at least one difference \(S_u-S_v\) for \(v\ne u\). For sufficiently large \(L\), \(\sum_{p\in P_u}\log p\le40L^3\), by taking the product of the absolute nonzero differences. A collision at \(p\in P_u\) requires \(t\) to belong to one residue class modulo \(p\). The fraction of lifts with any collision at \(u\) is at most
\[
\sum_{L<p\le L^3,\ p\equiv3\bmod4}\frac1p
+\frac{40}{3\log L}+\frac{40}{L\log2}
=\tfrac12\log3+O(1/\log L).
\]
The second term uses \(1/p\le\log p/(3L^3\log L)\) for \(p>L^3\). The last term bounds \(|P_u|/K\). Averaging gives a lift with at least \(L^2/3\) cells free of such collisions. A blocked selected residual has a positive even number of inert primes to odd valuation by its residue modulo 4 and the two-square theorem. The exact valuation at 3 is even, so all these odd witnesses exceed \(L\). Their sets are disjoint on the selected cells.

## Reciprocal-prime estimate

For the nonprincipal character \(\chi\) modulo 4, write \(A(y)=\sum_{k\le y}\chi(k)/k=A(\infty)+O(1/y)\), where the alternating series has positive limit. The sum \(\sum_{m\le x}\chi(m)\log m/m\) is bounded by summation by parts. Expanding \(\log m=\sum_{d\mid m}\Lambda(d)\) identifies it with \(\sum_{d\le x}\chi(d)\Lambda(d) A(x/d)/d\). Replacing \(A(x/d)\) by its limit incurs \(O(x^{-1}\sum_{d\le x}\Lambda(d))=O(1)\) by Chebyshev. Thus the signed sum of \(\Lambda(d)/d\) is bounded. Removing prime powers of exponent at least two costs \(O(1)\). The unsigned weighted prime sum is \(\log x+O(1)\), by expanding \(\log(\lfloor x\rfloor!)\) and controlling the floor error with the same Chebyshev bound. Subtracting the signed sum from the unsigned sum and dividing by two gives \(\sum_{p\le x,\ p\equiv3\bmod4}\log p/p=\tfrac12\log x+O(1)\), where omitting 2 changes only the bounded error. Partial summation over \((L,L^3]\) gives the stated estimate.

## Aggregate supply at the same target

If every selected cell is blocked, choose two odd-valuation inert primes from each. With \(m\) selected cells their product \(D\) divides \(\operatorname{lcm}_{u}(R_u/9)\), with the lcm taken over those \(m\) cells. In particular
\[
2m\log L < \log D \le \sum_u\log(R_u/9)<m\log n.
\]
The lower bound is of order at least \(L^2\log L\), while the elementary upper bound is of order \(L^3\). The product is charged to actual residuals at the common target. The order-collision average and the inert-parity constraint give no contradiction to that supply bound. The argument neither proves a norm on this family nor certifies a full-menu counterexample.
