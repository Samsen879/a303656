# One complete stock product for the canonical owner-31 image

This closes the original fixed-U j=9 high-s p3-only
(30,31,35) row with tag 17 and s=3168481. The scoped
ledger moves from 327 to 326 under the inherited
witness-to-quotient, owner-order, stock-allocation and
prime-floor assumptions.

## Projecting all prefixes at once

Let a,b,c be the factors from owners 30,31,35, and
set $y=ac$ and $E=p_3s$. The original candidate uses
$$
e=Eyb,\qquad
k=f_{28}q p_2(P/s)(R_{30}/a)(R_{31}/b)(R_{35}/c)
  \prod_{i\ne30,31,35}R_i,\qquad N=ek .
$$
In particular b must divide the authentic reduced
$R_{31}$. The independent closed cuts for e and k
give the product interval by intersecting
$E_L\le Eyb\le E_U$ and $K_LEyb\le N\le K_UEyb$.
Use its lower endpoint L and the final signed
endpoint U for the exact tagged phase and owner
orders. Here $L=34459251112766155524949642419976512$
and $U=35200344087427676155627688425301777$.

For each fixed prefix ($y\ge Y$), the original full
signed phase gives a class for b modulo
$M=32\cdot3^{19}$ by inverting Ey. Joined with
the owner-31 order class, it has period
12,013,134,522,912. The original upper bound is below
one full period for every allowed prefix, so a valid
b is the literal canonical lift.

The prefix owner orders have gcd 2736, and their
common factor with M is 144. Thus every actual prefix
has $y\equiv1\bmod144$. Reducing the exact signed
phase modulo 144 gives
$$
 b\equiv E^{-1}\theta\equiv17\pmod{144}.
$$
Join with $b\equiv1\bmod5168$ to get
$b\equiv41345\bmod46512$. Since
$Y=296728551649\cdot389539209313$,
$b\le\lfloor U/Y\rfloor=304534425430$.
With the inherited owner-31 lower floor, the image
is covered by 167,825 addresses from 296728554689
through 304534384577, inclusive.

## Reverse check and stock certificate

The progression is also the exact image in the
relaxed model for y. That model retains $y\ge Y$,
the prefix order class, both physical cuts, and the
full tagged phase. It omits labeled factorization
and stock requirements on y. For a proposed b,
its reverse phase equation joins a class modulo M
with $y\equiv1\bmod2736$. Compatibility modulo 144
follows from the definition of the image progression.
The reverse period is $S=706654971936$.

The first reverse lift is the upward-rounded class
at $\max(Y,\lceil L/b\rceil)$. A single check at the
largest projected b, denoted B, gives uniform room
for every reverse class: $B(Y+S-1)\le U$ and
$L+BS\le U$. Either lower-endpoint choice leaves room
for rounding by at most S-1. This proves reverse
existence for the relaxed model. The exact replay
independently computes the first reverse lift for
each projected b.

The contiguous product and the reverse traversal
give the same residue and gcd 1 with the pinned
3,635-bit reduced owner-31 stock. A genuine allocation
would give a b dividing both the stock and the
complete image product. This excludes the entire
prefix family in the row without enumerating the
labeled pairs or using another prime mask.

The prior canonical lift b=298441545137 occurs at
index 36829 of the complete image. Its stock gcd
is 1 and its projected e fails literal divisibility.
The previously empty fixed prefix remains empty.
The replay checks the reverse lift at the final image
address and that the next address would exceed the
upper cut even at the minimum prefix product.
Removing the final address changes the fold and
fails coverage even though the shortened gcd is 1.

## Replay boundary

Lean 4.28.0 Std checks phase projection, the uniform
reverse window, canonical identity, exact progression
membership and the stock contradiction from a
faithful product. Python authenticates the archive
and prior receipts, reconstructs both cuts and phase,
and evaluates the two numerical paths. Original
candidate classification and the large evaluated
products remain external to Lean. The source bundle
contains no raw archives or previous stock scans.

[Archived stock](https://github.com/Samsen879/a303656/pull/2691) ·
[Pinned signed heights](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)

Use Python 3.9+ and the pinned Lean toolchain.
Prepare the following files in an empty directory.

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
git apply --include=check_p3_order17.py --include=P3-ORDER17.receipt.json \
  /path/to/D13-multiprime-p3-order17.patch
git apply --include=SingletonMask.lean --include=check_p3_singleton33.py \
  --include=P3-SINGLETON33.receipt.json /path/to/D13-multiprime-p3-singleton33.patch
git apply --include=check_p3_pair33.py --include=P3-PAIR33.receipt.json \
  /path/to/D13-multiprime-p3-pair33.patch
git apply --include=check_p3_triple33.py --include=P3-TRIPLE33.receipt.json \
  /path/to/D13-multiprime-p3-triple33.patch
git apply --include=MixedThreshold.lean --include=check_p3_mixed_floor.py \
  --include=P3-MIXED-FLOOR.receipt.json /path/to/D13-multiprime-p3-mixed-floor.patch
git apply --include=JointLift.lean --include=check_p3_joint23.py \
  /path/to/D13-multiprime-p3-joint23.patch
git apply --include=StockCapacity.lean --include=check_p3_capacity30.py \
  --include=P3-CAPACITY30.receipt.json /path/to/D13-multiprime-p3-capacity30.patch
git apply --include=CanonicalLift.lean --include=check_p3_canonical31.py \
  --include=P3-CANONICAL31.receipt.json /path/to/D13-multiprime-p3-canonical31.patch
git apply /path/to/D13-multiprime-p3-image31.patch
bash replay-p3-image31.sh /path/to/order-caps.zip /path/to/handoff.json
~~~

An optional third argument supplies the Lean executable.
