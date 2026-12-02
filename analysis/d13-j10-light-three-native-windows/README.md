# Three light fixed-U D=13 j=10 windows

This certificate covers exactly `(769,1)`, `(97,1)` and `(97,17)`
from the original fixed-U native rank. The declared clip counts are
266, 395 and 395. The two earlier product receipts and the one bounded
whole control account for 61 previous exclusions. Their keys are
checked for disjointness from this plan. The five zero-terminal ranked
windows stay separate.

The original closed endpoint rule is preserved at every clip. The
packed bitset reads direct coordinates. The standard eight-gate
program reads four base CRT gates followed by four quotient masks.
The driver requires byte equality for both streams and exact equality
of the numerical per-mask products, then rechecks every terminal
physical address against the original gates. Both implementations
use the frozen native inputs, mask table and stock arithmetic.
Every worker performs the inherited literal seven-row anchor and
signed nonsquare checks. The pinned tags are 1694572635 and 337744603.

A window's stock cover meets every possible native factor
allocation. A true divisor would therefore have a nontrivial gcd
with its stock cover and would make the product gcd nonunit.
A whole exclusion requires every declared clip, equal per-mask
rank counts, endpoint continuity, exact residue folds and unit gcd.
Terminal counts refer to projected addresses. An incomplete fold
uses a null whole gcd and keeps the precise missing clip indices.
Resuming verifies existing clip bytes and skips their computations.

The earlier measured planning charges gave approximately 1,204
seconds for putting 266 wide-cover and 395 narrow-cover clips on one
worker, so the jobs were declared as a two-worker wave followed by a
one-worker wave. Each wave has its own 938-second coordinator deadline
with no new clips after 930 seconds. The outer guard is 952 seconds.
The coordinator has a 40 MiB address-space limit and each of the
at-most-four active Python and native processes has a 112 MiB hard
limit. The conservative combined limit is 488 MiB while work is
paired, and the separate offline fold uses 256 MiB. The spools
are partitioned by window and protected by a local launch lock.

## Public tree inputs

Each path below is an immutable commit and a directory within it.

