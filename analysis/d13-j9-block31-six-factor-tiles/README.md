# Six certified block-31 tiles, original D=13 j=9 (1,17)

All six admitted consecutive factor tiles returned gcd 1 against the
authenticated block-31 modulus. The exact progression is
p(i) = 296728570193 + 93024 i. The union of the new factor indices is
[553648145,2164260881), representing 1610612736 progression addresses
from 51799293610673 through 201624932671313 inclusive.

Every main degree-16384 product matched the numeric product of four
complete disjoint index classes modulo 4 at degree 8192. Direct
scalar multiplication checked the first and last full groups of each
main product and each retile product. The complete retiling uses the
same exact interpolation engine with a different decomposition. A
nonunit would have stopped all further jobs and remained unsealed.
The proof inherited from the original factor cover excludes every
genuine candidate with a block-31 prime in these unit intervals.

All evaluations were serial. The child engine cap was 384 MiB of
address space and the complete run was protected by one 900-second
outer guard. Admission reserved at least 60 seconds per tile plus a
30-second safety margin, using four times the preceding measured
upper tile time if larger. The thirty evaluations took 82.702 s of
engine time. The six elapsed tile times total 85.580 s, including
retile and seam checks, with a maximum of 14.810 s for one tile.
Peak engine RSS was 250864 KiB. No degree-32768 job, native clip or
other stock-block job was started.

## Fold and scope

The inherited initial prefix, both earlier full tiles and shortened
final tile were authenticated before the run and again on each
read-only fold. The verified coverage is [0,2164260881) and
[3758096384,4016943376). The sole gap [2164260881,3758096384) contains
1593835503 factor addresses. Omitting new tile 2 reopens exactly
[1090519057,1358954513) in addition to that real gap. The whole-branch
gcd is null and the original signed window remains unresolved.

The exact combined product SHA-256 of the new six tiles is
512a2d8b5d4b50e577055393a769184d07c31b0e99ed764ed140ea61cbe05ce4.
Its gcd is 1. The fold SHA-256 is
89d45d9f931f753852687183826425a72e597e0934f829ea86c6bf556eefbbce.
The omitted-tile fold SHA-256 is
87ef60ae8f6d5ec934fffdadd8b8d74d8af8018cfe2089d97e61bd76fd710555.

The remaining block-31 factor gap admits five full degree-16384
tiles and one shortened interval [3506438161,3758096384) of
251658223 terms. These were not run. Even a completed block-31
smaller-factor branch leaves the distinct smaller-factor allocations
in blocks 30 and 33.

See REPLAY.md for reproducibility. This source package contains only
the driver, documentation and compact arithmetic receipts.
