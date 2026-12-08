# Weighted least-exception descent on overlapping radials

Base: wave4/integration at 2d27d45db44132a52f0a7ca8d2ba286c2ae0a681.
Input: #3850, analysis/wave4/core_x18_square_product_descent.md.
This is an intermediate inequality and an arithmetic limitation of the method.

## Weighted necessary condition

Suppose n is a least exception. Choose a finite family of radials
D_i = B_i Q_i as in #3850, with Q_i squarefree and inert and coprime to
B_i. Use a common interval [L,T] with 2 <= L <= T < n. Put
M_i = {m in [L,T] : D_i divides n-m}, so m=n-D_i k_i with k_i positive.
Use every distinct physical shift s=3^c+5^d <= T. Put
P_{i,s}=gcd(Q_i,n-s). Let A_{i,s} consist of the m in M_i with m>=s and
P_{i,s}^2 dividing m-s. For m>s this enforces m-s>=P_{i,s}^2. For m=s
the count includes that predecessor exactly once.

Let M be the union of the M_i, and let I(m) be the indices containing m.
Define A_s as the m in M for which m belongs to A_{i,s} for every
i in I(m). For every w:M -> [0,infinity),

    sum_{m in M} w(m) <= sum_s sum_{m in A_s} w(m).

Indeed choose one actual representation at each predecessor. Its one
physical shift passes every square-product condition there, since an
inert prime dividing a sum of two squares divides both coordinates.
There is no consistency assumption between representations at distinct
predecessors. The exact obstruction for this entire class of weights is
a predecessor with no admissible shift: a point mass detects it, and if
each point has a shift the inequality holds term by term.

For two radials write H_i=|M_i|, H_12=|M_1 intersect M_2|, and
C_i=sum_s |A_{i,s}|, C_12=sum_s |A_{1,s} intersect A_{2,s}|.
Unit weight on the union gives the necessary condition

    (C_1-H_1) + (C_2-H_2) >= C_12-H_12.

The ambient predecessor overlap and the same-shift overlap have
different coefficients in this slack comparison. In particular, a
strict reverse inequality contradicts minimality even if both individual
slacks and the intersection slack are nonnegative. Weight supported
only on M_1 minus M_2 also gives C_1-H_1 >=
sum_s |A_{1,s} intersect M_2| - H_12, with the analogous inequality
for M_2 minus M_1.

## Exact scope of the coupling

On the stratum with I(m)=J, write D_J=lcm_{i in J} D_i. Its predecessors
belong to the D_J radial and avoid every omitted radial. The joint
square condition is lcm_{i in J}(P_{i,s})^2 dividing m-s. Equivalently,
use #3850 on D_J with panel consisting of the primes from the union of
the Q_i, i in J, that have exponent exactly one in D_J, then restrict
to the stratum. A removed panel prime p has p^2 dividing D_J; whenever
p divides n-s, the joint test needs p^2 dividing m-s, which is equivalent
to p^2 dividing n-s throughout the stratum. Thus this equivalence
includes that additional preliminary rejection of shifts whose removed
prime divides n-s exactly once. It covers zero too, since m=s implies
n-s divisible by D_J. In the squarefree case there is no preliminary
rejection. This reduction specifies what weighting can extract from
square-product predicates alone. In particular, weighting does not
supply cross-predecessor arithmetic on the Gaussian coordinates.

## Physical strict gain and an unbounded limitation

Take [L,T]=[2,24], D_1=Q_1=7, D_2=Q_2=11, and n>24 with
n=24 mod 77^2. The full shift menu is (2,4,6,8,10,14).
The predecessor sets are (3,10,17,24) and (2,13,24). The per-shift
capacity vectors, in menu order, are (4,3,3,3,1,2), (1,2,2,2,2,1),
and (0,1,1,1,0,1) for the two radials and their common points.
The 1 for shift 2 on the second radial is the zero at m=2.
The summed marginal slack is 19 and the overlap slack is 3, so the
combined slack is 16. At m=24 the first condition removes shift 10
and the second removes shift 2. The admissible intersection is
{4,6,8,14}. Each radial has an exclusive part.

Every weighted test above holds for this physical configuration:
2=2+0, 3=2+1, 10=2+8, 13=4+9, 17=4+13, 24=4+20,
where all the added terms are sums of two squares. The same examples
survive any further necessary condition on actual predecessor norms.

For every integer U>=24, there are arbitrarily large represented n
with this same configuration and with a true odd-valuation witness
for every physical shift <=U at n. To see this, choose s_*=3^c+1>U
with c=1 mod phi(77^2), so s_*=4 mod 77^2. For every distinct
physical shift s<=U choose a distinct inert prime p_s>s_*+U.
There are infinitely many inert primes by the usual Euclidean
argument applied to four times a product of any proposed finite
list minus one. Prescribe n=24 mod 77^2 and n=s+p_s mod p_s^2.
All these conditions are compatible and force v_{p_s}(n-s)=1.

The prescribed residue for n-s_* is a unit at each of the primes
7, 11, and p_s. Every unit mod an odd prime square is a sum of
two squares. Modulo the prime, the sets of squares and of the
unit minus squares each have (p+1)/2 elements, so they intersect.
At least one coordinate is nonzero, and changing that coordinate
by a multiple of p lifts to the required residue modulo p^2.
Apply CRT to the two coordinates separately. Keeping b fixed
and taking arbitrarily large a in its prescribed class gives
n=s_*+a^2+b^2 with every prescribed congruence.

Thus even a growing, truly obstructed initial menu can coexist
with a positive overlap saving and with every weighted test
satisfied on the fixed nominated radials. The construction concerns
those radials and that predecessor interval. It establishes neither
a global counterexample nor a limitation for all adaptively chosen
radials and intervals.
