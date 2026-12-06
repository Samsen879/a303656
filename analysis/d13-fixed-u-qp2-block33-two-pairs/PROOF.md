# D=13 fixed-U qp2 on block 33

Frozen Samsen879/a303656 main 21ca85cc4eb2058ea165ceedabeb60425532a54d.
The domain is the original positive-R, negative-L, high-t qp2 bridge
on two formerly open pairs (6529,33) and (13073,33). They respectively
have literal (j,side)=(1,1),(1,17), with raw lengths 80192135484 and
40050061392. The actual residual block 33 has order 8208 and 4074 bits.

## Gate transfer and exact raw coverage

Write e=F*s*ell with F=q*p2, R=g*N/e-13*H*e. The original square
readings depend on e, so for units s and u=ell modulo 61 the admissible
u-set is obtained from the reference s0=769 by multiplying by s0/s.
The reference units are 1,2,8,16,22,27,34,39,45,53,59,60.
For the present two pairs, R is respectively 14/u-u and 40/u-40*u
modulo 61. The two readings are 13-R^2 and 17-R^2. Direct enumeration
of the original readings for every unit proves the claimed transfer.
All admitted reads are nonzero squares, so these same residue disks
pass the two square tests at all 61-adic depths. Genuine residual
primes exceed 296728550909, hence are units modulo 61.

Both raw steps are coprime to 11*41*61 and divisible by 19. The two
mod-19 reads at each constant raw residue are square units. Intersecting
the authentic CRT columns with these mod-61 classes produces 960
offsets modulo 27511 per phase. The verifier checks equality of all
literal CRT progressions, including their starts, steps, and counts,
then verifies consecutive window coverage of the raw intervals.

| Pair | Tested modulo 61 before the separate 17 gate | Exact joint 17/61 projection | Original all-depth ledger cut |
|---|---:|---:|---:|
| (6529,33) | 2798315225 | 996785461 | 5066992902 |
| (13073,33) | 1397552209 | 822089535 | 4178955151 |

Both full products, and each of their 23 window products, have gcd one
with the actual residual block. Hence all candidates surviving the
new necessary gate are excluded by exact divisibility. The first
column sums to 4195867434, while the two exact prior ledger cuts sum
to 9245948053. The old ten-pair total 1152006381449 becomes
1142760433396 over eight open pairs. The pair (769,33) remains open.

The second table column independently intersects the original frozen
17-adic square partition with the new 61 classes. Ordinary disjoint
17-adic cylinders are intersected by CRT. Only genuine singleton
terminal intersections are read at full 17-adic precision. On s=6529
the old rule has 54 residue classes and two terminal cylinders. Sixteen
terminal singleton addresses pass 61, and exactly one also passes 17
at ell=62237544506435809 with v17 of the exact positive numerator equal
to 8. Its gcd with the real block is one. For s=13073 the ten 17
classes all come from unit readings (after the original normalization)
and there are no terminal cylinders.

The combined exact product residue has SHA-256
52deec28519621a8beba20d0bc0ca730be91bd8242356bd91d3ee43bff9a07fe
on lowercase hexadecimal without prefix or trailing newline.
The pair hashes in the same encoding are
83f9f9fa0a9842686bd60f9d88646a8714a84f9a189335b2890dcfc5266e3022 and
6d9d53d0bf7d3d215f2399df7887cd96192680e33cbb6f712c403bcd971bfaee
in the order shown above. All 23 window digests are pinned separately.

## Exact window plan and work

The inherited 3599712-word input budget gives 128 words per coefficient
and a cap of 28122 coefficients per convolution. The actual peak sum
is 28122 or 3599616 words. The best full aligned geometry under this
rule uses D=16 and c=12761, with 5617085936 raw positions. All interpolation
denominators are strictly below the actual prime floor and are units.
At the same cap the period-451 mask would schedule 137 windows (91 and 46).
The chosen mask schedules 23 in 13 batches. Seven batches mix both
literal pairs with distinct masks; three others share data between
windows of s=6529. The shared shifts depend only on the modulus and
geometry, never on the choice of mask or progression.

A denser local intersection can cost more. On the all-unit s=13073
branch a flat combined 17/61 mask has verified width 9600 and would
schedule 5 windows. In the unchanged worker a window of width w
evaluates exactly w*(w+1) seed factors, so the flat mask would use
460848000 seed-factor multiplications, versus 7380480 in the 8
executed width-960 windows. This is an exact comparison of schedules
and seeding counts. The five-window alternative was not running.

| Precomputation | Separate windows | Shared batches |
|---|---:|---:|
| Shift preparations | 179 | 99 |
| Modular inversions | 292 | 162 |
| Inverse-kernel coefficients | 1456795 | 788755 |

The executed shared pass used 93.4148 child CPU seconds and 237892 KiB
peak child RSS. Work counts are checked separately from timing. Direct
short products on both literal progressions verify mask evaluation.
A nonunit gcd would be localized to a raw index before being checked
as an ordinary integer. For a whole residual hit the verifier requires
e divides N, constructs k=N/e, and tests both signed squares and
the original height bounds. No hit occurs in either pair.

Both original seven-row controls 1694572635 and 337744603 replay both
heads, ordinary height, both oriented Gaussian norms and their signed
difference, all 49 exact valuations, and 42 inert nondivisibilities.
The true qp3 divisor
6065816916062199861209125813070686788456503315399162885777
again has two signed integer nonsquares.
