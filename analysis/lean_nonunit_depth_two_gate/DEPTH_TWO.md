# Valuation-two receiver gate

This source delta uses the unchanged [#3055 unit receiver module](https://github.com/Samsen879/a303656/pull/3055) at head `1af5a1e1ebbf2f3ed1203deda0accb5e2598ccd0`. Its `ReceiverTable.lean` and Lean 4.28.0 toolchain marker are pinned by `DEPTH_TWO.sha256`.

## Exact theorem

Let the inputs be integers with `p ≠ 0`, `e = p²w`, and `N = e k = p² N0`. Cancellation gives `k w = N0`. For any modulus `m` with an explicit inverse `w i ≡ 1 (mod m)`, the trace `T = g k − h e` has residue `g N0 i − h p² w`. Each original radicand is `c − T²`. Clearing the normalized denominator multiplies its residue by the unit square `w²` and gives `c w² − (g N0 − h p² w²)²`. Lean proves the equivalence of the two square-residue conditions at both endpoints.

At `m = p`, those formulas simplify to `T ≡ g N0 i` and the two tests `c w² − (g N0)²`. The endpoint constants and radicands stay undivided. The proofs allow arbitrary integer `g,h,c_lower,c_upper`; at a prime the explicit inverse supplies the unit premise. The native computation also checks exact valuation two for the input dividend and the two sampled denominators. For a signed `E = p² E0`, the exact original integer square equations imply membership of `u mod p` in the table of the normalized receiver pulled back by `E0`, provided `e = E u`, `N = e k`, `E0 u` has the stated inverse, and the three supplied coefficient residues agree with the original values.

## Published depth-two controls

The [#3059 receipt](https://github.com/Samsen879/a303656/blob/fd450f7bbdf1a590ee185e00951e71cecff76214/analysis/d13_j9_input_driven_cover/receipt.json) identifies the original signed key `(222241,1)` and its physical interval. The pinned receiver reconstruction yields `(g N0, σ, σ+52A) ≡ (9,9,0) (mod 17)`. These three congruences are explicit hypotheses in Lean's `original_row_gate`. Reconstruction also yields `13H ≡ 13` and `(σ+52A)/289 ≡ 1` for the wrong-depth control.

| Recorded mod-323 lane | Recorded passing index | `u mod 17` | Direct radicand pair | Normalized cleared pair | Wrong depth-one pair |
| --- | ---: | ---: | --- | --- | --- |
| 20 | 1,331,310 | 3 | (1,9) | (8,4) | (9,14) |
| 39 | 2,545,611 | 5 | (0,8) | (0,4) | (9,14) |

Lean checks the addresses, their inclusive cut, unit inverses, both pairs and all 16 local unit classes. It recovers the admitted classes `[2,3,4,5,12,13,14,15]`. It verifies that 14 is a nonsquare, so the wrong-depth formula rejects both recorded projected addresses. The local class `u=1` supplies a second adverse control with the same coefficients. Its correct pair is `(5,13)`, so it is rejected, whereas unchecked clearing by `e` sees two zero residues. The source only supplies projected coordinates for these samples. Existence of an original exact division or original integer square witnesses is separate. There is also a synthetic control that instantiates the theorem on an exact integer quotient and both actual squares.

## Flat cold replay

From this source directory, which includes the pinned `ReceiverTable.lean` and `lean-toolchain` from #3055, run

```sh
bash replay_depth_two.sh
```

Use the pinned Elan marker or set `LEAN` to a Lean 4.28.0 release binary. The script verifies source hashes, compiles from source in a new temporary directory and audits 17 named declarations. The only allowed axioms are `propext`, `Quot.sound` and `Classical.choice`. Closed tests use kernel reduction.

The optional provenance replay regenerates the small Lean literals from SHA-pinned inputs. It calls only the original receiver reconstruction and reads two recorded controls. Authenticity of the source extraction, exact stock divisibility and other native gates or exclusions stay outside the Lean theorem.

| Input | Immutable public source |
| --- | --- |
| `CAPS_DIR/order-caps.zip` | [#2757 order-cap archive](https://github.com/Samsen879/a303656/blob/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window/inputs/D13_fixed_U_mixed_q_order_caps.zip) |
| `SCOPE_REPLAY` | [#3021 scope module](https://github.com/Samsen879/a303656/blob/afce35094cbf8d84491ebf1eda56d9ed6b516f84/analysis/d13_j9_low_s_exact_cover_transfer/replay.py) |
| `RECEIVER_REPLAY` | [#3038 receiver module](https://github.com/Samsen879/a303656/blob/cb142b18c2ef21124aa16a7814f331f4ce094673/analysis/d13_j9_951473_two_gates/replay.py) |
| `SOURCE_3059_DIR/{SHA256SUMS,receipt.json}` | [#3059 directory](https://github.com/Samsen879/a303656/tree/fd450f7bbdf1a590ee185e00951e71cecff76214/analysis/d13_j9_input_driven_cover) |

```sh
set -o pipefail
python3 -IB derive_depth_two17.py CAPS_DIR SCOPE_REPLAY RECEIVER_REPLAY SOURCE_3059_DIR |
  cmp NativeDepthTwo.lean -
```
