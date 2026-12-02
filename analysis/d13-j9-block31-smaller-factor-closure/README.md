# Block-31 smaller-factor branch excluded, original D=13 j=9 (1,17)

## Exact scope

The authenticated factor-cover proof requires a prime from block 31
to occur at p(i) = 296728570193 + 93024 i whenever that prime is the
smaller factor in this signed window. The complete in-bound range is
0 <= i < 4016943376. The last term is 373968869086193, below
floor(sqrt(U)) = 373968869097284, and the next progression term exceeds
the bound. Each of the 16 exact interval receipts has gcd 1 with the
authenticated block-31 modulus. The full read-only fold verified a
disjoint partition of [0,4016943376). The product of those units is a
unit, so the whole-branch gcd is exactly 1.

The older initial receipt retains its digest and certified gcd rather
than its numeric residue. The whole-branch result folds exact unit
gcds. The numeric product digest in fold.json covers the six new tiles.
The remaining smaller-factor allocations in blocks 30 and 33 still
require work, so the original j=9 (1,17) signed window remains open.

## Final-gap checks

The new batch completed exactly [2164260881,3758096384). Five tiles
contain 268435456 addresses each. The last one runs over
[3506438161,3758096384), with 251658223 terms, from 326479632059057
through 349889886502385 inclusive. It has 15359 full groups of 16384
and a 16367-term tail. The factor at the next index is 349889886595409,
the first factor of the prior far-end certificate.

Every primary product at degree 16384 matched its complete four-class
retile at degree 8192. For the shortened tile the class lengths are
62914556, 62914556, 62914556 and 62914555. Each class has 7679 full
groups, with tails 8188, 8188, 8188 and 8187 respectively. All primary
and retile seams matched independent direct scalar multiplication.
Retiling uses the same interpolator under a different exact partition.

The independent omission fold drops only this actual shortened tile.
It reports exactly [3506438161,3758096384) open, with whole-branch gcd
null. It preserves the other 15 entries byte for byte.

## Receipts and measured resources

- Full fold SHA-256
  70b765d6cba439f8b32982845fe764e2158e32fd6ae733776a50d29a289141c7
- Omitted-short-tile fold SHA-256
  111e0f2aa447f8ffe0fd1a5deb7da0d83b503e1d88b831e66b989cad3ec6d967
- Shortened tile receipt SHA-256
  8485cb88cc4b882e3781cbf367ebb5eb1e9f4f23bd5040634878aab9d594751a
- New six-tile numeric product SHA-256
  79c2b6d6eaca78b9932f1ecfaa1a742feb666bfa741c2c950f0beab1cfb21323

The thirty successful numeric evaluations took 81.323 seconds of
engine time. Elapsed tile time totaled 84.415 seconds and peak engine
RSS was 250772 KiB. The numeric processes were serial, each with
the same 384 MiB address-space limit. The first worker failed at
serialization after running its engine and produced no receipt.
After correcting the wrapper, the same unsealed interval was evaluated
inside the remaining cumulative guard. The successful timing totals
exclude the abandoned worker.

See REPLAY.md for exact source pins, the full fold and omission checks,
and instructions for regenerating each numeric receipt.
