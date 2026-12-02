# Native j=9 (1,17) factor-product calibration

Scope is the authenticated fixed-U D=13 mixed qp3 window, key
(1,17), phase 9. The proof and the three progression bounds are in
the predecessor's README. This increment uses that proof unchanged.
The projection mask SHA-256 is
`7e3454f18fd33f81c5f9fa5fcd6783d5b5019cdc278280d20ceaba22185d8349`.
Indices below are zero-based, with the right endpoint excluded. The
block-31 term at index i is 296728570193 + 93024 i.

## Calibration and verified receipt

Two disjoint jobs were attempted serially on the genuine block 31.

- The degree-32768 full job [16777233,1090519057) ended with SIGABRT
  under a 384 MiB child address-space cap. It produced no sealed
  receipt. The abort gives no completed high-degree time or RSS
  calibration. The candidate degree-32768 final tile would be
  [3221225472,4016943376), length 795717904. It was never run.
- The degree-16384 final job [3758096384,4016943376) completed within
  the same conservative 900-second lease. Its 258846992 terms
  comprise 15798 full groups of 16384 and 12560 remaining terms.
  The inclusive endpoints are 349889886595409 and 373968869086193.
  The latter is the last term of the genuine smaller-factor
  progression. Peak engine RSS was 247756 KiB and peak Python driver
  RSS 26052 KiB (separate peaks). Engine wall time was 5.130768 s,
  with 0.102609 s setup and 5.183506 s engine plus scalar controls.
  These are observations of this shortened tile only.

The first complete group and the last complete group together with
the exact tail were compared against direct scalar multiplication
modulo block 31. These controls checked 16384 and 28944 terms and
their exact inclusive endpoints. The full tile product has gcd 1.
The product residue itself is in `last.json`. Its lowercase
hexadecimal SHA-256 is
`9d9d206b25dccf82b94c190b58767ddbbc169561e36780dac4e050a7a8e8b9a3`.
The exact receipt SHA-256 is
`c734c1d8e50eb1325b3dec8b597d819174a1e8a7e97365e6510f70289693461f`.

The checked coverage of block 31 is [0,16777233) from the predecessor
and [3758096384,4016943376) from this increment. A unit gcd excludes
every genuine block-31 prime in the tested interval, even if that
factor is the larger one. The gap is [16777233,3758096384).
An omission control removes the new receipt and reports the single
gap [16777233,4016943376). The whole-branch gcd remains null in both
cases. The original signed height, actual factor allocation and both
integer-square conditions continue to govern any remaining candidates.

## Comparison with native clip work

Each promoted lane has either floor(width/323323) or one more visits
in a clip. Both counts round up to the same number of 256-address
words for either clip width. For 2304 lanes, clip packing therefore
charges exactly 15303168 words in each of the 144003 full clips and
7617024 in the shortened last clip. The whole phase would take
2203709718528 such words and exactly 564142406121824 promoted prefix
visits before the extra masks. These counts were computed from the
pinned progressions without native replay. The three factor grids
contain 95067659884 necessary addresses in total, about 5934 times
fewer than the number of promoted prefix visits. Factor progression
addresses, native visits, and packed words measure different
operations. No wall-clock speedup over a native engine is inferred.

An eligible next bounded batch, unrun, is
[16777233,285212689) followed by [285212689,553648145), serially at
degree 16384 with proactive caps. The prior measurement was on the
shortened shape, so either full tile may still halt unsealed if it
exceeds the cap. An arbitrary available stock branch is not admitted
by this block-31 calibration.

## Replay

Requires Python, GMP, a C++17 compiler and Linux prlimit. From the
original input directory, with this archive extracted into
`D13_j9_factor_calibration` and the predecessor archive also unpacked
into `D13_j9_factor_min`, run the following. The .zip files referred
to are the existing local originals. The predecessor source ZIP has
SHA-256
`4556a8084ab91981bd24a9f22b99af66a77ce5fe2b1795999059982172f53fb0`.
Both input archive hashes are inherited from its byte-checked source.

```bash
stage=D13_j9_factor_calibration
(cd "$stage" && sha256sum -c SHA256SUMS)
args=(--predecessor D13_j9_factor_min_source.zip
      --prior D13_j9_factor_min
      --projection D13_fixed_U_qp3_cross_phase_compression.zip
      --stock-seal D13_fixed_U_qp3_j10_s1_sign17_seventeenth_raw.zip)

python3 -IB "$stage/check_receipt.py" "${args[@]}" --receipt "$stage/last.json"
python3 -IB "$stage/check_receipt.py" "${args[@]}"

c++ -O3 -std=c++17 "$stage/progression_seams.cpp" -lgmpxx -lgmp -o "$stage/progression_seams"
timeout -k 5 900 python3 -IB "$stage/calibrate.py" last --degree 16384 \
  "${args[@]}" --binary "$stage/progression_seams" --output "$stage/replayed_last.json"
cmp "$stage/last.json" "$stage/replayed_last.json"
```

The first command that checks a receipt authenticates and verifies
its compact data and directly recomputes both seam products. The
engine replay independently regenerates the exact receipt from the
inputs. Timing lives outside the immutable receipt. For a future
approved next batch the same driver supports `full --degree 16384
--tile 0` and `full --degree 16384 --tile 1`, each writing a separate
receipt under one serial lease.
