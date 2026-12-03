# Joint residue lifts for the original owner-30 sibling

This check covers only owner labels (29,30,33), tag 1,
s=2547841 in the pinned provisional 328-row ledger.
The mixed qp3 chart and the six earlier mixed-owner
exclusions are separate.

## Rule

For two masks modulo m and n, retain one residue r_i
modulo a common multiple M for each labeled factor.
If the actual order is d_i, join r_i with 1 modulo d_i
before rounding a floor or testing a height interval.
A compatible class t modulo D has first lift

$$
L+((t-L)\bmod D).
$$

A class meets the inclusive interval [L,H] exactly when
that first lift is at most H. If H-L<D, the lift is
unique. Two witnesses for two projected congruences
can be different integers.

Reduce the product of the three joint residues to each
mask. On a permitted tuple, multiply its three joint
lifts to get a necessary lower bound. The least product
over all permitted tuples is the joint table bound.
Repeated factors still occupy separate positions.
Minimizing at intermediate product residues is exact:
after multiplication by a positive next lift, the lower
partial product stays lower. The checker also enumerates
the finite residue triples directly to confirm the minima.

## Native result

The inherited literal allocation gives
$$
u=\prod_i u_i,\quad u_i\mid R_i,\qquad
e=p_3su,\qquad k=f_{28}q p_2(P/s)\prod_i(R_i/u_i),\qquad N=ek.
$$
The independent physical e and k cuts are intersected
as inclusive product intervals, using K_L E u ≤ N ≤ K_U E u
for E=p_3s. The exact tagged phase modulo $32\cdot3^{19}$
and the combined owner orders still apply. The final
signed address is used as an upper cap. Dividing it by
the two other inherited floors gives a safe individual
factor cap before admitting a CRT lift.

For M=391, owner 30 is variable in both residue
coordinates. The domain sizes after clipping are
22, 352, and 44 in owner order. Modulo 17 the normalized
upper-square mask is imported from the marked triple
proof and independently replayed. Modulo 23, E is a
unit and the literal quotient reduces the trace to
$9/u-5u$. The cleared square constants are 1 and 11.
The two square tests give product residues
1, 8, 10, 11, 12, 13, 15, 22 modulo 23.

| Floor-table constraints | Minimum |
| --- | ---: |
| mod 17 only | 42841174156103021697895636202917681 |
| mod 23 only | 42841174551122138254650078486257377 |
| joint | 42841175771476167261093021946779793 |

These use the same unit domains and lifts. The joint
minimum is strictly higher, but is still below the actual
physical lower endpoint. It does not move the first
signed product or exclude the whole row.

Two exact prime projections exercise the conditional
geometry. With the two other factors fixed, each has
exactly one owner-30 order-and-phase lift inside both
physical cuts. One has product residues (15,4) and
fails the mod-23 upper square. The other has (9,10)
and passes both local masks. Both fail original stock
membership and exact quotient divisibility. The first
fixed-factor slice is excluded at the projection level.
The provisional row count stays at 328.

The short-window control uses the real owner-30 order
2736 and the interval [296728551649,296728557121].
The residues 3 modulo 17 and 22 modulo 23 are separately
attained there. Their first common lift respecting the
order is 296729438113, outside the interval.

## Replay boundary

Lean 4.28.0 Std proves the common-product reduction,
labeled bound, exact interval and uniqueness lemmas,
and the two concrete control calculations. The Python
replay authenticates the inherited stock floors, rebuilds
the cuts and masks, and checks the small CRT tables.
The archived original classification and inherited
stock products remain external. No stock scan or prior
row exclusion is rerun.

[Archived stock](https://github.com/Samsen879/a303656/pull/2691) ·
[Pinned signed heights](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)

~~~sh
git apply --include=check_high_s.py /path/to/D13-high-s-one-prime.patch
git apply --include=check_owner35.py /path/to/D13-high-s-owner35-tag17.patch
git apply --include=check_multiprime_allocation.py /path/to/D13-high-s-multiprime-allocation.patch
git apply --include=check_p3_29triple.py --include=P3-29TRIPLE.receipt.json \
  /path/to/D13-multiprime-p3-29triple.patch
git apply --include=check_p3_floor_transfer.py /path/to/D13-multiprime-p3-floor-transfer.patch
git apply --include=P3-29TAG1-TAIL.receipt.json /path/to/D13-multiprime-p3-29tag1-tail.patch
git apply --include=check_p3_owner35_floor.py /path/to/D13-multiprime-p3-owner35.patch
git apply --include=check_p3_order17.py /path/to/D13-multiprime-p3-order17.patch
git apply --include=check_p3_singleton33.py --include=P3-SINGLETON33.receipt.json \
  /path/to/D13-multiprime-p3-singleton33.patch
git apply --include=check_p3_pair33.py --include=P3-PAIR33.receipt.json \
  /path/to/D13-multiprime-p3-pair33.patch
git apply --include=check_p3_triple33.py --include=P3-TRIPLE33.receipt.json \
  /path/to/D13-multiprime-p3-triple33.patch
git apply --include=MixedThreshold.lean --include=check_p3_mixed_floor.py \
  --include=P3-MIXED-FLOOR.receipt.json /path/to/D13-multiprime-p3-mixed-floor.patch
git apply /path/to/D13-multiprime-p3-joint23.patch
bash replay-p3-joint23.sh /path/to/order-caps.zip /path/to/handoff.json
~~~

Use Python 3.9 or newer. An optional third argument
supplies the Lean executable. Compilation happens in
a temporary directory.
