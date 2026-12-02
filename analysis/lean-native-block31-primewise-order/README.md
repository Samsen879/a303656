# Primewise order of the original D13 stock block 31

The archived (1,1) and (1,17) low-s j=10 rank rows both select block 31.
The original stock integer has 3,635 bits. Its canonical lowercase hex,
without a prefix or newline, has SHA-256
`380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c`.
The original plan gives order 5168 and its pinned order helper supplies
base 3. See the immutable [#2841 source head](https://github.com/Samsen879/a303656/commit/c8b6c985ea87c28908af6020c6e45ed57683cbc3)
and `SOURCE-PINS.json` for the archive, member, helper and residue hashes.

The Python exporter checks the hashes, extracts the exact stock integer,
reads the helper syntax without executing it, and factors only the small
exponent. It regenerates the binary digits and all four canonical residues
by square-and-multiply, cross-checks them with modular `pow`, and computes
the three gcds. The generated exact values are in `NativeData.lean`.

| Power | Verified check |
| --- | --- |
| 5168 | Residue 1 |
| 2584 = 5168/2 | Gcd of the difference with block 31 is 1 |
| 304 = 5168/17 | Same gcd is 1 |
| 272 = 5168/19 | Same gcd is 1 |

Lean independently checks the binary exponents and residues with a proved
square-and-multiply fold that reduces every multiplication. It kernel-checks
all gcds and the complete prime-factor list `[2,2,2,2,17,19]`. The declaration
`NativeBlock31.block31_primewise_order` proves that for every prime divisor
`p` of this exact integer, `3^n % p = 1` exactly when `5168 ∣ n`.

Deleting the q=19 row fails with the complete exponent factorization.
Removing 19 from that factorization also fails. Adding 1 to the q=17
residue preserves the canonical range and gcd 1, and fails the power check.

The archive identity and extraction are checked externally by Python.
Lean proves the order statement for the decoded literal integer without
factoring the block or materializing an unreduced power. Candidate
classification and terminal verification remain outside the proof.

## Cold replay

Lean 4.28.0 Std, release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`, plus Python 3.9 or later
for archive-backed regeneration. Two inputs are supplied separately.

```sh
LEAN=/path/to/lean-4.28.0/bin/lean sh replay.sh \
  /path/to/D13_fixed_U_qp3_j10_s1_sixth_raw.zip \
  /path/to/verify_j11_budget.py
```

Use `sh replay.sh --lean-only` with the pinned Elan toolchain to check the
bundled exact integer and residues. Both modes rebuild from source and
audit 30 declarations. Four reusable files are copied unchanged from
`D13-primewise-order-certificate.zip`, SHA-256
`1bcb24350efaf86f20cab2613cba3747a43742db66a3683f51ca32d021a10687`.
