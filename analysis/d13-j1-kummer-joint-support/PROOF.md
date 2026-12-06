# D13 owner-31 Kummer support and joint square criterion

Work in the genuine reduced owner-31 stock M for receiver 1694572635, j=1, state 1. The native (633313,17) band and its two original signed square equations retain their exact endpoints and literal quotient. The factor probes in this certificate returned unit gcds on M. The forced cofactor and native singleton are still open, and the original ledger contains 44 open keys.

## A factorization-free split-support certificate

Every prime p of M has exact order 5168 for 3. Put K(X)=X^17-3. On the native singleton the square gate forces p=188 modulo 289; on the forced cofactor lane q=1 modulo 289. More generally, for any prime p of M and any root alpha of K in an algebraic closure, Frobenius sends alpha to

    alpha^p = 3^((p-1)/17) * alpha.

The multiplier is 1 precisely when p=1 modulo 289. Otherwise it has order 17, since the order of 3 is 5168 and p=1 modulo 17. Thus K splits into 17 distinct linear factors at high-depth primes, and is irreducible of degree 17 at low-depth primes.

Let f be an integer polynomial reduced to degree below 17. Write c for its coefficient content, and N(f) for its resultant with K, equivalently the determinant of multiplication by f in the Kummer algebra. At a low-depth prime the exact valuation identity is

    v_p(N(f)) = 17*v_p(c).

After dividing by the common p-power, the primitive part is a nonzero element of the residue field, so its multiplication determinant is a unit. At a split prime, the norm valuation is the sum of the 17 evaluations' valuations. The roots lift separately because K' is a unit there. These statements include repeated prime factors of M.

A reusable exact split test is to form D=gcd(M,N(f)) and C=gcd(M,c). Complete the prime-power support of a divisor d of M by taking sat(d)=gcd(M,d^bit_length(M)). Then

    H = sat(D)/sat(C)

is an exact divisor of M supported entirely on high-depth primes. It captures precisely the primes where some component of f vanishes and the coefficient vector does not vanish in full. If H is nonunit, M=H*(M/H) is an exact coprime split and all native low-depth factors stay in M/H. For an integer f with known nonzero content, the stronger test after dividing by its full integer content is gcd(M,N(f/c)). It detects any split valuation in excess of the common content valuation. A unit test for one f leaves the untested support open.

M itself is composite by the replayed base-2 Fermat witness. M=222 modulo 289 ensures genuine low-depth support exists, since a product of factors all equal to 1 modulo 289 would equal 1 modulo 289.

## Norm-one probes and exact controls

In the algebra X^17=3 let zeta=3^304 modulo M. It has exact order 17 at every stock prime. The element beta=(X-1)/(zeta*X-1) has norm 1 by cyclic reindexing of the factors. The inverse of the denominator is the finite geometric sum divided by 2. At a low-depth prime beta is not constant, by comparing the constant and linear coefficients in X-1=c(zeta*X-1).

There the norm-one group has order Phi_17(p). Its factor of 17 occurs once. Every other prime divisor is 1 modulo 17, since the order of p modulo such a prime is 17. Thus for an exponent e supported on primes outside 1 modulo 17, beta^e cannot be 1 at a low-depth prime. Otherwise the norm-one order would divide 17 and beta would lie in the base field. This gives an all-components high-only norm test, including any high prime where beta^e-1 has full coefficient content.

The replay uses half and all of q0-1 as exact norm-one exponents, where q0=290232266016971801777 is the certified projected prime from the forced lane. Those exponents meet the prime-support hypothesis by its explicit factorization. The genuine stock results are units. Six other probes use the Frobenius defects (X-b)^M-X^M+b^M and the partial-component norm/content criterion. All six norm gcds are units on the genuine M. These probes use M itself as exponent and do not raise an earlier smooth-tail cutoff.

The control adjoins q0^9 and the removed genuine primitive low-depth prime 149873, using explicitly CRT-lifted roots of unity. For half the exponent exactly seven components vanish at q0, each to valuation one. The norm gcd is q0^7 and the coefficient gcd is 1. Saturation recovers q0^9. With the full exponent all components at q0 vanish and the partial test becomes empty, while the all-components norm-one argument still isolates q0^9. This checks the distinction between a nonzero proper ideal and a full-component zero.

A short, primitive degree-16 polynomial in the receipt annihilates the supplied root at q0 and has coefficient height 9. Its exact integer norm is 97*q0, checked using an independent determinant. It has genuine stock gcd 1. Scaling it by 149873^2 gives exact low-prime norm valuation 34; dividing content removes that low prime. This provides a compact control for the valuation and complement criteria.

The short witness mechanism is complete in a finite box for an individual forced-lane split prime. Its upper endpoint is below 17^17, so by pigeonhole two vectors in the 17-dimensional coefficient box [0,16]^17 have equal evaluation at a root. Their difference gives an annihilator of height at most 16. Dividing its integer content preserves the root since the target prime exceeds 16. Even identifying each nonzero vector with its negative gives 32636755824132221485912336 box candidates before primitive normalization. No box scan was run. A compact annihilator whose norm actually meets the reduced stock, or a certified factorization of its high component, remains a missing input.

## Two equations at the same component

Given reduced polynomial residuals f and g, the prime support of simultaneous vanishing at one Kummer component is exactly

    gcd(M, N(f), N(f+g), ..., N(f+17*g)).

In a splitting field N(f+T*g) is a product of 17 linear polynomials in T. It is identically zero modulo a prime if and only if at least one factor is identically zero, meaning f and g vanish at the same root. Its degree is at most 17, so the 18 indicated evaluations detect the coefficient ideal. The Vandermonde determinant is a unit modulo M since every stock prime exceeds 17. Equivalently this detects failure of the map sending (u,v) to f*u+g*v in the residue algebra to be onto.

For an exact adverse control, take square residuals (1+F)^2-1 and (1+F(zeta X))^2-1 using the short polynomial F at q0. Each norm vanishes, but the first residual vanishes only at component 0 and the second only at component 16. The joint gcd is 1. Replacing the second residual by (1+2F)^2-1 produces a shared component and joint gcd q0. Both controls concern the projected q0 field.

At a genuine native low-depth p, a square root of a scalar in the Kummer field is itself scalar because the extension degree 17 is odd. More precisely, if a reduced polynomial f satisfies f^2=c modulo p^h and v_p(c)=2t<h, then every nonconstant coefficient of f is divisible by p^(h-t). Divide by p^t and lift the scalar square root uniquely; the complementary linear factor is a unit. If c=0 modulo p^h, all coefficients of f are divisible by p^ceil(h/2). An odd valuation below h is impossible. This applies independently to both literal radicands, and supplies an exact coefficient-content obstruction to proposed nonconstant Kummer square-coordinate formulas.

The calculation requires integer k=N/(E*p) before assigning C-(g*k-13*H*E*p)^2 and C+52*A-(g*k-13*H*E*p)^2. The certified projected native prime passes the tested local square gates and has nonzero literal N mod (E*p). The graph of local or norm conditions does not supply an actual native factor or an integer quotient.

## Offline replay

Use Python with GNU libgmp and the pinned dependency directory. The preceding stock, packing and forced-lane products are not recomputed. The reader replays both signed Gaussian identities, heads, ordinary height and all 49 exact and 42 inert conditions on both original anchors.

```sh
sha256sum -c SHA256SUMS
(ulimit -v 393216 && python3 -I -B replay.py /path/to/dependencies) | cmp receipt.json -
```
