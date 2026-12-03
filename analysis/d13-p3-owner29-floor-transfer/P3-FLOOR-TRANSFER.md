# Transfer of the owner-29 prime floor to fixed-U j=9 triples

The pinned owner-29 product excludes the full progression from
296728552513 through 389109639169 with step 2448. The earlier
receipt checks its exact modular product along two complete
traversals. Its residue is a unit modulo the original reduced
owner-29 stock. Every owner-29 prime has the inherited floor
296728550909 and is 1 modulo 2448. If such a prime were in the
progression, it would divide both the true progression product
and the stock. Thus every owner-29 prime is at least the next
address, 389109641617.

The transfer uses the inherited witness-to-quotient implication,
stock and owner-order facts, and floor. Let $u_i\mid R_i$ be the
product allocated to owner $i$, with $u_i=1$ when the owner is
absent. For $s\mid P$ in the original high-s range and $F=p_3$,
put $E=p_3s$ and $u=\prod_i u_i$. The original exact quotient is

$$
e=Eu,\qquad k=f_{28}q p_2(P/s)\prod_i(R_i/u_i),\qquad ek=N.
$$

Each owner $i$ occurs $m_i$ times. If its individual factors
are at least $L_i$, then $u\ge\prod_i L_i^{m_i}$. Repeated
factors contribute at every occurrence. The improvement takes
$L_{29}=389109641617$ and keeps the first progression address
at or above the inherited floor for each other owner.

Both original cuts give the inclusive range

$$
u\in
\left[
 \max\left(\left\lceil E_L/E\right\rceil,\left\lceil N/(E K_U)\right\rceil\right),
 \min\left(\left\lfloor E_U/E\right\rfloor,\left\lfloor N/(E K_L)\right\rfloor\right)
\right].
$$

For each tag the signed product class joins
$u\equiv r_{\mathrm{tag}} E^{-1}\pmod{32\cdot3^{19}}$
with $u\equiv1\pmod{\gcd_{i:m_i>0}\operatorname{ord}_i}$.
For the original square equations, $g$ and $52A$ vanish
modulo $3^{19}$. With $W=13H$, the lower and upper radicands
are both congruent to $\sigma-(We)^2$, and depth nine requires
the residue $3^{18}$. The pinned solution $r$ for $e$ modulo
$3^{19}$ is unique at the required sign modulo 3, since
$W$ and $e+r$ are units modulo 3. The mod-32 sign and this
root give the exact class for $e$. The replay retains the
previous forced mod-17 and mod-19 square tests when every
allocated factor is 1 modulo the relevant prime.

A row is excluded if its largest signed product inside both
physical cuts is below the new multiplicative lower bound.
The checker also advances the first signed product to the new
lower bound and checks both physical cuts directly by cross
multiplication.

## Exact result

The two known-divisor enumerations agree on the 10 divisors,
and the original signed row hash matches the pinned 485-row
inventory. Of those rows 54 are excluded, including the
previously closed $(29,29,29)$, tag 17, $s=1893137$. The
53 new exclusions have one, two and three owner-29 positions
in 31, 20 and 2 rows respectively. The other 431 rows remain
in the projection. For $(29,29,29)$, only tag 1,
$s=1886881$ remains. Counts are for distinct (owner
multiset, tag, $s$) rows. The scope is only $p_3$ with
three unmarked factors. The mixed $qp_3$ chart is separate.

The actual $(29,29,31)$, tag 17, $s=2523089$ row would
remain if the raised floor were applied only once. The
$(29,29,30)$, tag 17, $s=1893137$ row still passes this
projection after both copies are counted. Its exact stock and
square obligations remain. A one-address truncation of the
actual unit product remains a unit, but has a different
residue and fails receipt authentication.

The [archived caps](https://github.com/Samsen879/a303656/pull/2691)
and [signed height handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)
supply the pinned original stock and height inputs.

## Cold replay

Use Python 3.9 or newer with the standard library. In an empty
directory apply the four predecessor source patches and this
patch. The transfer reads the exact previously checked unit
receipt and verifies its pins, endpoint coverage, and gcd.
Replaying the full original product is a separate check.

~~~sh
git apply --include=check_high_s.py /path/to/D13-high-s-one-prime.patch
git apply --include=check_owner35.py /path/to/D13-high-s-owner35-tag17.patch
git apply --include=check_multiprime_allocation.py --include=MULTIPRIME.receipt.json \
  /path/to/D13-high-s-multiprime-allocation.patch
git apply --include=check_p3_29triple.py --include=P3-29TRIPLE.receipt.json \
  /path/to/D13-multiprime-p3-29triple.patch
git apply /path/to/D13-multiprime-p3-floor-transfer.patch
bash replay-p3-floor-transfer.sh /path/to/order-caps.zip /path/to/handoff.json
~~~
