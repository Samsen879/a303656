# Twelve more certified block-30 tiles, D-13 j=9 (1,17)

The pinned smaller-factor progression is p(i) = 296728551649 + 5472 i
for 0 <= i < 68287915804. This batch used only the next twelve complete
degree-32768 tiles starting at 4563402752. It covered 12884901888 new
factor addresses in [4563402752,17448304640), from 25267668410593 to
95773851536257 inclusive. Every exact product has gcd 1 against the
pinned 1351-bit block-30 modulus.

Each primary product was matched by the product of four disjoint classes
of the index modulo 4, evaluated at degree 16384. Both endpoints of each
class and primary evaluation were checked by direct scalar multiplication.
The retiling uses the same exact interpolation engine with a different
partition. The original aligned projection, signed height, and smaller
factor allocation are inherited from the endpoint proof. All five
earlier intervals and their exact numeric carry product were authenticated.

One 900-second serial guard and the prior 384 MiB per-engine address-space
cap were in force. Admission reused the packed GMP memory prediction and
measured prior times, reserving the larger of 60 seconds or four times
the maximum measured tile time, plus 30 seconds to stop. The driver
stops on nonunit, memory pressure or guard depletion. The same measured
RSS cutoffs of this batch are 256 MiB for a primary and 192 MiB for a
retile. No unsealed diagnostic was needed. The sixty successful
arithmetic evaluations totaled 112.923 seconds of engine time with
118.689 total elapsed tile seconds. The longest tile was 11.268 seconds,
and peak RSS was 190936 KiB.

## Exact cumulative and omission folds

The verified union is [0,17448304640) with covered gcd 1. The exact
remaining gap is [17448304640,68287915804), length 50839611164. Removing
the actual interior tile 5 reopens [9932111872,11005853696) in addition
to that remaining gap. Neither fold has a whole-branch gcd. Blocks 30
and 33 remain open and the original signed window remains unresolved.

- Full fold SHA-256
  62dd92481199fd19996ecda979c524bc43653aaf588c61c796dd8537e1c10347
- Omitted tile 5 fold SHA-256
  b74f44b5f355e9cf6924989adc5895b5526b59d5020d0c33b3e59d72ed8382e7
- Exact covered product SHA-256
  b02da69af803d8edc5a98ed29eaaaf612225dd5809053152a8fb708a18f828bd
- Compact arithmetic commitment SHA-256
  7d05a375a1f4e9b33ad17b55c4d5660774b38eb4f3506fc4f0127028cf6837b6

The authenticated-chain verifier and the standalone arithmetic verifier
produced byte-identical full and omission results. The latter requires
only this package and no raw archives. Its original arithmetic scope
comes from the pinned commitment, which is authenticated against the
original tightened endpoint proof by the chain verifier. No native
clips or alternate branches were scanned.
