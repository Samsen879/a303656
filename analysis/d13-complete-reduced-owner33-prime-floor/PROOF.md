# A complete prime floor for the exact reduced owner-33 stock

Let M be the authentic reduced owner-33 stock of
[#3255](https://github.com/Samsen879/a303656/pull/3255) and the
same reduced R33 pinned in
[#3239](https://github.com/Samsen879/a303656/pull/3239):

    M = (3^4104+1)(3^72+1) / ((3^1368+1)(3^216+1)*34226703361).

The quotient is exact, positive and 4074 bits. Its unprefixed
lowercase hexadecimal SHA-256 is
9bfb99d694adc527e22690d7d92ba50bd6cb4420497ca4741f76d8d117760878.
Every prime divisor of this literal integer is at least
800000008705. This integer claim needs no inherited lower floor.

## Complete congruence progression and exact products

The verifier checks 3^8208=1 mod M and, for each prime divisor
r of 8208 (2, 3, 19), gcd(3^(8208/r)-1,M)=1. Thus the order
of 3 at every prime p|M is precisely 8208. In particular p=1
modulo 8208 gives p=1 modulo 12. By quadratic reciprocity 3 is
a square modulo p; hence 8208 divides (p-1)/2. It follows that
p=1 modulo 16416. The first possible integer p>1 is 16417.

The full progression is evaluated exactly as three adjacent
blocks, without assuming primality of any address:

| Block | First | Last | Count | Product modulo M, low 64 bits | gcd with M |
|---|---:|---:|---:|---:|---:|
| Below old global floor |16417|296728540705|18075569|8995553345836124442|1|
| Through native pair root |296728557121|793274242177|30247667|4586758726558671415|1|
| Tail |793274258593|799999992289|409707|8533915348324933888|1|

The 48,732,943 terms cover every eligible address before
800000008705. The forward, reverse, and head interleaved lane
traversals agree exactly modulo M before truncation. The code
also omits the last tail term in a countercontrol: the shorter
product still has gcd one but does not equal the exact full fold.
Thus neither the displayed low words nor gcd alone are used as
a substitute for true coverage.

## Two consequences in the original charts

In original state 191, j=1, signed (222241,1) with fixed
receiver 1694572635, any valid two-factor allocation into this
same reduced owner-33 stock has pq≤629284043240904691815553.
Its smaller factor is at most 793274254744. This contradicts
the proven stock floor, regardless of c, smooth cofactors,
gap J, label reuse, ordering orientation, or multiplicity
(including p=q). It subsumes the specific owner-33 pair
exclusions in #3255, #3268, #3271, #3275 and #3280. It does
not exclude a one-factor allocation, other-stock pairs, other
signed keys or unproved chart-entry alternatives.

For the original fixed-U high-s p3-only j=9 triple chart,
the same exact R33 occurs in its allocation. Keep the original
prime lower bound 296728550909 on the other two occurrences.
Even one owner-33 factor gives u≥800000008705*(296728550909)^2.
Using e=p3*s*u, p3=55432752090077377, and original
E_U=6182504721181719864649965336131991909024182184542026695705
gives s≤1583395. This contradicts the original s>1588372
requirement. Any earlier excluded rows remain excluded;
numerical ledger reconciliation is a separate certificate.
The original witness-to-quotient and individual stock allocation
remain premises for this transfer, not consequences of the floor.

## Replay

A 64-bit GMP C++ build and Python standard library suffice.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    tmp=$(mktemp -d)
    trap 'rm -rf "$tmp"' EXIT
    g++ -O3 -std=c++17 fold.cpp -o "$tmp/fold" -lgmpxx -lgmp
    python3 -I -B verify.py "$tmp/fold" | cmp ROOT_REPLAY.txt -
