# CORE-X49 — An absolute lower bound for the unit CRT corner cover

Use the physical interval and semiprime lifts of #3878. Write H = log T, Y = floor(log H), S = 3^c + 5^d and n = S + r, where r = 5pq. All asymptotics below hold for fixed 0 < beta < 1. The bound is uniform in the chosen unit CRT classes and in every semiprime lift that realizes them.

**Theorem.** Even if one uses every inert prime up to C Y for any fixed C, and both corner primes p and q, there are H^(2-o(1)) legal rows surviving those witnesses. The survivors can be taken with i even, with neither exponent zero, with residual 1 modulo 4 and coprime to 3. The same conclusion holds if arbitrary powers or exact odd valuations are used at the primes up to C Y. In particular the absolute target H/log H cannot be attained by this extension of #3878.

## Exact classes and physical audit

Put Delta(i,j) = S - 3^i - 5^j. For each chosen prime l, within the exponent periods ord_(l^2)(3), ord_(l^2)(5), the surviving classes are precisely those with Delta not congruent to -r modulo l and those with Delta congruent to -r modulo l^2. These are disjoint and describe the complement of valuation exactly one. The primes used in #3878 are greater than 5. If l divides Delta and r is a unit then valuation is zero, irrespective of the lift. The CRT-selected residues can therefore be audited on periodic exponent classes and intersected with the physical menu.

The rectangle is 0 <= i < c, 0 <= j <= k, with residual greater than T/6. A power 5^(k+1) exceeds 5T/3, and 3^(c+1) exceeds n for large T. At i=c, the legal indices are 0 <= j <= d. For j<d their residual exceeds (4/5)5^d > n^beta, since n < 2T and 5^d > 2(2T)^beta. For j>d their residual is negative. The chosen corner residual satisfies T^beta/5 < 5pq < T^beta. Thus there is exactly one legal residual at most floor(n^beta), including zero in that test. Since c and d are even, S is 10 modulo 12, and the two factors in 7 modulo 12 give n congruent to 3 modulo 12.

The valuation-one probability at a prime is exactly 1/l if l does not divide Delta and zero otherwise. The per-column order bound and the product estimate in #3878 thus apply. The axis displacements are nonzero and have logarithm of their non-base part at most L log 5. At most L log 5 / log Y pool primes divide any one of them, so a pool of at least 4L allows all 2L assignments. The class at 7 is a unit since T-3^(c-1) is a unit modulo 7. The total CRT modulus is polylogarithmic in T, and the target class for q is reduced, so the stated Siegel–Walfisz application applies with a log-power saving exceeding the exponent in the modulus bound. This checks the construction in #3878 itself, including its stated 2L axis rows. The comparison to the historical axis length in #3875 is not needed here.

## Periods of shifted primes

Let D(Z) = lcm{l-1 : l <= Z prime}. Then log D(Z) = o(Z).

To prove this, fix an integer K >= 2. In the prime factorization of D, all contributions from prime bases t <= Z/K have total at most psi(Z/K) + O(sqrt(Z) log^2 Z) = O(Z/K) + o(Z). Indeed the excess contributions come only from prime powers of exponent at least two. For t > Z/K and Z > K^2, a contributing t must have mt+1 prime for some integer 1 <= m < K and cannot contribute a higher power.

For each fixed m the number of such t is o(Z/log Z). To see this, sift the primes t by any fixed finite set of odd primes s not dividing m. Among the s-1 nonzero residues, one is excluded by mt+1 being prime, except when mt+1=s. The prime number theorem in fixed progressions, applied to the product of these s, bounds the upper limiting proportion among primes by the product of (1-1/(s-1)). The product tends to zero as the set expands by the divergence of the reciprocal prime sum. The finitely many exceptions have no effect. Multiplication by log Z shows the total contribution of the large t is o_K(Z). Letting K tend to infinity proves the lemma.

## Count on the actual rectangle

Take Z=C Y, enlarging C to include 7 and the full axis pool, and D=D(Z). Then D=H^o(1), and D is even. Use the rectangle subgrid i congruent to c modulo D, j congruent to d modulo D, with i,j >= 1. It contains H^(2-o(1)) rows because c and k are both of order H. Fermat's theorem gives Delta=0 modulo every included inert prime greater than 5, while r is a unit there. Hence no positive valuation occurs at any of them. At 3 the residual is a unit since j>=1, i>=1 and n is 0 modulo 3. With even i and n congruent to 3 modulo 4 the residual is 1 modulo 4.

For s=p or q, divisibility requires 3^i=S-5^j modulo s, with at most 1+c/ord_s(3)=O_beta(1) hits per column even before restricting to the subgrid. Here ord_s(3) >= log(s+1)/log 3 and s is of order T^(beta/2). The two factors remove at most O_beta(H) rows total. This leaves H^(2-o(1)) genuine positive residuals. The upper near-cover bound in #3878 is compatible with this lower bound.

## Allowing larger primes with actual extra cost

Here is a condition under which adding primes outside the original range still fails. First one may absorb a set A of primes greater than Z and distinct from 5,p,q into D by adjoining both base orders for each prime, provided the resulting D remains H^o(1). This still forces valuation zero for all absorbed unit classes. On the resulting subgrid let I,J be the numbers of allowed i,j. For an additional prime s distinct from 3,5,p,q define u_s=ord_s(3^D) and v_s=ord_s(5^D). At most J(1+I/u_s) rows or I(1+J/v_s) rows can have s dividing the residual, by fixing the other coordinate. The fraction removed is bounded by the sum over the added primes of min(1/I+1/u_s, 1/J+1/v_s). All bounds allow arbitrary residue choices. In particular, for O(log H) added primes with max(u_s,v_s) >= (log H)^2, the fraction removed tends to zero. This regime includes any additional prime-square CRT product H^O(1) satisfying that order condition. For such a product, Siegel–Walfisz still realizes the combined tuple in the same corner interval.

There is also a cost obstruction for singleton repair with any larger primes. After stripping out the corner factors, a repair in which each new prime hits at most B subgrid rows and the prime-square CRT product is at most H^A can remove at most BA log H/(2 log 2) rows. Thus even polynomially many hits per prime with B <= H^(2-delta), for fixed delta>0, cannot reach the absolute target at this lift height. This statement concerns an explicit modulus budget and does not infer impossibility from the modulus exceeding an interval length.

These bounds leave open assignments of larger primes with many hits and small stepped orders, including possible special lifts beyond the uniform prime-in-progression budget. They do not decide whether any surviving residual is a sum of two squares.
