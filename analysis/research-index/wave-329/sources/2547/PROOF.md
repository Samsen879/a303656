# D=13 fixed-U primitive-order divisor gaps

## Result and scope

This certificate concerns the original receiver with U mod 2^32 equal to
1694572635, on its inherited ordinary-height bridge R>0, L<0, high t=gk.
Both original seven-row anchors (tags 1694572635 and 337744603) are
rebuilt and checked for ordinary height, both heads, the signed
Gaussian identities in orientation 3−2i and their difference, all
49 exact marked valuations, and all 42 inert nondivisibilities.
The original odd control and the separate shallow nondivisor control
are also replayed.

Let N0=S/g and let f[i] be the original, zero-based pairwise coprime
stock, with product N0. If a native solution exists anywhere on the
bridge, there is an i in {28,29,...,36} with

    min(gcd(k,f[i]), f[i]/gcd(k,f[i])) > 269517888.

The alternative in which every lesser side is at most this value is
fully excluded. This permits both small-factor directions on each
block and applies in every phase of the stated bridge.

## Factor gap certificate

Write E_i for the common multiplicative order of 3 at the prime
factors of f[i]. The checker verifies f[i] | Phi_{E_i}(3) and
gcd(f[i],E_i)=1, with E_i respectively

    912, 2448, 2736, 5168, 7344, 8208, 15504, 46512, 139536

for i=28,...,36. Indeed the roots of X^{E_i}−1 are simple
modulo such primes, so a Phi_{E_i} root has exact order E_i.
Therefore a prime factor is in the progression 1 mod E_i.
Also f[26] is prime by the added recursive Pocklington certificate,
so a genuine split of that stock block is impossible.

The first possible prime in the nine exact-order progressions is
16417. Choose C=16417^2−1=269517888, below the product of any two
possible prime factors of a lesser side of one of these pieces.
For each i the verifier tests just p=1+j E_i with p<=C.
The cheap necessary pow(3,E_i,p)=1 test precedes exact division of
f[i], and all actual hits are trial-division certified prime.
Exactly two hits occur, 1326817 in f[29] and 2084833 in f[33], each
to exact exponent one. These are literal factors of the frozen
stock. Every other unresolved prime factor of the nine blocks
exceeds C. The search is bounded by the one-prime complement
criterion and requires no factorization of the residual blocks.

It follows that if every lesser side is at most C, all unresolved
blocks other than 29 and 33 are empty or full in k. At each of
29 and 33 there are exactly four allowable choices for the portion in k,
in code order [1, small_prime, block/small_prime, block].
Block 36 is empty since hi<f[36]. The four combinations with no
partial split belong to the preceding frozen whole-block theorem.
This checker constructs only the twelve new combinations with
at least one genuine split. These combinations are pairwise
disjoint because gcd(k,f[i]) recovers each literal local choice.

## Exact bridge join and terminal square check

For each of the twelve cases and each empty/full selection of the
other large blocks, let p be that product. The allowed remaining
small prime product s must obey

    ceil(lo/p) <= s <= min(product(f[:18]), floor(hi/p)).

Exact bitlength inequalities reject some products before big-integer
multiplication. A sorted meet-in-the-middle publishes the full
joint counts. The small inputs are primes, including the authentic
exponent capacity two of 17. The stock is pairwise coprime, so there
is one construction per k. In particular each calculated complement
d=N0/k is exact. The two original square reads are

    sigma−(g k−13d)^2,  sigma+52A−(g k−13d)^2.

The wheel takes each read at the same k,d. All 171652 new literal
height-compatible divisors, including 18959 shallow-phase divisors,
fail a necessary original square test. No sign choices or Gaussian
coordinates are inferred from modular data. An explicit nonshallow divisor fails at modulus 81 with residues
(15,15). Its k SHA is
9f979df676df3dea0496c1ae74b00e9d10ebe72acb62ec56fa9951d319f1d27d.

## Independent small complementary sector

If blocks 34 and 36 are both absent, let n=N0/(f[34]f[36]).
Then the literal complementary integer e=n/k is bounded by
ceil(n/hi)<=e<=floor(n/lo), with both endpoints of bitlength 192.
Let P be the product of the first 28 stock blocks (now certified
prime powers). If e only contains factors from P and the two newly
extracted primes, it has the form e=s*r with s|P and
r in {1,1326817,2084833,1326817*2084833}. The case r=1 is covered by
the old theorem. Independently joining the other three complementary
forms finds respectively 599, 597, 342 literal in-height divisors,
and these counts agree with the direct construction filtered for the
absence of block 34. The double split gives an actual shallow
negative with k=289 mod 864. It passes the earlier wheel entries and
has original square residues (11,29) mod 31, both nonsquare. Its k
SHA is 336f089d04e633124544e9d7f66e8129ce123da441d248c03413ccb9ad0d0b2e.
Consequently, a native solution in this sector
would need a prime >269517888 in the reduced complement e, from an
unresolved block. In particular e/gcd(e,P*1326817*2084833) must exceed
269517888.

The c=289 first stratum already requires both sides of the cut in the
highest block to exceed C. This proof leaves that stratum and all
other cases with an interior split above C open. No new native
integer is claimed.
