# Original D13 (1,1) modulo-19 gate

`D13Gate19.native_progression_passes19` discharges the modulo-19 component of
`CandidateAllocationComplete` in the prior conditional exclusion. The lemma
`native_late_gates_of_equations` gives the exact two-gate Boolean needed by that
composition once its modulo-17 component is supplied. The exact progression
and both residue lists come from the pinned original (1,1) row and prior
checker. `GateTable.lean` retains the relevant definitions verbatim.

At s = 1, put e = F*u and use the original equations k*e = N,
T + 13*H*e = G*k, L² + T² = σ and M² + T² = σ + 52*A. The positive
height asserted by the native verifier allows its exact signed subtraction to
be written as the second natural-number equality. The two square roots can
be chosen nonnegative. The pinned N ≡ 1 (mod 19) excludes a zero u residue
in Lean. Lean checks completeness and validity of the inverse table.
Multiplying k*F*u = N by the modular inverses shows
G*N*F⁻¹*u⁻¹ ≡ G*k. The decoded height is therefore T modulo 19, and the
two gate reads are exactly L² and M² modulo 19. See `accepts_of_equations`
for the parameterized statement for any matching descriptor with verified
inverse entries.

The pinned phase-10 wrapper (PR #2785) inherits the original verifier
(PR #2757), in particular its `exact`, `pair` and `read` definitions.
`extract_gate19.py` uses SHA-256 pinned data and recomputes the reduced
constants and physical reads in Python. Its ancestry decoder is reused from
the prior route certificate. It reads the archived verifier and wrapper as
bytes and independently computes the gate with the physical inverse of e.
The check compares the resulting positive residues with the prior Lean list,
and validates the exact two progression controls. All input and nested member
pins are in `SOURCE-PINS.json`.

| Original index | u mod 19 | T mod 19 | Left and right reads | Gate |
| --- | --- | --- | --- | --- |
| 11 | 1 | 12 | 16, 16 | passes |
| 0 | 16 | 9 | 3, 3 | fails |

Both physical denominators are units. Index 11 is a modular control.
Synthetic equations with σ = 153 supply an exact positive witness.
Changing σ to 172 preserves the entire decoded descriptor and acceptance,
yet every possible exact height is 3 and the left square would be 163,
strictly between 12² and 13².

## Proof boundary

Lean takes the four exact equalities and the five raw residue identities as
explicit premises. The pinned Python decoder checks the latter for the
archived inputs. Deriving the original label and progression index and
supplying the four exact equalities for each eligible candidate remain
at the source interface. The modulo-17 gate, original index bounds,
candidate-to-rule and prime allocation, terminal capture and authentic
receipt products remain external to this increment.

## Replay

Use Lean 4.28.0 release commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b
(the exact Elan identifier is in `lean-toolchain`) and Python 3.9 or newer.
`bash replay.sh` verifies package hashes and builds from fresh copied source
files. Its optional five positional arguments also replay the archival
extraction. Arguments may be absolute paths. On the checked host the
end-to-end command was

```bash
root=/workspace/scratch/dc076fb1d8af
LEAN_BIN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean bash replay.sh \
  "$root/D13_fixed_U_qp3_j10_s1_sixth_raw.zip" \
  "$root/D13_fixed_U_qp3_j12_public_source/inputs/D13_fixed_U_mixed_q_order_caps.zip" \
  "$root/D13_fixed_U_qp3_j12_public_source/verify_qp3_j12_full.py" \
  "$root/a303656-codex-audit/updates/wave-348/sources/2785/verify_j10.py" \
  /workspace/shared/D13-native-low-s-route-incidence.zip
```

The replay audits all new public theorem declarations. Its allowed axioms
are `propext` and `Quot.sound`. The exact controls use kernel reduction.
