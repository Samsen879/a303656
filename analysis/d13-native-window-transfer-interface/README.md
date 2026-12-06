# Original D13 native-window interface

The input is an authenticated signed phase and a pinned allocation
and square-gate contract. The checker reconstructs exact clip
geometry, quotient lanes, mask labels, and a sufficient stock modulus.
It also binds and folds authenticated receipts. It makes no native
engine calls. A cold test reads only a few members from each sealed
archive and checks archive hashes by streaming.

## Reproduce the checks

Run from the source directory with the original local archives.

```bash
sha256sum -c SHA256SUMS
python3 -IB native_window.py \
  --projection ../D13_fixed_U_qp3_cross_phase_compression.zip \
  --j10 ../D13_fixed_U_qp3_j10_s1_sign17_seventeenth_raw.zip \
  --j11 ../a303656-j11-s1-sign17-full.zip
```

No native receipt material is included. The checker pins all three
archive hashes and every material member by SHA-256.

## What carries to a neighboring phase

Let s be the low-stock divisor, phi the original signed class,
E = F*s the original denominator factor, and [EL, EU] the
inclusive signed height interval. Recompute the native progression.

```text
L = ceil(EL/E), U = floor(EU/E)
m = 3^(2*j+1), b = 32*m
e = rho_phi*(1+3^(2*j)) mod m
e = phi mod 32
u = e/E mod b
a = first lift of u in [L,U], n = 1+floor((U-a)/b)
```

The authenticated signed 3-adic root rho_phi must be available
modulo m. Dividing the CRT class by E requires gcd(E,b)=1. On a
nonempty row, the bounds satisfy a-b < L <= a <= a+b*(n-1) <= U < a+b*n.
This determines the true progression u_i = a+b*i and physical
exponent e_i = E*u_i.

The integer candidate equation is e*k = N. The `actual_quotient`
function requires exact division and the quotient height box.
For a local residue test with a unit u, one may compute
g*(N/E)*u^(-1) - 13*H*E*u at the required modulus after proving E
divides N. Modular square tests alone do not establish an integer k.
Reuse a physical u mod p gate table only for the same E, frozen
coefficients, prime powers and cancellation rule. Rebind the table
to native indices by solving a+b*i = r mod p with the new a and b.
A different E needs new gates. In particular the original valuation
one at 17 requires the right-square read modulo 17^3, then exact
division by 17^2 before testing the quotient modulo 17. The supplied
adapter uses the authenticated gate table for E = F.

The 27 singleton and pair allocation rules come from the original
two-prime-factor cap and exact orders at every prime of the residual
blocks. The six mask rules cover the 27 by order divisibility and
height floors. The compact protocol stores one mask per lane.
It requires all rule floors to lie below the physical interval and
323*b to be divisible by every rule modulus. Otherwise split the lane
at its actual onset or residue period. The promoted 7, 11, 13 gates
give index stride A = 323*7*11*13 and physical quotient stride b*A.
The latter must be invertible at every remaining wheel prime. Rebuild
the wheel residues and masks from the actual gates and progression.

To select the product target, take every still-compatible original
allocation as an edge on the stock labels. A same-block allocation
gives a loop. A stock cover must meet every edge. Its modulus is the
product of its pairwise coprime, order-certified blocks. Any true
supported candidate must have a prime factor in the cover. A unit gcd
of the exact terminal product therefore excludes the covered window.
For a block M with order o, verify pow(3,o,M)=1 and
gcd(pow(3,o/q,M)-1,M)=1 for each prime q dividing o. That checks the
order at every prime factor of a composite block.

For c promoted lanes, the width w must obey w <= 2^39 and
c*ceil(w/A) <= 2^32. For each ordinal i, the actual inclusive native
indices are iw through min((i+1)w,n)-1. There are ceil(n/w) clips.
Calculate prefix visits and packed words with the shortened final
span and enforce native unsigned serialization limits.

In a fold, the authenticated plan hash must bind j, s, phi, E, a, b,
n, w, the masks and the target. Legacy receipt keys omit j. Reject
duplicates and reversed order, and return a null whole gcd on a gap.
Full coverage also needs an independently established terminal rank.
For receipts with a separate packed-reference field, pass both
required packed indices to `fold` with the authenticated plan.

## Replay controls and exact stopping point

The sealed j=10 ledger has zero open keys. The supplied j=11
sign-17 archive already excludes its corresponding (1,17)
window. The authenticated cross-phase archive supplies j=9
(1,17) as a nonempty neighboring projected sector. It gives
**1,960,786,626,833,143** addresses after 17/19 and the order union.
The checker reproduces that number by summing the archived CRT
columns and independently by counting the rebuilt physical lanes.
Neither the j=10 closure nor the supplied neighboring archives
provide a native terminal rank or unit-gcd closure for j=9.

| Original phase | Native step | Clips | Final clip width |
|---|---:|---:|---:|
| 9 | 37,192,366,944 | 144,004 | 273,591,074,438 |
| 10 | 334,731,302,496 | 16,001 | 213,650,946,234 |
| 11 | 3,012,581,722,464 | 1,778 | 451,326,849,273 |

The real j=9 shortened geometry ends at native index
79,166,760,058,388,101. Its final prefix has 1,949,610,252 visits and
7,617,024 packed words. Its last promoted-prefix address is at index
79,166,760,058,388,045. These are arithmetic projections. The exact
four- and six-gate work counts, eight-gate terminal rank, and terminal
products for j=9 require separate bounded native evidence.

The j=11 archived endpoint at clip 1777 is a second positive check.
The geometry and reconstructed prefix work agree with its authenticated
dual-stream receipt of 144,026 terminal records. A fold of that one
receipt has null whole gcd. Its omission and a deliberately duplicated
omitted receipt test the gap and duplicate conditions. The checker
also reads and verifies the actual j=10 packed endpoint from its
existing seal.

For the cross-phase negative control, the j=10 endpoint receipt receives
a synthetic j=9 plan hash. Its clip ordinal 16000 is valid in j=9, and
its signed key, mask 32 and block 31 agree. The original exponent
fails the j=9 phase congruence, so the receipt is rejected before
its product can enter the fold.
