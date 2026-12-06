# Fixed-U D13 j=8, (55777,1) exact smaller-factor exclusion

Receiver 1694572635 and frozen main
21ca85cc4eb2058ea165ceedabeb60425532a54d. The result covers this one
original low-s qp3 key in the positive-R, negative-L, high-t bridge.
The signed e interval, both orientations and the exact denominator
E=2465748095776648186005185390881249 are inherited from the pinned
capacity replay. The 111,463,108 figure from that replay bounded
numerical pairs. This certificate tests stock membership in a complete
necessary projection of the smaller factor.

## Coverage

The original 112 signed bands admit only (29,30), (29,33), (30,32)
and (32,33). Existing unit stock certificates cover both directions
for the allocations involving 30 on every band. For the other two
allocations, the existing block-33 certificate covers both directions
on 56 bands. The remaining 56 bands have both directions for
(29,33) and (32,33).

A true pair p<q from a remaining band has both factors at least
B=296728550909. The block-29 and block-32 positions share a numerical
class because u=1 mod 27 and the block-33 factor is 1 mod 27.
Their stocks have separate exact orders and are authenticated
individually. Each numerical class for the smaller factor has step
279072. For lane residue r, let p0 be its least point at least B.
Let D be the maximum true inclusive upper product endpoint across
the bands for that lane. Let delta be the least positive value of
q-p modulo 279072 across all partner classes for that lane. Since
p*q<=D and q>=p+delta, a true p must be in the finite progression

    p=p0+279072*n, p*(p+delta)<=D.

The checker independently verifies that the last included term
satisfies the inequality and the next term fails it. It checks the
compatible band map and the prior certified scope before invoking
the product engine. No restriction on the larger factor is needed
for this stock projection.

| Smaller stock(s) | Progressions | Terms | Tiles |
| --- | ---: | ---: | ---: |
| 29 or 32, with 33 larger | 14 | 64,550,653 | 994 |
| 33, with 29 or 32 larger | 4 | 18,443,043 | 284 |
| Total | 18 | 82,993,696 | 1,278 |

Every tile multiplies its full progression modulo the relevant stock
or the product of the two coprime smaller-factor stocks. Its gcd
with the modulus is 1 exactly when all terms are coprime to that
modulus. A true smaller factor, which divides the stock for its
physical position, cannot be omitted by this test. The receipt also
contains separate exact gcds for each authentic stock. All are 1.
Thus the original signed key has no admissible pair and no original
divisor.

The forward engine reduces a contiguous multiplication every 32
terms. The second engine multiplies even and odd positions separately
via reverse batches of balanced integer product trees, then combines
their residues. They agree byte-for-byte on every tile product, gcd,
endpoints and recovered divisor list. On a nonunit, the first engine
recovers all dividing leaves by binary gcd descent, while the second
tests each leaf in the nonunit tile. Candidate reporting retains
authentic stock ownership and compares two exact partner recoveries,
one using the common product phase followed by band lookup and the
other using each band's full product congruence and inclusive bounds.

Any restored pair must have e=E*p*q in its own band. The checker
preserves actual N mod e and, on a divisor, the literal k=N/e and
T=g*k-13*H*e, along with both signed radicands sigma-T*T and
sigma+52*A-T*T. A pair passing both exact square tests would keep
the key open for final signed-axis replay. No pair or divisor reaches
this stage in the certified run. The pinned receiver replay checks
both original seven-row anchors, heads, Gaussian norms, 49 valuations
and 42 inert conditions.

## Native controls and timings

The two independent short scalar slices have 257 smaller-factor
positions each. The opening slice of lane 4 has 134 numerical pairs.
The closing slice of lane 17 has zero. Both reproduce the scalar
inventory gcd checks and the exact band CRT geometry. Two explicit
height-and-phase numerical pairs in opposite physical directions
are recovered by both partner paths and have nonzero literal
N mod e. The original archived nondivisor is also retained.

Each lane has a shortened final tile. The very last is lane 17,
index interval [4587520,4610761), with first and last factors
1576976971393 and 1583462604673. It has 23241 terms, split into
11621 even and 11620 odd positions. The separate checker multiplies
these two parts using Python integers and rejoins the tile with
its exact prefix. Omitting this tile leaves exactly that gap and
the whole-window exclusion is null.

Measured paired computation and native preflight on the attached
host took 18.673 seconds. A separate cold run took 18.267 seconds
and reproduced the complete canonical receipt byte for byte. Both
runs were serial with a 90-second wall guard and 384 MiB virtual
address-space cap. Times are observations, not receipt inputs.

## Replay

Use the byte-pinned dependencies of [#3163](https://github.com/Samsen879/a303656/tree/1c007fd462d9cbf3a93c8f271cb4e9da05668968/analysis/d13-j8-55777-factor-capacity), placed in the sibling
D13_qp3_j8_55777_cap directory. Its replay and receipt are pinned
directly. That replay specifies the public native inputs, the
predecessor coverage receipt and the two original receiver anchors.
The unchanged signed projection and inherited products are from
[#2719](https://github.com/Samsen879/a303656/pull/2719),
[#3016](https://github.com/Samsen879/a303656/pull/3016) and
[#3021](https://github.com/Samsen879/a303656/pull/3021).
No archive or compiled object is part of this package.

Run from this directory with Python 3.11+ and C++17/GMP on LP64.

```sh
sha256sum -c SHA256SUMS
g++ -std=c++17 -Wall -Wextra -O3 products.cpp -lgmpxx -lgmp -o products
python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py --compare receipt.json >/dev/null
python3 -B verify_tail.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py | cmp - tail.json
```

For a bounded replay, add one or more --lane indices, ranging
from 0 to 17, and omit --compare. A partial replay reports all
missing lanes explicitly and leaves the whole exclusion null.
