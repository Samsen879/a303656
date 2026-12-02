# D=13 fixed-U 192-bit complement: elliptic prime certificate and order-factor extraction

The scope is the original fixed receiver tag 1694572635, on the
R>0, L<0, high-t bridge t=gk, restricted to the sector where the
zero-based inventory blocks f[34] and f[36] are absent from k.
The package rechecks the original bridge endpoints. It reconstructs
both genuine seven-row anchors, tags 1694572635 and 337744603, and
checks ordinary height, both heads, both original Gaussian products
and their signed difference, 49 exact valuations and 42 inert
nondivisibilities. It also replays the original odd and shallow
nondivisor controls.

Put H=f[34]f[36], N=N0/H, e=N/k. Thus d=H e and the true bridge has

    ceil(N/hi) <= e <= floor(N/lo), e | N,
    R=g(N/e)-13H e,
    L²=sigma-R², M²=sigma+52A-R².

The two integer bounds are

    6052340913597920775225260228174851431103096879347420921089
    6182504721181719864649965336131991909024182184542026695705.

## Block 28 is forced into k

The embedded 11-step elliptic certificate proves the literal 321-bit
f[28] prime. Every certificate step has n, a, b, affine point P and
an already proved prime q. It verifies gcd(4a³+27b²,n)=1,
P on y²=x³+ax+b, and [q]P at infinity, using only integer arithmetic
mod n with unit denominators. If n were composite with least prime
divisor p, the operations would reduce to an elliptic curve over
F_p. The reduced point would be affine and have exact order q,
whereas Hasse gives #E(F_p) <= (sqrt(p)+1)^2 <= (n^(1/4)+1)^2.
The verifier's integer bound on q makes this impossible. The chain
ends at 201233, verified by trial division. The primality proof does
not rely on the curve-search method or on probable-prime tests.

Since e< f[28], the block f[28] is absent from e and enters k
in full everywhere in this sector.

## Reusable extraction by a known common order

For each remaining block F, first remove any previously certified
small factors. Its primitive order M is checked by F | Phi_M(3)
and gcd(F,M)=1. Every prime p|F has p=1 mod M. Write
L_B=lcm(1,...,B). If (p-1)/M divides L_B, Fermat gives
2^(M L_B)=1 mod p. Hence the integer GCD

    h = gcd(2^(M L_B)-1,F)

extracts a certified divisor without enumerating candidate primes p.
If the same GCD is one on the residual block F/h, then every prime p
of that residual block satisfies (p-1)/M not dividing L_B. This
conclusion allows arbitrary products and repetitions of residual
primes in e. No inference of primality is made from a trivial GCD.

The actual exact GCDs, each verified modulo the original F, are

    i   M       B      h
    29  2448    50000  689735055169
    30  2736    50000  1
    31  5168    50000  1
    32  7344    50000  1069228162081
    33  8208    50000  1
    35  46512    3000  3650447809

The three nontrivial factors are proved prime by trial division,
occur exactly once, and have the stated exact order of 3. The
certificate verifies gcd(2^(M L_B)-1,F/h)=1 in each block.

## Exact new divisor enumeration

Let P be the first 28 certified prime-power factors times the five
extracted primes (including 1326817 and 2084833 from the predecessor).
Every e|P in the interval is checked by joining two sorted lists of
bounded prime products within the exact quotient interval for each
of the five-prime masks. The four masks with no new prime use the
previous whole/split certificates. The 28 new masks are disjoint
and give 3598 literal complementary integers, 401 with shallow
k=289 or 305 mod 864. All 3598 fail the necessary simultaneous
square wheel, at the two source radicands for that same e.

For a literal shallow negative the complement is
6116955698884830044389284685668756957003304368087513382769.
It contains 689735055169, is an exact divisor of N in the stated
interval, and gives original square residues 12 and 30 mod 31, both
nonsquares. Its k SHA-256 is
889e2b0c939dd47e56f6545cfd2c80d9742e73c889816266790c24ed668d0e91.

## Support exclusions on the six residual blocks

For any live e let s=gcd(e,P) and r=e/s. Let J be the nonempty set
of residual indices among {29,30,31,32,33,35} that contribute to r.
If every member of J has common order divisible by m, then r=1 mod m.
For m=9 or 27, the two radicands accordingly reduce to their
values with R=-13H s, since g vanishes. This fixes the read modulo 9
if J omits 31, and modulo 27 if J is contained in {32,33}.
The read at 19 is fixed if J omits 29 and 32 and uses
R=gN/s-13H s mod 19, with inverses computed modulo 19.

If J omits 30 and 33, r=1 mod 17. Write j=v17(s) in {0,1,2},
s0=s/17^j, T0=g(N/17²)/s0, and D0=13H s0 modulo 17.
At j=0 the read uses R=-D0, and at j=2 it uses R=T0. At j=1,
the first radicand is the unit 9 mod 17. For the second,
(sigma+52A)=289 mod 17³ and R/17=T0-D0 mod 17, so the
quotient by 17² must be a square 1-(T0-D0)² mod 17.
The checker compares these projections with direct integer
radicands on literal control divisors for every residual support.
These local controls are allowed to have other heights.

In particular when s=1, the read at 9 fails unless 31 participates
and the read at 17 fails unless at least one of 30 or 33 participates.
This excludes every one-block support for this known-factor part,
independently of the size of its primes.

For the subrange r>=s, the necessary s cap is floor(sqrt(e_max)).
The certified prime-product stock contains 58241 possible s through
that cap. The four projections above reduce 3669183 pairs
(s, nonempty residual support) to 2089130 such pairs. These counts
measure support labels through a specified height bound. They do
not assert the existence of an actual divisor for any surviving
label.

A true solution in the 192-bit sector must include a prime of one
of the six residual blocks. The new order and square conditions
restrict those primes and their support. Residual divisibility
and the full integer squares still need to be solved there.
