# Ordered factor partner windows

For a fixed positive p, the closed product cut L ≤ p*q ≤ U gives the
integer partner interval from ceil(L/p) to floor(U/p). Take the maximum
of the lower endpoint, B, and the optional floor q0. The exact change
for an order constraint is listed below.

| Constraint | Endpoint change |
| --- | --- |
| p ≤ q | Raise lower endpoint to at least p |
| q ≤ p | Lower upper endpoint to at most p |
| p < q | Raise lower endpoint to at least p+1 |
| q < p | Lower upper endpoint to at most p−1 |

After these changes, write the interval as [lo,hi]. For class r modulo
D > 0 its first eligible address at or above lo is f = lo + ((r−lo) mod D).
The exact count is max(0, 1 + floor((hi−f)/D)). Thus a span at least
D−1 guarantees one address or more, and a span less than D has at most
one. A closed span exactly D−1 has exactly one per class. Both weak
orders may include the diagonal q=p.

The checked example uses p=6, B=2, L=19, U=90, q0=5, and r=0 mod 3.
The weak p≤q list is [6,9,12,15], the strict p<q list is [9,12,15],
the weak q≤p list is [6], and the strict q<p list is empty. Replacing
U=90 by U=89 drops the included endpoint 15 and changes the count from
4 to 3.

This is the Lean counterpart for the generic partner-window problem used by [the atlas #3303](https://github.com/Samsen879/a303656/pull/3303), not a verification of native stock products. The exact pinned CRT module is [#3304](https://github.com/Samsen879/a303656/pull/3304).

## Replay

Use Lean 4.28.0. The flat directory includes the byte-identical prior
ClippedCRT.lean and needs only Std.

~~~sh
sha256sum -c SHA256SUMS.txt
set -euo pipefail
lean --version
partner_build=$(mktemp -d)
{
  LEAN_PATH="$partner_build" lean -o "$partner_build/ClippedCRT.olean" ClippedCRT.lean
  LEAN_PATH="$partner_build" lean PartnerWindow.lean
} | cmp ROOT_REPLAY.txt -
rm -r "$partner_build"
~~~

The two files print their declaration-level axiom audits.
