# Native Pell transfer for the H91 source at offset 13

This is a transfer of a published native family, using the coefficientwise
induction checker. The earlier `inductive_menu.py` is included byte for
byte and SHA-256 checked before import. Its ring substitution and
invariant-combination rules are reused. This adapter adds a symbolic
seed interface and a denominator-cleared readout check. The prior
finite-integer-seed JSON CLI is unchanged.

## Authenticated inputs

| Bundled source | Immutable project path | Git blob |
| --- | --- | --- |
| `source/213-verify_nine.py` | [#213, head 2d08e48a](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py) | `ebc920debce3986c5b5f9635d5840f115e99684c` |
| `source/184-h91_gate.py` | [#184, head 16fede18](https://github.com/Samsen879/a303656/blob/16fede18a64cf24b70648555b2ab71d2f2929e51/analysis/r8_short_window_90_and_gate_91/h91_gate.py) | `25c9ce9e6d4cdce849d8c53bb830c02700021423` |
| `source/1434-base_plane_verify.py` | [#1434, head 66300dd3](https://github.com/Samsen879/a303656/blob/66300dd3286810e938bd60a940e7662cab56aa15/analysis/h91-frozen65000-exact-sparse-density/base_plane_verify.py) | `1cad41edae4b2979db315e3f6d4788664dba2cc7` |

All three Git blob IDs were cross-checked when fetched. The replay checks
the source SHA-256 pins before decoding anything. It reads selected
AST nodes without executing the upstream programs. It reconstructs
the 24-row index CRT of #213 and compares `R,M` to #1434, decodes the
quartic and the coordinate pair at offset 13 from #213, and reads
the literal source and shift masks from #184.

## Literal original target and labels

Let `beta = 39480499 + 2496966*sqrt(250)`, `m = R + M*k` for `k ≥ 0`,
`y+w*sqrt(250) = beta^m`, `Z=2yw`, and `t=500Z^4+180Z^2`.
These are the native indices and target polynomial. The published
half-source is `t+13`. Its physical even source is `2t+26`.
At `x=2t+1` this is in the inner source interval `[2t,2t+58]`.
Adding shift 28 gives `2t+54`, inside the target window
`[2t+2,2t+92]`. The exact labels are `(c,d)=(1,2)` and `(3,0)`.
They remain separate obligations with literal shifts `3+25` and
`27+1`. For this selected source and edge, both are certified for
every native index. The original H91 criterion has other requirements.

## Coefficientwise induction

Write `beta^M = G + H*sqrt(250)`, `kappa=(G-1)/25`, and `j=(y-1)/25`.
Binary modular powering checks that the real terms of `beta^R`
and `beta^M` are both 1 modulo 25. Hence the initial `j` and the
fixed `kappa` are integers. The full integers `beta^R, beta^M` are
given by their mathematical powers. Replay does not materialize them.

The invariant vector consists of `D=y^2-250w^2-1`,
`E=y-1-25j`, and `F=G^2-250H^2-1` with `G=1+25*kappa`.
Multiplication of quadratic integers and the checked norm of
`beta` imply the seed equations `D=F=0` by multiplicativity of
the norm. The quotient seed supplies `E=0`.

The simultaneous transition has integer coefficients:

```text
y' = G*y + 250*H*w
w' = H*y + G*w
j' = G*j + kappa + 10*H*w
```

It leaves `kappa,H` constant. The checker expands and compares the
three polynomial identities `D'=(G^2-250H^2)D+F`, `E'=G*E`,
and `F'=F`. The first two transition rows are exactly
multiplication by `beta^M`. Induction therefore follows the authentic
Pell orbit and preserves the quotient.

The #213 coordinates use
`U=-60w^2+(9+16y)/25`, `V=80w^2+(-12+12y)/25`,
`C=200w^2+2` and `D_0=-100w^2+3`. Substitution of
`y=1+25j` turns them into integer polynomials `u=UC-VD_0`
and `v=UD_0+VC`. Read out the physical coordinates
`a=|u-v|` and `b=|u+v|`. Their squared norm is twice
`u^2+v^2`. In each label obligation the coefficientwise check is

```text
625 * ((2t+54) - (u-v)^2 - (u+v)^2 - (3^c+5^d))
    = L_D*D + L_E*E + L_F*F.
```

The multipliers are in the replay receipt. They are proposed by monic
division and checked by multiplying back in the original ring. The
integer clearing factor is nonzero, so the equality proves the
original representation on every orbit state. For positive powers
the Pell coordinates are positive and strictly increase on
multiplication by `beta^M`. Thus the targets give infinitely many
distinct represented integers. This checks a published positive
source, not the full H91 gate or any global coverage claim.

## Why the quotient state matters

The adjacent off-phase point `beta^(R+1)` still has norm one, but its
real term is 24 modulo 25. The two literal coordinate numerators from
#213 have residues 8 and 6 modulo 25 there. Neither coordinate is
integral. After norm doubling, the two signed coordinate numerator
residues are 2 and 14 modulo 25, which are still nonzero.

In fact no integer polynomial in the two raw Pell coordinates can
agree with either literal signed readout on the whole frozen
progression. Suppose there were one. The parametrization
`y=(1+250s^2)/(1-250s^2)`, `w=2s/(1-250s^2)` with
`s=w/(y+1)` parameterizes these points and the off-phase point.
The difference of the purported polynomial and the literal coordinate
becomes a rational function of `s). It vanishes at infinitely many
distinct (s), so its numerator is the zero polynomial. It must then
vanish at the off-phase point too. There the integer polynomial
would take a noninteger value at integer arguments, a contradiction.
The same argument applies to either raw #213 coordinate. This
limitation concerns the **literal signed formulas** and leaves open
other witnesses. The auxiliary integer quotient is a legitimate
extension of the certificate's state.

## Cold replay

```sh
sha256sum -c SHA256SUMS
python3 -B -O native_transfer.py --expect receipt.json > /tmp/h91-transfer-replayed.json
cmp receipt.json /tmp/h91-transfer-replayed.json
```

Optimized Python 3.12.16 cold replay checks the source hashes, the
three transport identities, both exact label readouts, two bounded
modular controls at the native seed and first step, and three
mutations. The mutations drop a label, alter a label, and change a
cleared-readout coefficient. The separate off-phase control tests
the necessity of the integrality guard. The algebraic identities are
machine-checked in Python and the induction is the mathematical
argument above. No Lean compilation was run.
