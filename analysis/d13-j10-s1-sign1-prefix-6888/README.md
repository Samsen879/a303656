# Serial right-range resume of native j=10 (1,1)

The original fixed-U (1,1) window has 16,001 clips. This wave
starts with the exact original sealed prefix [0,5312) and
928,882,898 terminal records. The third-wave certificate is
`ddb637e95e496661b07d71c5932625a55e35015d31918f171b379b6d37a11bbd`
and the third raw archive is
`e0f87ae92dca974c6c7347b25b64a488dcb663bd0fbffd28474e91c7232d2dbf`.

The single worker completes the existing [5280,6720) lane.
It validates each of the 32 existing [5280,5312) receipts from
the third raw archive and records its exact digest in a skip
ledger. It begins native computation at 5312. Every new
receipt in [5312,6720) uses the original plan SHA and original
coordinates. No predecessor receipt is rebound or recopied to
the new spool. The direct packed control at 5280 is carried
from the earlier verified probe. Clip 6719 has a fresh direct
packed check when reached.

The existing #2808 scan-only-six and standard-eight emitters
compare every exact terminal byte string and numerical
per-mask product. Standard-eight counts, scalar physical
gates, strict lane ordering, original inclusive bounds, stock
order and both original anchors and the signed nonsquare
control are checked through the pinned native setup. Both
emitters share the frozen source projection and masks. The
stock cover is the same 3,635-bit block 31.

The 900-second guard is shared by all work in this wave. The
first 32 fresh clips set a forecast using the maximum measured
eight-clip batch. A forecast at or above 840 seconds stops
after calibration and preserves its exact partial span. The
guard ends new batch admission at 870 seconds. One Python
worker and its at-most-one native child each have a hard 112
MiB address-space cap. The coordinator has 40 MiB, bounding the
whole active execution by 264 MiB.

Only after all 1,408 new resume clips finish does the
coordinator consider one adjacent optional block starting at
6720. It uses actual elapsed time and the maximum measured
batch of the complete resumed range. It reserves 60 seconds
for setup, two packed controls and sealing, and admits at most
480 clips in multiples of eight. Fewer than 32 affordable
clips means no optional launch. A separate immutable plan
pins the measured decision, exact admitted endpoint and the
packed controls at both endpoints. The optional worker checks 32
fresh clips against the shared 840-second forecast target and
retains the same global 900-second guard. There is no sign-17
job.

## Cold cumulative verification

The audit reads all three immutable predecessor archives and the
new raw files without changing them. It runs the exact pinned
third auditor over a read-only ZIP view, compares its output
byte for byte to the earlier certificate, then independently
folds the resumed and optionally admitted ranges by clip and
by atom. Globally disjoint clip identities, the original affine
endpoints and the exact measured optional admission are checked.
The covered-product gcd is labeled separately from the whole
gcd. The original whole status stays open with null whole gcd
and exact half-open missing ranges.

Use these named paths to the earlier raw archives:

| Variable | SHA-256 |
|---|---|
| `first_raw` | `507438b32d59ada78ea7e19755f6a6f403653a925fc5bf67229f76cad268af27` |
| `second_raw` | `2b68d131521d1561e339328fc6446d52c09db89125c7c967f3b1077594d88d5e` |
| `prior_raw` | `e0f87ae92dca974c6c7347b25b64a488dcb663bd0fbffd28474e91c7232d2dbf` |

From a fresh extraction of this raw continuation:

```sh
sha256sum -c SHA256SUMS
audit=(--rank rank.json --sample sampled_harness.zip --first "$first_raw" \
       --second "$second_raw" --prior "$prior_raw" --spools evidence)
python3 -IB audit_fourth.py "${audit[@]}" | cmp - range_certificate.json
python3 -IB audit_fourth.py "${audit[@]}" --omit 5312 | cmp - evidence/omission5312.json
```

The omission is a read-only view of a single actual new clip.
It does not amend the historical calibration or skip ledger.

## Public inputs and reproducible run

