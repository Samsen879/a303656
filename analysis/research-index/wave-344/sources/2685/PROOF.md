# Actual fixed-U D-13, (17,31)

Frozen Samsen879/a303656 main 21ca85cc4eb2058ea165ceedabeb60425532a54d.
This closes the last open pair of the original positive-R, negative-L,
high-t low qp2 ledger at the frozen U. The actual residual block is
3635 bits and of order 5168. This original signed ledger defines the
scope of the closure.

## Genuine phases and endpoints

| j | Side | Raw start a | Raw step b | Raw length n | Original all-depth count |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 23508775462737720785 | 279072 | 1811676306487 | 321361650816 |
| 1 | 17 | 23508775462737694945 | 279072 | 1811676306487 | 321361650818 |
| 2 | 1 | 23508775462737813809 | 2511648 | 201297367388 | 35706850091 |
| 2 | 17 | 23508775462738718209 | 2511648 | 201297367388 | 35706850091 |
| 3 | 1 | 23508775462748697617 | 22604832 | 22366374154 | 3967427790 |
| 3 | 17 | 23508775462752950881 | 22604832 | 22366374154 | 3967427789 |

The authentic frozen sources reconstruct the six progressions
ell=a+b*x with 0<=x<n. For e=F*17*ell and F=q*p2, both ends are
checked against the original e bounds and the rational quotient
constraints lo*e_max<=N<=hi*e_min. The predecessor signed-real
endpoint inequalities also replay. A whole-ell hit would be tested
using exact e|N, actual k=N/e, and both original oriented squares
at the true height.

All steps are multiples of 17 and 19. The original exact normalization
gives v_17(e)=1, and original square valuations 0 and 2 with unit
digits 9 and 2 at 17. In fact N has valuation 2 and for e=17*u,
R=17*(g*(N/17^2)/u-13*H*u); u modulo 17 is fixed by the phase.
The two original reductions at 19 are fixed square units 11,11.
These gates are valid at whole depth without a terminal exception.
The old 11/41 gate is kept, with the original nonzero requirement
at 41. Independent counts per physical phase sum to 722071857395
over the frozen all-depth ledger.

## Exact selector and both independent paths

Use P=1293017=11*41*47*61 and Q=26381=23*31*37.
There are 11520 left offsets and 960 right offsets. The verifier
checks literal intersections of all original 11/41 columns with
the 47/61 reads and their finite first and last indices. It derives
the right offsets from the original square equations. All extra
primes are below the genuine residual prime floor, and all required
raw step inverses are checked. Four further filters use 79,97,89,67.
Eight disjoint slices of 1440 left offsets per phase give 48 windows.

The forward representative is r+P*((t-r)*P^-1 mod Q), and the
transpose representative is t+Q*((r-t)*Q^-1 mod P). Each is lifted
by PQ within the original finite interval. Forward gates act on ell,
and a balanced exact integer product tree is reduced in chunks.
Reverse gates act on independently converted index classes, with
reduction after every factor. A third independent arithmetic check
counts each CRT visit using complete cycles and binary search on
the remaining cyclic interval.

The raw starts and actual factors exceed 2^64. The worker stores
the immutable origin a in GMP, verifies that b*(n-1) fits an
unsigned machine word, and only then uses word-sized increments.
Forward modular filters use a mod p plus the increment mod p.
Each product factor and any exceptional gcd uses the full GMP
integer a+b*x. A short independent nonunit control at a=2^64+5
checks both paths, one actual terminal atom in that control and
decoded gcd hits. That control is separate from the original
six-phase exclusion.

Both paths agree on every full residue, count, index sum, and hit
list on all 48 actual windows. Their visit and factor counts are:

| j | Side | CRT visits | After all four added gates |
|---:|---:|---:|---:|
| 1 | 1 | 587366362 | 1808883 |
| 1 | 17 | 587366010 | 1811499 |
| 2 | 1 | 65262838 | 201648 |
| 2 | 17 | 65262783 | 201157 |
| 3 | 1 | 7251030 | 22277 |
| 3 | 17 | 7251251 | 22446 |

All 48 actual gcds and the combined gcd against the genuine residual
modulus are one. The 1319760274 prefilter visits and 4067910 product
factors count the tested mask. The original all-depth ledger cut is
722071857395, leaving zero open addresses in this signed fixed-U
low-qp2 ledger.

Combined residue SHA-256 on canonical lowercase hexadecimal without
prefix or newline:
b2aed4744de6e8e567acc3a33ba738ce504619c76645b8f046f5acbd9ad58d2c.
Full exact receipt SHA-256:
1479e613caa58fcd800f8269276aef754c143d3f8cdaafff19489cbc28a47e07.
The receipt includes the actual modulus and every complete residue.

Both genuine seven-row anchors 1694572635 and 337744603 replay
ordinary height, both original heads, the signed Gaussian norms
and their difference, all 49 valuations and 42 inert checks.
The genuine qp3 divisor
6065816916062199861209125813070686788456503315399162885777
again produces two signed integer nonsquares in the original
difference tests.
