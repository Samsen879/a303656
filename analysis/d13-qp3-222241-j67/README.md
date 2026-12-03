# Fixed-U D13 (222241,1) at j=6 and j=7

These two original keys are excluded for receiver 1694572635
in the positive-R, negative-L, high-t low-s qp3 branch.
The fixed main is 21ca85cc4eb2058ea165ceedabeb60425532a54d.
The existing j=8 exclusion is the pinned ledger source.
The same signature's j=1 through j=5 keys remain open.

## Signed scope and shared stock

The exact denominator E is 9824664692498665570145013293200417.
The original inclusive u=e/E bounds are
[616035366399731492028212,629284043240904692082908].
Every phase is reconstructed from the native shallow/deep
allocation archive, including e=1 mod 32, its own phase
modulus D_j=10336*3^(2*j+1) and both true closed
physical endpoints. The plan digests match the existing
authenticated original phase inventory.

For every j>=2 in this inventory, the eight live states
20, 39, 115, 134, 172, 191, 267 and 286 are owner-30
singletons. No pair remains. The native j=1 exception
has singleton owners 30 and 33 and the (33,33) pair lane.
Its union stock M30*M33 divides original N/E and hits
every active owner allocation. Authenticated stock floor
and gate reasoning for that shallow union would be
valid for a pair product as well as a singleton. This
receipt does not evaluate the shallow union.

The small-prime square tables are shared because the
receiver, E and original quotient are fixed across phases.
For the depth-two mod-17 branch, the 17^2 factors in E
and N cancel before computing the reduced trace; the
literal 19 gate also holds identically on every selected
native band. All other gate primes are units for both
E and D_j. The authentic prime floor B=296728550909 makes
a genuine owned singleton a unit at each such gate.
The two signed radicands give the unit tables via the
literal trace and an independently cleared denominator.

## Common rotated CRT construction

The previous 29 and 97 tables move into the initial
two-wheel stage with the inherited square gates. The
moduli and residue counts are

| Wheel | Primes | Modulus | Residues |
| --- | --- | ---: | ---: |
| Left | 11,23,41,47,61,29 | 862442339 | 921,600 |
| Right | 31,37,79,89,97 | 782262029 | 844,800 |

The original allowed u residues are common to all
bands of this key. For a phase stride D, build base
index residues using D^(-1) once per wheel and phase.
Each band u=a+D*i is a translation by -a/D in these
two residue lists. For a translated left class x mod m,
write i=x+m*k with 0<=k<=floor((n-1-x)/m), where n
is the number of native terms in the closed band.
After scaling the base right residues by m^(-1) mod q,
the qualifying k values are precisely the intersection
with one circular interval starting at
(x+a/D)/m mod q. The right list is sorted once, so both
exact count and emission use two binary endpoints per
cut, with a second interval only at wrap. No shifted
copy of the large right list needs to be sorted per band.

The preflight counts exactly 8,247,704 early candidates
across the sixteen actual bands, below the declared
9,000,000 cap. Both CRT directions reproduce the count
and the same late-stage index lists. The added necessary
local tables 131,113,67,59 are applied before the remaining
43,53,7,13 tables. The checker admits stock evaluation only
after proving the exact final count below 30,000.

| Phase | Original addresses | Early CRT indices | Stock candidates |
| --- | ---: | ---: | ---: |
| 6 | 6,431,817,040,787 | 7,422,724 | 6,100 |
| 7 | 714,646,337,865 | 824,980 | 674 |

Direct controls at both edges and near the first survivor
agree in every actual band. The freshly compiled wheel
also passed 280 small exact wrap/orientation controls
against full scalar enumeration.

## Owned stock and exclusions

The inherited identity Phi_2736(3)=651169*M30 is
independently reconstructed. In each new native phase,
a state-20 adverse has nonzero literal N mod e and gcd
651169 with the full primitive polynomial, while its
gcd with actual M30 is 1. The certificate uses M30 only
for the actual owner-stock exclusion.

All sixteen exact scalar stock folds and independently
grouped products have gcd 1 against actual M30.
No owned residual singleton survives. For any nonunit,
the checker preserves the band and actual N mod e. When
e divides N, the fallback retains k=N/e and both
original signed square conditions
L^2=sigma-(g*k-13*H*e)^2 and
M^2=sigma+52*A-(g*k-13*H*e)^2.

Omitting a tested band reopens that state only in its
own phase. The other phase retains its independent
stock receipt. A cold fresh-build replay reproduced
the canonical receipt byte for byte in 19.557 seconds
under a 40-second and 384 MiB virtual address guard.

The original 592-key ledger now has 166 nonempty
exclusions, 40 empty keys and 386 open keys. The only
new retirements are (6,222241,1) and (7,222241,1).

## Replay

Use Python 3.11+ and a C++17 compiler. Keep this directory
beside D13_qp3_222241_j8_singleton and the previous
transfer directories named in that package's README.
The native input manifest remains in
D13_qp3_lower_phase_transfer. Earlier receipts and
native readers are byte-pinned. From this directory:

```sh
sha256sum -c SHA256SUMS
g++ -std=c++17 -Wall -Wextra -O3 wheel.cpp -o wheel
python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py --engine ./wheel
python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py --engine ./wheel --verify-stock --compare receipt.json >/dev/null
```

The first invocation independently counts the sparse
native windows without settling any stock. The second
proves both fully scoped exclusions and their omissions.
