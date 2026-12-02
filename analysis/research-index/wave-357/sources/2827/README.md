# Third bounded continuation of native j=10 (1,1)

The original fixed-U window has 16,001 clips. The sealed prefix
[0,3840) has 671,483,653 terminal records. Its range certificate
has SHA-256 `0039f71299aaec9af5db3cf39828701f2901ea74b005048f51c26991e1b754df`
and its continuation raw ZIP has SHA-256
`2b68d131521d1561e339328fc6446d52c09db89125c7c967f3b1077594d88d5e`.
Both are verified from the immutable raw archive. The separate
first raw archive, for [0,960), has SHA-256
`507438b32d59ada78ea7e19755f6a6f403653a925fc5bf67229f76cad268af27`.

The prospective ranges were [3840,5280) and [5280,6720). The
paired probe was exactly 32 clips in each lane. The estimate
charges the slowest observed eight-clip batch for each remaining
clip and includes the elapsed setup. The right lane can proceed
past its probe only if both original forecasts are under 840
seconds. Individual failure stops that lane and seals its probe.
For a failed pair, the implemented serial fallback may continue
the first lane only, with 32 fresh timing clips and the previous
wave's measured time rounded up and reserved. It retains the
existing clips, charges the reserved budget in its forecast,
and has a hard remaining guard. The guard is 900 seconds across
the active waves.

One coordinator uses at most 40 MiB and each Python worker and
its at-most-one native child has a hard 112 MiB address-space
cap. This bounds two-worker execution at 488 MiB and serial
execution at 264 MiB. Receipt spools are disjoint. Every clipped
terminal byte string and numerical atom product is compared
between the verified #2808 scan-only six and standard eight.
The independent stage counts and scalar physical reads are
unchanged. Both original anchors and the literal nonsquare
control are replayed. The native stock cover is the same
3,635-bit block 31.

The declared packed controls were 3840, 5279, 5280 and 6719.
A control is run when its clip is reached. The compact
certificate records which were reached, and each actual
packed read is independently compared byte for byte and by
numerical atom products. Full original window endpoints are
checked arithmetically. No work was admitted on (1,17).

## Read-only cumulative verification

The two prior archives remain distinct. The verifier reads them
and the new spools without modifying or rebinding a single
receipt. It checks the old manifests and commitments, each
original affine endpoint, the occupancy and packet identity
of every clip, distinct plan hashes, numeric products grouped
both by clip and by mask, and the exact gate decisions. The
covered-product gcd concerns only sealed ranges. Whole status
remains open and the whole gcd remains null until all 16,001
clips are represented.

Run from a fresh extraction of the raw third archive, with
`first_raw` and `predecessor_raw` pointing to the original pinned
first and second raw archives.

```sh
sha256sum -c SHA256SUMS
audit=(--rank rank.json --sample sampled_harness.zip --first "$first_raw" \
       --predecessor "$predecessor_raw" --spools evidence)
python3 -IB audit_third.py "${audit[@]}" | cmp - range_certificate.json
python3 -IB audit_third.py "${audit[@]}" --omit 5280 | cmp - evidence/omission5280.json
```

The omission view does not change historical calibration. It
withholds one actual receipt from the numeric fold and updates
the exact missing ranges.

## Public inputs and replays

`PUBLIC_INPUTS.txt` pins individual files. Use immutable local
public-tree inputs with Python 3.10+, Linux x86 POPCNT, C++17
and GMP development headers.

