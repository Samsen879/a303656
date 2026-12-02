# First bounded native j=10 (1,1) block

This evidence covers only the first two approved ranges, [0,480)
and [480,960), of the original 16,001 clips. The earlier (17,17)
receipt is pinned at SHA-256
`8cb680899646f330aa3cc4ac49adb00a58283f38849c8cfb9290ae3a3079166f`.
The launcher also checks the distinct (17,1) antecedent. The
scan-only derivative and harness come from the #2808 sample
archive at SHA-256
`08e4e53af969862b47affcb5c73bfba075ad0166021f5cc2a0207a17850c5850`.

## Graph, endpoints and admission

Native setup checked the original projection and the exact
physical inclusive endpoints. The (1,1) allocation graph has
edges (30,31) and (31,33), so its minimal hitting covers are
{31} and {30,33}. They have exact modulus widths 3,635 and
5,424 bits. The two-operand cover is a literal alternate
modulus, with independent numeric atom comparisons on clips
0, 479, 480 and 959. Its agreement is scoped to those probes.
The primary {31} cover has packed checks at clips 0, 137, 479,
480, 719 and 959, all of which were put into the production spool
after the measured plan was frozen. The final original clip
16000 was checked arithmetically for its inclusive endpoint.
No terminal scan was run there.

The slowest serial preflight pair plus scalar checks took
587,764 microseconds. A conservative admission model doubles
that per-clip cost for two workers, reserves 60 seconds for
setup and 30 seconds before the 900-second guard, and chooses
the largest affordable multiple of eight up to 480 per spool.
This selects the requested two 480-clip ranges. Each production
worker has a hard 112 MiB address-space cap that its at-most-one
native child inherits. The coordinator has 40 MiB, so the total
cap is 488 MiB. The first-32 ledger includes one reused packed
preflight receipt and 31 fresh clips per worker. The measured
seven-clip batch is normalized to eight when projecting the
remaining cost.

## Exact products and scope

Every production clip compares the two actual byte strings
and each per-mask product. The standard eight engine supplies
its independent stage counts. A scalar pass tests all physical
gates, lane ordering and tags and computes the physical u
stream digest. Both original seven-row anchors and the signed
nonsquare control are replayed. All engines share the frozen
native projection, gate inputs and stock proof.

Only sealed per-clip JSON receipts contribute to the interval
products. The two independent folds keep separate missing
ranges and compute the interval product gcd only for complete
intervals. They also verify adjacency at clip 480 using the
original affine e step. The prior fold's `role:"whole"` field
is a per-clip schema tag. The new whole-window state stays open
with null whole gcd, independently of the block product's gcd.
Only the first 960 clips are authorized for this block, and the
runner cannot launch the other sign.

## Immutable inputs and replay

Use x86 Linux with POPCNT, two available CPUs, C++17, GMP headers
and Python 3.10+. `PUBLIC_INPUTS.txt` lists exact file hashes.

