# #693 fixed q=4 — central involution of the original row-28 carry

The index-76 graph has p=11, q=4, beta=4+3alpha mod 11, twist 1, x0=1
and original labels (1740,1722,1688,1362). The new assertion is an
internal symmetry of each of these 121 charts. It follows from one
coefficient identity and the inherited #3408 signed translations.
The original-root statement uses the inherited #3426 digit encodings.

## Coefficient identity and exact controls

In the authentic (alpha,j)=(1,4) chart, use the two-coordinate section
(s,t) of #3421. Its conic is C=2s^2+8st+5t^2+7s+2t+7. On the conic,
the original row-28 digit R is given by the remainder U(t)s+V(t), with
U=5+9t+5t^2 and V=4+7t+10t^2+4t^3. Write s=5+u,t=9+v. Exact
expansion in F_11 gives

    C = 6 + 2u^2 + 8uv + 5v^2
    R = u(7+5v^2) + 4v + 4v^3  on C=0.

Thus (u,v) -> (-u,-v) preserves the conic and negates the actual
row-28 digit. The center is outside the conic, so no branch is fixed.
The checker computes the centered coefficients and verifies all 12
signed entries of (1,4) against its immutable receipt. It verifies
reflection in (0,0) separately and verifies that the #3408 displacement
(1,10) sends the entire (0,0) packet to (1,4). The centers are (4,10)
and (5,9). Both parents are matched in #345 by their full original
32-coordinate keys, including literal coordinate x24=47.

The unsigned automorphism (s,t) -> (s,5s-t) of the (0,0) low root set
sends (0,0) and (3,7), both with carry 4, to roots with carries 4
and 10 respectively. So no uniform carry permutation repairs this
unsigned map. Testing the possible images of a noncollinear ordered
triple gives 24 unsigned affine automorphisms. Only identity and
central reflection induce a permutation of the actual carry values.
That assertion can be checked on at most 24 image triples: the
four singly occupied carry values give four distinguished points
which any carry-permuting map must permute. Only identity preserves
each individual carry.

## Transfer to original modular roots

For alpha,j in the fixed graph, let d be the #3408 displacement from
(0,0). Conjugate the reflection in (0,0) by signed translation d.
This gives r -> 2((4,10)+d)-r, sending R to -R on all twelve eligible
low branches. These involutions commute with the known signed chart
translations. The affine carry-permutation classification transfers
by the same conjugation.

For original roots modulo 11^10, choose a #3426 recoverable digit
encoding on each branch and a common ordered tag alphabet. Send the
low branch to its reflected branch, copy the free tags, and solve the
target pivots. Applying this twice restores both the original branch
and all its tags. Thus it is a fixed-point-free involution of all
literal modular roots in each chart. For the unit-restored reps,
copy the prescribed next-residue tags on rows 14,15 and the unused
pivot tags for 26,27. Those next digits and all zero next digits are
preserved. The original row-28 digit is negated modulo 11. The seed,
parent, chart, twist, gauge and physical labels stay fixed.

Each chart has six branch pairs, with 6*11^34 literal roots with least
row-28 digit in {1,...,5} and the same number in {6,...,10}. The carry
multiplicities per chart are one branch each at 1,3,8,10 and two each
at 4,5,6,7. These counts use the inherited modular root coverage.
The construction supplies no affine identity in the 32-coordinate
ambient space and no lift to 11^11.

## Replay

Copy the four immutable inputs with replay_filename in ANCHORS.json
to one flat directory. Then run

    python3 -I -B verify.py INPUT_DIR | diff -u EXPECTED.txt -
    sha256sum -c SHA256SUMS.txt

The replay reads two chart records, verifies the four Git blob pins,
checks the full parent keys and literal chart signatures, and separately
does the coefficient and affine checks. It runs no original solver
or 121-chart audit.
