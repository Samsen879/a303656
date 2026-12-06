# Coupled owner-33 thresholds in the original fixed-U j=9 p3-only triples

This transfer starts at 342 live rows and closes all six
live rows at $s=3168481$ or $s=3957697$ with two
owner-33 factors and a third owner of order divisible
by 17. It retains the inherited source allocation,
prime floors, stock order, and witness-to-quotient
premises. The mixed $qp_3$ chart is separate.

## Original quotient and pair cap

Let $a,b$ be the two owner-33 factors and $c$ the third
factor. Count $a$ and $b$ separately even if they are
equal. The stock requirement is $ab\mid R_{33}$, with
the other owner product also dividing its own stock.
For $E=p_3s$ and $u=abc$ the original allocation gives
$$
e=Eu,\qquad k=f_{28}q p_2(P/s)\prod_i(R_i/u_i),\qquad ek=N .
$$
The two original physical cuts for $e$ and $k$ give the
inclusive interval
$$
\left[
 \max\left(\left\lceil E_L/E\right\rceil,\left\lceil N/(EK_U)\right\rceil\right),
 \min\left(\left\lfloor E_U/E\right\rfloor,\left\lfloor N/(EK_L)\right\rfloor\right)
\right]
$$
for $u$. Retain the original tagged class for $e$
modulo $32\cdot3^{19}$ and the product class 1 modulo
the gcd of the three owner orders. If $U$ is the last
such signed product, $ab\le\lfloor U/L_c\rfloor$, where
$L_c$ is the authentic floor for the companion owner.
Since $c$ is 1 modulo its order, the phase also gives
a necessary pair product class modulo the gcd of that
order and the phase modulus. It is compatible with
$ab\equiv1\bmod8208$ in every selected row. The checker
rounds each bound down to that exact pair class.
The resulting maxima are 118628098075431313497649
and 94972120103722110012433 for the two $s$ values.

## Pair mask and residue-dependent floors

The companion order forces $c\equiv1\bmod17$, so
$u\equiv ab\bmod17$. The earlier quotient cancellation
gives the same two masks for $ab$ as for $u$. The
factor residues themselves can range over all units
before using height and stock constraints. For example,
2 and 10 multiply to 3 modulo 17, which is accepted
in the first slice even though neither factor residue
belongs individually to that mask.

The two authenticated singleton owner-33 receipts
exclude complete initial lane segments in this same
stock. Each initial segment belongs to the exact CRT
lane $p\equiv1\bmod8208$, $p\equiv r\bmod17$. Taking
the longer prefix where both receipts cover a lane
gives a known first remaining address $A_r$ for each
unit residue $r$. This floor transfer uses the stock,
owner order, and original lower bound shared by both
slices.

Residues 6 and 11 have products 2 or 15 with each
other, including the two repeated cases. Both masks
exclude those products. Keep their floors at $A_6$
and $A_{11}$. For each other residue $r$, let its new
floor $B_r$ be the first CRT address at or above the
maximum of the following values.

- Its inherited address $A_r$.
- The integer square root of each pair cap plus one.
- $\lfloor Q_s/A_j\rfloor+1$ whenever $j$ is 6 or 11
  and $rj\bmod17$ is in the mask for the cap $Q_s$.

A pair outside the two spared residues exceeds the cap
by both square-root floors. A mixed pair with allowed
product exceeds it by the divided bound. A pair inside
the spared residues fails the product mask. The checker
also verifies every allowed ordered residue edge against
the actual rounded floors, including repeated residues.

The only new product covers the disjoint half-open
lane segments $[A_r,B_r)$ with stride 139536. It has
5,061,200 addresses. Independent traversal in the base
owner order with exact lane cutoffs gives the same
residue as the contiguous CRT lane folds. The residue
has gcd 1 with the original reduced owner-33 stock.
Any actual stock prime in those segments would divide
both the true product and the stock. The prior and new
unit products therefore establish the required floors
and exclude the six rows. No earlier product is rerun.

## Native controls

The original live $(31,33,33)$, tag-1, $s=3168481$
row has the literal prime projection
$(a,b,c)=(320064639841,349829096833,309783687553)$.
It passes the new individual floors, both original
physical cuts, the exact signed phase, and the mod-19
square test. Its owner-33 pair has residues 6 and 11,
and product residue 15, so it fails the native mod-17
square test. The triple also fails stock membership
and exact $e\mid N$. It is a control for the projected
conditions only. Omitting a retained final address
changes the new fold and fails coverage even though
the shortened gcd is still 1.

## Lean and cold replay

PairThreshold.lean reuses SingletonMask.lean for the
exact quotient and stock kernels, and proves the general
residue-threshold implication. NativePairChecks.lean
checks both finite tables over all nonzero residue pairs
and applies them to arbitrary integer-sized natural
factors. The Python replay authenticates the row inputs,
checks both physical cuts and exact phase, derives the
Lean data, and evaluates the two numerical traversals.
Archive authenticity, classification, and the large
products remain external to the Lean declarations.
The 336 other projected rows retain their original
obligations.

The [archived stock inputs](https://github.com/Samsen879/a303656/pull/2691)
and [pinned signed heights](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)
supply the original data. Use Python 3.9 or newer and
Lean 4.28.0 Std.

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
git apply /path/to/D13-multiprime-p3-pair33.patch
bash replay-p3-pair33.sh /path/to/order-caps.zip /path/to/handoff.json
~~~

Pass the Lean executable as a third argument if it is
outside PATH. Compiled modules use a temporary directory.
