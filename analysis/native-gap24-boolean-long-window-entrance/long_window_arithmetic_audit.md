# Independent adversarial audit: native fixed-gap Boolean entrance

Audited input: `../proofs/long_window_entrance.md`, including its revision
from the provisional exponent41/42 to the exponent5/6. The audit below concerns
the mathematical proof, not only finite numerical checks.

**Verdict: ACCEPT for the stated positive-order lower bound at every fixed
window exponent theta>5/6.** This does not prove the sharp two-point constant,
nonnegative centered covariance, or a theorem for arbitrary growing gaps.

## 1. Published analytic inputs were independently checked

I read Tolev's original manuscript pages1--3, including the exact definition
of S_{q,a}(x), eta_a(q), and Theorem(10), and viewed the original printed Hooley
pages210 and212. Tolev's stated bound is

`(q^(1/2)+x^(1/3))(a,q)^(1/2) tau(q)^4 log(x)^4`.

It is not restricted to squarefree q or to (a,q)=1. The application stays
within q<x^(2/3) anyway. Hooley's convention makes the sieve variable squarefree
and supported on split primes below v; his(2),(3) are precisely support d<=D
and the pointwise lower-sieve inequality. His Lemma1(ii) supplies bounded rho
and the positive main sum with `2^omega(d)/d`. No binary-correlation theorem
is being imported implicitly.

## 2. Hyperbola identity and the original modulus

For m=1 mod4 and T>=sqrt(m), pairing d and m/d is legitimate because their
chi_4 values agree. The exact identity is

`r(m)/4 = 2 sum_{d|m,d<=T}chi(d) - sum_{d|m,m/T<=d<=T}chi(d)`.

The second inner sum corresponds to m<=dT, including equality. Hence the
two circle endpoints are Y+24 and d sqrt(Y)+24. The formula remains correct
when m or Y is a square; no half-endpoint convention was lost.

On m=73 or181 mod216, m and m+24 are odd, units at3, and have gcd1. For
split-supported coprime A,B, compatibility with d|m is exactly `(d,6B)=1`.
Writing L=[A,d], the modulus216BL is a product of pairwise coprime components.
The specified circle residue has gcd exactly B with that modulus.

The local densities were recomputed: eta(8,1)=eta(8,5)=16 and eta(27,a)=36
for every unit a. Their product divided by216^2 is1/81. At a unit odd-prime
residue the density is `(1-chi(p)/p)/p^e`. At a split p^e with zero residue,
it is `(e+1-e/p)/p^e`. Thus the main local coefficient in the proof is correct;
there is no unproved 'standard extension' to the original216 slices.

## 3. The conditional divisor sum has enough uniform cancellation

The claimed convolution `G=c_A(chi*h*w)` was independently checked prime
by prime. Outside6AB its local series is `(1-z/p)/(1-chi(p)z)`. At3 the factor
1+z cancels the chi series; at a prime of B the factor1-z cancels it; at
p^e||A the numerator is
`1+sum_{j=1}^e(p^j-p^(j-1))z^j`.

Because partial sums of chi have absolute value at most1,
`c_A sum|w|=2 g(rad A)2^omega(B)<=2B` proves the stated logarithmic partial-sum
bound. It controls both the tail and the d-weighted sum. The infinite value
is `(3/pi)F(A) product_{p|B}(1+1/p)^(-1)`; the baseline3/pi also follows
directly from L(1,chi)=pi/4 and the absolutely convergent zeta(2) product.
Substitution produces the coefficient8/27, including all factors4 and pi.

The accumulated circle errors are
`O((A^(1/2) B Y^(3/4)+B^(1/2)Y^(5/6))(ABY)^epsilon)`.
For the second endpoint y=d sqrt(Y)+24, the ratio
`216ABd/y^(2/3)` is at most `O(Y^(-1/24))` when AB<=Y^(1/8).
Thus the varying modulus does not exit the admissible range at small d.

## 4. Squarefree split truncation is a real short-window estimate

The factors of a squarefree Delta with Delta^2|m(m+24) split uniquely between
the two coprime residuals. If Delta>R, at least one of the two parts exceeds
sqrt(R). After harmless divisor bounds, the actual window contribution is

`O_epsilon(X^epsilon [H/sqrt(R)+sqrt(X)])`.

The `H/q^2+1` count is valid in an arbitrary translated interval, so using H
here does not require a short-window equidistribution theorem. This is the
reason the revised5/6 range is valid and the older41/42 range is unnecessarily
weak. It is essential to retain the +sqrt(X) endpoint cost.

The formal Euler tail is also uniform in d: the inequality
`G0([d,Delta^2]) <=4^omega(d)6^omega(Delta)/Delta^2` gives
`O_epsilon(d^epsilon R^(-1+epsilon))`. The local difference ratio is exactly
`g_*(p)=4(p-1)/(p^2+2p-4)`, and all factors of B_* are positive.

## 5. The weighted-to-Boolean step is genuinely pointwise

The adjustment `Y(p)=(p^2+2p-4)/(2p(p-1))` lies between1/2 and1 and satisfies
`Y(p)g_*(p)=2/p`. Applying the lower-sieve inequality to a randomly chosen
subset of the finite set of split prime divisors of one fixed integer N is
only a proof of an algebraic inequality. It gives

`sum_{d|N}rho(d)Y(d) <= product_{p|N,p<=v}(1-Y(p)) <=2^(-omega_v(N))`.

This reasoning does not posit random/independent primes in physical integers.
It remains valid with negative rho. On the squarefree split support,
`r(m)r(m+24)=16*2^omega_*(m(m+24))` whenever both are true norms, while the
representation product is zero when either is not a norm. The number of split
prime divisors above X^beta is at most3/beta. Consequently the claimed Boolean
minorant holds separately for every integer m, including when its right side
is negative. Representation multiplicity is not being relabeled Boolean.

## 6. Final parameter payment and scope

Set e=theta-5/6, delta=e/16, eta=e/4. Then delta+2eta<1/8, and the three
total-error sizes before epsilon are

`X^(5/6+7e/8)`, `H X^(-e/16)`, `X^(1/2+e/16)`.

With epsilon<e/64, all are `o(H/log X)` uniformly for H>=X^theta. The main
term stays positive by the actual Hooley sieve lemma. The native shift
Z=X-(3^c+25) is in[X/3,X] for X>=150 under3^c<=X/2, and its two residues
are181 and73, so the original-label statement follows without changing the
probability space.

The lower constant is existential and very small, depending on the published
sieve constants and theta. Nothing in this proof establishes that it reaches
the sharp threshold needed for the project's centered covariance objective.
The original fixed gap24, original slices, actual coprimality, and full pointwise
Boolean minorant are essential parts of the accepted statement.
