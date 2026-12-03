# Signed pair capacities for the original fixed-U owner-30 sibling

This closes the whole (30,33,33), tag-1, s=2547841
row of the original j=9 high-s p3-only chart, under
the inherited witness-to-quotient, prime floor, owner
order and stock allocation assumptions. It is disjoint
from the earlier six mixed rows and the prior joint
mod-17/mod-23 sibling. The provisional ledger moves
from 328 to 327.

## Exact quotient and phase

Write a for the owner-30 prime and b,c for the two
owner-33 occurrences. The native requirements are
$a\mid R_{30}$ and $bc\mid R_{33}$, with repeats counted.
With $E=p_3s$ and $u=abc$, the literal quotient is
$$
e=Eu,\qquad
k=f_{28}q p_2(P/s)(R_{30}/a)(R_{33}/(bc))
  \prod_{i\ne30,33}R_i,\qquad N=ek.
$$
The e and k cuts intersect at the actual closed range
$$
\max(\lceil E_L/E\rceil,\lceil N/(E K_U)\rceil)
 \le u \le
\min(\lfloor E_U/E\rfloor,\lfloor N/(E K_L)\rfloor).
$$
The checker joins the exact tagged phase for e modulo
$32\cdot3^{19}$ with the product owner congruence.
Its final signed product is
43774953552626294487473330681809729.

Both owner-33 factors are 1 modulo 8208, so their
product is 1 modulo 432, a divisor of the full signed
phase modulus. Reducing the original signed phase on
u modulo 432 forces $a\equiv1\bmod432$. Combining with
the owner-30 order 2736 gives $a\equiv1\bmod8208$.
This projects a necessary part of the full signed
phase onto the stock address.

## One capacity per residue and complete stock cover

Let $A_r$ be the authenticated owner-33 bound in
unit residue r modulo 17. The normalized upper-square
test for s=2547841 is inherited unchanged. It forces
the product residue of $abc$ into the marked mask M.
For each possible $a\bmod17=r$, define
$$
 W_r=\min_{\,st\ne0,\ rst\bmod17\in M} A_s A_t ,
$$
where s,t range over nonzero residues modulo 17.
Every actual pair $bc$ has product at least $W_r$,
including the repeated-prime case. Thus
$a\le\lfloor U/W_r\rfloor$ for the original signed
upper endpoint U.

The table has two weights. Residues 3, 6, 7, 10, 11
and 14 give cap 295749150976, below the inherited
owner-30 floor. The other ten residues give cap
318657389270. Within the exact phase progression the
common cap would cover 2,671,642 addresses. The ten
nonempty lanes with the residue-dependent caps contain
1,571,555. All are included in a new product modulo
the authentic reduced owner-30 stock.

Contiguous lane folds and an independent scan of the
projected phase progression agree on the exact
residue. Its gcd with that stock is 1. Any candidate
a divides the actual stock and would divide this
complete product, which excludes the whole row.
The check uses no new small prime and does not replay
earlier stock products. It does not enumerate every
pair prefix.

## Exact fixed-prefix checks

For a fixed pair product y=bc, divide the physical
product interval by y, rounding the lower endpoint
up and the upper endpoint down. The full signed phase
for a is the tagged residue multiplied by the inverse
of Ey, joined with the order-2736 class. Compute its
first lift inside the physical interval before any
square test.

The repeated prime projection b=c=370638773569 gives
the a-interval [311948513019,318657389270]. The weaker
projected phase admits 311948520193. The first full
signed lift is 633829754593, outside the interval.

For the distinct projection b=370638773569 and
c=371141661313, the full signed progression has step
706654971936 and exactly one a-lift, 313621409089.
It passes both physical cuts and the existing mod-17
and mod-19 tests. Its stock gcds are 1 and its e does
not divide N. Omitting the final address of a nonempty
stock lane also gives an invalid coverage receipt,
even though the shortened gcd is still 1.

## Replay and boundary

Lean 4.28.0 Std checks the phase projection, fixed
prefix window and inverse, all pair minimum inequalities,
and both concrete prefix controls. Python authenticates
the inherited records, reconstructs the physical and
signed cuts and coefficients, and checks the two exact
numerical stock paths. The archive authenticity, source
candidate classification, and large products remain
external to Lean.

[Archived stock](https://github.com/Samsen879/a303656/pull/2691) ·
[Pinned signed heights](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)

Use these files from the pinned prior patches in an
empty directory, then apply the new patch.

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
git apply --include=MixedThreshold.lean --include=check_p3_mixed_floor.py \
  --include=P3-MIXED-FLOOR.receipt.json /path/to/D13-multiprime-p3-mixed-floor.patch
git apply --include=JointLift.lean --include=check_p3_joint23.py \
  --include=P3-JOINT23.receipt.json /path/to/D13-multiprime-p3-joint23.patch
git apply /path/to/D13-multiprime-p3-capacity30.patch
bash replay-p3-capacity30.sh /path/to/order-caps.zip /path/to/handoff.json
~~~

Use Python 3.9 or newer. An optional third argument
supplies the Lean executable.
