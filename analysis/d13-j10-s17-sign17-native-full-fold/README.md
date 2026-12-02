# Native fixed-U j=10 sign-17 window (17,17)

This is the original signed window on the exact native rank. Its
2,469 clips are partitioned at 1,232, giving `[0,1232)` and
`[1232,2469)`. Each worker has its own atomic clip-receipt spool.
The paired engines are scan-only six and standard eight from the
sample harness frozen at SHA-256
`08e4e53af969862b47affcb5c73bfba075ad0166021f5cc2a0207a17850c5850`.
The launcher checks every hash in that archive and the byte
identity of the harness and scan-only source at the point of use.
The earlier sign-1 exclusion is the distinct pinned receipt
`322e793b01c7425d4dd783f49299423cd29eca58303bf5df33d47e4c086f6b05`.
The verifier requires its original (17,1) key, 2,469 complete
clips, terminal count 473,179,263 and gcd 1.

The paired workers compare the literal terminal byte strings and
per-mask numeric products on every clip. The independently
enumerated eight-gate ranks check the six wheel's six-visit and
terminal counts. A separate scalar pass checks all eight physical
gate predicates, strict sequence within each aligned lane, unique
lane starts, tags, and the physical u hash. Each receipt contains
the original inclusive index/u/e endpoints, stream commitments
from both engines, numerical atom products, and the reduced
product modulo the certified 3,635-bit block-31 cover. Raw receipts
are the immutable per-clip JSONs. Native regeneration checks
the two byte streams at runtime and recreates their commitments.

Packed direct-coordinate runs are exactly clips **0, 1231, 1232
and 2468**. They cover both outer endpoints and both sides of
the split. Their byte/product agreement has its own field in
each affected receipt. Eleven separately pinned old sample
commitments are rechecked when their clips occur in this run.
The six and eight implementations use different emission rules
but share the affirmative affine projection, aligned prefix
lanes, mask tables, stock-cover proof and initial CRT base primes.
The packed controls use direct-coordinate bitsets. Native setup
replays the original seven-row anchors 1694572635 and 337744603
and the original signed in-height nonsquare on both workers.

The coordinator has a 900-second wave guard, with new batch
admission ending 30 seconds before it. Each worker records a
projection after its first 32 new clips (four eight-clip
batches), charging the slowest measured batch for the remaining
full-width clips. Whole closure requires actual completed
clips. The two Python workers and their at-most-one native
child each have hard 112 MiB address-space caps, and the
coordinator has 40 MiB, for an aggregate cap of 488 MiB.

The block-31 cover meets every possible original allocation
edge on this sign. A genuine residual divisor would contribute
a nonunit at a prime in this cover. An exclusion requires all
original clips, exact signed seam adjacency, the original
per-mask counts, and a unit gcd of the whole product. An
incomplete fold has precisely enumerated missing indices and
null whole gcd. All evidence concerns sign 17 of s=17.

## Public inputs and native replay

Use x86 Linux with POPCNT, two available CPUs, C++17, GMP headers
and Python 3.10+. `PUBLIC_INPUTS.txt` pins the individual files.
The variables in the commands refer to these immutable local
directories or files. In the public compact tree, set `sampled` to #2808 below, export `S17_PREVIOUS` as the exact [#2804 fold](https://github.com/Samsen879/a303656/blob/dc9a55b956a439f38ebbc5abba07ee4af39cbcaf/analysis/d13-j10-native-window193-adjacent-fold/evidence/fold/result.json), and set `prior` to the exact [#2811 predecessor fold](https://github.com/Samsen879/a303656/blob/1cce7d5c58a9cf857ebc81c55543e0317767467e/analysis/d13-j10-s17-sign1-native-full-fold/evidence/fold/result.json). The raw archive contains the original ZIP-mode inputs.

