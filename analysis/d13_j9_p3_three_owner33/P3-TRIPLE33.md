# Three owner-33 factors in the original fixed-U j=9 p3-only chart

The original high-s chart has two remaining all-owner-33
rows after the paired owner-33 exclusion. Both have tag 1.
Their $s$ values are 1886881 and 2547841. The new check
closes both under the inherited stock, prime floor, owner
order and witness-to-quotient assumptions. The scoped
ledger moves from 336 to 334. The mixed $qp_3$ chart is
separate.

## Original physical cut and quotient

For $E=p_3s$ and three allocated owner-33 prime factors
$a,b,c$, set $u=abc$. The condition $u\mid R_{33}$
contains every occurrence, even when some factors
are equal. The integer quotient is
$$
e=Eu,\qquad
k=f_{28}q p_2(P/s)(R_{33}/u)\prod_{i\ne33}R_i,\qquad N=ek .
$$
The original independent inclusive cuts on $e$ and $k$
give the interval
$$
\left[
 \max\left(\left\lceil E_L/E\right\rceil,\left\lceil N/(EK_U)\right\rceil\right),
 \min\left(\left\lfloor E_U/E\right\rfloor,\left\lfloor N/(EK_L)\right\rfloor\right)
\right]
$$
for $u$. The tagged class for $e$ modulo $32\cdot3^{19}$
is transferred through $E$ and combined with
$u\equiv1\bmod8208$. The last signed products in the
two physical cuts are 59108985375589096913509229874784609
and 43774953552626294487473330681809729, respectively.

## Two different product masks

Write $T=gk-13He$. For $E=dE_0$ and $N=dN_0$
with the original $N=ek$, cancel $d$ to obtain
$N_0=E_0uk$. Then
$$
uT\equiv gN_0E_0^{-1}-13HEu^2
$$
at a modulus where $E_0$ is a unit. Every allocated prime
also gives a unit factor modulo 17. This use of the literal
quotient justifies inversion after cancelling the original
common scale.

At $s=1886881$, $d=17^2$ and $uT\equiv9\bmod17$.
The lower square $\sigma-T^2$ gives the necessary square
residue $9u^2-81\bmod17$ by multiplying by the unit
square $u^2$.

At $s=2547841$, $d=17$ and
$uT\equiv17(9-13u^2)\bmod289$, while
$\sigma+52A\equiv289\bmod4913$. The trace is divisible
by 17. If the upper radicand is an integer square, its
root is divisible by 17 as well. After dividing that
equation by $17^2$ and multiplying by $u^2$, the
necessary square residue is $u^2-(9-13u^2)^2\bmod17$.
For product residue 7 the actual upper radicand is 0
modulo 289 and 2890 modulo 4913. The latter has
normalized unit 10, a nonsquare modulo 17.

| s | Allowed product residues modulo 17 |
| --- | --- |
| 1886881 | 1, 3, 5, 8, 9, 12, 14, 16 |
| 2547841 | 1, 2, 4, 6, 8, 9, 11, 13, 15, 16 |

The independent direct and denominator-cleared square
tables agree. The second case has all 16 units modulo
17 and all 272 units modulo 289 before imposing the
cube-level upper condition. The table constrains $abc$,
with all three occurrences included.

## Residue floors and their exact stock products

For each unit residue $r$ modulo 17, the authenticated
earlier receipts give a first remaining owner-33 address
$A_r$ in the corresponding residue class modulo 139536.
Their unit products are read by hash and their lane
endpoints are checked. For a signed product cap $U$,
keep residues 3 and 14 at their inherited floors.
Any triple from those two classes, including repetitions,
has product residue 7 or 10, forbidden in both masks.

For each other residue raise its floor to the first owner
address that meets the following applicable bounds for
both rows.

- The inherited floor $A_r$ and $\lfloor\sqrt[3]{U}\rfloor+1$.
- $\lfloor\sqrt{U/A_j}\rfloor+1$ when an allowed triple
  can include $r$, one spared residue $j$, and a third
  residue outside the spared pair.
- $\lfloor U/(A_jA_\ell)\rfloor+1$ when $r,j,\ell$
  are allowed and both $j,\ell$ come from the spared
  pair, with $j=\ell$ permitted.

These bounds cover triples with zero, one, or two spared
occurrences. The remaining case of three spared
occurrences is incompatible with both product masks.
Lean independently checks all ordered nonzero residue
triples against both rounded tables.

The new stock product covers exactly 6,506,037 fresh
addresses, in the adjacent half-open lane segments
up to their new floors. Contiguous and transposed
traversals return the same numeric residue, with gcd 1
against the reduced owner-33 stock. Earlier stock
products are authenticated without recomputation.
Together these certificates imply that every allowed
triple has its endpoint product above the signed cap.

The actual three-prime projection
$(384001159537,394881216481,386525365777)$ for the first
row meets the new floors, both physical cuts, the exact
signed phase and the mod-19 square test. Its residues lie
in the spared pair and their product is 7, so the
reciprocal mask rejects it. It fails stock membership
and exact $e\mid N$. Omitting a retained address from
the stock fold also fails coverage while leaving gcd 1.

## Lean, provenance, and cold replay

TripleMask.lean proves the reciprocal clearing, the
marked upper-square cancellation, their native quotient
interfaces and the general three-factor bound. The
generated data and NativeTripleChecks.lean check the
exact finite bounds. Python authenticates the original
inputs, verifies the coefficient reductions and cut/phase
geometry, and evaluates the large numerical stock
products. Archive authenticity, original candidate
classification, and those numerical products remain
external to Lean. The other 334 rows retain their
original obligations.

The [archived stock inputs](https://github.com/Samsen879/a303656/pull/2691)
and [pinned signed heights](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)
supply the pinned ancestor data. Use Python 3.9 or newer
and Lean 4.28.0 Std.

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
git apply /path/to/D13-multiprime-p3-triple33.patch
bash replay-p3-triple33.sh /path/to/order-caps.zip /path/to/handoff.json
~~~

Pass the Lean executable as a third argument if it is
outside PATH. Compiled modules use a temporary directory.
