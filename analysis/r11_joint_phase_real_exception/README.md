# Joint native phases sharpen the real integer exception bound

For (A,B)=(3,5) the upper limiting proportion of X<n<=2X not of the form
a²+b²+3^c+5^d with all variables nonnegative integers is less than
626282/10^9 (thus less than 627 per million). The upper bound is
627654/10^9 on each of 72 residue slices mod 216 and 625595/10^9 on each
of the other 144 slices. This is an upper density result, not an exact
exception density, density one, or a pointwise theorem.

Analytic and numerical prerequisites are the frozen squarefree certificate
[#166](https://github.com/Samsen879/a303656/tree/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665),
the Gaussian real L² bridge
[#208](https://github.com/Samsen879/a303656/tree/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile),
and the split-coordinate zero-set and slice transfer
[#212](https://github.com/Samsen879/a303656/tree/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60/analysis/r10_actual_sun_exception_density).

## Joint martingale on shared target coordinates

On each fixed low slice b mod 216 take the phases (c0,d0) mod (2,18) for
which the eventual dyadic residual is 1 mod 8 for odd b or 2 mod 8 for
even b, and the ternary residual is a unit or has valuation 2. There are
always two or nine such phases. The first c0 and the parity of d0 are
fixed within this selection. Put uniform mass on the union of these
phase subspaces of the common Haar exponent space, weighted equally by
phase. Use the **same** uniform target coordinate at each prime for
every phase, and test only inert primes p>=7. Let S_y denote survival
mass divided by delta_y=prod_{7<=p<=y,inert}(1-1/p).

Deleting auxiliary split target rows is exactly conditional expectation
of the corresponding full SF mass: condition on the Haar labels first,
and each deleted normalized row has mean one. Conditional Jensen and
Jensen over phases preserve the inverse moment bound
E(1/S_Y)<=M=10769/9040 at Y=35801, from the audited #166 input as replayed
in #212. In particular S_Y is positive almost surely. The surviving
phases contribute to the nonsplit Gaussian profile at least
(2j/27)*prod_{7<=p<=y,inert}(1-p^(-2))*S_y at every finite y, where j is
the number of phases and the low Gaussian factors are 2 and 4/3. The
product has a positive limit. By the split-coordinate zero-set argument
of #212, a zero of the Gaussian terminal implies S_infinity=0, on the
same fixed slice. The weighted real Gaussian count is zero exactly when
there is no representation; #208 and the slice Portmanteau argument of
#212 transfer the same upper bound back to integer counts.

## Conditional variance with an exact negative correction

Let a_p be an upper bound for the maximum label atom before any target
coordinates are revealed, for the mixed phase space. Conditional on a
positive old survival mass S, denote the posterior of the label at p by
w_t. Its atom is at most a_p/(delta*S). With a uniform new target, the
exact variance of the increment is S²*(p sum_t w_t²-1)/(p-1)². Thus it
is bounded by S*delta^(-1)*p*a_p/(p-1)² - S²/(p-1)². At S=0 the same
inequality is trivial. No phase independence is used. Conditional
orthogonality and E(S_old² | F_Y)>=S_Y² show
Var(S_infinity | F_Y) <= S_Y*C_j - S_Y²*D, where C_j upper-bounds the
whole deterministic coefficient tail and D lower-bounds the sum of
(p-1)^(-2) on the finite interval Y<p<=180000. L² convergence follows
from the summable old coefficient tail as in #166.

The old atom estimate is 1/max(ord_p(9),ord_p(5^18)). For nine phases,
all exponents of one parity are selected, replacing the second-axis
order by ord_p(5²). For two phases the difference of d0 is 6 or 12
modulo 18. The two cosets of <5^18> are distinct if ord_p(5^6) exceeds
ord_p(5^18): the order of the coset generator 5^6 is then three. In that
case the second-axis effective size doubles. The mixed distribution
therefore obeys the improved maximum-atom bounds in the checker.

For all p>Y the inert-only inverse normalization is the old full inverse
normalization multiplied by a split product at most
xi_Y=prod_{5<=p<=Y,split}(1-p^(-2)). Thus xi_Y*C0 bounds the same baseline
tail, where C0 inherits the proved #166/#212 infinite-tail budget. For
the finite rows Y<p<=180000, subtract the certified gain in the atom
bound, multiplied by the lower inverse-normalization bound
prod_{7<=p<=Y,inert}p/(p-1)>621/250. The reciprocal and coefficient
roundings in verify.py are directed lower for gains and D, upper for
C0 and xi_Y. In particular this subtraction is from a common baseline
coefficient sum, not from an unrelated upper bound.

Conditional Cauchy–Schwarz bounds terminal zero probability by
h/(1+h) with h=C_j/S_Y-D>=0. This function is increasing and concave,
so Jensen gives at most (M*C_j-D)/(1+M*C_j-D).
The uniform target measure gives each slice weight 1/216. The attached
exact standard-library checker replays the numerical bounds, low slices,
and actual positive and negative phase-covariance controls. It inherits
the frozen upstream analytic tail and finite inverse-moment proof; it
does not establish either from finite simulation.

Run `python3 verify.py` with assertions enabled.
