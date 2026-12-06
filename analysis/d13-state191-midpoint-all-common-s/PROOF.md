# State 191: all equal smooth cofactors in the high-c gap-j=1 sector

Retain the same original signed state 191, receiver 1694572635,
(222241,1) in the 3-adic chart j=1, two physical orientations,
literal quotient, and closed product endpoints L,U of
[#3261](https://github.com/Samsen879/a303656/pull/3261).
Consider a common odd normalized p-1 multiplier c>=160,
a common 12000-smooth p+1 cofactor s, and distinct p+1 large prime
labels with the gap parameter j=1 from that result. This certificate
has no squarefree-kernel restriction. It does not exclude other gap
parameters, unequal cofactors, or the entire signed key.

Let w=16416c, t=(ell_p+ell_q)/2, with ell_p and ell_q the original
odd p-1 order labels. The gap rule gives

    ell_p=t-s, ell_q=t+s, p=1+w(t-s), q=1+w(t+s).

Since s is odd, t must be even. Setting n_t=1+w*t/2, the p+1
equations imply s|n_t and the two large labels equal n_t/s-w/2
and n_t/s+w/2. Only the true factors of n_t are needed.

The two possible native roles for (p,q) modulo 17 are (8,9) and
(9,8). Therefore 1+wt=0 mod 17 and t lies in one exact mod-34
class. The exact replayed common multiplier filter of #3255 gives
c=169,171,175. With p0=1+w*266663, s is at most
floor((floor(U/p0)-p0)/(2w)), since q-p=2ws and p>=p0.
Also pq=(1+wt)^2-(ws)^2. Substituting 1<=s<=S in these exact
inequalities gives a complete finite interval for t. The lower
test is 1+wt>=sqrt(L+w^2), the upper 1+wt<=sqrt(U+(w*S)^2).
The order floor also implies t>=266664. Only 302 midpoints in
the resulting mod-34 classes are needed.

For each midpoint, factor n_t exactly by the pinned trial bound.
Keep all 12000-smooth divisors s within its bound and having the
actual oriented role. Since p=q=-1 mod s, both cleared native
radicands must read as squares at pq=1 modulo s. Apply the two
exact bounds on pq and the floor on ell_p before testing the
other small square masks from the original signed axes. The stage
counts for c=169,171,175 are respectively

    (midpoints, role divisors, fixed square survivors, in-height, survivors)
    (109,29,18,16,0), (102,39,19,17,0), (91,10,1,1,0).

The 34 original height projections are exactly hashed in the
receipt. Every candidate genuine prime factor is larger than
61, so reading the square characters as unit values at 11,23,37,61
is safe for actual pairs. Independently both products of the 34
projected factors have gcd 1 with the exact reduced M33 stock,
which would be impossible if a genuine allocation occurred.
The previous out-of-kernel projection at (c,t,s)=(171,280180,9697)
is recovered with the real closed height and signs before rejection:
q is composite and its original companion label is 7*41411.
No actual prime allocation or integer-square witness is claimed.

## Replay

Place the three immutable public inputs listed in
[#3255](https://github.com/Samsen879/a303656/pull/3255) with its
byte-pinned replay.mjs under the name shared-replay.mjs. The
first command runs the pinned original reconstruction, emits
only the mathematical axes as exact hexadecimal integers, and
pipes them straight to the independently cold-run certificate.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    node emit_axes.mjs | python3 -I -B replay.py | cmp ROOT_REPLAY.txt -
