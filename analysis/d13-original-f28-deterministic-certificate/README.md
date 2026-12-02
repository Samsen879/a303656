# D13 f[28] certificate and sign-1 stock corollary

The exact compact-stock entry `f[28]` has multiplicity 1 and is

```text
3684063449452532878552747233314607170371686781714685684919296996888860672938907435729737775123681
```

`SOURCE-PINS.json` binds the outer ancestor, compact-stock file, and
`verify_192bit_order_factors.py`. The literal `chain` in that script
supplies the original 11 rows. The archived modulus bit lengths,
including the terminal prime, are
`[321,273,255,218,201,183,174,136,101,66,35,18]`.
The exact terminal integer is `201233`.

## Deterministic certificate validation

`certify.py` reads the pinned archive with standard-library ZIP/AST tools
and extracts the literal rows. It independently checks bounds,
nonsingularity, the initial affine point, each invertible affine
denominator and `qP=∞` in every row. The base case uses exact trial
division through 448. The mutation changes the first curve while
preserving the first point equation, and the independent checker
rejects it because the scalar no longer reaches infinity.

Here is the mathematical soundness argument. For a prime divisor `p`
of a row modulus `n`, every unit denominator remains invertible modulo
`p`. The chord, tangent and infinity branches reduce to their
elliptic-curve counterparts. The discriminant is a unit, so the
reduced curve is nonsingular. The initial affine point remains
nonidentity, and the verified scalar multiplication kills it. If
`q` is prime, this gives exact order `q`. For composite `n` take a
prime divisor `p ≤ √n`. With `n ≤ u^4`, Hasse bounds the point count
by `(√p+1)^2 ≤ (u+1)^2`, contradicting the checked `q > (u+1)^2`.
Induction from the trial-divided leaf proves the top integer prime.
See [Goldwasser and Kilian](https://dl.acm.org/doi/10.1145/320211.320213)
for the reduction of affine operations and the primality criterion.
The certificate check uses no probable-prime tests or factor searches.

## Kernel boundary

Lean independently checks all row bounds, unit witnesses, affine
operations, infinity results, row links, and trial divisors. Its
scalar multiplication uses a different bit recurrence. During replay,
the exact inverse witnesses are expanded from the 3.5 KB archive
certificate. Lean checks each witness and exact consumption. The
generated list skips code generation and is reduced by the kernel.
The Lean mutation both preserves the point equation and fails the
submitted certificate.

`leaf_prime` is unconditional in Lean. `certified_top_prime` verifies
the prime descent with the explicit proposition `AffineHasseTransfer`,
which contains the field-reduction, group-order and Hasse implication
above. Those elliptic results are external to Lean Std. The Python
replay and the mathematical argument validate the deterministic
certificate independently of the Lean proposition.

## Stock bridge

The kernel binds the checked chain's top integer to the previous
native `topBlock`. `original_stock_iff_row_coprime` uses only the
decidable per-index test `gcd(rowU i, topBlock)=1` in place of top
primality. Lean checks `gcd(F,topBlock)=1` and the two original index
endpoints as controls. These are individual checks.

The uniform version `original_stock_iff_bounded_top` needs only the
absence of nontrivial top-block divisors up to
`floor(EU/F)=139852715053901899673197607380`. The upper cut gives this
bound on `u`. The generic premise is strictly weaker than primality,
as Lean checks for the composite 25 at bound 4. The actual uniform
condition follows from the independently validated archived primality
certificate. Inside Lean the linked theorem
`original_stock_iff_via_archived_chain` carries the explicit elliptic
premise. The original split, axis product, source eligibility, route
allocation, terminal capture and receipt semantics are outside this
increment.

## Replay

Use Lean 4.28.0 Std at commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b` and Python 3.9 or later.
Set `STOCK_DIR` to the [pinned #2874 source
directory](https://github.com/Samsen879/a303656/tree/cc7f149461af4f0df0a2bd2d22b0dbfa1ab82a25/analysis/d13-original-sign1-stock-equivalence)
and `GAUSSIAN_DIR` to the [pinned #2871 source
directory](https://github.com/Samsen879/a303656/tree/8533b00733389f06655547bfc8bd6b94253e4cdf/analysis/d13-signed-gaussian-witness-equations).
Every used dependency is independently hash-checked. Then run
`bash replay.sh --lean-only`, or `bash replay.sh ANCESTRY_ZIP`
to regenerate the certificate rows from the pinned archive identified in
`SOURCE-PINS.json`. Both modes perform a clean build and inspect the
declaration dependencies. No upstream ZIP is distributed here.
