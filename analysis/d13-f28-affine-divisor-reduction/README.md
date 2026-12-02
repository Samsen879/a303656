# D13 affine reduction modulo a hypothetical divisor

`D13TopCert.checked_step_reduces` proves that a successful call to the
exact archived affine evaluator descends from modulus `n` to every
`p > 1` dividing `n`. The finite inputs are canonical modulo `n`.
The result is their output reduced coordinatewise modulo `p`,
with the exact unconsumed suffix of inverse witnesses reduced
coordinatewise as well. The proof handles the two identity cases,
vertical pairs, tangents and ordinary chords.

- A consumed inverse satisfies `d*i ≡ 1 mod n` and therefore
  `d*(i mod p) ≡ 1 mod p`. In particular a successful ordinary chord
  still has unequal abscissas modulo `p`, and a successful tangent
  still has `2y ≠ 0 mod p`. Verticality descends by direct congruence.
- The coordinates computed with the checker’s natural subtraction
  offsets descend exactly. Canonical coordinates ensure those
  subtractions represent the intended signed differences.
- `checked_mul_reduces` lifts the result to the existing binary
  scalar evaluator. `checked_row_reduces` derives all of the following
  from a row’s success: the reduced curve has characteristic coprime
  to 6 and nonzero discriminant, the initial affine point lies on
  the reduced curve and is distinct from infinity, and the same
  scalar kills it in the reduced evaluator.
- `prime_annihilator_exact` proves exact prime order in an abstract
  sequence of group multiples. From the identity at zero, the law
  that adding an annihilator preserves every multiple, a nonidentity
  first multiple, and a prime annihilator `q`, it proves that a
  multiple is the identity iff `q` divides its index. The proof
  uses remainder reduction and the Euclidean algorithm.

## External elliptic step

For a prime divisor `p` of `n`, the remaining interpretation is that
the reduced evaluator is the chord-and-tangent law of the finite
elliptic-curve group over `F_p`, with its elements counted by that
curve’s point count. This supplies the abstract multiple laws above.
Exact order `q` then gives `q ≤ #E(F_p)`. The still external numerical
bound is Hasse’s `#E(F_p) ≤ (sqrt(p)+1)^2`. For the certificate’s
case `p ≤ u²` it gives `q ≤ (u+1)^2`, contradicting the archived
size inequality. This increment leaves that field/group
interpretation and cardinality bound out of Lean. It also leaves
candidate eligibility, terminal capture, and receipt semantics out
of scope.

## Controls and source pins

The prior f[28] archive has SHA-256
`e7ebe5dc29035c0a2cedafb45cc7ce74e44f9c9871ce6adf3548ac284b3bfe76`.
`UpstreamCertKernel.lean` is its exact `CertKernel.lean` member,
and `ArchivedData.lean` is its exact `CertData.lean` member.
The replay appends `AffineReduction.lean` to the former so the new
proofs can refer to the original private definitions without changing
their bodies. The binding to the first archived row uses only its
literal identity and an explicit prior acceptance proof.

Synthetic modulus 35 and divisor 5 check a tangent, chord, vertical
pair, infinity pass, and a three-step scalar. Three mutations exercise
wrong inverse, chord-to-tangent collapse, and tangent-to-vertical
collapse when a denominator is a nonunit. The last two use points on
nonsingular curves. The replay does not regenerate archived inverses
or run the archived certificate evaluator.

## Cold replay

Use Lean 4.28.0 Std, release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`, Bash and Python 3.
From the extracted ZIP run `bash replay.sh`. The optional source-pin
check accepts the prior archive as its sole argument. Run `bash replay.sh PINNED_F28_ZIP` for that separate source-pin
check. The public exact source is [PR #2876](https://github.com/Samsen879/a303656/pull/2876).
No ZIP is bundled in this increment.

Both modes build from fresh sources and audit the declarations.