| Variable | Immutable public source |
|---|---|
| `ranked` | [#2785 rank, standard eight and helpers](https://github.com/Samsen879/a303656/tree/ddecf297e474751b93560f7aebbfab7305feca23/analysis/d13-j10-cached-quotient-band-rank-and-budget) |
| `budget` | [#2764 known six and j=11 helpers](https://github.com/Samsen879/a303656/tree/53015971658d58a76467f0e4267e84a3b6ebfea0/analysis/d13-j11-quotient-wheel-support-cover) |
| `native` | [#2757 native coefficients and packed engine](https://github.com/Samsen879/a303656/tree/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window) |
| `sealed` | [#2781 merged.json](https://github.com/Samsen879/a303656/blob/9ee605ce163fca79b21d8bb7ec344e42651f529c/analysis/d13-j11-close-both-s1-signs/merged.json) |
| `initial` | [#2787 initial batch driver](https://github.com/Samsen879/a303656/tree/3358cbd9d9f83ba3ce8cd6b39e9a634c09c1719f/analysis/d13-j10-eight-original-windows-packed-quotient) |
| Sample derivative | [#2808 two-sign sample](https://github.com/Samsen879/a303656/tree/916231975af7853614f0bfbc3a1a146aa4aba486/analysis/d13-j10-s17-native-paired-replay-benchmark) |

Provide local copies of those five variables. In this compact public tree, set `sampled` to the #2808 directory in the table, export `S17_PREVIOUS` as the exact [#2804 fold](https://github.com/Samsen879/a303656/blob/dc9a55b956a439f38ebbc5abba07ee4af39cbcaf/analysis/d13-j10-native-window193-adjacent-fold/evidence/fold/result.json), and set `prior1` and `prior17` to the exact [#2811 fold](https://github.com/Samsen879/a303656/blob/1cce7d5c58a9cf857ebc81c55543e0317767467e/analysis/d13-j10-s17-sign1-native-full-fold/evidence/fold/result.json) and [#2815 fold](https://github.com/Samsen879/a303656/blob/fd0bedb2e8dfe57ce417e25f5efc826107828c30/analysis/d13-j10-s17-sign17-native-full-fold/evidence/fold/result.json). The standalone raw archive retains the older ZIP-mode prerequisites. For an exact replay,
seed the original immutable preflight record. The preflight mode
can also measure a fresh host in a different output directory,
which makes a new plan SHA because it binds the new measurements.

```sh
args=(replay "$ranked" "$budget" "$native" "$sealed" "$initial" "$sampled" "$prior1" "$prior17")
bash replay.sh build "${args[@]}"
mkdir replay
cp evidence/preflight.json replay/
bash replay.sh freeze "${args[@]}"
cmp replay/plan.json evidence/plan.json
bash replay.sh run "${args[@]}"
bash replay.sh fold "${args[@]}"
cmp replay/fold/result.json evidence/fold/result.json
```

Resume with a fresh `--attempt` value and the same plan. The run
lock prevents overlapping waves, and the runner validates and
skips all saved clip receipts. The two immutable ranges can
also run serially with `--lanes 0` or `--lanes 1`. Use
`--fold-out replay/snapshot-2` to preserve an earlier partial fold.

## Cold audit and raw receipts

These commands need only the unpacked raw archive and Python.
Both audit paths treat the original receipt spools as read-only.

```sh
sha256sum -c SHA256SUMS
python3 -IB offline_fold.py --base archive_driver.py --evidence evidence --out rebuilt
cmp rebuilt/result.json evidence/fold/result.json
python3 -IB audit_block.py --rank rank.json --sample sampled_harness.zip \
  --prior-sign1 prior_sign1.json --prior-sign17 prior_sign17.json \
  --spools evidence --fold rebuilt | cmp - compact.json
```

## Recorded interval result

Verified 960 clips with 167,871,523 terminal records.
The block gcd is `1`.
The whole window has null gcd and exact missing ranges `[[960, 16001]]`.

The intervals had 83,938,167 and 83,933,356 terminal
records. Their interval gcd values were 1 and
1. Each worker sealed 477 new clips and revalidated
three preflight receipts. The first-32 projections were 225.067
and 220.785 seconds. The production wave took
223.070 seconds, with a conservative combined measured
RSS bound of 352 MiB from both worker and child maxima plus
the coordinator limit.

A separate omission control withheld seam clip 480. The block gcd
and whole gcd remained null, with exactly [480,481) additionally
missing. The omission receipts are under `evidence/omission480`.

Plan SHA-256 `3530803d33b912012df181786f50bd94d718ae0399d644a0a3d33412d174f0a5`.

Whole open-fold SHA-256 `be623e9cf761c3c7bd788df02428e9704585a7063c5d066d81b0e96b1bf1fdf6`.

Compact interval certificate SHA-256 `40d6fefec5e914308710077d54a56363041223fe64938aa6ca2095ef6e848d4f`.

Root cold folds, exact omission control and public directory source refreeze passed; see `ROOT_REPLAY.txt`.