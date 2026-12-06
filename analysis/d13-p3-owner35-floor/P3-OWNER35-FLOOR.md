# Owner-35 stock floor for the original fixed-U j=9 p3-only triples

This transfer uses the original reduced owner-35 stock, the
inherited prime floor and owner-order facts, and the
witness-to-quotient implication. It covers only the high-s
$p_3$-only branch with three unmarked factors. The mixed
$qp_3$ chart is separate.

## Exact physical and signed projection

For each admitted allocation write $u_i\mid R_i$ for the
product of the primes in owner $i$, including multiplicity,
and $u=\prod_i u_i$. With $E=p_3s$, the original equations
give the literal quotient
$$
e=Eu,\qquad k=f_{28}q p_2(P/s)\prod_i(R_i/u_i),\qquad ek=N.
$$
The inclusive product interval from the original height cuts is
$$
\left[
 \max\left(\left\lceil E_L/E\right\rceil,\left\lceil N/(E K_U)\right\rceil\right),
 \min\left(\left\lfloor E_U/E\right\rfloor,\left\lfloor N/(E K_L)\right\rfloor\right)
\right].
$$
Intersect it with the tag's exact $e$ residue modulo
$32\cdot3^{19}$, transferred by $E^{-1}$, and the product
class 1 modulo the gcd of the active owner orders. The
original radicands share the residue $\sigma-(13He)^2$
modulo $3^{19}$ since $g$ and $52A$ vanish there. The
required residue is $3^{18}$. For the specified sign
modulo 3, the corresponding solution for $e$ is unique
because $13H$ and $e+r$ are 3-adic units, where $r$ is the
pinned solution of that sign. The original inventory's
forced local square conditions are replayed.

## A new unit stock product

The all-owner-35 part of the live inventory has three
rows, all with tag 1 and $s$ equal to 1886881, 2547841 or
3168481. Let $U$ be the largest of their last signed
products in the physical cut. If $a$ is their minimum
prime, then $a^3\le U$, so $a\le389539200174$. Every
owner-35 prime satisfies $a\equiv1\bmod46512$. The complete
progression at or above the inherited floor starts at
296728559857 and ends at 389539162801. It contains
1995413 addresses.

Two exact traversals of these addresses give the same
remainder, with gcd 1 modulo the actual 21879-bit
reduced $R_{35}$. Any owner-35 prime on the progression
would divide both that product and the stock. The
next address, 389539209313, is thus a new lower bound
for every factor from this stock. The fold with its
last address omitted remains a unit but fails coverage and
has a different residue. No new owner-29 product is computed.

## Mixed-owner transfer

For a row with $m>0$ copies of owner 35, let
$C=\prod_{i\ne35}L_i^{m_i}$, where $L_i$ is its individual
owner floor. In particular the authenticated owner-29
floor is 389539201969. If $a$ is the minimum among the
owner-35 factors, then $Ca^m\le u$ even when an owner-35
prime is repeated, or another owner's factors are smaller.
For the final signed product $U_{\rm row}$, this gives
$$
a\le\left\lfloor
 \sqrt[m]{\left\lfloor U_{\rm row}/C\right\rfloor}
\right\rfloor .
$$
The row is excluded when this upper bound is below the
certified owner-35 floor. The checker compares both
forms, advances to the first signed product at the
raised lower bound, and checks both physical cuts again.
A separate enumeration with the shifted floors verifies
the full list of remaining rows.

The ledger moves from 430 to 366. The 64 removals contain
one, two and three owner-35 factors in 39, 22 and 3 rows,
respectively. All three all-owner-35 rows are excluded.
Of the native tag-1 rows at $s=1886881$:

- $(29,29,35)$ survives the comparison if the owner-29
  floor is returned to its inherited value.
- $(29,35,35)$ survives if the raised owner-35 floor is
  applied only once.
- $(29,30,35)$ still survives the projection with both
  raised floors.

The surviving rows retain their stock and integer-square
obligations. The [archived stock inputs](https://github.com/Samsen879/a303656/pull/2691)
and [pinned signed heights](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)
supply the original input pins.

## Cold replay

Use Python 3.9 or newer with its standard library. Apply
the needed files from the prior source patches in an empty
directory. Only the fresh owner-35 product is evaluated.
The replay checks hashes and compares the new receipt
byte-for-byte.

~~~sh
git apply --include=check_high_s.py /path/to/D13-high-s-one-prime.patch
git apply --include=check_owner35.py /path/to/D13-high-s-owner35-tag17.patch
git apply --include=check_multiprime_allocation.py --include=MULTIPRIME.receipt.json \
  /path/to/D13-high-s-multiprime-allocation.patch
git apply --include=check_p3_29triple.py --include=P3-29TRIPLE.receipt.json \
  /path/to/D13-multiprime-p3-29triple.patch
git apply --include=check_p3_floor_transfer.py /path/to/D13-multiprime-p3-floor-transfer.patch
git apply --include=P3-29TAG1-TAIL.receipt.json /path/to/D13-multiprime-p3-29tag1-tail.patch
git apply /path/to/D13-multiprime-p3-owner35.patch
bash replay-p3-owner35-floor.sh /path/to/order-caps.zip /path/to/handoff.json
~~~
