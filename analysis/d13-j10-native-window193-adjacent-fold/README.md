# Fixed-U D=13 j=10 signed window (193,1)

The unchanged native rank has 74 original signed windows, including
69 nonempty windows. This experiment covers only the original
`(193,1)` window with its 1,059 clips and 2,363-bit certified stock
cover on blocks 29 and 30. The 64 earlier nonempty exclusions are
separate and their exact pinned key sets are disjoint from this one.
The five zero-terminal rank entries stay separate. It remains a
fixed-U signed-phase proof.

The predeclared clip ranges are `[0,530)` and `[530,1059)`. Both use
the original inclusive physical limits and the original native step
`32 * 3**21`. The folded bounds check that the left range's last
native index plus one equals the right range's first index, with
the corresponding one-step difference in physical e. The clip
files retain the original signed endpoints and each range has its
own spool and receipt commitment.

## Arithmetic and scope

The pinned packed program enumerates direct coordinates using
translated bitsets. The pinned standard eight-gate program builds
four base CRT constraints and intersects the remaining four quotient
masks. For every clip the wrapper checks the complete terminal byte
streams for equality, compares both exact products for every mask,
and runs the scalar test of the eight gates for each emitted
physical address. The two implementations consume the same frozen
native inputs, physical masks and modulus. Both workers replay the
original seven-row anchors 1694572635 and 337744603 and the literal
signed in-height nonsquare. The cover proof for the original graph
is rebuilt from the six exact factor-order blocks.

A genuine residual divisor must meet the selected stock cover.
It would contribute a nonunit to the product in that cover.
If every declared clip is present and both independently computed
folds agree on endpoints, every mask count and the exact product,
a whole gcd of one excludes this signed window. A partial fold has
`whole_gcd: null` and exact missing half-open clip ranges. Each
interval product applies to precisely its listed completed ranges.

The previous comparable narrow-cover run took 930.120 seconds for
350 clips on a paired wave. Linear calibration with overhead gives
approximately 1,450 seconds for 530 clips. The predeclared first
wave therefore stops starting clips after 1,482 seconds, terminates
ongoing work at 1,490 seconds and has a 1,500-second outer guard.
It exits immediately when both ranges finish. The two Python
workers and each worker's at-most-one native child have hard
112 MiB address-space caps. The coordinator has 40 MiB, for a
conservative aggregate cap of 488 MiB during the wave. The offline
fold may use 256 MiB after both workers exit.

## Immutable public trees

