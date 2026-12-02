# Native fixed-U j=10 sign-1 window (17,1)

This is the original signed window on the exact native rank. Its
2,469 clips are partitioned at 1,232, giving `[0,1232)` and
`[1232,2469)`. Each worker has its own atomic clip-receipt spool.
The paired engines are scan-only six and standard eight from the
sample harness frozen at SHA-256
`08e4e53af969862b47affcb5c73bfba075ad0166021f5cc2a0207a17850c5850`.
The launcher checks every hash in that archive and the byte
identity of the harness and scan-only source at the point of use.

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
null whole gcd. All evidence concerns sign 1 of s=17.

## Public inputs and native replay

Use x86 Linux with POPCNT, two available CPUs, C++17, GMP headers
and Python 3.10+. `PUBLIC_INPUTS.txt` pins the individual files.
The variables in the commands refer to these immutable local directories or files. In this public compact tree, point `sampled` to the [immutable #2808 harness tree](https://github.com/Samsen879/a303656/tree/916231975af7853614f0bfbc3a1a146aa4aba486/analysis/d13-j10-s17-native-paired-replay-benchmark) and export `S17_PREVIOUS` as the path to the [#2804 exact predecessor fold](https://github.com/Samsen879/a303656/blob/dc9a55b956a439f38ebbc5abba07ee4af39cbcaf/analysis/d13-j10-native-window193-adjacent-fold/evidence/fold/result.json). Directory-mode independently pins the exact harness inputs used by the original compact ZIP. The raw packet still supports the original ZIP-mode commands below.

| Variable | Public source |
|---|---|
| `ranked` | [#2785 rank, standard eight and helpers](https://github.com/Samsen879/a303656/tree/ddecf297e474751b93560f7aebbfab7305feca23/analysis/d13-j10-cached-quotient-band-rank-and-budget) |
| `budget` | [#2764 known six and j=11 helpers](https://github.com/Samsen879/a303656/tree/53015971658d58a76467f0e4267e84a3b6ebfea0/analysis/d13-j11-quotient-wheel-support-cover) |
| `native` | [#2757 native coefficients and packed engine](https://github.com/Samsen879/a303656/tree/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window) |
| `sealed` | [#2781 merged.json](https://github.com/Samsen879/a303656/blob/9ee605ce163fca79b21d8bb7ec344e42651f529c/analysis/d13-j11-close-both-s1-signs/merged.json) |
| `initial` | [#2787 initial batch driver](https://github.com/Samsen879/a303656/tree/3358cbd9d9f83ba3ce8cd6b39e9a634c09c1719f/analysis/d13-j10-eight-original-windows-packed-quotient) |

```sh
args=(replay "$ranked" "$budget" "$native" "$sealed" "$initial" "$sampled")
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
python3 -IB audit_sign1.py --rank rank.json --sample sampled_harness.zip \
  --spools evidence --fold rebuilt | cmp - compact.json
```

## Recorded outcome

Both sealed ranges completed. Their terminal totals were
236,186,563 and 236,992,700, giving 473,179,263 in total.
Both interval gcds and the whole gcd are 1 against the fixed
block-31 cover. The independent offline fold matched the native
rank, every per-mask total and the exact interval products.
No clips are missing.

The first 32 clips gave projected elapsed times of 740.062
and 740.232 seconds by charging the slowest measured batch
for every remaining clip conservatively. The paired wave finished
in 615.694 seconds, with an observational combined
RSS bound of 385 MiB obtained by summing both worker/child
peaks and the 40 MiB coordinator cap.

With only clip 1232 withheld from a second spool view, both
folds reported exactly [1232,1233) missing, 2,468 verified clips,
and null whole gcd. The omission receipts are in
`evidence/omission1232`. The direct rank file and the rank
archive are both recognized by the offline audit.

Plan SHA-256 `21dae81f4c84f40b68145a42c6dfe5baeab0f2618362849fde15aeee0bda080b`.

Whole fold SHA-256 `322e793b01c7425d4dd783f49299423cd29eca58303bf5df33d47e4c086f6b05`.

Compact receipt SHA-256 `41b041cd1ae7bf71942b37d98f3ef30c313a0418691f7dfeb7085719e834438f`.

The root reproduced both complete archived folds, the boundary-clip omission, and the exact public-tree refreeze.