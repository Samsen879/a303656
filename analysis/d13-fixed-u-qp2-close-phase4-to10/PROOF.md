# Fixed-U D=13: the lower qp2 singleton branch

## Exact scope

Use the original seven-row receiver with tag 1694572635 on the positive
trace R, negative L, high-t bridge in the 192-bit complement sector with
blocks 34 and 36 absent from k. Preserve the exact ordinary-height interval
[EL,EU], H=f[34]f[36], e=N/k, d=He and t=gk. The source square equations are

    L^2 = sigma - (g k - 13 H e)^2
    M^2 = L^2 + 52 A.

Let R_stock mean the residual divisor inventory, to distinguish it from
the source trace R. The byte-pinned predecessor has
N=f[28] P R_stock, gcd(P,R_stock)=1, and the prime f[28]>EU. It certifies
q=797493430081, p2=18989666581892763852612577 and
p3=55432752090077377, all multiplicity one in R_stock. Put F=q*p2 and
R'=R_stock/(q*p2*p3). Every prime of R' is at least B=296728550909.
The predecessor excludes pure residual multiplier F and simultaneous
p2,p3. Since F*B^2>EU, an actual candidate in this branch must have exactly
one extra prime ell|R', and e=F*s*ell for s|P. The upper bound on s is
floor(EU/(F*B))=1375816987. The actual prime-power inventory gives 154
distinct possible s. Previous work excludes j>=11; this increment only
builds the projected addresses in j=1,...,10.

## Exact order and quotient test

Each residual block i=29,30,31,32,33,35 has a certified exact order M_i
of 3 for all its primes. Remove q,p2,p3 from these blocks. Every actual
ell in its assigned block remains 1 mod M_i. Intersect that condition
with the exact Hensel/CRT phase for e and the interval

    max(B,ceil(EL/(F*s))) <= ell <= floor(EU/(F*s)).

The Hensel condition comes from both original radicands, since in the
depth range of interest g and 52A are divisible by the phase modulus.
The two representatives e=1 or 17 mod 96 retain the original signed
phase. Where the block order contains 17 or 19, reduce both original
square equations using ell=1 at the relevant prime. For v17(e)=1,
the normalized second radicand is divided by 17^2 before the mod-17
test. All tests and endpoints are evaluated at exact integer precision.

The test for a projected progression uses the exact product modulo its
assigned residual block. When a product has nonunit gcd, the native
worker lists every individual nonunit gcd, using only blocks whose
product gcd is nonunit. For any term x, put d=gcd(x,R'_i).
The only viable case is d=x: if d<x then x does not divide its block.
When d=x, x>=B and x<=EU/F<B^2 imply that x is an actual prime divisor
of the block. The checker then reconstructs the literal divisor e and
quotient k, checks signed height and both original square equations.
No factoring of the block is required for a candidate.

A stronger sufficient test gives automatic primality of every nonunit
hit in a fixed (s,i) pair. If floor(EU/(F*s))<B*(M_i+1), a nonunit hit
x has some prime divisor ell of the block with ell≡1 mod M_i. Since
x≡1 mod M_i, x/ell≡1 mod M_i. If x/ell>1, then x>=B*(M_i+1), a
contradiction. Thus x=ell. Uniformly this applies for s>=561788, and
several blocks allow smaller s. The control uses the literal certified
q in block 29. A product window recovers q itself, while q*(M_29+1)
has the same order residue and has a proper gcd q with the modulus q.
The latter exercises the quotient distinction at the limiting size
for that prime.

## Complete disjoint coverage

The original-coordinate sieve for the 154 s gives 2043 labelled lanes
and 10,669,054,015,119 projected addresses. An address may belong to
more than one label; the counts include labels. The certified disjoint
partition is:

    full families with one of the four named known prime factors
    4269313, 5302369, 5641553, 23229617 : 124 lanes / 8,766,111 addresses

    all other (s,i) pairs satisfying the automatic-hit condition:
    1501 lanes / 8,106,266,609 addresses

    complementary (s,i) pairs for j=4,...,10:
    292 lanes / 16,613,718,597 addresses

Every tested lane product has unit gcd. The first partition has
5,4,4,2 known parts respectively and no duplicate family. Taken together,
the partitions prove no candidate at any j>=4 in the F branch, and close
135 of the 154 known s outright. Of the 135, 59 already have no lane
after projection.

The exact remainder is 126 lanes over 35 (s,i) pairs, only j=1,2,3,
over the following 19 known parts:

    17,97,193,289,769,3281,6529,9809,13073,16417,
    55777,55969,74593,110993,111361,149873,166753,222241,443713.

The verifier prints the complete associated block projection and the
10,644,325,263,802 projected addresses still unchecked for divisibility.
These survivors of necessary tests are not integer candidates certified
by all equations, and the two-factor qp3 branch is outside this new result.

The original two seven-row anchors, tags 1694572635 and 337744603, are
reconstructed with both signed Gaussian identities and their exact
difference, ordinary height, both heads, all 49 exact valuations and
all 42 inert checks. The genuine in-height qp3 divisor negative is
recomputed using the two signed integer radicands and local controls.
The full j=46 layer and the old large j=47,48,49 layers are not rerun.

## Further necessary 17-adic cut on the exact remainder

Of the 35 unresolved (s,i) pairs, 21 have 17 in the certified order.
Exactly three have a zero normalized radicand at 17. All three are in
block 31, for s=97,16417,55969. The two residues are (0,8) and e is a
17-adic unit. Since 17^2 divides N, modulo 17^2 the first radicand reads

    L^2 = sigma - (13 H F s)^2 ell^2.

Its derivative is a unit modulo 17 at ell=1. Consequently there is
exactly one compatible residue modulo 17^2, namely 86,171,86 in the
order above. For a square, a zero residue modulo 17 must vanish modulo
17^2. At modulo 17^3 each of these lifts gives precisely nine residue
classes passing both squares. The other radicand is a square unit
since it is 8 modulo 17. Checking the original trace modulo 17^3 and
intersecting these classes with the 126-lane remainder removes
696,482,876,152 projected addresses, leaving 9,947,842,387,650.
These are still projected address counts, pending the actual divisor
test. The computation does not change the 19 known parts or 35
known-part/block pairs.

For the same sector, (gN,13H,sigma,sigma+52A)=(25,13,20,20) mod 32.
For either phase side the original trace is 12 mod 32 and both
radicands are 4 mod 32. Their valuation at 2 is exactly 2, with
square units 1 mod 8. No finer 2-adic square test can narrow this
remainder.
