# Block-30 continuation, 24 certified tiles

This batch advances only the smaller-factor block-30 allocation in
the original D-13 j=9 (1,17) signed window. The fixed progression is
p(i) = 296728551649 + 5472 i for 0 <= i < 68287915804. The previously
authenticated 17 receipts cover [0,17448304640). They are included
as compact arithmetic receipts and were rechecked individually.

All 24 new degree-32768 full tiles sealed with gcd 1 against the
committed 1351-bit block-30 modulus. The covered new range is
[17448304640,43218108416), exactly 25769803776 addresses from
95773851541729 through 236786217798529 inclusive. Every primary
residue matched the product of all four disjoint index classes modulo
4 computed at degree 16384. Direct scalar multiplication reproduced
both endpoint group products of every main and retile computation.
The retile uses the same exact interpolation engine with a different
partition.

The unchanged per-process address-space cap was 384 MiB. All
evaluations were serial under a shared 900-second guard. Admission
preserved the greater of 60 seconds or four times the longest
observed tile duration, plus 30 seconds of stopping reserve. No memory
pressure, nonunit, or failed exact check occurred. The 120 engine calls
took 210.782 seconds of engine time and 220.821 elapsed tile seconds,
including checks. The longest measured tile was 10.143 seconds.
Peak engine RSS was 190988 KiB.

The cumulative coverage is [0,43218108416), with covered gcd 1.
The remaining block-30 gap is [43218108416,68287915804), containing
25069807388 factor addresses. Omitting actual tile 12 opens exactly
[30333206528,31406948352) in addition to that remaining gap.
The whole-branch gcd stays null in both folds. The original signed
window remains open. No other block or native clip was evaluated.

- Full fold SHA-256
  a1aa7cffc694e9b7289df6d7ee2184dc239b7c383d0c2254ea3c66fa76c5d605
- Omission fold SHA-256
  e35dd2d723bc61e4f4e6070725d60a602f8edef027629e49c153699b98621ba2
- Covered numeric product SHA-256
  f29e3b1cc091c57929cb7ab56c6fd9ac8c147981e4432e0f65dbb4d7804826ba

The compact public arithmetic replay uses the inherited signed
arithmetic commitment and requires no raw archive. See REPLAY.md.
