# Final block-33 certificate for D13 j=9, key (1,17)

The sole new arithmetic tile covers lane 14 indices
`[1275068416,1338978632)`. It contains 63,910,216 addresses, from
356132621793313 through 373968173313793 inclusive, at stride 279072.
The degree-8192 primary has 7,801 full groups and a 4,424-term tail.
Each of the four index classes modulo 4 contains 15,977,554 terms,
with 3,900 full groups at degree 4096 and a 3,154-term tail. The
four exact products reproduce the primary. Both scalar endpoint
groups for each calculation also agree with the independent
chunked scalar replay in `certificate.py`.

The primary and four retiles all have gcd 1. The single approved
serial batch took 7.299 elapsed tile seconds including checks and
peaked at 136656 KiB engine RSS. It used the established 900-second
lease and hard 384 MiB per-engine address-space cap. The inherited
engine stops at its first nonunit.

The predecessor accounts for 10,647,918,847 addresses. The full
block-33 fold accounts for **10,711,829,063 addresses in 160 distinct
receipts**, with complete coverage of all eight lanes and gcd 1
against the exact block-33 stock. Omitting the actual final receipt
in a separate replay restores only lane 14
`[1275068416,1338978632)` and clears the whole-branch gcd.
Duplicate, padded-retile and counterfeit seam controls reject.

## Scope and dependency map

This excludes the original **fixed-U mixed qp3 (j=9), key (1,17)**
signed window for receiver tag 1694572635. The inherited original
conditions include the signed height, `e=Fxy`, `e | N`, and
`k=N/e`. The two signed square conditions are part of the original
target. The necessary divisor allocation already gives the
contradiction on this window before those square tests are needed.
Other (j=9) keys and the general D13 problem are outside the certificate.

| Dependency | Replay and conclusion |
|---|---|
| `D13_fixed_U_mixed_q_order_caps.zip` | Authenticated previous residual-prime floor proof, SHA-256 `0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957`. The terminal replay takes its proved floor 296728550909 as an inherited premise. |
| `D13_j9_factor_min` and the two pinned phase and stock archives | Reconstruct the original signed progression and the order/gate allocation. The height and floor force two factors, with edges (30,31) or (31,33). |
| `D13_j9_factor_close` and `D13_j9_factor30_first` | Replay block 31 and the tightened original signed factor bounds. The 4,016,943,376-address block-31 fold has gcd 1. Its exclusion supplies the lower bound for a block-31 cofactor on the remaining branches. The two tightened hulls are replayed exactly. |
| `D13_j9_factor30_close` | Replay the 68,287,915,804-address block-30 fold with gcd 1 over the tightened bounds. |
| `D13_j9_factor33_six`, `D13_j9_factor33_round24`, `D13_j9_factor33_next32`, `D13_j9_factor33_after3001`, `D13_j9_factor33_from_0b741ed9`, `D13_j9_factor33_from_6b6df01` | Reconstruct the authenticated eight-lane plan and the 159-receipt carry. Carry SHA-256 `55197cba26a00dc4e628b0e29f8d565f86c0288072d7a2ecb63a07c46a0bcb14`. |
| This delta | Verify the final block-33 tile and fold. All three possible smaller-factor blocks now have full unit covers on their necessary progressions. |

The replay verifies prior receipts and their source and stock pins.
The previous floor certificate retains its separate replay. This
delta contains no raw archive and starts no additional arithmetic jobs.

## Exact replay

Let `root` be the directory containing the prior packages and pinned
archives. Run from this delta directory with Python 3.11 or later.
The terminal checks use saved numeric products and recompute their
endpoint seams, aggregate, gcd and interval coverage.

```bash
set -euo pipefail
root=/absolute/path/to/prior-packages
args=(--prior "$root/D13_j9_factor33_six"
      --round24 "$root/D13_j9_factor33_round24"
      --next32 "$root/D13_j9_factor33_next32"
      --after3001 "$root/D13_j9_factor33_after3001"
      --last "$root/D13_j9_factor33_from_0b741ed9"
      --clipped "$root/D13_j9_factor33_from_6b6df01")
sha256sum --quiet -c SHA256SUMS
python3 -B checkpoint.py plan "${args[@]}" | cmp plan.json -
python3 -B certificate.py fold "${args[@]}" --receipt tile-00.json | cmp fold.json -
python3 -B certificate.py fold "${args[@]}" | cmp omit.json -
python3 -B certificate.py controls "${args[@]}" --receipt tile-00.json | cmp controls.json -
python3 -B handoff.py --workspace "$root" --receipt tile-00.json | cmp handoff.json -
```

For the chain replay the earlier archives and source directories retain
their original paths listed in `handoff.py`. The new block-33 result
has fold SHA-256
`a0bb357eb751973d1b291b3f405669a180d9ecb7b478993f784d1f035cd7eb37`
and aggregate numeric product SHA-256
`09579c5fbd561c896859f3711e8b44535e5315dddfdee14518648204244c44df`.
The signed-window handoff SHA-256 is
`06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65`.
