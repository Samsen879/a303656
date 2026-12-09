# CORE-X87 — Exact rectangle parity at growing physical targets

Scope: intermediate obstruction to forcing a norm from overlapping rectangle parity. This gives represented targets with a growing square of blocked exponent pairs. A303656 remains unresolved.

Source: wave4/integration at b8d8c8c2fcbd70804e44a1f5ca260da33ae9abad, specifically [X55](codex/X55/overlapping-rectangles.md). The description of X84 was supplied in the task. X55 isolates high odd valuations in probes at its canonical targets. The construction below produces a different family of targets and determines all rectangle-product norm classes within a growing block.

## Theorem

Fix A>=1 with 3 not dividing A, and integers a,b. For every sufficiently large m there exists an actual n congruent to 2+a²+b² modulo A such that:

1. Every distinct shift s=3^c+5^d with 0<=c,d<=m is strictly below n and has an assigned distinct prime p_s congruent to 3 modulo 4. The valuation of n-s at p_s is exactly 1, and every other distinct shift in the block gives a p_s-unit.
2. There is an explicit representation at (h,0), where h is the least multiple of ord_A(3) at least 2m (use order 1 for A=1). All assigned primes are units at this residual.
3. log n is Theta_A(m² log m). Thus the minimum of max(c,d) over all representations at these targets is strictly above m and at most h=2m+O_A(1).

If A is even and a+b is odd, n is odd and zero is excluded across the entire legal menu.

## Construction and height

Let S be the set of distinct block shifts and s*=3^h+1. For large m, s*>max S since 9^m dominates 3^m+5^m. For each s choose a different prime p_s congruent to 3 modulo 4 in [m^4,2m^4], avoiding A and all divisors of the nonzero integers s-u for u in (S union {s*}) minus {s}. The product of the absolute differences for one s has log O_A(m³): there are at most (m+1)² differences of log O_A(m) each. It excludes O_A(m³/log m) primes in the interval. At most (m+1)² previously used primes are forbidden. The prime number theorem in arithmetic progressions for the fixed class 3 mod 4 supplies asymptotically m^4/(8 log m) primes there, so greedy selection succeeds. This standard asymptotic is used only for eventual existence.

Prescribe x²+y² = s+p_s-s* modulo p_s². Its right side is a unit mod p_s. Every element of F_p is a sum of two squares, because the squares and their translate reflected about that element both have (p+1)/2 elements. In a solution for a unit at least one coordinate is nonzero mod p_s. Adding a suitable multiple of p_s to that coordinate lifts the solution modulo p_s², since the derivative is invertible mod p_s. Apply CRT to the two coordinates, also imposing x=a and y=b mod A. Put M=A times the product of p_s², take the representatives in [0,M), then add M to x. The target n=s*+x²+y² lies in [M²+s*,5M²+s*) and has all the claimed exact valuations. Its representation is (x,y,h,0).

For d>=ceil(3m/4), the shift bands for consecutive d are disjoint for large m, since 4*5^d>3^m. There are m+1 distinct c values in each band. Thus |S|=Theta(m²), giving log M=Theta_A(m² log m) and the assertion for n.

## Simultaneous rectangle identities and parity

Write R(c,d)=n-3^c-5^d. Every rectangle in the full block simultaneously has R00+R11=R10+R01 and R00 R11-R10 R01=-(3^c1-3^c0)(5^d1-5^d0). All entries are positive. For any finite multiset of corners, the product of their residuals is a sum of two squares exactly when each distinct shift appears with even multiplicity. Odd multiplicity is detected by its assigned prime, and even multiplicities make the whole product a square.

In the subgrid d>=ceil(3m/4) every shift is distinct. Let r and t be its row and column counts. Map each positive integer to the vector over F2 of its valuations modulo 2 at primes 3 mod 4. The parity vectors of residuals in this subgrid are independent by the assigned prime coordinates. Hence the parity vectors of rectangle products have rank exactly (r-1)(t-1). Rectangles anchored at the first row and first column form a basis: each has a unique interior corner, and each arbitrary rectangle is a sum of anchored rectangles over F2. In particular the ratio between the two diagonal products in a nondegenerate subgrid rectangle is also detected by an odd assigned valuation. These additive and determinant identities therefore coexist with the maximal possible number of independent rectangle products in the quotient by rational two-square norms.

## Exact replay

The finite replay below checks a 4×4 block with 15 distinct shifts, on n=3 mod 4. Its outside exponent pair is (6,0). The finite example uses directly selected primes and requires no eventual prime-count bound.

~~~python
from math import isqrt
s_star = 730
x = 9863893985361978264149594810091927825058894649751783761
y = 6382489177720985459256735392111381424715114911664355396
n = s_star + x*x + y*y
assert n % 4 == 3 and s_star == 3**6 + 1
shifts = sorted({3**c+5**d for c in range(4) for d in range(4)})
primes = (19,23,31,43,47,59,67,71,79,83,103,107,127,131,139)
assert len(shifts) == len(set(primes)) == len(primes)
for s, p in zip(shifts, primes):
    assert p % 4 == 3 and all(p % q for q in range(2,isqrt(p)+1))
    assert n>s and (n-s) % (p*p) == p
    assert all((n-u) % p for u in shifts+[s_star] if u!=s)
assert 3+25 == 27+1
~~~

The construction certifies a limitation for rectangle-only deductions on blocks of this size. At these same targets a genuine norm occurs outside the blocked block. The analysis places no restrictions on witnesses outside the block or on identities using exponents near the physical boundary.
