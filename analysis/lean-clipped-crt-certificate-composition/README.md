# Certified intersection of two finite integer progressions

A progression is represented by a congruence and inclusive integer bounds.
Its points satisfy lo ≤ x ≤ hi and step ∣ x − residue. A negative step has
the same meaning as its magnitude. A zero step allows just the residue
if it lies within the bounds. Bounds in reverse order give no points.

Submit either a root that satisfies both congruences or an incompatibility
certificate. The incompatibility check tests whether gcd(m,n) fails to divide
the difference of the two residues. The Bézout proof establishes existence
of a common root whenever the difference is divisible by the gcd. Any verified
root yields exactly one class with the canonical LCM period. The checker
distinguishes invalid evidence (none) from a valid empty intersection
(some []).

For positive period d and root r, the clipped intersection contains r + dj
for every integer j between ceil((L − r)/d) and floor((U − r)/d), where
L is the larger lower bound and U the smaller upper bound. The module
checks inclusive clipping, exact length, emptiness, and unique enumeration.

The signed product of the intersection divides the product of either parent
over the same factor function. Thus a gcd-one certificate on either parent
transfers to the intersection, including when products are reduced modulo
the stock. The proof uses occurrence-level divisibility and requires the
selected index list to have no duplicates.

The worked signed join gives [-4, 14] for 2 mod 6 and 5 mod -9 over
[-12, 16] and [-10, 25]. Shortening the first upper bound to 13 removes
14. The overlapping clips [2,3] and [3,4] share 3. Concatenation gives
72 ≡ 2 mod 5, while their union gives 24 ≡ 4 mod 5. The concatenation
still gives gcd 1, so unit status cannot certify the claimed union residue.

This is the independent intersection/certificate counterpart to [#3299](https://github.com/Samsen879/a303656/pull/3299), which proves the different disjoint partition identity.

## Replay

Run with Lean 4.28.0 from this directory.

~~~sh
sha256sum -c SHA256SUMS.txt
set -euo pipefail
lean --version
lean ClippedCRT.lean | cmp ROOT_REPLAY.txt -
~~~

The file imports only Std. Lean prints the declaration-level axiom audit.
