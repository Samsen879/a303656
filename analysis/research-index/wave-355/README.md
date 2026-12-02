# A303656 independent theorem index · Wave 355

This wave independently replays a bounded sample, cold-builds a finite theorem in Lean, and independently folds one complete native signed window.

| Draft | Exact head | Verified scope |
|---|---|---|
| [#2808](https://github.com/Samsen879/a303656/tree/916231975af7853614f0bfbc3a1a146aa4aba486/analysis/d13-j10-s17-native-paired-replay-benchmark) | `916231975af7853614f0bfbc3a1a146aa4aba486` | 22 sampled clip receipts across the two `s=17` signs, 3,898,884 saved terminal addresses |
| [#2810](https://github.com/Samsen879/a303656/tree/9c713fb853a525617867999b9682b4d21c630963/analysis/lean-ordinary-label-quartic-partition) | `9c713fb853a525617867999b9682b4d21c630963` | Universal finite weighted fourth-pattern partition, including repeated label occurrences |
| [#2811](https://github.com/Samsen879/a303656/tree/1cce7d5c58a9cf857ebc81c55543e0317767467e/analysis/d13-j10-s17-sign1-native-full-fold) | `1cce7d5c58a9cf857ebc81c55543e0317767467e` | Complete fixed-\(U\) D=13 signed \(j=10\) window \((17,1)\) from all 2,469 immutable receipt boxes |

Frozen main is `21ca85cc4eb2058ea165ceedabeb60425532a54d`. The previous [#787 release](https://github.com/Samsen879/a303656/tree/3ac0de2ade1de3952e243fe729736a95779c484d/analysis/research-index/wave-354) has root tree `82927954df04b796672c05f6622e8990c3d06a77` and a 53-path Wave 354 subtree `960335e43a22065cba34be50a67a856f4e8c7aef`. This delta independently read and byte-verified the six predecessor index files used here. The local Git seal has Wave 354’s seal as its parent. [Release readback](indices/release-readback.json) · [Immutable source pins](indices/immutable-pins.json)

## #2808 · Two bounded native samples

The two signed samples use exactly indices \(0,1,137,617,987,1234,1679,1852,2311,2467,2468\), eleven on each sign. Reconstructing the signed limb from the frozen native coefficients gives affine step \(32\cdot3^{21}=334731302496\). Each full clip has 209,640,693,262 native index positions and the final clip has 36,573,332,574. The exact inclusive index, \(u\), and \(e=17Fu\) bounds match every sample receipt. The number 3,898,884 counts saved terminal addresses, with 1,948,753 on sign 1 and 1,950,131 on sign 17.

The independent verifier derives the twelve ordinary prime masks and the special lifted 17 mask from the literal two norm expressions. It rebuilds six-bit tags and the original 27-rule support from stock orders, checks all 13 local reads and the strictly increasing order within each aligned lane, hashes each physical \((u,\mathrm{tag})\), and recomputes every per-mask product modulo block 31. The comparison with the published offline verifier and timing projection is byte exact. The archive retains a saved stream per sampled clip. The originating experiment recorded four engine paths and bounded timing observations. This audit does not reproduce their runtime or claim equivalence on unsampled indices. Both whole gcds remain null in the sample certificate. [Sample proof and replay scope](sources/2808/README.md) · [Independent arithmetic receipt](receipts/independent.log) · [External archive and 22 stream pins](indices/external-receipts.json)

## #2810 · Exact finite fourth partition

For any finite list of label occurrences with integer shifts and natural weights, group the weights by numerical shift. Expanding across each of the four ordered slots preserves the original multiplicities. The coefficients \(1,4,6,12,24\) come from placements of repeated shifts and orderings of distinct shifts. In particular two pairs have six placements once the two shift values have a fixed increasing order, and the paired-plus-singletons pattern uses six choices of repeated positions and two singleton orders. The all-distinct pattern selects the unique minimum in four ways and orders the three remaining values in six ways.

Lean 4.28.0 at commit `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b` rebuilt the eight modules in a fresh directory, audited all 64 declarations, and replayed the fixtures. The reused `Weighted.lean` and `Partition.lean` exactly match #2806. Independent ordered occurrence enumeration gives \((898,5912,3654,9312,960)\), totaling 20,736, with the two distinct shift-28 labels contributing weight \(2+3=5\). The repeated-shift controls give 1,200 and 960, and the wrong ordered pair convention yields 7,308 against the correct 3,654. An auxiliary finite test enumerates actual power labels and all signed ordered square representations on the two half-open integer cuts \((0,26]\) and \((26,53]\). These are finite coefficient identities and controls. [Lean proof](sources/2810/LabelQuartic.lean) · [Full Lean kernel and executable log](receipts/2810-lean.log)

## #2811 · Full signed native window \((17,1)\)

All 2,469 boxes were independently read from the pinned external archive. The full window has native indices \([0,517429804303189]\), with 517,429,804,303,190 positions. The quotient denominator \(17F\) is exactly 751523345253473997563299418129. Its physical \(u\)-band comes from the original \(\lceil E_{\min}/(17F)\rceil\) and \(\lfloor E_{\max}/(17F)\rfloor\). The actual first and last \(u\) are 8053430344943689971615862769 and 8226630297288346811272322513. The literal \(u\) span is 173199952344656839656459744. We checked every seam in all three coordinates, including the cross-worker join between clips 1231 and 1232. The exact \(e\) bounds, affine span and both denominators are recorded in the independent replay log.

The original stock-order constraints select block 31. Each compatible original support edge meets block 31, including a singleton edge that forces its presence. The six distinct stock moduli are pairwise coprime and the claimed primitive order is valid at every prime of each block, as checked by the order power and proper-divisor gcd tests. Thus a residual prime in this window would produce a nonunit in the full product over the original gates.

The two intervals \([0,1232)\) and \([1232,2469)\) contain 236,186,563 and 236,992,700 terminal addresses. The independent fold matches every covered mask and visit count, each per-lane product, the 3,635-bit modulus and the whole gcd 1. The four packed commitments are clips 0, 1231, 1232 and 2468. Eleven old sample commitments bind to the corresponding #2808 records. The raw archive carries hashes and numeric products rather than all terminal streams. This is an exhaustive independent refold of the supplied 2,469 boxes under their pinned native-engine commitments, without rerunning the engines. Both complete fold and compact receipt reproduce byte for byte.

Removing only clip 1232 leaves exactly \([1232,1233)\) missing, 2,468 verified clips, 472,988,093 terminal addresses, and null whole gcd. The retained first interval still has gcd 1. The omission case reproduces both published negative receipts byte for byte. [Whole receipt](sources/2811/compact.json) · [Omission control](sources/2811/evidence/omission1232/compact.json) · [Independent and reference regression](receipts/full-regression.log)

## Ledger and historic onset

The audited #2811 scope is only \((17,1)\). The exact additive ledger uses #2785’s fixed 74-window denominator and its earlier complete control, the disjoint source folds, and the pinned later [#2815 result](https://github.com/Samsen879/a303656/tree/fd0bedb2e8dfe57ce417e25f5efc826107828c30/analysis/d13-j10-s17-sign17-native-full-fold). It gives **67 nonempty excluded, five rank-empty and two nonempty open**, with open keys \((1,1)\) and \((1,17)\), each with 16,001 declared clips. The pinned [#2818 result](https://github.com/Samsen879/a303656/tree/72d86ba7a9e5b68ce8d7a8b4b3c1d122bc046cf6/analysis/d13-j10-s1-sign1-first-960-interval) certifies just the first interval \([0,960)\) of \((1,1)\). Its original whole-window gcd remains null and the cited receipt leaves \([960,16001)\) missing. The two later drafts are ledger readbacks, with no new raw refold for either in this wave.

The index preserves the existing priority chains **#367, #356, #693 and #765–#774**. The historic independently audited #2384 \(s=65\) certificate uses every real \(X\ge2^{2^{65}}\), the two actual shifted endpoints, and the integer denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\). Wave 287 verified strict 224.202272783652 ppm via its four-prime split-5 input and 224.202242748242 ppm via the ten-prime input with the separate split-17 estimate. These are historic whole-window density bounds. Wave 355 adds no density or pointwise claim and copies the explicit-onset frontier byte for byte. [Pinned #2384 source](https://github.com/Samsen879/a303656/tree/75c52451f57643be7a2be85b3c7004308b422262/analysis/r6_s65_whole_window_marked_exponent_clock) · [Current frontier](index/best-onsets.md)

## Portable replay

```sh
python3 -IB verify_bundle.py --run
python3 -IB verify_bundle.py --run --lean /path/to/lean-4.28.0/bin/lean \
  --sample-archive /path/to/D13_fixed_U_qp3_j10_s17_sample_raw.zip \
  --raw-archive /path/to/D13_fixed_U_qp3_j10_s17_sign1_raw.zip --reference
```

The compact ZIP contains the proof sources, code, receipts, and individual archive entry pins. The two larger raw archives are external inputs. All checks run offline. Python assertions must remain enabled. The seal contains no GitHub write.

