# Singleton owner-33 masks for the original fixed-U j=9 p3-only triples

This closes ten original high-s $p_3$-only rows under the
inherited allocation, stock order, prime floor and
witness-to-quotient premises. It starts from the 352 live
rows after the previous order-17 gate. The selected rows
have one owner-33 factor. Both companion owner orders
are divisible by 17. At $s=3168481$ we cover the six such
rows in which a companion comes from owner 29 or 35.
At $s=3957697$ we cover all four such rows. The ledger
move is 352 to 342. The mixed $qp_3$ chart is separate.

## Original quotient and singleton pullback

Let $p$ be the allocated prime from $R_{33}$ and let $v$
be the product of the two companions. Count every factor
occurrence, including a repeated companion. Put $F=p_3$,
$E=Fs$, and $u=pv$. The original quotient is
$$
 e=Eu,\quad
 k=f_{28}q p_2(P/s)\prod_i(R_i/u_i),\quad
 N=ek,
$$
where $u_i\mid R_i$ includes all factors allocated to
owner $i$. The two original physical cuts translate to
$$
 u\in\left[
 \max\left(\left\lceil E_L/E\right\rceil,\left\lceil N/(EK_U)\right\rceil\right),
 \min\left(\left\lfloor E_U/E\right\rfloor,\left\lfloor N/(EK_L)\right\rfloor\right)
 \right].
$$
The checker retains the original exact tagged class
for $e$ modulo $32\cdot3^{19}$ and the product class
given by the gcd of the owners' orders. For the last
allowed signed product $U$ in the two cuts, the
companion floors $L_1,L_2$ give
$p\le \lfloor U/(L_1L_2)\rfloor$. The floor is applied
to each occurrence. It also checks the order pullback
on $p$ from the known signed class modulo the gcd of
the phase modulus and the two companion orders.

Since both companion orders are divisible by 17, their
product is 1 modulo 17. Thus $u\equiv p\bmod17$ even
though owner 33 has order 8208, which permits different
unit residues modulo 17.

In both native slices, $E$ is a unit modulo 17 and
$17\mid gN$. The literal quotient and the unit of $e=Eu$
then imply $17\mid gk$. For $T=gk-13He$ this gives
$T\equiv-\beta p\bmod17$, where
$\beta=13HE\bmod17$ is 1 and 3 in the two respective
slices. The lower radicand becomes $9-\beta^2p^2$.
The upper becomes $-\beta^2p^2$, which is always a
square modulo 17 since $4^2\equiv-1$. The resulting
owner-33 masks are

| s | beta | allowed p mod 17 |
| --- | --- | --- |
| 3168481 | 1 | 1, 3, 5, 8, 9, 12, 14, 16 |
| 3957697 | 3 | 1, 3, 4, 6, 11, 13, 14, 16 |

The independent exact joint square tables at moduli
17, 289, and 4913 project to the same respective
masks. The stronger-depth table is used here as a
control for the coefficient cancellation.

## Exact stock check

The CRT lanes intersect $p\equiv1\bmod8208$ with the
appropriate mask and the inclusive interval from the
inherited floor to the largest singleton cap for the
six or four rows. The maximal caps are 304534428051
and 320063972957. The finite exact evaluations are

| s | rows | unmasked addresses | retained addresses | gcd with reduced R33 |
| --- | --- | --- | --- | --- |
| 3168481 | 6 | 951008 | 447532 | 1 |
| 3957697 | 4 | 2843009 | 1337887 | 1 |

The first traversal folds each of the eight disjoint
CRT progressions in exact contiguous tiles. The second
scans the base owner progression in address order
and filters by its residue modulo 17. The paths
match numerically and by per-residue counts. Any
actual prime $p$ would divide both the complete
masked product and $R_{33}$. Each unit gcd therefore
excludes its entire specified subfamily.

The actual addresses 296728598161 and 296728688449
exercise residues 4 and 5. Swapping the two masks
reverses their acceptance. Omitting a retained final
address changes the residue and fails coverage in
each slice, even though the shortened product remains
a unit. A missing-companion control shows that the
product of residues 2 and 9 can pass the lower test
in the first slice while residue 2 itself fails.

## Cold replay and proof boundary

SingletonMask.lean uses only Lean 4.28.0 Std. It proves
the general singleton pullback, quotient cancellation,
height division, modular stock contradiction, and
native finite implications for both masks. The Python
replay authenticates the data, preserves the exact
signed and height cuts, and computes the two large
products independently. Lean does not load the raw
archive, prove the source candidate classification, or
evaluate those products. The 342 other rows retain
their original obligations.

The [archived stock inputs](https://github.com/Samsen879/a303656/pull/2691)
and [pinned signed heights](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)
supply the original source. No earlier stock products
are rerun. Use Python 3.9 or newer and Lean 4.28.0.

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
git apply /path/to/D13-multiprime-p3-singleton33.patch
bash replay-p3-singleton33.sh /path/to/order-caps.zip /path/to/handoff.json
~~~

Pass the executable as a third argument if Lean is
outside PATH. The toolchain marker pins the release.
