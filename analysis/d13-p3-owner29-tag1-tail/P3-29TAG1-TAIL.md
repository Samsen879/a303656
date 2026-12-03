# Final all-owner-29 row in the fixed-U j=9 p3-only triple inventory

This closes the remaining original high-s row with $F=p_3$,
owners $(29,29,29)$, tag 1 and $s=1886881$. The inherited
prime floor, owner orders, exact stock allocation, and
witness-to-quotient implication apply. This is separate
from the mixed $qp_3$ chart.

For $u=abc\mid R_{29}$ with allocated primes $a\le b\le c$,
including repetitions, write $E=p_3s$ and $e=Eu$. The
original complementary quotient is the integer
$$
k=f_{28}q p_2(P/s)\left(\prod_{i\ne29}R_i\right)(R_{29}/u).
$$
This preserves $ek=N$. The cuts $E_L\le e\le E_U$ and
$K_L\le k\le K_U$ are applied independently by integer
division and checked again by reciprocal cross multiplication.
They yield the same lower and upper product bounds here.
The tag-1 phase is $e\equiv17824043425\pmod{37192366944}$.
Combining this class with $u\equiv1\pmod{2448}$ gives a
largest possible signed product of
$59108985375589096913509229874784609$.

## Minimum-factor tail

The pinned prior unit product implies $a\ge389109641617$.
Since $a^3\le abc$, the signed upper endpoint implies
$a\le389539200174$. The complete new tail contains
175474 addresses. It starts at 389109641617, ends at
389539199521, and has stride 2448. The next address is
389539201969, whose cube also exceeds the physical upper
endpoint before applying the signed congruence.

The signed row is excluded by the gcd of the tail product
with the actual reduced owner-29 stock, which is 1. Any
admitted smallest factor would divide both. The checker
evaluates the tail as contiguous tiles and, independently,
as seven disjoint index classes with modular reduction per
factor. It verifies their coverage and exact agreement. It
also checks that the new tail begins immediately after the
old prefix and that the combined residue has gcd 1. The
authenticated old residue is read from its receipt. The
37,737,373-term prefix needs no new computation.

## Controls and scope

The exact primes 389166648193, 389166648193, and 389535463873
give a repeated-prime projection inside both physical cuts
and the actual signed phase, and pass the mod-17 and mod-19
square tests. They fail owner-29 stock membership and $e\mid N$.
If the raised floor is counted on only two copies, the exact
signed height projection still survives. Counting all three
excludes the row. Omitting the last tail address changes the
product residue and fails coverage even though the shortened
product is still a unit.

Applying the new floor to the pinned p3-only triple inventory
changes the projected row count from 431 to 430. The target
row is the only removal, and no all-owner-29 rows remain in
that inventory. The 430 other rows retain their stock and
square obligations.

The [archived stock inputs](https://github.com/Samsen879/a303656/pull/2691)
and [pinned height handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)
supply the exact input pins.

## Cold replay

Use Python 3.9 or newer with its standard library. Apply the
source-only patches in an empty directory and pass the
original caps ZIP and handoff JSON. The replay checks the
dependency hashes and compares the new receipt byte-for-byte.

~~~sh
git apply --include=check_high_s.py /path/to/D13-high-s-one-prime.patch
git apply --include=check_owner35.py /path/to/D13-high-s-owner35-tag17.patch
git apply --include=check_multiprime_allocation.py --include=MULTIPRIME.receipt.json \
  /path/to/D13-high-s-multiprime-allocation.patch
git apply --include=check_p3_29triple.py --include=P3-29TRIPLE.receipt.json \
  /path/to/D13-multiprime-p3-29triple.patch
git apply --include=check_p3_floor_transfer.py --include=P3-FLOOR-TRANSFER.receipt.json \
  /path/to/D13-multiprime-p3-floor-transfer.patch
git apply /path/to/D13-multiprime-p3-29tag1-tail.patch
bash replay-p3-29tag1-tail.sh /path/to/order-caps.zip /path/to/handoff.json
~~~
