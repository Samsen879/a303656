# Fixed-U D13 (1268081,17), lower-phase unit-product transfer

For receiver 1694572635 in the original low-s qp3 positive-R,
negative-L, high-t bridge, the existing j=8 exclusion for
(1268081,17) extends to the seven separate native phases j=1
through j=7. The frozen main remains
21ca85cc4eb2058ea165ceedabeb60425532a54d. The one new product
evaluation is a 126,727-term progression in j=1. No j=8 lane
or other signed key is scanned.

## Projection and transfer

The fixed denominator is E=56058380892492385900239193496496497.
The global inclusive u=e/E endpoints are
[107964961121602426437934,110286894176241028509375].
The phase-j native period is D_j=10336*3^(2*j+1). For a fixed
original state mod 323 and signed tag phi=17, the program
reconstructs u from e=17 mod 32 and the literal archived
root rho_phi*(1+3^(2*j))/E mod 3^(2*j+1). It checks those
conditions at both original inclusive endpoints of each
allocation, including
sigma-(13*H*e)^2=3^(2*j) mod 3^(2*j+1).
Here the g*k term vanishes at that modulus. It verifies all
archived counts, the owner labels, and their ordered digests.
The j=1 plan uses the actual shallow table. Larger j use the
deep table.

At each phase the only original unordered allocations are
(30,31) and (31,33). The inherited stock products cover
both (30,31) directions and the already covered (31,33)
directions. The surviving four bands have both physical
directions for (31,33). There are no singleton branches.
The proof of the lane implication from the preceding j=8
certificate applies separately to every native phase.
For base factor classes a mod m and b mod n, the product
class u forces p=u/b mod n and q=u/a mod m. The periods
divide D_j. Each signed band is clipped at its own
inclusive endpoints, and every admissible smaller factor
lies in the corresponding stock-labelled lane.

For a target lane a+m*n and an old unit lane b+h*n with
the same stock owner, h divides m and a=b mod h imply
that every target term between the old endpoints occurs
in the old product. A unit product modulo the authentic
stock implies unit gcd for each individual term. Transfer
therefore only requires subtracting the resulting closed
numeric intervals in target index coordinates. Multiple old
unit lanes can be joined on those indices. No signed endpoint
or phase tag participates in the unit inference itself.
They remain recorded in the original band-to-lane implication.

The live owner pair has joint numeric period 279072,
which has 3-adic depth 3. For j>=2 the phase factor
1+3^(2*j) is 1 mod 27 and u=22 mod 27. All five resulting
target lanes are contained in the authentic j=8 unit lanes.
Their signed band endpoints are separately reconstructed.
At j=1, u=4 mod 27. The four block-33 smaller lanes transfer,
including one shorter lane. The smaller block-31 class is
217057 mod 279072, versus 124033 in the deeper phases.

| Native phase | Smaller-factor terms in projection | Terms inherited | New terms |
| --- | ---: | ---: | ---: |
| j=1 | 633,638 | 506,911 | 126,727 |
| each j=2 through j=7 | 633,639 | 633,639 | 0 |

The previous receipt is byte-pinned, and the checker
recomputes its tile products' unit gcds, their contiguous
coverage and the full-lane product hashes without revisiting
their factor addresses. The new shallow lane is clipped
to [296728823425,332094501697]. The forward and parity
retile engines agree on both tile streams, and a third
Python scalar computation independently checks both tile
products and inventories. Both gcds are 1 against actual
block 31, so no admissible smaller factor remains at any
of the seven phases. The exact candidate path retains
e=E*p*q, actual N divisibility, literal k=N/e,
T=g*k-13*H*e and both original square tests
L^2=sigma-T^2 and M^2=sigma+52*A-T^2.

## Native adverse controls

For (1268081,17), j=1, state 58, ordered stocks (31,33),
the native numeric pair p=296728823425 and q=363850708321
satisfies the original height and shallow signed projection.
It lies outside the old smaller block-31 unit class
and has nonzero N mod e. This catches an invalid direct j=8
transfer for the whole j=1 phase.

The second control uses actual (193,1), state 2, where the
shallow labels include (32,33) and the deep labels drop it.
The phase residues modulo gcd(ord_32,ord_33)=432 are 1
and 289, respectively. A literal pair in the shallow band
is (296728621057,2390633939380897), with owners (32,33)
and nonzero N mod e. This is an original-arithmetic
control only. It adds no closure for (193,1).

The new lane's shortened last tile is [65536,126727) with
61,191 terms, split 30,596/30,595. Omitting this tile leaves
exactly that gap in j=1 and returns null whole-phase status.
A duplicate tile fails validation. A fresh-build cold
replay reproduced every receipt byte in 1.976 seconds,
under a 40-second guard and 384 MiB virtual address cap.

Relative to the immediately preceding pinned j=1 through j=8
ledger, the seven new exclusions give 123 nonempty exclusions,
40 empty keys and 429 unresolved keys. The scope is still those
592 original signed windows. The j=8 row is unchanged.

## Replay

Keep this directory beside [#3170](https://github.com/Samsen879/a303656/tree/bd6de26c4293dbe64a3cabf44a4d06ecbd4e5f1c/analysis/d13-j8-1268081-stream-exclusion), named D13_qp3_j8_one_key,
[#3167](https://github.com/Samsen879/a303656/pull/3167), named D13_qp3_j8_55777_stream, and [#3158](https://github.com/Samsen879/a303656/pull/3158), named D13_qp3_lower_phase_transfer.
The checker pins the j=8 receipt, the original scope/receiver
readers and the earlier archive. The input manifest is in the
previous transfer package. No public or remote files were
modified. Use Python 3.11+ and C++17/GMP.

```sh
sha256sum -c SHA256SUMS
# Arithmetic-only proof of all owner lanes and the sole uncovered interval
python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py
# Full cold replay of the new shallow interval plus inherited unit receipts
g++ -std=c++17 -Wall -Wextra -O3 ../D13_qp3_j8_55777_stream/products.cpp -lgmpxx -lgmp -o products
python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py --engine ./products --compare receipt.json >/dev/null
```
