# Depth-one nonunit square gate

The only Lean dependency is the exact [#3055](https://github.com/Samsen879/a303656/pull/3055) `ReceiverTable.lean` from head `1af5a1e1ebbf2f3ed1203deda0accb5e2598ccd0`, SHA-256 `57bb8a988158284b94cb3c0f2bc583213d5eb5a0bec5e601cd9c9b2a22118e9f`. Replay uses Lean Std 4.28.0.

For integers with `p ≠ 0`, `e=p*w`, `N=e*k=p²*N0`, and `w*i ≡ 1 mod p`, the proof extracts an exact `k0` with `k=p*k0` and `N0=w*k0`. Thus the trace `T=g*k-h*e` is divisible by `p` and `T/p ≡ g*N0*i-h*w (mod p)`. In D13, `h=13H`.

Given exact divisibility of the upper constant `C` by `p²`, the upper radicand divided by `p²` is exactly `C/p²-(T/p)²`. Its residue is computed with the normalized trace above. The lower radicand retains residue `σ` because `T≡0 mod p`. To infer a square after exact division, the theorem takes the explicit hypothesis `PrimeSquareCancel p`, meaning `p∣z*z → p∣z`. It obtains the original upper witness as `M=p*v` and cancels `p²` in the integer equality. Lean proves the hypothesis for 17 by checking the 17 canonical residues.

The abstract positive control uses exact quotient and both integer squares. The negative control keeps the same exact quotient and lower square and changes the upper constant so that its normalized radicand is 3 modulo 17. Both unguarded cleared squares pass, while the normalized upper square test fails. The gate here uses the inverse of `w`. The original denominator `e` is a nonunit.

## Published mod-17 controls

The [#3044](https://github.com/Samsen879/a303656/pull/3044) receipt at `ccd6b651e4bad6a12ea0daae49f184a7801a2620` supplies keys `(693617,1)` and `(279089,17)`. The pinned receiver reconstruction yields `(g*N0,h,σ,C/p²) ≡ (9,13,9,1) (mod 17)`. Lean reproduces both complete ten-class tables and the two published projected sample pairs `(9,2)`. It checks each literal `e=E*u`, exact depth one at 17 and the proposed inverse of `(E/17)*u`. The sample quotient remainders recorded by the source are nonzero. The receiver reconstruction and raw source data remain external to the Lean proof. No stock tests ran.

The flat replay needs no source archives. The optional provenance replay regenerates `Native17Data.lean` by calling only the receiver reconstruction from the pinned #3038 source. It checks the original dividend digest and exact 17-adic normalization and reads the projected controls from the receipt. It does not call the wheel enumeration or any stock routine.

| Optional input | Exact public source | SHA-256 |
| --- | --- | --- |
| `ORDER_CAPS_DIR/order-caps.zip` | [#2757 order caps](https://github.com/Samsen879/a303656/blob/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window/inputs/D13_fixed_U_mixed_q_order_caps.zip) | `0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957` |
| `SCOPE_REPLAY` | [#3021 scope source](https://github.com/Samsen879/a303656/blob/afce35094cbf8d84491ebf1eda56d9ed6b516f84/analysis/d13_j9_low_s_exact_cover_transfer/replay.py) | `811620391e0a8e869732f40bab56aae7f8cf370c6353854cf6a1496e5d036fb7` |
| `RECEIVER_REPLAY` | [#3038 receiver source](https://github.com/Samsen879/a303656/blob/cb142b18c2ef21124aa16a7814f331f4ce094673/analysis/d13_j9_951473_two_gates/replay.py) | `12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b` |
| `RECEIPT_3044` | [#3044 receipt](https://github.com/Samsen879/a303656/blob/ccd6b651e4bad6a12ea0daae49f184a7801a2620/analysis/d13_j9_693617_279089_depth_one/receipt.json) | `134f162acf95d5c49965e660b6572d28d0d2622a5036bb558fc0388a01523e29` |

```sh
set -o pipefail
python3 -IB derive_native17.py ORDER_CAPS_DIR SCOPE_REPLAY RECEIVER_REPLAY RECEIPT_3044 |
  cmp Native17Data.lean -
```

## Flat Lean replay

From this directory, with the included pinned `ReceiverTable.lean` and `lean-toolchain`, run

```sh
bash replay_depth_one.sh
```

Use the pinned Elan marker or set `LEAN` to a Lean Std 4.28.0 release binary. Replay verifies source hashes, compiles in a fresh directory, and audits 14 declarations.
