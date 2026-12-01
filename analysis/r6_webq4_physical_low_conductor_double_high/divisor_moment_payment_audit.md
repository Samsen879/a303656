# Independent audit of the low-effective-conductor payment

Status: the divisor moments and weighted Euler inequalities below are
proved. They independently verify the arithmetic part of the root and
spectral agents' bound O(B(log X)^19) for the actual signed Fourier
remainder restricted to effective conductor at most B. This note does not
replace their full row/Fourier identity.

## Divisor moments without an arithmetic-progression theorem

For every integer k>=0 and n>=1,

\[
\tau(n)^k\le d_{2^k}(n).                            \tag{1}
\]

It suffices to prove (a+1)^k<=binomial(a+2^k-1,2^k-1). For every vector
(b1,...,bk) in{0,...,a}^k, assign to each subset S of{1,...,k} the number
n_S of j in{1,...,a} for which {i:b_i>=j}=S. Then sum_S n_S=a, and
b_i=sum_{S containing i}n_S recovers the vector. This is the required
injection into compositions of a into2^k labelled parts. Multiplication
over prime powers proves (1).

For every fixed positive integers g,k0 and integer k>=0,

\[
\sum_{\substack{1\le Q\le M\\gQ\pm k_0\ne0}}
 \frac{\tau(|gQ\pm k_0|)^k}{Q}
 \ll_{g,k_0,k}(\log(2M))^{2^k}.                     \tag{2}
\]

For positive n=gQ±k0, use 1/Q<=(g+k0)/n, omit the restriction
n=±k0 modulo g, apply (1), and use the exact inequality

\[
\sum_{n\le N}\frac{d_K(n)}n
\le\left(\sum_{a\le N}\frac1a\right)^K
\le(1+\log N)^K.
\]

The negative values gQ-k0<0 occur only among finitely many Q<k0/g and
cost a constant depending on g,k0,k. Zero must be omitted in the general
statement; tau(0) is not defined. In the actual native rows it cannot
occur: gQ=k0 and gk0=24/2^e would give g^2 Q=24/2^e, whose 3-adic
valuation is odd, whereas Q has no prime factor3 and the left side has
even 3-adic valuation.

## Why the conductor cutoff is linear in B

For a fixed actual branch n=dQ/D_tau, effective conductor c means
c=n/gcd(h,n). Hence c divides n, and h=(n/c)ell with (ell,c)=1.
Möbius inversion of the coprimality condition and the real symmetric
Fourier pairing give a bound proportional to

\[
\frac{2^{\omega(n)}}n
 \sum_{\substack{c\mid n\\c\le B}}c\sigma_{-1}(c)
 =\frac{2^{\omega(n)}}n
 \sum_{\substack{c\mid n\\c\le B}}\sigma(c)
 \le B\frac{2^{\omega(n)}\tau(n)\sigma_{-1}(n)}n.    \tag{3}
\]

The factor B, rather than B^2, uses the true restriction c|n. The argument
works uniformly with a finite Fourier cutoff: the elementary partial sums
sum_{ell<=K}sin(ell theta)/ell have a uniform absolute bound5. One proof
splits at1/|theta|, paying1 below the split and at most pi by Abel summation
above it. The smaller pi/2 bound applies to the infinite symmetric limit,
not to every finite partial sum; confusing the two would invalidate an
explicit finite-cutoff constant, though not the logarithmic exponent.

## Exact weighted Euler factors

Put r(Q)=2^omega(Q), y0(p)=(p+1)/(2p-1), and A_Q=(gQ)^2-k0^2. After
pulling r(Q)tau(Q)sigma_-1(Q)/Q from (3), the sum of the two actual
tau branches at a split prime p has factor

\[
c_p=\begin{cases}
\dfrac2p\dfrac{a+2}{a+1}
  \dfrac{\sigma_{-1}(p^{a+1})}{\sigma_{-1}(p^a)},
  &p^a\Vert Q,\\[4pt]
\dfrac{8(p+1)}{p^2},&p\nmid QA_Q,\\[4pt]
1+\dfrac{4(p+1)}{p^2},&p\nmid Q,\ p\mid A_Q.
\end{cases}                                                    \tag{4}
\]

The shared-prime factor is at most4(p+1)/p^2 and hence no larger than
the generic factor. The generic Euler factor obeys

\[
1+\frac{8(p+1)^2}{p^2(2p-1)}\le(1-2/p)^{-2}.       \tag{5}
\]

After clearing positive denominators the difference in (5) is precisely
4(p^3+7p^2-8p-8)>0. At an exceptional prime, its Euler factor is

\[
E_p=1+\frac{p+1}{2p-1}\left(1+\frac{4(p+1)}{p^2}\right),
\quad
2-E_p=\frac{p^3-6p^2-8p-4}{p^2(2p-1)}.
\]

It is less than2 for all split primes p>=13, while E5=173/75. Thus the
exceptional factors cost at most(173/150)2^omega(|A_Q|), including the
actual small-prime exception. The established split-prime Mertens bound
then makes the entire d-sum at most a constant times

\[
\frac{\tau(Q)\sigma_{-1}(Q)r(Q)}Q\,
 \tau(|A_Q|)(\log v)^2.
\]

Use sigma_-1(Q)<=1+log M, r(Q)<=tau(Q), and
tau(|A_Q|)<=tau(|gQ-k0|)tau(gQ+k0). Hölder with exponents(2,4,4) and
(2) with k=4 give

\[
\sum_{Q\le M}\frac{\tau(Q)^2\tau(|gQ-k_0|)\tau(gQ+k_0)}Q
 \ll(\log(2M))^{16}.                              \tag{6}
\]

There are only finitely many original g,e choices, and M is a constant
multiple of X. Combining (3)–(6), for v at most a fixed power of X,
gives the independently audited payment O(B(log X)^19), uniformly in
the two actual phases, the physical start, both endpoints and the finite
Fourier cutoff. With B=H/(log X)^21, this is O(H/(log X)^2), and hence
is smaller than the required H/log v budget for fixed v=X^beta.

The remaining high effective conductors must still satisfy the signed
one-sided estimate. No bound on them follows from this payment.

The proof actually yields a useful stronger norm. If L_q(T) denotes the
entire signed low-conductor contribution at fixed original row norm q,
including every g,root,Brun divisor and h<=T, then

    sum_q |L_q(T)| << B(log X)^19.

Indeed the estimates above take absolute values branch by branch
before summing the positive majorants over q. No cross-q cancellation
was used for this payment. This stronger form remains true at the
convergent Fourier limit and is used in the separate empty-q
negative-variation audit.