| Variable | Commit and directory |
|---|---|
| `ranked` | [#2785 `ddecf297e474751b93560f7aebbfab7305feca23/analysis/d13-j10-cached-quotient-band-rank-and-budget`](https://github.com/Samsen879/a303656/tree/ddecf297e474751b93560f7aebbfab7305feca23/analysis/d13-j10-cached-quotient-band-rank-and-budget) |
| `budget` | [#2764 `53015971658d58a76467f0e4267e84a3b6ebfea0/analysis/d13-j11-quotient-wheel-support-cover`](https://github.com/Samsen879/a303656/tree/53015971658d58a76467f0e4267e84a3b6ebfea0/analysis/d13-j11-quotient-wheel-support-cover) |
| `native` | [#2757 `1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window`](https://github.com/Samsen879/a303656/tree/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window) |
| `sealed` | [#2781 `9ee605ce163fca79b21d8bb7ec344e42651f529c/analysis/d13-j11-close-both-s1-signs/merged.json`](https://github.com/Samsen879/a303656/blob/9ee605ce163fca79b21d8bb7ec344e42651f529c/analysis/d13-j11-close-both-s1-signs/merged.json) |
| `initial` | [#2787 `3358cbd9d9f83ba3ce8cd6b39e9a634c09c1719f/analysis/d13-j10-eight-original-windows-packed-quotient`](https://github.com/Samsen879/a303656/tree/3358cbd9d9f83ba3ce8cd6b39e9a634c09c1719f/analysis/d13-j10-eight-original-windows-packed-quotient) |

The SHA-256 table in `PUBLIC_INPUTS.txt` gives file pins.
`advance_result.json` is supplied in the raw package. In this compact Git tree, use the immutable [preceding #2795 fold](https://github.com/Samsen879/a303656/blob/9c72d48e7c6ca8dad5760226ac9bbb7668b17cda/analysis/d13-j10-close-52-medium-windows/evidence/result.json), which has
SHA-256 `7d634498b1277b02d23151451b18de0d0fb6b0a2eeacb3afd989d4471a436258`.

With those variables pointing to local copies, run the following on
Linux x86 with POPCNT, GMP development headers, Python 3.10+ and two
available CPUs. Each command's first parameter selects an independent
mode. Use a new `replay` directory for regeneration.

```sh
paths=(replay "$ranked" "$budget" "$native" "$sealed" "$initial" advance_result.json)
bash public.sh freeze "${paths[@]}"
cmp replay/plan.json evidence/plan.json
bash public.sh build "${paths[@]}"
bash public.sh run-ab "${paths[@]}"
bash public.sh fold "${paths[@]}" --fold-out replay/ab
# Read replay/ab/result.json, then choose the next bounded command.
# If both AB windows are complete:
bash public.sh run-c "${paths[@]}"
# Alternatively, if only (97,1) has a missing suffix:
# bash public.sh run-bc "${paths[@]}" --attempt 1
bash public.sh fold "${paths[@]}"
cmp replay/fold/result.json evidence/fold/result.json
python3 -IB audit.py --rank "$ranked" --initial "$initial/evidence/result.json" \
  --advance advance_result.json --spools replay --fold replay/fold > replay/compact.json
cmp replay/compact.json compact.json
```

Use a fresh `--attempt` number to resume a wave. The
`run-bc` command requires a complete `(769,1)` spool and a partially
complete `(97,1)` spool. It starts the two disjoint signed windows
under the same cap and records the incoming checkpoint indices.
It was used in the recorded run after the slower first wave.
Completed clips are validated and skipped. Use `--fold-out replay/snapshot-1`
for a new immutable fold after an earlier partial fold.

## Raw receipt replay

The raw package also contains the original ranked archive, the archive-mode
driver, the prior results and labelled spools. It needs no GitHub checkout
for the read-only audit. It includes every clip receipt and both hashes for
each agreed stream. Native regeneration recreates the streams.

```sh
sha256sum -c SHA256SUMS
python3 -IB audit.py --rank D13_fixed_U_qp3_j10_cached_bands.zip \
  --initial initial_result.json --advance advance_result.json \
  --spools evidence --fold evidence/fold | cmp - compact.json
python3 -IB light.py fold --archive D13_fixed_U_qp3_j10_cached_bands.zip \
  --driver archive_driver.py --initial initial_result.json --advance advance_result.json \
  --out evidence --fold-out cold-fold
cmp cold-fold/result.json evidence/fold/result.json
```

## Recorded outcome

Both engines agreed on all 1,056 clips and 202,373,495 terminal
addresses. All three whole cofactors have unit product gcd. The
independent fold produced the same residues and complete rank totals.

The first wave ran for 930.515 seconds. Its checkpoint
excluded (769,1) and left (97,1) open with exact missing clips
[350,395). The public-tree recovery wave ran for 561.927 seconds.
It validated and skipped 350 existing (97,1) clips, generated only
the 45 missing clips, and generated all 395 clips of (97,17).
The first phase checkpoint is retained under `evidence/ab`.
Summing reported role peaks plus the 40 MiB coordinator limit gives
observational combined RSS upper bounds of 230 and 213 MiB.
The public-tree build reproduced all three preceding native binaries
byte for byte. Both anchor and signed nonsquare controls replayed.

The five nonempty windows outside this experiment are (1,1),
(1,17), (17,1), (17,17) and (193,1), totaling 37,999 clips.
The five zero-terminal rank entries remain separate.

Plan SHA-256 `9d5c0b87f070ff1311562b3e6de95165858c9b90f07252af4c88c0dfb8f7b1b8`.

Whole fold SHA-256 `f1439d42b76c82c2f22eb404f3cff4f531cca31e4510add277bfa2ffa21aea7d`.

Compact receipt SHA-256 `421281bba1a505c3021d3b1e97f58f53d99795f3fd5cd7fea1689760d7dc8845`.

The root cold offline audit checked both receipt-side folds. An independent omission check deleted final clip 394 of (97,17); the entire window reopened and its gcd became null. See `ROOT_REPLAY.txt`.