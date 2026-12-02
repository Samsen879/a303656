# Weighted clock profiles

Lean 4.28.0 Std proof of finite weighted aggregation over exact shared residue classes. This standalone A303656 increment reuses the affine CRT and cancellation proofs from the earlier finite H91 clock bundle. The original H91 dependency argument is in [draft #2624](https://github.com/Samsen879/a303656/pull/2624).

## Theorem and assumptions

Let `S > 0` be the shared modulus, `qᵢ > 0` the pairwise-coprime quotient moduli, and `Q = ∏ᵢ qᵢ`. In the exact shared row `a = n % S`, the quotient is `k = n / S`. Clock `i` has local natural-number weight `wᵢ(a, k % qᵢ)`, and the exact row has weight `W(a)`. For the complete block `0 ≤ n < S*Q`, Lean proves

```text
Σₙ W(n % S) ∏ᵢ wᵢ(n % S, (n / S) % qᵢ)
  = Σₐ₌₀..S₋₁ W(a) ∏ᵢ (Σᵦ₌₀..qᵢ₋₁ wᵢ(a, b)).
```

Weights of zero and one count passing addresses. Positive integer weights can represent multiplicities. The theorem needs quotient moduli to be pairwise coprime. They may share factors with `S`. Empty clock families use quotient period one and the empty product one.

- `weightedProfileAggregation` is the complete-block formula. `weightedCompleteBlocks` scales the exact finite mass over any number of complete blocks starting at address zero.
- `ClockProfile.ofAbsolute_apply` proves the row conversion for absolute tables with period `S*qᵢ`. `weightedProfileAggregationFrom` accepts a pointwise certificate for a raw executable weight table over the block.
- `weightedProfileAggregationGrouped` groups exact rows by a bounded profile label after proving their product masses equal the stored label masses. Each label receives the sum of the weights of its exact shared residues.

These are finite identities for exact inputs. They do not establish a natural density, certify any H91-specific profile table, or compute the 223/331/367 candidate count.

## Executable controls

The synthetic coprime example uses shared modulus 4 and quotient moduli 2 and 3, with absolute periods 8 and 12. Direct enumeration, exact-row aggregation and grouped aggregation each give mass 72 over 24 addresses. The three profile weights are `[2, 4, 2]` and the stored profile masses are `[2, 8, 18]`. Three complete blocks have mass 216.

The negative control has two quotient moduli 2 whose gates both select digit zero. In the same four-address block the direct count is 2 and the product of the two marginal row counts is 1. Lean proves the coprimality hypothesis fails and the proposed equality is false.

## Replay

Use Lean 4.28.0, commit `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`. With that Lean on PATH, run `./replay.sh`, or run `LEAN=/path/to/lean ./replay.sh`. The script checks file hashes, rebuilds all modules in an empty temporary directory, audits the theorem dependencies, and runs the executable controls. The formal controls use kernel reduction. The separately executed replay compares the computed totals.
