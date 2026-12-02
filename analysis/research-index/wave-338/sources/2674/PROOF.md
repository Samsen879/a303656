# Actual fixed-U D=13, (769,30)

Frozen Samsen879/a303656 main 21ca85cc4eb2058ea165ceedabeb60425532a54d.
The sole target is the original positive-R, negative-L, high-t low
qp2 pair (769,30), on the actual 1351-bit residual modulus of order
2736. All its live signed phases have side 1.

## Scope and choice

| Previously open pair | Exact all-depth old-ledger addresses |
|:---|---:|
| (17,31) | 722071857395 |
| (193,30) | 192573280318 |
| (769,29) | 111738037746 |
| (769,30) | 48331135373 |

The chosen pair is smallest by the exact old tally. The common
seven-prime CRT prefilter visits 247992251 addresses for it,
below the certified complete-period lower bound 265420800 for
the next pair. The selection proof reconstructs all four prior
ledgers but computes products for the sole new target.

| j | Side | Raw start | Raw step | Raw length | Exact old all-depth count |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 519699847680815041 | 16416 | 680851043660 | 43020021606 |
| 2 | 1 | 519699847680902593 | 147744 | 75650115962 | 4780002405 |
| 3 | 1 | 519699847681099585 | 1329696 | 8405568441 | 531111362 |

## Original full-depth 17 gate

The original two oriented square equations are tested conditionally
on ell being the genuine divisor. Along the three raw progressions,
19 is fixed with square-unit readings. The old 11/41 CRT is kept
with its exact nonzero rule at 41. The old 17-adic test is retained
directly in the native products, using faithful disjoint cylinder
and terminal-atom data recovered from the frozen proof. The 54
ordinary classes are 6 modulo 17 and 16 at each of 17^3,17^5,17^7.
The two terminal root classes are 6418139883 and 557617558 modulo
17^8=6975757441. Disjointness and singleton status on each original
11/41 column are checked exactly.

For a terminal ell, let e=F*s*ell and take the exact numerator
Sigma*e^2-(g*N-13*H*e^2)^2. A zero numerator or an even 17-adic
valuation and a square unit is accepted. At phase j=2 the literal
ell=525759902091904897 has valuation 8 and digit 2 and passes;
ell=520894365967631809 has valuation 8 and digit 3 and fails.
There are 32,4,1 terminal candidates and 16,2,0 accepted terminal
atoms across the three original phases. Their union with the
ordinary cylinders independently recovers the old counts.

## CRT and exact independent products

Use P=1293017=11*41*47*61 and Q=26381=23*31*37. Intersect the old
literal 11/41 progressions with the necessary 47/61 reads to verify
the exact 11520 left offsets. Use the exact individual reads for
the 960 offsets on the right mask. Each phase has eight disjoint
slices of 1440 left offsets. The total 24 windows cover both actual
finite endpoints through 0<=x<n in ell=a+b*x. There are four extra
necessary small gates at 79,97,89,67. All new primes are below the
certified genuine residual prime floor and all required inverses
of raw steps are checked.

Forward CRT forms r+P*((t-r)*P^-1 mod Q) and traverses each lifted
progression through the original endpoint. It checks the gates
on ell, including the full-depth 17 sparse union, and accumulates
balanced exact integer chunks before reduction. The transposed
mode forms t+Q*((r-t)*Q^-1 mod P), uses independently transformed
index residue sets for every gate and cylinder and exact indices
for terminal atoms, and reduces after each factor multiplication.
Machine-word bounds are checked before evaluating integers.
The complete residues, both stages' counts, index sums and hit
lists agree for every window. A Python cyclic-interval binary
count independently checks all prefilter visit counts.

| j | Prefilter visits | After the four extra small gates | After original 17 depth |
|---:|---:|---:|---:|
| 1 | 220739618 | 679807 | 241891 |
| 2 | 24527543 | 75442 | 26910 |
| 3 | 2725090 | 8340 | 2971 |

All 24 complete window residues and the recombined residue have
gcd one against the actual residual modulus. The true candidate
is covered by the retained original gates and the new necessary
filters, so this excludes the entire specified pair. The 271772
product factors (763589 before the added full-depth check) differ
from the original tally cut 48331135373. The prior 1074714310832
addresses now leave 1026383175459 over three open pairs.

The combined residue SHA-256 on canonical lowercase hexadecimal
without prefix or newline is
c2e4d88602e37feafc9d1647f6f28be265ae439f3352a0ad1ca6ca0642f695eb.
The full receipts JSON SHA-256 is
f4d00f84091c874544e5788ed46b22aa43fa91687ce17a0e23c05d16313733e0.
Every window's complete residue and the actual residual modulus
are in that JSON.

The earlier frozen inputs replay both authentic seven-row anchors
1694572635 and 337744603 with their original ordinary height,
two heads, signed Gaussian norms and difference, 49 exact
valuations and 42 inert nondivisibilities. The actual qp3 divisor
6065816916062199861209125813070686788456503315399162885777
again gives two signed integer nonsquares. An additional short
nonunit fixture independently verifies the dual paths with one
terminal atom and exact gcd hits. On a nonunit result in the main
calculation, a whole-ell hit would require exact e|N, k=N/e,
original height bounds and both signed square equations.
