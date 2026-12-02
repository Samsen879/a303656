# Original D13 (1,1) modulo-17 gate

`D13Gate17.native_both_late_gates` derives the precise two-gate Boolean used
by the original `(1,1)` conditional exclusion. Use it where
`CandidateAllocationComplete` previously supplied the two-gate condition.
For an eligible index `x`, the remaining source interface must supply
natural witnesses `k,T,L,M` for the following equalities at
`u = firstU + stepU*x` and `e = F*u`:

```text
k*e = N
T + 13*H*e = G*k
L*L + T*T = sigma
M*M + T*T = sigma + 52*A
gcd(e,R) = e
```

These are the original verifier's `exact(s,u)` equations and stock support at
`s = 1`. The original positive signed height justifies the Nat equality.
The two square roots can be taken nonnegative. The stock product `R` is
the original product of the six reduced blocks before the later cover
selection. The pinned extraction computes `R ≡ 11 mod 17`.

The original gate `gate17(E,u)` has `E = F` in this row and `F ≡ 1 mod 17`,
so its exponent `h = v17(E)` is zero. Both `N` and `sigma+52*A` have
residue 289 modulo 4913. Thus the unit gate substitutes `N ≡ 0 mod 17` in
the inverse term and uses ordinary square residues modulo 17.
The theorem `unit_of_stock_divisor` proves `u % 17 ≠ 0` from `e ∣ R`
and the stock residue. It takes no prime hypothesis. The exact height and
two square equations then imply the ordinary gate for the unit `u`. Its
accepted residue list is `[2, 3, 4, 5, 12, 13, 14, 15]`, kernel-checked
against the previous checker. The modulo-19 proof is imported unchanged.

## Native signed row and controls

The progression has stride `32*3^21` and physical exponent `e` with
residue `290568067681` modulo that stride. In particular `e ≡ 1 mod 96`.
Its residue modulo `3^21` is `8138531200`, with
`(13*H*e)^2 + 3^20 ≡ sigma mod 3^21` using the pinned reduced data.
Lean proves the progression identities for every natural index and checks
the root equation with the extracted values of `H` and `sigma` modulo `3^21`.
The exporter independently lifts the sign-1 root for the 20 successive
ternary digits from the original residue modulo 3 and fixes the mod-32 sign.

| Index | u mod 17 | Reads mod 17 | Gate 17 | Gate 19 |
| --- | --- | --- | --- | --- |
| 0 | 12 | 0, 8 | pass | fail |
| 2 | 9 | 5, 13 | fail | pass |
| 8 | 0 | 9, 0 (height expression only) | fail | fail |
| 11 | 4 | 8, 16 | pass | pass |

The index-8 square values use the reduced height expression with its inverse
term zero and are documented only to show why zero must be excluded.
Synthetic exact equations on index 11 with valid stock support exercise
the composed theorem. A second synthetic witness on index 25 has the same
native multiplier, signed progression, all four exact equations, all raw
gate residues for 17 and 19 and stock residue 11. Its `u` is divisible by
17, so it passes gate 19 and fails gate 17. The kernel verifies its stock
gcd fails. Neither synthetic fixture uses the original raw arithmetic
values as witnesses.

## Source and proof boundary

The pinned phase-10 wrapper (#2785) inherits `exact` and `gate17` from
the original verifier (#2757). `SOURCE-PINS.json` pins these files,
the published raw archive, and the ancestor bytes. `extract_gate17.py`
reuses the pinned decoding of the modulo-19 increment, also checks that
increment's SHA-256, and reconstructs the six stock integers and their
exact quotient-product identity using the weighted and mixed ancestors.
Its read-only arithmetic checks establish the linkage between the archived
raw values and the reduced residue premises. Lean checks arithmetic given
those premises. Neither source replay runs archived source or a native
engine. The original label, eligible index and witness classification,
index bounds, wider candidate-to-route and prime allocation, terminal
capture and receipt completeness remain at the source interface.

## Replay

Use Std-only Lean 4.28.0 release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b` and Python 3.9 or later.
`bash replay.sh` checks source hashes, compiles fresh copies, and audits
the declarations for `propext` and `Quot.sound` only.
With six absolute paths it also regenerates both native data files
byte-for-byte. Use these six positional inputs in order: raw archive, ancestry archive, native verifier, phase-10 wrapper, route bundle, and gate-19 bundle. The exact basenames and expected digests are in `SOURCE-PINS.json`.