Use local immutable sources and the exact file pins in
`PUBLIC_INPUTS.txt`, with Python 3.10+, Linux x86 POPCNT,
C++17 and GMP development headers.

| Variable | Immutable public source |
|---|---|
| `ranked` | [#2785 original rank and standard eight](https://github.com/Samsen879/a303656/tree/ddecf297e474751b93560f7aebbfab7305feca23/analysis/d13-j10-cached-quotient-band-rank-and-budget) |
| `budget` | [#2764 six-wheel helpers](https://github.com/Samsen879/a303656/tree/53015971658d58a76467f0e4267e84a3b6ebfea0/analysis/d13-j11-quotient-wheel-support-cover) |
| `native` | [#2757 native source and inputs](https://github.com/Samsen879/a303656/tree/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window) |
| `sealed` | [#2781 merged.json](https://github.com/Samsen879/a303656/blob/9ee605ce163fca79b21d8bb7ec344e42651f529c/analysis/d13-j11-close-both-s1-signs/merged.json) |
| `initial` | [#2787 initial batch driver](https://github.com/Samsen879/a303656/tree/3358cbd9d9f83ba3ce8cd6b39e9a634c09c1719f/analysis/d13-j10-eight-original-windows-packed-quotient) |
| Derivative | [#2808 sample source](https://github.com/Samsen879/a303656/tree/916231975af7853614f0bfbc3a1a146aa4aba486/analysis/d13-j10-s17-native-paired-replay-benchmark) |

The two prior sign receipts are in the first raw archive.
Use a fresh output directory. The optional range on a new host
is determined by its own actual timings. The cold audit below
the recorded outcome verifies this run's exact optional decision
and archived bytes.

```sh
args=(replay "$ranked" "$budget" "$native" "$sealed" "$initial" sampled_harness.zip \
      "$prior_sign1" "$prior_sign17" "$second_raw" "$prior_raw")
bash replay.sh build "${args[@]}"
bash replay.sh run "${args[@]}"
```

## Recorded outcome

The 32 predecessor clips in [5280,5312) were validated and
skipped. The fresh resume forecast was 628.589
seconds. The same original plan sealed `[[5312, 6720]]`
with 246,210,911 new terminal records and exact reached
packed controls `[6719]`. The existing
right range now has 1,440
verified clips and 251,806,681
terminal records. Its interval gcd is
`1`.

After the right range finished, the measured optional decision
admitted `[6720, 6888]`. Its sealed ranges are
`[[6720, 6888]]`, with 29,377,451 terminal records
and reached packed controls `[6720, 6887]`.
The optional 32-clip forecast was
`772838750` microseconds.

Total elapsed time through the last wave was
767.805 seconds. The conservative
combined observational RSS bound was 196 MiB from the maximum
sum of worker and child peaks plus the coordinator cap.

The cumulative fold covers 6,888 clips and
1,204,471,260 terminal records. Its covered-product
gcd is 1. The whole status is open with
null gcd and exact missing ranges `[[6888, 16001]]`.
Omitting clip 5312 returns null whole gcd and exact missing ranges
`[[5312, 5313], [6888, 16001]]`.

Cumulative range certificate SHA-256
`9f0c84867679896556a609172c7cb78f07998d6cc47e7b9b2948cf0d4a60fa4d`.

## Repository scope

The preceding source draft is [#2827](https://github.com/Samsen879/a303656/pull/2827).
This compact source tree carries exact plans, calibration, source, and normal
and omission certificates. The pinned sampled harness and raw receipt spools
are separate inputs. Root replay verified both archive manifests and matched
both cold folds byte-for-byte, without rerunning the native engines.
The whole window remains open.

- Original compact ZIP SHA-256: `953a5725259c0ee064043ed3f543e4c84a916ddd92eeb0d3465a1e30d082fe8e`
- Raw continuation ZIP SHA-256: `5883a2c46dfbfa7135faca144b421cd748d2461e7d72ab71a0a7451a9a376c10`
