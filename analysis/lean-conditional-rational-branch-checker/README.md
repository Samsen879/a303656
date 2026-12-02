# Exact rational conditional-branch certificates

This standalone Lean 4.28.0 Std checker accepts rational interval certificates for a caller-supplied, finite weighted model. Each branch has an eligibility predicate and two rejection predicates. The rejection predicates may share clocks. Different branches may also include the same atoms. Each occurrence in the finite list contributes its given rational weight.

Within one branch, let T be eligible mass, L and R the masses rejected by the two components, and O the mass rejected by both. Lean proves that the directly counted survivor mass S satisfies

```text
S + L + R = T + O
```

The checker uses exact rational arithmetic to compare the bounds with S/T. It checks that model weights are nonnegative, T is positive for each branch, and both endpoint denominators are positive. The theorem `verifyCertificate_sound` proves these facts and the two inclusive rational inequalities for every listed branch. `boundsAt` exposes the bound at a list index. The exact finite model and its predicates are inputs supplied separately by the caller. The certificate supplies only positional indices and interval endpoints.

## Certificate format

One line per branch in the supplied order, with consecutive indices starting at 0.

```text
0:2/5:2/5
1:3/8:3/8
```

The numerator is a decimal integer with an optional minus sign. Denominators and indices are decimal naturals. A denominator of zero is rejected by verification. ASCII layout around fields and at the ends of the file is accepted. Extra delimiters, internal empty lines, missing rows, duplicate indices, and out-of-order indices are rejected. An empty file describes zero branches. Fractions need not be reduced.

To reuse the checker in Lean, import `ConditionalBounds`, construct a `Model α` and a list of `Branch α`, then call `verifyCertificate model branches text`. The shipped command-line demo supplies the fixed model from `ConditionalControls.lean`.

## Controls

The demo uses rejection components on clocks `[0,1]` and `[1,2]`. The first branch has actual survivor proportion 2/5, while multiplying the two separate survivor proportions gives 3/10. The second branch includes the first branch's atoms and has proportion 3/8.

The exact certificate is accepted. The ordered interval `[1/3,399/1000]` parses but is rejected because its upper endpoint is 1/1000 too low. The ordered interval `[401/1000,1/2]` parses but is rejected because its lower endpoint is too high. The control proofs evaluate the same structural parser and checker by kernel reduction.

## Replay

Run `LEAN=/path/to/lean ./replay.sh`, or leave `LEAN` unset if Lean 4.28.0 is on PATH. The script checks source hashes, builds in an empty temporary directory, audits the theorem dependencies, and runs all three files through the command-line checker. No external packages are needed.

This toolkit checks finite conditional statements. It contains no native 223/727 recomputation or natural sequence-density claim.
