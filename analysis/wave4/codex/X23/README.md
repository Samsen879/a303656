# CORE-X23 · Large split-prime contribution to small-cofactor certificates

Public inputs: wave4/integration at `2d27d45db44132a52f0a7ca8d2ba286c2ae0a681`
and [#3847](https://github.com/Samsen879/a303656/pull/3847) at
`3426d974a913aa7bab9fc8292629a1e44a068614`. The latter proves the
adaptive two-inert-prime threshold. Here the obstruction concerns the
certified norm factor itself, across the full legal shift menu and
with an expanding prime cutoff.

## Theorem

Fix A > 0 and 0 < delta < 1. Outside a set of natural density zero,
every integer n > 1 has the following property. For every nonnegative
c,d with m = n - 3^c - 5^d > 0, and every divisor F of m that is a
sum of two squares, put U = m/F and let G be the product of primes
p > max(2,(log n)^A) occurring to odd exponent in F. Then

    G U > n^(1-delta).

Every prime in G is 1 modulo 4. In particular, on every fixed
arithmetic progression, for relative density one of its targets,
every certificate with U <= n^beta (0 <= beta < 1) requires
G > n^(1-beta-delta), with delta arbitrarily fixed in (0,1-beta).
Taking F to include the entire dyadic factor of m makes U the odd
cofactor. The theorem also allows F to include certified even
inert powers and arbitrary square factors. The zero residual
remains an immediate representation.

## Proof and finite bounds

For X >= 3 put z = max(2,(log(2X))^A), Y = X^eta and choose
0 < eta < 1. Call a positive integer h eligible when its squarefree
part has all prime factors <= z. For any 1/2 < sigma < 1,

    sum_{eligible h >= Y} 1/h
      <= Y^(-(1-sigma)) zeta(2 sigma) product_{p <= z}(1+p^(-sigma)).

Indeed h = k t^2 uniquely with k squarefree, and 1/h <=
Y^(-(1-sigma))/h^sigma for h >= Y. The sum factors over k and t.
The product is at most exp(z^(1-sigma)/(1-sigma)), by comparison
of the sum over primes with the integral bound over integers.

Write L(X) = (1+floor(log_3(2X)))(1+floor(log_5(2X))). This
bounds the number of physical exponent pairs for all targets in
[X,2X]. For one such pair, the number of n in the block for which
m>0 has an eligible divisor h>=Y is at most the sum of
floor(2X/h) over those h. The bound comes from counting positive
multiples of h up to 2X, so it remains valid for shifts near the
upper endpoint. The number with 0<m<=Y' is at most floor(Y') per
pair. Consequently, with Y'=(2X)^(1-delta/2), the exceptional
count is at most

    L(X) [ floor(Y') +
      2X X^(-eta(1-sigma)) zeta(2 sigma)
           exp(z^(1-sigma)/(1-sigma)) ].

Take eta=delta/2 and choose sigma with A(1-sigma)<1. The last
exponential is X^o(1), so the display is
O_{A,delta,sigma}(X^(1-eta(1-sigma)/2)). Summation over dyadic
blocks yields the same power bound for the number of exceptional
targets up to X. On any fixed progression the resulting relative
exceptional density is zero.

For a target outside the block's exceptional set, all positive m
are greater than (2X)^(1-delta/2). Write F=Gh. The squarefree
part of h uses primes <=z, by the definition of G at the actual
target n. Also h divides m, so h<X^(delta/2)<=n^(delta/2).
Therefore GU=m/h>n^(1-delta), as claimed. The two-square
criterion forces all primes in G to be split.

## Consequence for divisor selection

Even allowing all primes up to (log n)^A, arbitrary square
multipliers, and unrestricted choices among legal exponents and
dyadic classes, a divisor with no larger prime in its squarefree
part can only yield U>n^(1-delta) at density one. To obtain a
polynomially smaller U via #3847, the divisor selection must find
a product of larger split primes at the same actual residual, or
a method must certify a cofactor of nearly full size. The result
does not control the supply of such split products or establish
whether some residual represents each target.