| Variable | Immutable public source |
|---|---|
| `ranked` | [#2785 rank and standard eight](https://github.com/Samsen879/a303656/tree/ddecf297e474751b93560f7aebbfab7305feca23/analysis/d13-j10-cached-quotient-band-rank-and-budget) |
| `budget` | [#2764 exact six-wheel helpers](https://github.com/Samsen879/a303656/tree/53015971658d58a76467f0e4267e84a3b6ebfea0/analysis/d13-j11-quotient-wheel-support-cover) |
| `native` | [#2757 native source and inputs](https://github.com/Samsen879/a303656/tree/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window) |
| `sealed` | [#2781 merged.json](https://github.com/Samsen879/a303656/blob/9ee605ce163fca79b21d8bb7ec344e42651f529c/analysis/d13-j11-close-both-s1-signs/merged.json) |
| `initial` | [#2787 initial batch driver](https://github.com/Samsen879/a303656/tree/3358cbd9d9f83ba3ce8cd6b39e9a634c09c1719f/analysis/d13-j10-eight-original-windows-packed-quotient) |
| Derivative | [#2808 sample source](https://github.com/Samsen879/a303656/tree/916231975af7853614f0bfbc3a1a146aa4aba486/analysis/d13-j10-s17-native-paired-replay-benchmark) |

The sample harness zip is included. The prior sign receipts are
in the first raw archive. A fresh native run starts with the
same plan and its own timings. A faster host may admit both
lanes. To check the recorded range certificate, use the actual
sealed receipts and their calibration files in the cold audit.

```sh
args=(replay "$ranked" "$budget" "$native" "$sealed" "$initial" sampled_harness.zip \
      "$prior_sign1" "$prior_sign17" "$predecessor_raw")
bash replay.sh build "${args[@]}"
bash replay.sh freeze "${args[@]}"
cmp replay/plan.json evidence/plan.json
bash replay.sh run "${args[@]}"
# Only if both lanes stopped with exactly 32 receipts on failed paired forecasts
bash replay.sh run "${args[@]}" --attempt 1 --lanes 0 --serial-fallback
```

## Recorded outcome

The two paired forecasts were 953.577 and 855.195
seconds. Both failed the 840-second gate and both lanes stopped
after their first 32 receipts. The first lane then revalidated
its 32 saved clips in serial and measured 32 fresh clips. Its
serial forecast, including the 30-second
reserve for the earlier wave, was 764.379
seconds. The right lane remained at its 32 calibration clips.

The active wave times were 28.066 and
639.240 seconds. A conservative observational
RSS bound across the two modes was 336 MiB, taking the larger
of their summed role peaks plus the coordinator limit.

The left sealed ranges are `[[3840, 5280]]`, with
251,803,475 terminal records. The right sealed ranges
are `[[5280, 5312]]`, with 5,595,770 terminal
records. The exact reached packed controls are
`[3840, 5279, 5280]`.

The cumulative fold has 5,312 clips and
928,882,898 terminal records. Its covered-product
gcd is 1. The original whole window is
open with null gcd and missing ranges `[[5312, 16001]]`.
The view omitting clip 5280 has null whole gcd and exact missing
ranges `[[5280, 5281], [5312, 16001]]`.

Plan SHA-256 `ef5ea1cff8f1b908919aeac1d19a2e3d8c77b6686f303b38f3d3c7664c1ba0b8`.

Cumulative range certificate SHA-256
`ddb637e95e496661b07d71c5932625a55e35015d31918f171b379b6d37a11bbd`.

## Repository evidence and cold check

The predecessor result is [PR #2823](https://github.com/Samsen879/a303656/pull/2823).
This small draft keeps the sources, plans, cumulative and omission certificates.
The separately pinned raw receipt archives and sampled harness are inputs to the
short read-only fold, not included in the source tree.

Root verified both freshly extracted archive manifests and rederived
the JSON certificates for both complete supplied ranges and omission of 5280
from all three original receipt archives, without rerunning the native engines.
The whole window remains open with gcd null.

- Third original compact ZIP SHA-256: `1192986986c97373a29de31217e3b01afe9e251ebd265e324de9c955fdc7ccaa`
- Third raw ZIP SHA-256: `e0f87ae92dca974c6c7347b25b64a488dcb663bd0fbffd28474e91c7232d2dbf`
