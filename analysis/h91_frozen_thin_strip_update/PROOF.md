# Exact endpoint-strip changes for a frozen H91 window

The anchor is the inclusive signed window [-10^15,10^15] and its exact finite-panel pass count 1,761,211,992,153,748, as established by [#3109 at its fixed head](https://github.com/Samsen879/a303656/tree/f1d83c0889a83cd81a60580e54d9700f7fc2b960/analysis/h91_frozen_literal_parity_1e15). The pass indicator is fixed at each signed physical address independent of which window contains it. Consequently for closed integer intervals I and J,

S(J) - S(I) = S(J \ I) - S(I \ J).

Each difference is expressed as a disjoint union of at most two inclusive strips. The overlap never needs rescanning. For each strip the pinned quotient CRT engine counts optimistic depth-two passes. The actual union of established higher odd shells is subtracted, with coincident physical addresses removed only once. The remaining depth-two-passing singleton candidates are individually tested to the first nonzero digit. Hence each strip's literal count is exact; the certificate works for shrinking, expanding, and either direction of translation.

| Window change | Entering passes | Exiting passes | Difference | Exact new count |
|---|---:|---:|---:|---:|
| Translate left by 10^8 | 88,060,646 | 88,060,612 | +34 | 1,761,211,992,153,782 |
| Translate right by 10^8 | 88,060,700 | 88,060,369 | +331 | 1,761,211,992,154,079 |
| Extend right endpoint by 64 | 57 | 0 | +57 | 1,761,211,992,153,805 |

The closest count change is at displacement +7 on the right and -14 on the left, both +1, with all smaller nonzero shifts in the corresponding direction checked. The two 10^8 translations used 445,724 and 446,072 CRT probes, against 625,449,380 in the frozen full-window threshold-64 count. These are measured work counts for this panel, not a universal scaling statement.

At 865571009591549, two actual depth-three shells survive depth two but cause only one subtraction. A closed shift taking this point in and releasing a literal pass changes the count by -1. At -560158064815864, two depth-three shells coincide but the point already fails a different prime at depth one, so subtract zero. The actual remaining singleton -614825977997666 resolves at depth five rather than being approximated.

The two dependencies are exact byte pins. Use the C++17-capable environment from #3109. Timing fields are removed for exact comparison.

```sh
set -o pipefail
sha256sum -c SHA256SUMS.txt
python3 -I -B h91_thin_strip_update.py --check-16 |
  sed -E 's/, seconds=[0-9.e+-]+\)/)/g; s/ strip-seconds [0-9.e+-]+$//' |
  cmp ROOT_REPLAY.txt -
```
