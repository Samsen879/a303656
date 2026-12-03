# R9 independent source audit and replay provenance

Requested repository baseline: `Samsen879/a303656@21ca85cc4eb2058ea165ceedabeb60425532a54d`.
Additional source artifacts are identified separately; their content is not
represented as merged into that baseline.

## Direct read-only GitHub authentication in this turn

The raw published archive manifest was fetched through the connected GitHub
read-only tool at this immutable URL:

https://github.com/Samsen879/a303656/blob/34e9a45740dab59c18303239e30d568f2b555aa5/analysis/d13-true-qp3-f20-fixed-u-closure/pinned-parent.json

It identifies the original `D13_fixed_U_mixed_q_order_caps.zip` by its complete
SHA256, `0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957`, and
contains its complete base64 bytes. The new verifier decodes those bytes,
checks that hash, traverses the ten explicit nested archives, and reads exactly
the three fields below. No downloaded Python code is executed.

The field selection and published hashes were independently fetched from:

https://github.com/Samsen879/a303656/blob/8fcbe8146302cfdbd4dc849e9e5ee168fe914e4a/analysis/q6c-native-divisor-circle-stock-inverse/extract_public_inputs.py

The archive selection is a mathematical source input, not an approval to change
repository state. No GitHub mutation or external communication was performed.

| Complete raw field | SHA256 |
| --- | --- |
| axes.json | 9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88 |
| bridge_case.json | a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6 |
| compact_stock.txt | 5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6 |

## Independence and controls

`verify_inputs.py` is newly written for R9. It does not import R8 producer or
verifier code. Its strict stock grammar parser, subset evaluation of cyclotomic
values, literal endpoint rounding by separate integer square-root brackets,
and modular valuation checks reconstruct all required integers. The full U,
not its 32-bit tag, is used throughout. All constants are retained in
`reconstructed_constants.json`, in signed hexadecimal.

`normalized_mother_gate.py` imports only this new verifier. It tests the newly
derived small-coefficient coupling and exact split-13 inverse congruence.

`nonlinear_referee.py` likewise imports only the new verifier. Its nonlinear
map evaluation uses stereographic coordinates rather than the producer's
three-numerator formula. Both use CPython integers; this is an algorithmic and
implementation cross-check, not a claim of different arithmetic libraries.

The actual anchored tuple is a positive control for all algebraic and stock
conditions and a negative control for BOTH physical windows. The other supplied
anchor has a different complete U and cannot be transferred into the target
receiver. Neither is presented as a complete original mother witness.

The prescribed actual in-window negative-circle point has h=145818665165.
Its Gaussian divisor of beta_star is **340019+173798i**. R8's source notation
g0=340019-173798i instead appears in the phase g0/conjugate(g0); confusing that
source with the divisor reverses the sign and makes the exact division fail.
The independent replay caught and corrected this orientation in a suggestion,
without attributing an error to R8's correctly interpreted source convention.

No residual-norm factor scan, new non-perfect-power proof, or broad circle
enumeration is performed. Finite numerical checks are not substitutes for
the separately written universal proof.

## Time-accounting boundary

This audit began with a clock observation at 2026-12-03 09:37:47 UTC.
The first independent source replay records its own start/finish timestamps;
later replays record their own CPU and wall times. The nonlinear exact-control
replay took about 38.45 seconds wall and CPU on its completed run. None of
these times should be added to concurrent agents' wall time as if sequential.
The parent is responsible for the overall 90-minute research accounting.
