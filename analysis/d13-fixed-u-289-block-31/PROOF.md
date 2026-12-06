# Actual fixed-U D13, (289,31)

Frozen Samsen879/a303656 main 21ca85cc4eb2058ea165ceedabeb60425532a54d.
The proof concerns the original positive-R, negative-L, high-t low
qp2 bridge. The target has the genuine residual block 31 of 3635 bits
and order 5168, with all six original labels (j, side) in
{1,2,3} x {1,17}.

## Choice from the five live pairs

With the same prefilter primes 11,41,47,61,23,31,37, all these raw
progression steps are prime to the combined period L=34111081477.
The original nonzero-square reading at 41 is used. The common number
of admissible classes per period is 11059200. In a phase of length n,
the floor(n/L) complete periods are exact and the last prefix
contributes between zero and at most 11059200. The resulting
bounds over the actual five pairs are:

| Pair | Lower prefilter visits | Upper prefilter visits |
|:---|---:|---:|
| (17,31) | 1282867200 | 1349222400 |
| (193,30) | 962150400 | 995328000 |
| (289,31) | 66355200 | 132710400 |
| (769,29) | 265420800 | 298598400 |
| (769,30) | 232243200 | 265420800 |

Thus the selected pair has strictly the lowest visitation workload
in this common recipe. This comparison makes no claim about a
different factoring method or universal wall-clock optimality.

## Exact local packing and independent product identities

Every raw phase is read as ell=a+b*x with 0<=x<n. The verifier
recovers the original start, step, length, side and signed height
interval, and checks the fixed square-unit 17/19 gates from the
original reads. Genuine ell are primes greater than the selected
small primes. Every extra gate therefore checks the necessary
reductions of the original two square equations at all allowed
unit classes.

Put P=1293017=11*41*47*61 and Q=26381=23*31*37. A mask of 11520
offsets modulo P is recomputed and matched as literal progressions
against the old 11/41 CRT, with the nonzero status at 41 kept.
The 960 offsets modulo Q come from the exact original reads.
The left mask splits disjointly into eight sorted 1440-offset
subsets. In each of the 48 labelled windows the worker stores
1440+960 mask indices instead of an expanded product mask.

For r in the left mask and t in the right mask, the forward
CRT representative is

    x0 = r + P*((t-r)*P^-1 mod Q).

The independent transposed representative is

    x0 = t + Q*((r-t)*Q^-1 mod P).

Both enumerate x=x0+PQ*h with h>=0 and x<n. The forward mode
tests four further gates at 79,97,89,67 as residues of ell and
accumulates exact integer chunk products before reducing.
The transpose mode uses the equivalent independently translated
index classes x=(u-a)/b mod p, then multiplies each factor
and reduces immediately modulo the block. Both use actual
machine-word-sized factors only after an exact range test.
The two modes agree as full residues, visit counts, selected
counts, index sums modulo 2^64 and hit lists on all 48 windows.
No comparisons in this run are sample-only.

A third arithmetic count verifies every full prefilter visit
count. For fixed left residue r, write x=r+P*h and bound h
from the actual endpoint. The set of allowable h modulo Q is
P^-1*(B-r), where B is the right mask. Complete Q cycles and
one circular interval in the sorted list P^-1*B give the exact
count by binary search. This verifies the interval endpoints
without enumerating the joint masks in Python.

## Exact result and preserved controls

| j | Side | Raw start | Raw step | Raw length | Visited | Product factors |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1382869144867105633 | 279072 | 106569194499 | 34550916 | 106345 |
| 1 | 17 | 1382869144867038449 | 279072 | 106569194499 | 34551108 | 106193 |
| 2 | 1 | 1382869144869245185 | 2511648 | 11841021611 | 3838886 | 12070 |
| 2 | 17 | 1382869144867968689 | 2511648 | 11841021611 | 3838811 | 11688 |
| 3 | 1 | 1382869144880966209 | 22604832 | 1315669068 | 426575 | 1327 |
| 3 | 17 | 1382869144883875793 | 22604832 | 1315669068 | 426438 | 1369 |

The full products have 238992 factors after the added gates out
of 77632734 exact prefilter visits. Every window has gcd one with
the true residual modulus. Exact recombination also has gcd one.
The original all-depth ledger cut is 42474815142 addresses, with
1074714310832 old-ledger addresses still open over four pairs.
The 238992 factors and the old-ledger cut have different meanings.

The recombined SHA-256 is
635169beb751490b8c43897bbfd90342b84178ec2576689e000f416a22391226
on canonical lowercase hexadecimal without prefix or newline.
The raw JSON receipt SHA-256 is
bf38aaf2a6400be214af5437ca5d54975638d2c0784a86a5ec303ae1178d1256.
It contains all full residues and the actual residual modulus.
On a nonunit gcd, the worker enumerates literal gcd hits, and a
whole-ell hit would be checked against e divides N, k=N/e,
the actual height constraints and both signed square equations.

The earlier source rebuilds the two authentic seven-row anchors
1694572635 and 337744603 with ordinary height, both heads, both
signed Gaussian norms and their difference, all 49 exact
valuations and all 42 inert conditions. The genuine qp3 divisor
6065816916062199861209125813070686788456503315399162885777
again gives two signed integer nonsquares. A new short
enumeration also verifies both CRT paths and a nonunit gcd
with actual decoded index hits against elementary integer loops.
