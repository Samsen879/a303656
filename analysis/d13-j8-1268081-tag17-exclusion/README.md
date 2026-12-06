# Fixed-U D13, j=8, (1268081,17)

The single new exclusion is for receiver 1694572635 in the
original low-s qp3 positive-R, negative-L, high-t branch.
The frozen main is 21ca85cc4eb2058ea165ceedabeb60425532a54d.
The complete run reuses the pinned smaller-factor product engine
from the (55777,1) certificate. The earlier key was not rescanned.

## Arithmetic shortlist

The shortlist was sorted by the certified sum of smaller-factor
progression lengths among keys without a remaining singleton.
The counts require no factor address traversal. All eight rows in
the receipt retain their authentic original allocation and owner
lists.

| Key | Pair progression terms | Lanes | Remaining singleton bands |
| --- | ---: | ---: | ---: |
| (1268081,17) | 633,639 | 5 | 0 |
| (1260097,17) | 652,456 | 5 | 0 |
| (1260097,1) | 652,457 | 5 | 0 |
| (951473,17) | 2,173,659 | 7 | 0 |
| (1155169,1) | 11,011,793 | 30 | 0 |
| (222241,1) | 0 | 0 | 8 |
| (633313,17) | 7,447,279 | 4 | 1 |
| (166753,17) | 26,619,675 | 4 | 1 |

Only (1268081,17) was scanned. Its original E is
56058380892492385900239193496496497 and its inclusive u=e/E
range is [107964961121602426437934,110286894176241028509375].
The ten native bands contain 17,395,457,822 projected u addresses.
The only unordered allocations are (30,31) and (31,33).
Existing stock products account for 32 band-orientations,
including every (30,31) direction. Four bands have surviving
(31,33) and (33,31) directions. The surviving smaller block-31
class is 124033 mod 279072. Modulo 93024 this is 31009, so it
cannot inherit the earlier (1,17) coverage in class 56849.

## Complete smaller-factor reduction

The archived residual-prime floor is B=296728550909.
Since F*B^3>EU and E<EL, a genuine u is a product of one or
two residual primes with multiplicity. The archived stock labels
eliminate all singletons for this key. A true pair has a strict
physical order p<q because the two owners have coprime stocks.

For each live band the full product class is u mod D, with
D=10336*3^17. For an original ordered owner pair, obtain the base
factor classes p=a mod m and q=b mod n from the respective exact
orders and the original 9/32 phase. Both m and n divide D.
A true p obeys p=u/b mod n, and a true q obeys q=u/a mod m.
Combining these congruences gives both slots on the same period
W=lcm(m,n). Direct endpoint clipping also tests the inherited
stock-product ceilings in each actual class.

For a clipped q interval [q0,q1], original band [L,U], and
least positive q-p difference delta in the projected classes,
a necessary p obeys

    p >= ceil(L/q1), p <= floor(U/q0), p*(p+delta) <= U.

The lane calculation uses exact integer floors and closed
physical band endpoints. For the same owner and residue class,
overlapping or adjacent p intervals are joined with all band
and partner-owner labels preserved. The selected plan has one
block-31 smaller lane of 126,727 terms, and four block-33
smaller lanes of 126,728 terms each. The receiver replay
independently checks the 32-sign and depth-16 original residue
at both ends of every live band before any scan.

For each of the ten tiles, the forward accumulator and the
even/odd balanced-product engine agree exactly on the original
endpoints, modular product, modulus gcd and any recovered
dividing leaves. Every gcd is 1 against its authentic stock.
Hence no true p survives, and no e dividing original N occurs.
The candidate path preserves stock ownership, reconstructs the
full band congruence and height, and on a true divisor retains
k=N/e and the exact equations for both squares,

    T=g*k-13*H*e,
    L^2=sigma-T^2, M^2=sigma+52*A-T^2.

The candidate path conservatively keeps a divisor that passes both
square tests open for final signed-axis replay. The actual result
does not reach that branch.

## Controls and ledger

Two slices of 4,096 positions, one in each physical direction,
use direct Python product and ownership tests. Two distinct CRT
calculations agree on their 99 and 30 numerical pairs. An actual
signed numerical nondivisor is recorded for each orientation.
Both have nonzero literal N mod e. The final tile, lane 4
[65536,126728), has 61,192 terms, split 30,596/30,596. Direct
scalar product reproduces that entire tile. Omitting it produces
only that gap and null whole-window status, and inserting a
duplicate is rejected.

A fresh-build cold replay reproduced the complete receipt in
1.042 seconds. It used a 40-second wall guard and 384 MiB
virtual address-space cap. The pinned receiver replay preserves
both original seven-row anchors and their heads, Gaussian norms,
49 valuations and 42 inert checks.

The original j=8 ledger now has 17 nonempty exclusions, 5 empty
keys and 52 open keys. Across j=1 through j=8, the corresponding
totals are 116, 40 and 436. These counts incorporate the two
already sealed j=7/j=8 corner keys and the previous (55777,1)
exclusion, all imported by exact receipt pins.

## Reproduce

Keep this directory alongside [#3158](https://github.com/Samsen879/a303656/tree/40a449374cda7627e899ea4259c0c81f906e428b/analysis/d13-qp3-lower-phase-factor-transfer), named D13_qp3_lower_phase_transfer, and
the [#3167](https://github.com/Samsen879/a303656/tree/10bad4341637be1993edda8b26db736007cf74dd/analysis/d13-j8-55777-smaller-stock-exclusion) files, named D13_qp3_j8_55777_stream. The checker pins their necessary files
and the authenticated native scope and receiver readers. The
original input manifest is in the previous transfer package,
with public dependencies from
[#2719](https://github.com/Samsen879/a303656/pull/2719),
[#3016](https://github.com/Samsen879/a303656/pull/3016) and
[#3021](https://github.com/Samsen879/a303656/pull/3021).

From this directory, using Python 3.11+ and C++17/GMP:

```sh
sha256sum -c SHA256SUMS
python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py
g++ -std=c++17 -Wall -Wextra -O3 ../D13_qp3_j8_55777_stream/products.cpp -lgmpxx -lgmp -o products
python3 -B scan.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py --engine ./products --compare receipt.json >/dev/null
```

The first Python command performs the count-only shortlist.
The second only admits the selected signed key after checking
the full lane coverage. Its comparison is byte-for-byte.
