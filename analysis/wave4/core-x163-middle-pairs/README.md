# CORE-X163 — A middle-modulus obstruction for the joint-orbit correction

A303656 remains unresolved. For the X160 joint-orbit correction on a balanced unextended 9/25 rectangle, the exact joint-period density correction can underestimate the negative contribution of a signed union of intermediate moduli by a factor tending to infinity. The raw discrepancy grows at least as \(\log n/\log\log n\). This is a fixed-target result for the specified union.

## Correction and signed partition

Write \(R_{ij}=n-9^i-25^j\), \(H_q=\sum_{ij}w_{ij}{\bf1}_{q\mid R_{ij}}\), and let \(r_q(n)\) be the exact complete joint-orbit density from X160. In additive characters, with \(e_q(x)=\exp(2\pi\mathrm{i}x/q)\), the identity is
\[
H_q=\frac1q\sum_{h\bmod q}e_q(-hn)
\left(\sum_i a_i e_q(h9^i)\right)
\left(\sum_j b_j e_q(h25^j)\right).
\]
Replacing each normalized factor by its complete-period counterpart gives \(Wr_q(n)\). Orthogonality is applied jointly at each modulus. In particular no multiplication of marginal local densities is used.

Partition the retained moduli in \([Y,4Y^2]\) into disjoint pairs \(\{p,p^2\}\) for the primes chosen below and the remaining moduli. For just the union of the pairs, the actual and corrected signed sums are respectively
\[
S=\sum_p(-H_p+H_{p^2}),\qquad C=W\sum_p(-r_p+r_{p^2}).
\]

## Primes and true heights

Take \(k=\lfloor Y^{1/10}\rfloor\) distinct primes \(p\equiv3\bmod4\) in \([Y,2Y]\) with \(\operatorname{ord}_p(9)>Y^{2/5}\). Such primes exist for all large \(Y\). The prime number theorem in the two reduced classes modulo four gives \(\sim Y/(2\log Y)\) inert primes in the interval. The excluded primes divide \(\prod_{1\le j\le \lfloor Y^{2/5}\rfloor}(9^j-1)\), whose logarithm is \(O(Y^{4/5})\), hence at most \(O(Y^{4/5}/\log Y)\) distinct primes in the interval divide it.

Put \(P=\prod p\) and \(M=120120P^2\). Choose \(n\in[M,2M)\) with \(n\equiv5775\bmod9240,\ n\equiv1\bmod13,\ n\equiv2+P\bmod P^2\). This is one CRT residue. Use the unextended rectangle \(0\le i<\lfloor\log_9(n/4)\rfloor,\ 0\le j<\lfloor\log_{25}(n/4)\rfloor\). All its residuals exceed \(n/2\). Each coordinate weight is nonincreasing, in \([0,1]\), and sums to half its coordinate length, as in X160. The initial weight in each coordinate is at least \(1/2\) by monotonicity. Thus \(w_{00}\ge1/4\) and \(W=\Theta((\log n)^2)\). The anchor \(R_{00}=n-2\) is positive and \(v_p(R_{00})=1\) at every selected prime. The moduli are allowed since they exceed or avoid all fixed excluded primes and the rectangle is unextended.

## Pointwise bound

For every actual cell, \(-{\bf1}_{p\mid R}+{\bf1}_{p^2\mid R}=-{\bf1}_{v_p(R)=1}\). Hence \(S\le-k/4\), including all other cells in the rectangle. Reduction of the complete \(p^2\) periods to the \(p\) periods gives \(0\le r_{p^2}\le r_p\). For each phase of 25 modulo \(p\), at most one phase of 9 hits, so \(r_p\le1/\operatorname{ord}_p(9)<Y^{-2/5}\). Consequently
\[
|C|\le kW Y^{-2/5},\qquad S-C\le-k/4+kW Y^{-2/5}\le-k/8
\]
for sufficiently large \(Y\), since \(L=\log n=\Theta(k\log Y)\). The corrected absolute mass is \(o(k)\); the actual absolute mass is at least \(k/4\). The normalized negative discrepancy is at least a constant times \(1/(L\log L)\). The selected moduli lie at polylogarithmic heights well beyond the early range of X160 and below its reflected range.

This refutes a uniform one-sided relative error bound by any fixed multiple of the corrected mass on this paired union. It does not bound the signed contribution from the remainder of the interval, or refute a bound for contiguous prefixes or global CE. There is no averaging over targets, assumption of a norm, or assertion about the full conjecture.
