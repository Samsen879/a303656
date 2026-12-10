# CORE-X130. Pointwise two-square correlation on an X119 rectangle

At a single target one can have positive two-square mass at both ends of the horizontal edge list and at both ends of the vertical edge list, with zero joint mass on both lists. This occurs on a physically legal X119 exponent rectangle with no shared inert divisor other than 3. The construction can pass any prescribed finite screen of inert primes. On the same rectangle and with the same local survivor mask, a second family gives strictly positive horizontal covariance. These results concern axis shifts on a fixed rectangle. A303656 remains open.

## A sufficient pointwise inequality

Put (R_{c,d}=n-3^c-5^d), (I(R)=1) for a positive sum of two squares and (0) otherwise, and (W(R)=r_2(R)/4), with signed ordered representations counted by (r_2). For a directed edge list (E) of legal positive residuals and cutoff (B), let (H_B(R)=1) if all inert valuations at primes at most (B) are even, and (0) otherwise. One possible local-to-global target would be

[
 |E|sum_{(u,v)in E} W(R_u)W(R_v)
  ge delta(n,B,E)
 Big(sum_{(u,v)in E} H_B(R_u)Big)
 Big(sum_{(u,v)in E} H_B(R_v)Big),
 qquad delta(n,B,E)>0.
]

Positive right-hand side forces an actual norm pair and hence a representation. This uses only local marginals on the right. A second test replaces the two local marginals by the corresponding true (W)-marginals and takes (delta=1), the nonnegative covariance inequality. The latter has a conditional interpretation since positive true marginals already certify a representation. On the example below both tests fail for either axis, even with (I) in place of (W) and with any strictly positive multiplier in the second test. No averages over targets are used.

## Two sign patterns

Use rows (c=4,6) and columns (d=0,18), which are the first two rows and columns of the (L=2) X119 exponent template. In column order the shifts are

| Index | ((c,d)) | (S=3^c+5^d) |
|---|---|---:|
| 0 | (4,0) | 82 |
| 1 | (6,0) | 730 |
| 2 | (4,18) | 3814697265706 |
| 3 | (6,18) | 3814697266354 |

For the diagonal pattern set (x=167669949, y=167658573, e=3). For the row pattern set (x=317891438805, y=317891438799, e=2). In each case
[
 A=S_0+x^2=S_e+y^2,qquad n=A+t^2.
]
The coordinates come from factoring (x^2-y^2=S_e-S_0): choose (h=5688) or (3), respectively, and let (x=(S_e-S_0)/(4h)+h, y=(S_e-S_0)/(4h)-h). The two values of (A) are (28113211797662683) and (101054966865513059828107). Both satisfy (Aequiv91pmod{108}) and (A>2max S_j). Require (tequiv0pmod{18}). Every residual lies in ([n/2,n)) and is (9mod108), so (v_3=2) and (Requiv1mod4). The two designated corners have the displayed integral two-square certificates.

For each undesignated corner (j), (K_j=A-S_j) is positive, odd and nonsquare. The integer square roots, in undesignated index order, are (167669948,167658573) for the diagonal pattern and (317891438804,317891438798) for the row pattern. Thus the odd positive squarefree part (q_j) of (K_j) exceeds one. By quadratic reciprocity there is a reduced residue class modulo (4q_j) of primes (pequiv3mod4) with ((K_j/p)=-1). Indeed fix (pequiv3mod4), and choose the square or nonsquare residue of (p) independently at each prime dividing (q_j) to give the required product of Legendre symbols. Dirichlet's theorem supplies arbitrarily large primes in that class. Choose distinct such primes larger than (B) and (max_{i,j}|S_i-S_j|). Then ((-K_j/p)=1), so there is a nonzero root of (t^2+K_jmod p). Of the (p) lifts of that root modulo (p^2), exactly one has zero residual modulo (p^2), because (2t) is a unit modulo (p). Use any other lift to force (v_p(R_j)=1).

For every inert (7le ple B), avoid the roots of (t^2+A-S_j) for all four corners. At most eight residues are excluded for (pge11). At (p=7), (t=0mod7) is allowed for both patterns by direct substitution. To exclude shared inert primes above (B), consider the finite inert prime divisors of the six differences. For each such prime (pge7), only values of (S_jmod p) attained at least twice can cause a collision. There are at most two, so at most four residues of (tmod p) are forbidden. The witness primes were chosen outside this palette. The Chinese remainder theorem imposes all the requirements on (t) simultaneously, giving infinitely many nonnegative (t) for either pattern. The resulting (n=A+t^2) are sparse targets rather than a full arithmetic progression of targets.

The diagonal indicator matrix, in row order, is (left(egin{smallmatrix}1&0\0&1end{smallmatrix}ight)). Both axes have two edges, true marginal sums 1 and 1, and pair count 0. The row matrix is (left(egin{smallmatrix}1&1\0&0end{smallmatrix}ight)); its horizontal marginal sums are 1 and 1 with pair count 1. Both masks (H_B) are all ones. The two patterns therefore give opposite strict signs for horizontal covariance without changing this sieve profile or the absence of shared inert primes other than 3. This is compatible with positive average correlation and leaves open pointwise inequalities on growing menus or inequalities that use other shifts.

## Exact replay

Run `python check.py` with Python 3.8 or later. It constructs the canonical CRT parameter for (B=1000), prints the exact targets, checks the full 2-by-2 rectangle by integer arithmetic, and verifies the inert collision palette by trial division of the differences. Small explicit witness primes replace Dirichlet's theorem in the finite examples.

| Pattern | Index (j), witness (p), parameter (tmod p^2) |
|---|---|
| Diagonal | (1, 1019, 109), (2, 1031, 122) |
| Row | (1, 1019, 181), (3, 1087, 87) |

A separate replay computed the six pairwise residual gcds directly and factored them, recovered inert support ({3}) in all six pairs for each target, and checked the four square offsets and exact witness valuations directly. Each target has two certified representations within the rectangle.
