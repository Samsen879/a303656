# D=13 fixed-U low qp2, block 35 at s=769

Frozen Samsen879/a303656 main 21ca85cc4eb2058ea165ceedabeb60425532a54d.
The scope is the sole pair (769,35) in the actual original
positive-R, negative-L, high-t qp2 bridge. The checked residual
modulus has order 46512 and 21879 bits. Earlier pairs enter only
the accounting of the prior tally.

## Exact finite scope and modular projection

All three original raw phases have side 1 and are retained:

| j | Start | Step | Length | Projected terms |
|---|---:|---:|---:|---:|
| 1 | 519699847680962785 | 279072 | 40050061392 | 356821730 |
| 2 | 519699847682823265 | 2511648 | 4450006821 | 39646880 |
| 3 | 519699847697055937 | 22604832 | 494445202 | 4405222 |

The code reconstructs each raw finite progression from frozen
inputs and checks both original signed square coefficients at its
17/19 constant classes. Every original step is divisible by both
17 and 19, with nonzero square readings. The original 11/41
progressions are kept exactly. Let F=q*p2, e=F*769*ell, and
R=g*N/e-13*H*e. Reduce the square reads Sigma-R^2 and
Sigma+52*A-R^2 at 47 and 61, where the genuine ell is a unit by
the original least-prime bound. Enumerating the units against
both original square reads gives

    ell mod 47: 2,5,11,12,14,17,30,33,35,36,42,45
    ell mod 61: 1,2,8,16,22,27,34,39,45,53,59,60

These are necessary simultaneous classes. With raw phase
a+b*x, at each phase the 11/41/61 mask has width 960 and period
P0=27511. For each such raw index offset r and each admitted
47-class u, the new offset is

    r+P0*((u-a-b*r)/(b*P0) mod 47).

The 12 masks at period 1293017 are explicitly checked disjoint.
Each mask is compared to literal CRT on every original
progression, including starts, steps and finite endpoints. The
verified capacity schedule yields 6,1,1 windows per tile on the
three phases; the 36 tiles give 96 windows. The combined
projection tests exactly 400873832 labelled addresses. It
covers every genuine candidate in the old-ledger pair, which
contained 7981288411 addresses before the new necessary filters.

## Independent arithmetic and closure

The exact product-tree worker visits all selected offsets and
only those offsets. It checks that every literal factor a+b*x
fits an unsigned LP64 word by testing the final allowed index
bound before doing any machine-word multiplication. Up to 16384
listed factors are gathered in a chunk. A balanced product tree
in GMP integers multiplies the chunk exactly; leaves use
mpz_mul_ui. Reduce each integer chunk product modulo the actual
block, and multiply those residues modulo the block. The
congruence is the ordinary multiplicativity of reduction in
Z/MZ. This does not rely on a translation or interpolation
recurrence. Work is bounded by the fixed chunk size rather
than storing all the selected terms. The executed schedule had
24540 chunks in total.

The unchanged old folded interpolation engine independently
agrees on complete residues for these four native windows:

    (j,side,u47,offset)         terms
    (1,1,2,0)                   5456640
    (1,1,45,7349508628)         5456640
    (2,1,2,0)                   3303908
    (3,1,2,0)                   367097

All three literal phases also pass short exact direct-product
controls. A separate short native gcd recovery check includes
the known actual q at its exact address, once inside a full
block and once in a tail.

All 96 complete window products have gcd one against the actual
residual block; their exact recombination has gcd one as well.
This excludes every genuine ell for the specified pair. The
full residue SHA-256, using canonical lowercase hexadecimal
without prefix or newline, is
cb7dab048103b6f192f2ed92fd861841bbe8437bd2f5fc12b06052f3743be327.
The full receipt JSON hash is
45edc60bcbe832194426c3508b2bdf855ec2b404d8955e50c715e42dbdf5b2d6.
Each window includes the full residue, gcd, raw phase, tile,
offset, literal start, step, length, tested count and digest.

The prior ledger had 1125170414385 addresses over six pairs.
Removing all 7981288411 addresses of this pair leaves
1117189125974 over five pairs still open for true divisibility.
The cut is distinct from the 400873832 projected terms actually
multiplied here. The proof gives no divisibility verdict on the
remaining five pairs.

Any reported gcd hit would be localized to literal raw integer
addresses. A whole-ell hit is checked by exact integer e|N, the
reconstructed k=N/e, the original height bounds and both signed
square equations. No hit occurs on the 96 windows.

The two actual original seven-row anchors 1694572635 and
337744603 replay both original heads, ordinary height, signed
Gaussian norms and difference, 49 exact valuations, and 42
inert nondivisibilities. The literal qp3 divisor
6065816916062199861209125813070686788456503315399162885777
still gives two signed integer nonsquares.
