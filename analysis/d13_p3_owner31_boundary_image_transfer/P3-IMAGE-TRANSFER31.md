# Reuse of the verified owner-31 image on two new signed rows

In the original fixed-U j=9 high-s p3-only chart, this
transfer closes the tag-17 rows at s=3168481 with owner
multisets (29,31,32) and (31,32,35). The scoped
ledger moves from 326 to 324, conditional on the
inherited allocation, prime floors, orders and exact
quotient assumptions.

For owner-31 factor b and the labeled companions a,c,
write $y=ac$, $E=p_3s$, and $u=yb$. The original
allocation requires each $u_i\mid R_i$ and gives
$$
e=Eu,\qquad k=f_{28}q p_2(P/s)\prod_i(R_i/u_i),\qquad N=ek .
$$
Labels and all occurrences are retained. The real e
and k cuts form the inclusive intersection
$E_L\le Eyb\le E_U$ and $K_LEyb\le N\le K_UEyb$.
The code derives its lower product endpoint L and
the final exact signed upper endpoint U. The latter
keeps the full tag-17 phase modulo $32\cdot3^{19}$
and the combined owner-order class.

## Period, reverse room, and the endpoint

In both new rows the prefix order gcd is 2448.
The reverse period is consequently 632270238048,
different from the ancestor's 706654971936. The
common phase divisor is 144. Reducing the genuine
signed equation on $u=yb$ gives $b\equiv17\bmod144$,
and joining with owner-31 order 5168 gives
$b\equiv41345\bmod46512$. The full signed lift
period for b is still larger than its physical
upper cap for every possible prefix.

Let Y be the product of the two authentic companion
floors, S the reverse period, and B the largest
projected b. Uniform reverse room follows from
$B(Y+S-1)\le U$ and $L+BS\le U$. The largest integer
satisfying both tests is
$$
C=\min\left(\left\lfloor U/(Y+S-1)\right\rfloor,
           \left\lfloor (U-L)/S\right\rfloor\right).
$$
These exact limits separate the unrounded cap from
the final address.

| Prefix owners | Raw cap floor(U/Y) | Room limit C | Raw integers above C |
| --- | ---: | ---: | --- |
| 29,32 | 304534427772 | 304534427771 | 304534427772 |
| 32,35 | 304534422031 | 304534422029 | 304534422030, 304534422031 |

Those tails contain zero projected owner-31 addresses.
For both rows the last address is 304534384577, and the
next is 304534431089. At the last address there is
uniform room. The b projection makes the reverse
phase inverse compatible with the prefix order. The
replay calculates the first reverse y at both actual
image endpoints and checks both physical cuts. These
are relaxed prefix lifts, with y subject to order,
phase and height but without a labeled prime or exact
quotient claim.

## Stock transfer and controls

Both new images consist of the 167,825 addresses
already covered by the pinned owner-31 product,
starting at 296728554689 with step 46512. The replay
authenticates that exact product residue and its unit
gcd against the same reduced owner-31 stock. It checks
progression containment at both ends. Any actual
owner-31 prime in either row would divide the certified
stock product as well as the stock. No new modular
products or stock scans are evaluated.

Removing the ancestor's last address still gives gcd
1, but it invalidates the containment check for both
transfers. The wrong-phase control 296728559857 obeys
the raw owner-31 order and lies within both caps. Its
residue modulo 144 is 1, and the reverse phase and
prefix order have no compatible class.

Lean 4.28.0 Std checks reusable progression containment,
stock transfer, reverse compatibility, uniform room
for both native rows and the empty integer tails.
Python authenticates the source bytes, the old residue,
both physical cuts, the exact phase and the endpoints.
Original witness classification and the faithful old
numerical product remain external to Lean.

[Archived stock](https://github.com/Samsen879/a303656/pull/2691) ·
[Pinned signed heights](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)

## Cold replay

Use the prepared source files listed under Replay in
P3-IMAGE31.md from the ancestor patch, including the
ancestor's StockImage.lean, checker and receipt. There
is no need to execute that replay. Instead apply the
new patch and run:

~~~sh
git apply /path/to/D13-multiprime-p3-image-transfer31.patch
bash replay-p3-image-transfer31.sh /path/to/order-caps.zip /path/to/handoff.json
~~~

Apply the new patch with the old lean-toolchain file
already present and byte-identical by excluding that
file if required by git apply:

~~~sh
git apply --exclude=lean-toolchain /path/to/D13-multiprime-p3-image-transfer31.patch
~~~

Python 3.9+ and Lean 4.28.0 Std are sufficient.
An optional third argument supplies the Lean executable.
