# Exact shift extrema under endpoint synchronization

Use the frozen 103-row, 221-root H91 panel from [#3107](https://github.com/Samsen879/a303656/pull/3107). For any integer shift step let k be the exiting address, so the entering address is k+W for positive closed-window width W. The change in the number of literal passes is the difference of their two failure indicators, as in [#3114](https://github.com/Samsen879/a303656/pull/3114).

At a fixed prime p, the threshold valuation ≥e is periodic modulo its authenticated T_p p^(e−1). If W is a multiple of T_p p^(h−2) for every prime, k and k+W agree on all thresholds through depth h−1. If both also miss depth h for every prime, then their actual valuations are equal prime by prime. The shift increment is therefore zero. The depth-h hit classes on either boundary contain every possibly nonzero increment. For each such physical class, intersect the exit interval after subtracting either boundary offset and take its ordered integer representatives. For a span strictly smaller than every depth-h period this gives at most 442 possible steps across the two sides. If all periods at depth h divide W, the two hit-class sets agree and 221 suffice. Direct literal parity checks distinguish even and odd at each surviving candidate; the resulting gaps have constant relative count. The argument is relative to an anchor shift, not a computation of the large absolute anchor count.

Set L=−614825977997666, D5=lcm_p(T_p p^4) of bit-length 7089, and examine shifts −123456 through 234567. Two actual controls each leave only step 1 as a candidate:

- W=1439 D5: the only retained outgoing and incoming nonzero valuation is 5 at prime 1439. The relative shift count is identically zero.
- W=749 D5: the same outgoing point has valuation 5; the entering has valuation 6. The offset is 0 up to shift 0 and +1 from shift 1. With the candidate depth raised to 6, only the entering hit class remains, so a one-sided outgoing test would incorrectly miss the sole change.

The original window width 2·10^15+1 is not divisible by any of the 103 tame periods. Because every frozen row's root count is coprime to its period, no smaller shift can stabilize its entire root set: any translation stabilizer has orbits whose length divides the period and the root count. In an actual signed control with that width the endpoints 1000000003000054 and 3000000003000055 both miss all depth-two hits, but the outgoing address has valuation 1 at prime 823 and the entering point passes. Their different literal indicators directly show that higher-depth-only candidates do not suffice at the original width.

Neither the synchronization theorem nor these controls requires a scan of every shift. All valuations and possible candidates are for the original frozen finite panel only.

```sh
set -o pipefail
sha256sum -c SHA256SUMS.txt
python3 -I -B h91_synchronized_extrema.py | sed -E 's/ seconds [0-9.e+-]+$//' | cmp ROOT_REPLAY.txt -
```
