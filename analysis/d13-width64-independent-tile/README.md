# Width-64 deterministic audit of a bounded #3453 product

This audit uses one interior tile of the genuine phase-1348 parent 2652
for signed key (443713,17), state 1, owner-31 singleton. It keeps the
production width 64 and the 208-entry mask of the original parent,
with the exact rotation required by moving the origin. The full
stock modulus, original phase rules and original physical cuts come
from the already authenticated fixture in D13SharedBoundedTrace3453.zip
(SHA-256 31946e3a3d456034bee2c5fc95909f82b276517ead02ba942c454334d6b275f0).
The source fixture is copied byte-for-byte. The public sources are
the [original progression routines](https://github.com/Samsen879/a303656/blob/34e9a45740dab59c18303239e30d568f2b555aa5/analysis/d13-true-qp3-f20-fixed-u-closure/fast_progression.cpp)
and [#3453 shared suffix at b447bbf8a3fbaea9e282fbe3a4c6ca9b29d416e4](https://github.com/Samsen879/a303656/blob/b447bbf8a3fbaea9e282fbe3a4c6ca9b29d416e4/analysis/d13-shared-interpolation-phase1348/shared_suffix.cpp).

## Exact independent computation

In the original parent coordinate t, the candidate addresses are a+c*t.
For each original phase parameter mu and mask entry j they are indexed
by the progression t = w*mu+q*j+q*w*z for integer z. The checker computes
z's first and last values by ceiling and floor of the two inclusive
cuts, directly on these absolute progressions. It verifies distinctness
within and between phase cells and evaluates every admitted address
with a balanced integer product tree reduced modulo the stock.

The two chosen inclusive t endpoints are 2750891673 and 4817034404.
Both are actually admitted, in original mu=1661 and mu=3929 respectively.
The nearest admitted addresses outside are 2750881410 and 4817047295.
The exact physical denominator is e=E*(a+c*t), with inclusive cuts

    6052383213289466702471657753278968125708636150664326142737
    6052414983788115561671616493264926950607569121033421508465

inside the signed original bounds and with e = 17 mod 32. The source's
quotient hypothesis is ek=N for admission as a witness. This arithmetic
works on its projected addresses.

Write the new origin as a'=a+c*t0. The phase changes to
mu' = mu - t0/w mod q. Since q is a unit modulo w, the mask rotates
by subtracting t0/q mod w from every old mask entry. In fact if
t = w*mu+q*i = t0+w*mu'+q*i', then i = i' + t0/q mod w. Thus the
new local engine reads and the independent old absolute progressions
address the same set. The four translated phases stay disjoint.

For verification, the C++ comparison adds logging anchors around
the published reads and fringes. The checker assigns each already
enumerated absolute address to its bounded read or fringe, compares
every read to an exact scalar block product, checks every printed
fringe index and exact factor, and compares the final fold to the
tree over all addresses. No interpolation, factorial, packed
convolution, or denominator sweep is used to obtain the reference.

| Original mu | Retiled mu | Full width-64 reads | Leading fringe | Trailing fringe | Total |
|---:|---:|---:|---:|---:|---:|
| 1661 | 0 | 3 | 0 | 215 | 40151 |
| 3929 | 2268 | 3 | 107 | 107 | 40150 |
| 803 | 3439 | 3 | 166 | 50 | 40152 |
| 3071 | 1410 | 3 | 74 | 142 | 40152 |

All **160,605** addresses and all 12 complete block reads agree; the
combined product has gcd 1. Removing either included endpoint or
adding either nearest excluded address changes the residue. The full
trace binds the actual executed reads by SHA-256. expected.json also
contains all exact block and cell residues.

## Why two matching samples do not certify this product

For each local phase the translated block polynomial is literally

    F(X) = product over 0 <= v < d and j in J
             of (a' + c*(w*mu' + q*(j + w*(v+d*X)))).

Its degree is exactly d*|J| = 13,312 because the slope c*q*w*d is
a unit modulo the authentic stock. The checker verifies the actual
leading coefficient (c*q*w*d)^13312 is a unit. The forged polynomial
F(X) + X*(X-1) has the same degree and leading coefficient. It passes
points 0 and 1 exactly, fails point 2 by 2, and changes the whole
mu'=2268 cell fold. This is an explicit countercontrol in the
genuine modulus. Agreement on two fixed points cannot prove the
equality even with the degree and leading coefficient given.

A deterministic sufficient test over Z/MZ is agreement at K+1 points
with unit pairwise differences for polynomials of degree at most K:
the evaluation matrix has unit Vandermonde determinant. For genuine
random checking, the difference polynomial must be fixed before
drawing independent uniform challenges. If it is nonzero modulo M,
there is a prime power p^e dividing M under which some coefficient
survives. Divide its coefficients by their minimum p-adic valuation
v < e and reduce modulo p, obtaining a nonzero polynomial of degree
at most K. Any agreement modulo M implies a root of that polynomial
modulo p, and uniform sampling modulo M gives uniform residues modulo
p. Thus two independent checks miss with probability at most
min(1,K/p)^2 for such a prime. Fixed challenges, an adaptive
uncommitted polynomial, or the lack of a suitable verified prime
floor do not yield that quantitative guarantee. No probability
bound is used in the deterministic block audit.

## Replay

Use Python 3.10 or later, g++, and the GMP development headers.
Tested with g++ 14.2.0 and GMP 6.3.0.

    sha256sum -c SHA256SUMS
    python3 -I -B check_width64.py --expect expected.json

The check covers these 12 reads and all their clipped fringes.
The rest of the native phase remains outside this independent trace.
The Lean 4.28.0 draft is still uncompiled.