| Variable | Source |
|---|---|
| `ranked` | [#2785 `ddecf297e474751b93560f7aebbfab7305feca23/analysis/d13-j10-cached-quotient-band-rank-and-budget`](https://github.com/Samsen879/a303656/tree/ddecf297e474751b93560f7aebbfab7305feca23/analysis/d13-j10-cached-quotient-band-rank-and-budget) |
| `budget` | [#2764 `53015971658d58a76467f0e4267e84a3b6ebfea0/analysis/d13-j11-quotient-wheel-support-cover`](https://github.com/Samsen879/a303656/tree/53015971658d58a76467f0e4267e84a3b6ebfea0/analysis/d13-j11-quotient-wheel-support-cover) |
| `native` | [#2757 `1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window`](https://github.com/Samsen879/a303656/tree/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window) |
| `sealed` | [#2781 `9ee605ce163fca79b21d8bb7ec344e42651f529c/analysis/d13-j11-close-both-s1-signs/merged.json`](https://github.com/Samsen879/a303656/blob/9ee605ce163fca79b21d8bb7ec344e42651f529c/analysis/d13-j11-close-both-s1-signs/merged.json) |
| `initial` | [#2787 `3358cbd9d9f83ba3ce8cd6b39e9a634c09c1719f/analysis/d13-j10-eight-original-windows-packed-quotient`](https://github.com/Samsen879/a303656/tree/3358cbd9d9f83ba3ce8cd6b39e9a634c09c1719f/analysis/d13-j10-eight-original-windows-packed-quotient) |

The exact public file SHA-256 pins appear in `PUBLIC_INPUTS.txt`.
The raw packet includes the two newer prerequisite receipts. For the public compact tree, obtain those same bytes from the immutable [#2795 fold](https://github.com/Samsen879/a303656/blob/9c72d48e7c6ca8dad5760226ac9bbb7668b17cda/analysis/d13-j10-close-52-medium-windows/evidence/result.json) and [#2799 fold](https://github.com/Samsen879/a303656/blob/a72653c2f996b7db8ff61b849a556d103fc5d0b7/analysis/d13-j10-light-three-native-windows/evidence/fold/result.json). The
52-window fold `advance_result.json` has SHA-256
`7d634498b1277b02d23151451b18de0d0fb6b0a2eeacb3afd989d4471a436258`.
The three-window fold `three_result.json` has SHA-256
`f1439d42b76c82c2f22eb404f3cff4f531cca31e4510add277bfa2ffa21aea7d`.

## Native regeneration

Use x86 Linux with POPCNT and two available CPUs, Python 3.10+, a
C++17 compiler, and GMP development headers. Set the five variables
in the table above to the corresponding local directory or file.
Use a fresh work directory for an independent replay.

```sh
paths=(replay "$ranked" "$budget" "$native" "$sealed" "$initial" advance_result.json three_result.json)
bash public.sh freeze "${paths[@]}"
cmp replay/plan.json evidence/plan.json
bash public.sh build "${paths[@]}"
bash public.sh run "${paths[@]}"
bash public.sh fold "${paths[@]}"
cmp replay/fold/result.json evidence/fold/result.json
python3 -IB audit193.py --rank "$ranked" --initial "$initial/evidence/result.json" \
  --advance advance_result.json --three three_result.json --spools replay --fold replay/fold | cmp - compact.json
```

If a wave ends with missing clips, use a fresh `--attempt` value
on `run`. Both workers verify and skip the exact saved clips.
For a new fold after a partial fold, use `--fold-out replay/snapshot-2`
and point the audit at that snapshot. The old fold remains immutable.

## Cold raw audit

The raw packet holds the original source archive, all relevant
prior receipts, both raw spools and the pinned archive-mode driver.
The raw spool contains each clip receipt and the two engine stream
commitments. The native command above regenerates the streams.

```sh
sha256sum -c SHA256SUMS
python3 -IB audit193.py --rank D13_fixed_U_qp3_j10_cached_bands.zip \
  --initial initial_result.json --advance advance_result.json --three three_result.json \
  --spools evidence --fold evidence/fold | cmp - compact.json
python3 -IB window193.py fold --archive D13_fixed_U_qp3_j10_cached_bands.zip \
  --driver archive_driver.py --initial initial_result.json --advance advance_result.json \
  --three three_result.json --out evidence --fold-out cold-fold
cmp cold-fold/result.json evidence/fold/result.json
```

## Recorded outcome

The sole wave finished in 757.738 seconds, with a conservative
observational combined RSS bound of 245 MiB based on the reported
worker/child peaks and the coordinator cap. Both engines agreed
on all 1,059 clips and 202,953,843 terminal addresses. The two
ranges had 101,605,652 and 101,348,191 terminal addresses.
The independent fold verified both interval residues and the
whole-window product, whose gcd is 1.

The recomputed allocation graph has edges (29,30), (29,33) and
(30,32). The 2,363-bit cover on blocks 29 and 30 meets every edge.
The complete record excludes this signed window. The four
nonempty windows outside this experiment are (1,1), (1,17),
(17,1) and (17,17), totaling 36,940 clips.

As an omission control, both folds were rerun after withholding
only clip 530 from a second spool copy. Both reported the open
interval [530,531), 1,058 verified clips and null whole gcd.
The control receipts are under `evidence/omission530`.

Plan SHA-256 `a3f0cda1c85788919e37ffb0d28f8952e0518784e738984bc7cdeccaeab07138`.

Whole fold SHA-256 `6e300cbd144a01a8bc6991086776aaac6d9b2fd3aea394760436f7d4273da6bf`.

Compact receipt SHA-256 `ecc750f254b768300b8a9ee012f1587f8ab5df106941903db71d9c089c6a3c25`.

The root independently verified both archived folds, the exact public-tree refreeze and the omission of the split-boundary clip 530.