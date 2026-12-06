# D13 j=9 block-33 signed projection

## Theorem and scope

`remaining_candidate_projection` is a necessary arithmetic projection
for the original $j=9$ signed key `(1,17)`. Its inputs include the
original candidate relation `e = F*(y*x)` with $y$ from block 31 and
$x$ from block 33, the literal integral quotient `e*k = N`, and the
original inclusive physical and signed phase constraints. The scale is
`44207255603145529268429377537`. The signs are `e % 32 = 17` and
`e % (3^19) = 772140047`. The exact exponent cut is the one bound to
`e_inclusive` in the compact source. Reuse of the prior signed-order
theorems checks the factor classes `y % 93024 = 56849` and
`x % 16416 = 1`.

Lean derives the signed $u=e/F=x y$ box
`[136908315864042726528473562257,139852715053901899646028895601]`,
with residue `30776412785` modulo `37192366944 = 32*3^19`.
The earlier block-31 exclusion gives the first possible old cofactor
`373968869179217`. Since $x=1\bmod 27$ and $u=5\bmod 27$, the new
cofactor satisfies

$$
y\equiv242897\pmod {279072},
\qquad y\ge373968869365265.
$$

Lean keeps the exact stock quotient formula

```text
k = (N/(F*M31*M33)) * (M31/y) * (M33/x)
```

under the displayed stock ownership and divisibility premises.
Mod 17 passes through $y=1$ to $x$. At 19 both factors are 1.
The resulting eight labels are disjoint. Within a lane the address
is unique. The exact kernel-checked sum of their lengths is
`10711829063`, removing `12050807696` of the `22762636759` old hull
addresses.

## Rounding

Let $L,U$ be the signed $u$ endpoints, $l,h$ the old block-33 hull,
$Y_0$ the new cofactor floor, and $\rho$ the lane residue. Write
$\uparrow$ or $\downarrow$ for rounding within the indicated class.

1. $x_0=\uparrow_\rho l$ and $x\ge x_0$ give $y\le\lfloor U/x_0\rfloor$.
2. $Y_{\max}=\downarrow_{242897}\lfloor U/x_0\rfloor$ still satisfies
   $y\le Y_{\max}$. Thus $L\le xy$ implies
   $x\ge\lceil L/Y_{\max}\rceil$.
3. The lower endpoint is
   $\uparrow_\rho\max(x_0,\lceil L/Y_{\max}\rceil)$.
   The upper endpoint is $\downarrow_\rho\min(h,\lfloor U/Y_0\rfloor)$
   because $Y_0\le y$ and $xy\le U$.

`row_geometry` verifies those formulas for the eight literal rows.
`exact_lane` characterizes the inclusive interval and congruence
by a zero-based address less than its exact count. `lane_cover` gives
necessary coverage. A lane address alone supplies the stated interval and residue conditions.

The boundary controls reject the old cofactor floor modulo 27,
the upper ceiling on the last lane, and one old-hull address at
the forbidden mod-17 residue 7. The archive's wrong-phase exponent
passes the physical cut, divisibility by $F$, and sign mod 32, but
fails the full signed $u$ congruence.

## Source assumptions

The remaining block-33 allocation is supplied by the earlier
classification and the block-30/block-31 closure receipts. This
bridge uses the mathematical conclusion of the block-31 receipt as
`ClosedPivot`. The prior aligned upper hull
`x <= 373968173576449`, the exact prime orders, the outer Euler
half-period, and the original mod-17 gate are explicit premises.
The lower hull endpoint follows from the inherited prime floor and
the outer congruence.

The stock identities and divisibility of the original $N$ by
$F M_{31} M_{33}$ remain source premises. The compact source pins the
original dividend's hexadecimal digest as
`fa8f9ee0dae26a17c0e307ac75f6db880ac882a061b18f7157208551755d7fa2`.
The large dividend and the wrong-phase control's integer-quotient claim remain external. Original
square conditions and receipt authenticity remain external.
No tile products, scans, or compiled engine replay are part of this
bundle. Block 33 and the full $j=9$ window remain open.

## Pins and replay

`D13_j9_factor33_first_source.zip` SHA-256
`70ec290ecd86ddc7cdcb83bb66d930161c82dfd83af74b598f514a2f0172129d`.
Only `scope.json`, `bounds.json` and `arithmetic.json` are copied
from it. `export.py` checks the member hashes and regenerates
`ProjectionData.lean`. The prior signed-order theorem sources are
copied byte-for-byte from `D13-j9-smaller-factor-lean.zip`, SHA-256
`23ce4d94c9f458b69514daa7604393cb02828da14d9cb1d221b9f142716989f7`.

Run `bash replay.sh` with Python 3 and Lean 4.28.0 Std on PATH.
With elan:

```sh
elan toolchain install "$(cat lean-toolchain)"
bash replay.sh
```

The toolchain marker is in `SHA256SUMS`. The script checks the
manifest, regenerates the source data, and checks the declarations
from a clean build directory. The numeric controls use
`decide +kernel`.
