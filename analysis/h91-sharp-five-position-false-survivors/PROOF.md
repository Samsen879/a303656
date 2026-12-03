# H91: sharp five-position window for a norm-obstruction certificate

Let (t=1175107921+36516630239u), with integer (uge0), in the original frozen Pell progression. Let (P=10079) and (q=1439). A point is certified here by valuation two at (P), one at (q), and unit values at the other five primes of the original six-row panel. Every five consecutive (u) contain a certified point. Four do not suffice for this specified certificate.

The actual affine lifts in the (u) coordinate give a unique forbidden digit (3543mod P) for the required valuation at (P), and (596mod q) for the required valuation at (q). The prime 161263 is a unit on the entire progression. The four remaining panel rows have their simple root positions in two collections modulo 761 and 197 with minimum circular distances 288 and 16. Thus over five successive (u) each collection eliminates at most one address. Adding the two forbidden lift digits removes at most four addresses total.

Each certified point passes all six original rows at every positive finite odd cap. In the original bounded oriented norm equation, written (U^2-11D^2=100W), the valuation two at inert (P) forces both coordinates divisible by (P). Dividing by (P^2) preserves the inherited height and residue in terms of original (U), and leaves an odd valuation at the distinct inert prime (q). An integral (U,D) is impossible. This is an obstruction to admissible norms, not a positive witness.

The exact native four-position gap starts at (u=9305238331747107675): the consecutive defects are valuation three at (P), valuation two at (q), valuation one at 1523, and valuation one at 3547. The adjoining positions on both sides satisfy the certificate. This shows sharpness only for the specified certificate class. In the original (t) coordinate a window of (182583151195) consecutive nonnegative integers always contains a certified point.

A separate, less restrictive counting certificate allows any non-odd-hit value on the remaining rows up to the stated cap. Retain the two exact forbidden lift digits and the actual mutual exclusions on the three rows sharing modulus 197. Combining the disjoint-root formula with the conditioned endpoint discrepancy method of [#3199](https://github.com/Samsen879/a303656/commit/127cad992cbb4daba5389b35bb8a2e2e5489032d) certifies at least 9,759,488 such norm-impossible points in any ten-million-position (u) window for cap 1, and 9,759,175 for cap 3. These are counts on the selected progression only.

## Replay

```sh
sha256sum -c SHA256SUMS.txt
set -o pipefail
python3 -I -B h91_uniform_normalized_false_survivors.py | cmp ROOT_REPLAY.txt -
```