| Variable | Public source |
|---|---|
| `ranked` | [#2785 rank, standard eight and helpers](https://github.com/Samsen879/a303656/tree/ddecf297e474751b93560f7aebbfab7305feca23/analysis/d13-j10-cached-quotient-band-rank-and-budget) |
| `budget` | [#2764 known six and j=11 helpers](https://github.com/Samsen879/a303656/tree/53015971658d58a76467f0e4267e84a3b6ebfea0/analysis/d13-j11-quotient-wheel-support-cover) |
| `native` | [#2757 native coefficients and packed engine](https://github.com/Samsen879/a303656/tree/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window) |
| `sealed` | [#2781 merged.json](https://github.com/Samsen879/a303656/blob/9ee605ce163fca79b21d8bb7ec344e42651f529c/analysis/d13-j11-close-both-s1-signs/merged.json) |
| `initial` | [#2787 initial batch driver](https://github.com/Samsen879/a303656/tree/3358cbd9d9f83ba3ce8cd6b39e9a634c09c1719f/analysis/d13-j10-eight-original-windows-packed-quotient) |
| Sampled derivative | [#2808 source and reproducible sample](https://github.com/Samsen879/a303656/tree/916231975af7853614f0bfbc3a1a146aa4aba486/analysis/d13-j10-s17-native-paired-replay-benchmark) |

```sh
args=(replay "$ranked" "$budget" "$native" "$sealed" "$initial" "$sampled" "$prior")
bash replay.sh build "${args[@]}"
bash replay.sh freeze "${args[@]}"
cmp replay/plan.json evidence/plan.json
bash replay.sh run "${args[@]}"
bash replay.sh fold "${args[@]}"
cmp replay/fold/result.json evidence/fold/result.json
```

A fresh `--attempt` runs only unsealed clips after validating
saved receipts. `--lanes 0` or `--lanes 1` selects a single
original range if a slower host requires serial jobs. A later
fold can use a fresh `--fold-out` directory to preserve a partial
fold. Timing measurements vary by host and scheduling.

## Cold raw audit

Unpack the raw archive in a fresh directory. These checks need
only the archive and Python. The numerical fold and independent
auditor both validate the full original range coverage and atom
arithmetic off the raw receipts.

```sh
sha256sum -c SHA256SUMS
python3 -IB offline_fold.py --base archive_driver.py --evidence evidence --out rebuilt
cmp rebuilt/result.json evidence/fold/result.json
python3 -IB audit_sign17.py --rank rank.json --sample sampled_harness.zip --prior-sign1 prior_sign1.json \
  --spools evidence --fold rebuilt | cmp - compact.json
```

## Isolated four-clip public replay

The public rebuild can reproduce the four boundary and seam
receipts using an already checked raw archive. In the following
commands, build and freeze exactly as above in an empty replay
directory before seeding it. Only the four declared packed-control
clips are regenerated. The other 2,465 receipts are revalidated
by the runner and then used in a new whole fold.

```sh
python3 -IB public_probe.py seed --evidence evidence --target replay --bin replay_native
bash replay.sh run "${args[@]}"
bash replay.sh fold "${args[@]}"
python3 -IB public_probe.py verify --evidence evidence --target replay --bin replay_native
```

## Recorded outcome

Verified clips 2,469. Verified terminal records 473,174,391.
Whole status `excluded`. Whole gcd `1`.
Missing half-open clip ranges `[]`.

The two original ranges had 236,193,071 and 236,981,320
terminal records. Their interval gcd values were 1
and 1. The independent offline fold checked every
per-mask count and the exact product at the signed seam.

The first 32 clips projected elapsed times of 735.138 and
741.438 seconds. The paired wave finished in 619.834
seconds with a conservative observational combined RSS bound of
387 MiB. Withholding clip 1232 left exactly [1232,1233) missing
and a null whole gcd in both folds.

The isolated public build regenerated four byte-identical
boundary receipts and reproduced the whole fold in
14.872 seconds of native replay. It reused
and revalidated the other 2,465 receipts.

Plan SHA-256 `8bf740a8e97db4d6e92c2d19798eee9bc62ebeabbd8a3cd076b4765cc2209cfb`.

Whole fold SHA-256 `8cb680899646f330aa3cc4ac49adb00a58283f38849c8cfb9290ae3a3079166f`.

Compact receipt SHA-256 `a0c037f0f15666a830fecb2c48261408ffb2e54cf7aa0459eff045c71091e9ad`.

The root checked both cold receipt folds, withheld split clip 1232, and reproduced the exact public-tree refreeze. See `ROOT_REPLAY.txt`.