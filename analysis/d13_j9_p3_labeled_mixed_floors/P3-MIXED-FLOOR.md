# Labeled product floors for the fixed-U j=9 mixed p3-only chart

For modulus m, give each of three positions its own
domain D_i and floor L_i(r). A candidate x_i contributes
its own residue r_i, so the exact masked table bound is

$$
W=\min_{\ r_i\in D_i,\ (r_1r_2r_3\bmod m)\in M}
 L_1(r_1)L_2(r_2)L_3(r_3).
$$

If the product mask is necessary, every candidate
product is at least W, by multiplicativity of reduction
and monotonicity of multiplication. Thus W above the
signed cap excludes the row. Keeping all three positions
preserves repetitions. Relabeling must move both the
factor and its floor/domain.

The exact adversarial control uses factors 19, 37, 73,
cap 51319, and product residue 13 modulo 17. Give their
respective labels floors 19, 37, 73 at residues 2, 3,
5, and floor 200 at other residues. The actual labeling
fits the cap. Swapping residues 2 and 3 preserves the
product class but incorrectly rules out the actual product
if their labels stay put. Taking a common pointwise
maximum likewise applies a false floor to the first factor.

## Native scope

Restrict to s=2547841 and one owner each from {29,35},
{31,32}, and {33}. Six such rows were live after the
all-owner-33 transfer. The first two positions are 1
modulo 17 by their original orders. The last uses the
full authenticated owner-33 residue table.

For the original allocation u=prod u_i with u_i dividing
R_i, including all repetitions, the literal quotient is
$$
 e=p_3su,\qquad k=f_{28}q p_2(P/s)\prod_i(R_i/u_i),\qquad N=ek.
$$
For E=p_3s the two independent physical cuts give the
intersection of the ranges from E_L ≤ E u ≤ E_U and
K_L E u ≤ N ≤ K_U E u. The replay derives both inclusive
ranges and retains the exact signed phase for e modulo
32*3^19 and the gcd of the original owner orders.
The last signed product is the cap.

The original normalized quotient yields
$uT\equiv17(9-13u^2)\bmod289$ and the upper radicand
constant is 289 modulo 4913. Its square witness and the
trace are divisible by 17. Dividing the upper equation
by 289 and clearing the unit denominator gives the
marked product mask from the preceding proof.
All six rows have minimizing residue tuple (1,1,4) in
the labeled order above. Even the smallest masked lower
bound, 46159580011988517119807006814140033, exceeds the
largest signed cap, 43774953552626294487474000144414721.
The previous masked bounds and current uncoupled bounds
are each at or below the corresponding cap.

The native (29,31,33) tag-1 prime projection
(389539272961,300947477329,373100049073) passes both
physical cuts, the signed phase, the three owner-order
tests, and the current individual floors. Its product
residue 3 fails the mask. It also fails stock membership
and exact e-divisibility. The neighboring (29,30,33)
tag-1 row retains the allowed residue tuple (1,3,3)
below its cap in the floor table. The owner-30 position
keeps its actual variable residue domain.

The transition is 334 to 328. No earlier stock product
or all-owner-33 row exclusion is rerun. Lean proves the
general rule and the native bound from the literal
quotient and marked square premises. The Python check
authenticates source bytes, recomputes the coefficient
reductions and signed cuts, and verifies the attached
floor ranges from pinned prior receipts. Their evaluated
stock products and original witness classification remain
external to these Lean declarations.

[Archived stock](https://github.com/Samsen879/a303656/pull/2691) ·
[Pinned signed heights](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)

## Cold replay

Use Python 3.9 or newer and Lean 4.28.0 Std. The replay
checks dependency hashes, rebuilds the native data and
Lean declarations, and compares the exact receipt.

~~~sh
git apply --include=check_high_s.py /path/to/D13-high-s-one-prime.patch
git apply --include=check_owner35.py /path/to/D13-high-s-owner35-tag17.patch
git apply --include=check_multiprime_allocation.py --include=MULTIPRIME.receipt.json \
  /path/to/D13-high-s-multiprime-allocation.patch
git apply --include=check_p3_29triple.py --include=P3-29TRIPLE.receipt.json \
  /path/to/D13-multiprime-p3-29triple.patch
git apply --include=check_p3_floor_transfer.py /path/to/D13-multiprime-p3-floor-transfer.patch
git apply --include=P3-29TAG1-TAIL.receipt.json /path/to/D13-multiprime-p3-29tag1-tail.patch
git apply --include=check_p3_owner35_floor.py --include=P3-OWNER35-FLOOR.receipt.json \
  /path/to/D13-multiprime-p3-owner35.patch
git apply --include=OrderedTrace.lean --include=check_p3_order17.py \
  --include=P3-ORDER17.receipt.json /path/to/D13-multiprime-p3-order17.patch
git apply --include=SingletonMask.lean --include=check_p3_singleton33.py \
  --include=P3-SINGLETON33.receipt.json /path/to/D13-multiprime-p3-singleton33.patch
git apply --include=check_p3_pair33.py --include=P3-PAIR33.receipt.json \
  /path/to/D13-multiprime-p3-pair33.patch
git apply --include=TripleMask.lean --include=check_p3_triple33.py \
  --include=P3-TRIPLE33.receipt.json /path/to/D13-multiprime-p3-triple33.patch
git apply /path/to/D13-multiprime-p3-mixed-floor.patch
bash replay-p3-mixed-floor.sh /path/to/order-caps.zip /path/to/handoff.json
~~~

An optional third argument supplies the Lean executable.
Compiled modules use a temporary directory.
