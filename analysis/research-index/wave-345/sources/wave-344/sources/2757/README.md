# D=13 fixed-U low-s qp3 j=12 source certificate

This package replays all 74 original signed windows at j=12, with the
original fixed U, endpoints, residual stock and both signed square
conditions. The completed calculation has 555 closed blocks and
87,012,084 terminal addresses. Every whole-window product has gcd 1
with the literal residual stock. See [the proof](PROOF.md) for the exact
arithmetic and scope.

## Replay offline

Use LP64 Linux, Python 3.10 or later, a C++17 compiler and GMP development
headers. Run these commands from the extracted source directory.

```sh
sha256sum -c SHA256SUMS
c++ -O3 -std=c++17 fast_progression.cpp -lgmpxx -lgmp -o legacy
c++ -O3 -std=c++17 packed_binary.cpp -lgmpxx -lgmp -o packed
c++ -O3 -std=c++17 wheel_binary.cpp -lgmpxx -lgmp -o wheel

python3 -IB verify_qp3_j12_full.py inputs ./legacy ./packed ./wheel --check-inputs
timeout 1260 python3 -IB verify_qp3_j12_full.py inputs ./legacy ./packed ./wheel replay --expect expected_j12.json
python3 -IB verify_j12_full_fold.py inputs/j12_plan_receipt.json expected_j12.json replay
```

Keep Python assertions enabled. The full run creates the fresh directory
`replay`. Its block and whole-window ledgers are streamed, and a whole
window is checked against its pinned exact record before it is appended
to the whole-window ledger. The final step rechecks both regenerated
ledger digests, folds all products and checks the original endpoints and
every gcd. Expect `D13_J12_FOLD 74 74 555 87012084 7615299744 0`.

The input-only mode reconstructs all 74 windows, checks both original
seven-row anchors, the literal qp3 nonunit control, all three frozen
prefix controls and one small complete signed window with both engines.
It creates no replay directory. The paired full calculation was already
run on the sealed inputs. The reduced input route preserves the same
arithmetic and output serialization. Its input-only mode and a separate
full ledger fold were tested during packaging.

## Input and output provenance

The frozen main is `21ca85cc4eb2058ea165ceedabeb60425532a54d`.
All three inputs are supplied directly under `inputs/`. The caps ZIP
is byte-identical to the decoded public manifest. The cross-phase input
is the exact public receipt compressed with XZ here. The j=12 plan
receipt is the exact input used for the original paired run.

| Byte sequence | SHA-256 |
|---|---|
| `D13_fixed_U_mixed_q_order_caps.zip` | `0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957` |
| `qp3_cross_phase_receipt.json.xz` | `c8acb8bc6d25649ef675b1440c2492b2682932b04f356320e848098dbe07c144` |
| `qp3_cross_phase_receipt.json` (decompressed) | `82e0ef40d83058c0ca1f12aef98e6fb51f0e816da1769b31df046e119fe7d034` |
| `j12_plan_receipt.json` | `1b81ef564b7d27998ca32710f973cd8ef5787eb5c9dad9c844ab151dacef07e2` |

Sources for the inherited pins are the [#2691 caps manifest](https://github.com/Samsen879/a303656/tree/34e9a45740dab59c18303239e30d568f2b555aa5/analysis/d13-true-qp3-f20-fixed-u-closure)
and the [#2719 cross-phase receipt replay](https://github.com/Samsen879/a303656/pull/2719).
The j=12 ledgers preserve the original planning archive digest
`a7241cb3197a906267fa103c24d2390440be5efdc890eef9f6c3090a993b0eef`
as a provenance marker. The individual input bytes above are what the
reduced checker reads and verifies.

`expected_j12.json` carries counts, gcds and the hash of each complete
window record, plus the original receipt and both original ledger
hashes. The detailed ledgers and full receipt are regenerated locally.

| Regenerated file | SHA-256 |
|---|---|
| `full_receipt.json` | `7e206db9ba56be0a39d48b790f527f89d8daab6b6fadd5128551d707e14efdcf` |
| `dual_blocks.jsonl` | `4e2aa58362dff81e18f091462888a2b2473c6f0e198dd2e07fce7c6f7fd299a3` |
| `complete_windows.jsonl` | `bb8733f67f1b8c156eaf4434a0f25603fee870b2f4599bf99bdeb4fcab1f3de3` |
