# Batch signed window changes for the frozen H91 panel

Use [#3109](https://github.com/Samsen879/a303656/pull/3109)'s exact literal pass count and [#3114](https://github.com/Samsen879/a303656/pull/3114)'s pinned signed endpoint semantics. The interval at shift s is the closed integer interval [L+s,R+s]. Let B(k) be 1 if a physical address fails the original frozen panel, and 0 otherwise. Moving from s−1 to s removes L+s−1 and adds R+s. Therefore the change in the number of literal passes is exactly B(L+s−1)−B(R+s). It is enough to build the two endpoint masks only for the requested interval of shifts. Mark a failing address once, regardless of how many primes veto it. The same physical address may generate entering and exiting events at different shifts; keep both. If two events land at the same shift, add their signs before updating the count or its extrema. The anchored change at s=0 fixes the additive constant throughout.

On all 2,000,001 integer shifts from −10^6 through 10^6, the minimum relative count is −60, attained in three runs containing 16 shifts; the first run is [134720,134724]. The maximum +152 occurs only at 966204. The first strict change of sign, disregarding intermediate zero shifts, has differences +1,0,0,−1 at shifts −596514, −596513, −596512 and −596511. The run has 424,281 nonzero steps and 26,615 paired cancellation steps.

The first native paired cancellation is at shift −999906. Both the entering and outgoing address fail, so the relative count stays +72. In a different control, address 865571009591549 is hit by two true odd shells but is marked only once. It still contributes separate entering and exiting events three shifts apart. The old independent thin-strip count is also checked at 83 distinct nonzero queries, including the stated extrema, using 2,845,224 CRT probes. Timing is host-dependent and is stripped from the stable replay. The wide anchor is not recomputed here.

This implementation builds finite masks in the two thin endpoint ranges; it does not claim a sublinear bound in the number of requested adjacent shifts in general, or make an assertion about primes absent from the frozen panel.

```sh
set -o pipefail
sha256sum -c SHA256SUMS.txt
python3 -I -B h91_boundary_event_sweep.py --check-crt |
  sed -E '/^band build seconds /d; s/ seconds [0-9.e+-]+$//' |
  cmp ROOT_REPLAY.txt -
```
