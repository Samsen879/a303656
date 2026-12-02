# D=13 fixed-U, j=10, disjoint packed and standard eight-gate batch

The declared domain is exactly the 52 nonempty signed windows in
`evidence/plan.json`. The first eight excluded window keys and the pinned
`(1326817,17)` control are disjoint from the declaration. The experiment
uses the immutable #2785 j=10 rank and sampled job plan. The sampled
costs choose whole windows only. The costs themselves are not exclusions.

The two workers have disjoint windows and separate receipt spools. They
preserve the closed native endpoints and step `32 * 3**21` in each
window. Each worker replays both original seven-row anchors and the
original in-height nonsquare. Each recomputes the authentic native
stocks, their multiplicative orders, and each selected window's stock
cover. The anchors' tags are 1694572635 and 337744603. The pinned
nonsquare has order index 7776 and factor 55432752090077377.

The packed kernel enumerates direct coordinates using translated
bitsets. The standard eight-gate kernel builds four base CRT constraints
and applies the other four quotient masks. They share the authentic
window, masks, stock arithmetic and signed-height rules. The enclosing
driver requires exact terminal byte equality and equality of numerical
per-mask products for each clip. Each emitted point also passes a scalar
evaluation of all eight original physical masks. These independent
enumeration paths do not remove the need for the shared native input and
cover checks.

A complete window must have every original clip, adjacent closed
physical endpoints, the pinned counts for every mask, and matching
per-clip and per-mask product folds. Its certified stock cover intersects
each feasible native factor allocation. If any genuine divisor lay in
the window it would contribute a nonunit at a prime of that cover. Thus
a unit gcd of the full product against the cover excludes that entire
original signed window. Rank-zero windows are reported separately.
An incomplete window has null whole-window gcd and exact missing clip
indices. The scope is this fixed-U signed phase only.

## Rebuild and independently fold the exact evidence

The compact Git tree includes the frozen plan, selection, stock blocks and exact
whole-window results. The 558 raw receipt boxes are independently regenerated,
then read again by an independent offline audit. This branch is based on the
frozen main and uses these immutable prerequisite trees:

- [rank #2785](https://github.com/Samsen879/a303656/tree/ddecf297e474751b93560f7aebbfab7305feca23/analysis/d13-j10-cached-quotient-band-rank-and-budget)
- [budget #2764](https://github.com/Samsen879/a303656/tree/53015971658d58a76467f0e4267e84a3b6ebfea0/analysis/d13-j11-quotient-wheel-support-cover)
- [native #2757](https://github.com/Samsen879/a303656/tree/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window)
- [sealed j11 fold #2781](https://github.com/Samsen879/a303656/blob/9ee605ce163fca79b21d8bb7ec344e42651f529c/analysis/d13-j11-close-both-s1-signs/merged.json)
- [initial j10 batch #2787](https://github.com/Samsen879/a303656/tree/3358cbd9d9f83ba3ce8cd6b39e9a634c09c1719f/analysis/d13-j10-eight-original-windows-packed-quotient)

Pass the three source directories, then the sealed fold file, then the initial batch
directory (the driver and a prior result in that directory are hash pinned). Run
on LP64 Linux with Python 3.10+, C++17, GMP, compatible x86 POPCNT and two CPUs:

```sh
sha256sum -c SHA256SUMS
bash regenerate.sh RANK_DIR BUDGET_DIR NATIVE_DIR SEALED_FOLD INITIAL_DIR NEW_OUTPUT_DIR
```

The full replay requires roughly seven worker-wall minutes on the reference
machine. There are two workers with a combined conservative address-space
bound of 488 MiB during native work; the final fold runs alone. The native
timeout is bounded. If the first pass ends with a partial fold, the replay
keeps it separately and resumes only missing exact clips in the same plan.
If the second pass also ends partial, the final comparison fails rather than
closing any incomplete window. The original reported archive hash is
`e8e05335c245e9725ee9beeae2a1426812e144c6a9b205fae4a5681de1627408`.
The public-tree adapter changes only how prerequisites are read and preserves
the original plan, selection and result byte for byte.

## Recorded outcome

All 558 declared clips completed (255 and 303 in their respective
spools). Both kernels agreed on all 99,766,729 terminal records. Each
of the 52 newly tested whole windows has unit gcd. There are no
missing indices and no complete windows requiring nonunit
localization. The terminal count counts projected physical addresses
that pass the shared masks. It is not a count of divisors.

The paired native command took 410.546 seconds. Its initial offline
fold reached the coordinator's 40 MiB cap after both workers had
exited. The complete spools were already durable. The standalone
fold then took 1.739 seconds and the independent read-only audit
took 1.626 seconds. The packaged driver raises only the offline fold's
limit once both native workers are reaped. No native clips were rerun
for that correction. An initial soft-limit launch and a wrong input
path each exited before any native clip started.

The peak worker/child RSS measurements (KiB) were 51124/51124 and
51568/51568. Adding those maxima and the parent's 40 MiB cap gives
a conservative upper bound of 241 MiB for the paired run. Elapsed
times and RSS measurements are observational and do not affect the
deterministic proofs.

The earlier nine nonempty exclusions are separate. Five additional
windows have zero terminal rank in the antecedent:
`(193,17), (577,1), (577,17), (6529,17), (55777,17)`.
The eight untouched nonempty windows are
`(1,1), (1,17), (17,1), (17,17), (97,1), (97,17), (193,1), (769,1)`,
with 39,055 clips in total.

Plan SHA-256
`ae54f7000229727ae39152e0291185402584deb35f0a641cfc7d3e5f9b1adc43`.

Selection SHA-256
`cfece8cb8c699d1afb403aff6778e5ed54fb90eaf0fde163fbf38e7d9cab310a`.

Whole-window result SHA-256
`7d634498b1277b02d23151451b18de0d0fb6b0a2eeacb3afd989d4471a436258`.
