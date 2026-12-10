# CORE-X137: Inert-prime obstruction to primitive two-seed addition

Let R(c,d)=n-3^c-5^d on the positive legal menu at a prescribed n. Pick Gaussian seeds z,w whose norms are positive residuals at n. Consider certifying an isolated residual R by N(uz+vw)=RQ with Q a positive certified norm, where u,v are rational integers with gcd(u,v)=1. The selector may choose the coefficients and either Gaussian representation of each seed adaptively. Iterated integer additions in the fixed pair's span are included if the final coefficient pair is primitive.

## Exact local range

Write M for the integer matrix with columns z,w in real and imaginary coordinates, with det M nonzero. For an inert prime p let s be the minimum p-adic valuation of the four entries (v_p(0)=infinity), and put t=v_p(det M)-s. The exact possible values of v_p(N(uz+vw)) for primitive integer pairs are 2s,2s+2,...,2t.

Indeed, p-adic Smith form reduces M to diag(p^s,p^t) by invertible changes of coordinates and coefficients over Z_p. These preserve coordinate minimum valuation and coefficient primitivity at p. The minimum output valuation is min(s+v_p(U),t+v_p(V)), where at least one of U,V is a unit. It ranges from s through t, as witnessed by (U,V)=(p^(j-s),1) for j=s,...,t. Inertness gives exactly twice the minimum coordinate valuation, by reducing the sum of squares of the divided coordinates modulo p. Pulling back each chosen coefficient pair modulo p^(t+1) determines the exact output valuation. A prescribed locally primitive pair modulo p^(t+1) has a globally primitive lift: fix a nonzero representative of its p-unit coordinate, then choose the other coordinate in its prescribed class and nonzero modulo each prime divisor of that fixed coordinate, using CRT. The same lifting argument works for simultaneous prescriptions at finitely many primes by fixing a nonzero first coordinate and avoiding prime factors outside the CRT modulus in the second coordinate.

Consequently a necessary condition for N(uz+vw)=RQ with Q a positive norm is that each inert v_p(R) be even and satisfy v_p(R)/2 <= t. This is an exact test of the inert-prime component of the congruence at primes dividing R. The condition handles integrality at those primes. Integrality of Q at 2 and split primes is a separate requirement. If the coefficients have a common scalar g and the residual requires p^e, then v_p(g) >= max(0,ceil(e/2)-t), by division by g before applying the range.

## Fixed-target family with every representation obstructed

For k>=1 let x+y sqrt(2)=(17+12 sqrt(2))^k and n=2x^2+4. The Pell identity gives x^2-2y^2=1, and the power formula modulo 3 gives 3|y and x^2=1 mod 3. The following positive cells are all legal at this same n.

| Cell | Residual | Norm certificate |
| --- | --- | --- |
| (0,0) | A=n-2=2x^2+2 | (x+1)^2+(x-1)^2 |
| (1,0) | B=n-4=2x^2 | x^2+x^2 |
| (0,1) | R=n-6=4y^2 | (2y)^2 |

The gcds of R with A and B divide 4 and 2, respectively. In particular R is isolated from the seeds at every odd prime. For any Gaussian representations of A and B, let I be their inner product and D their determinant. The identity I^2+D^2=AB=2 mod 3 forces both I and D to be units mod 3, because the only squares mod 3 are 0 and 1. Thus varying the inner product within the integral Gram identity cannot evade t=0 at 3. Every primitive combination has norm prime to 3, whereas v_3(R)=2v_3(y)>=2. Divisibility by R is impossible before any cofactor certification. Any nonprimitive combination satisfying divisibility must have both coefficients divisible by 3^v_3(y). The first control is n=582 with (A,B,R)=(580,578,576).

## Check and scope

An independent direct residue computation enumerated primitive pairs modulo 27 for all 6,048 nonsingular matrices with entries in 0,...,8 and t<3, recovering the full predicted coordinate-valuation interval. A separate enumeration checked all 48 nonnegative ordered representation pairs across the first two Pell controls, finding each determinant prime to 3. Signs preserve the mod-3 axis versus diagonal types (norm 1 versus norm 2), so the independent type argument covers all signs.

This is a barrier for primitive rational-integer mixing of these two specified residuals, including adaptive representations. Gaussian coefficients, adaptive seed-cell changes, and operations whose integral net coefficients have common inert content fall outside the obstruction. The Pell controls are represented and resolve no universal quantifier of A303656. The P49 premise comes from the task statement. The public integration snapshot used for repository context is c21fa5e08bbc57e75ffaafc7d48cf5ee9705f8b4.
