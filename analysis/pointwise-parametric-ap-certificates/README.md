# Parametric certificates for the original A303656 menu

A target is represented when
`n = a² + b² + 3^c + 5^d` with nonnegative integer parameters.
The active menu at `n` consists of **all ordered pairs** `(c,d)` with
`3^c + 5^d ≤ n`. Two different pairs with the same shift are still two
labels. Equality is active and has the witness `a = b = 0`.

## Obstruction transport theorem

Let `n(t) = A + Bt`, with `A > 1`, `B > 0`, and integer indices
`0 ≤ t ≤ H` or `t ≥ 0`. For a label of shift `s`, the first active
index is `t₀ = max(0, ceil((s − A)/B))`. The equivalence
`s ≤ n(t) iff t ≥ t₀` follows by division by the positive integer `B`.

For each claimed label, check the original pointwise obstruction at
`n(t₀)`, reconstructing `s` and `m₀ = n(t₀) − s`. The checker requires a
positive residual and fails closed at zero. The supported obstructions are:

| Test at the first active residual | Sufficient period |
| --- | --- |
| Certified prime `p ≡ 3 mod 4`, exact odd valuation `v_p(m₀) = e` | `p^(e+1)` |
| Exact `v₂(m₀) = v`, odd part `m₀/2^v ≡ 3 mod 4` | `2^(v+2)` |

If a later active target exists in scope, require its AP step `B` to be
divisible by the corresponding period. At every later target the residual
is `m₀ + B(t − t₀)`. Modulo `p^(e+1)` this preserves divisibility by
`p^e` and nondivisibility by `p^(e+1)`. Modulo `2^(v+2)` it
preserves the exact valuation and the odd part modulo 4.

A sum of two squares cannot have odd valuation at a prime `p ≡ 3 mod 4`.
If `p` divides the sum, then `p` divides both coordinates, by the
nonsquareness of `−1` modulo `p`. Divide off `p²` and repeat. The
odd part of a positive two-square sum is `1 mod 4`: divide off 4
as long as both coordinates are even. If exactly one is odd, the
remaining sum is `1 mod 4`. If both are odd, their sum is `2 mod 8`.
These obstructions are exact integer implications.

For a finite interval, the complete label set is independently regenerated
at `A + BH`. All earlier menus are subsets of that menu, and each listed
row is used only from its true first active index. Hence the checker can
certify a finite full-menu obstruction if all the needed rows pass.
The replay supplies no accepted full-menu obstruction. For an infinite
interval, the schema supports only a declared list of restricted labels.
In fact the labels `(c,0)` alone grow without bound as the targets increase.

## Witness-family theorem

For nonnegative parameters, set
`F(k) = a² + b² + 3^(c₀ + kΔc) + 5^(d₀ + kΔd)` for `k ≥ 0`.
Every value comes with the indicated original representation. All of the
values belong to `A + Bℕ` exactly when `F(0) ≥ A` and
`F(0), F(1), F(2) ≡ A mod B`. Necessity is immediate. For sufficiency,
the values are nondecreasing and the first differences
`D(k) = F(k+1) − F(k)` satisfy
`D(k+2) = (r+s)D(k+1) − rs D(k)`, where `r = 3^Δc` and `s = 5^Δd`.
Indeed the two summands in the difference have ratios `r` and `s`,
respectively. The recurrence propagates divisibility by `B` from
`D(0)` and `D(1)`, including for composite `B` and nonunit ratios.
A positive exponent increment makes all values distinct.

Two distinct infinite families in `19 + 9ℕ` are
`3^(k+3) + 1` (zero residual) and `3^(k+3) + 10` (residual `9=3²`).
Meanwhile label `(1,0)` fails everywhere on that progression because
its residual is `15 + 9t`. At its first step, from 19 to 28, label
`(0,2)` of shift 26 and the separate labels `(1,2)` and `(3,0)`
of shift 28 all activate. Both shift-28 labels have zero residual there.
The families certify infinitely many values inside the target progression.
An assertion covering every target in that progression would require
additional witnesses.

## Any fixed finite menu misses an infinite subprogression

Let `S` be a finite set of numerical shifts and fix `A + Bℕ`, `B > 0`.
For each distinct shift `s`, choose a different prime `pₛ ≡ 3 mod 4`
coprime to `B`. Such choices exist. For any finite list of primes to
avoid, `4 * product(list) − 1` is coprime to the listed primes, is 3
modulo 4, and has some prime divisor that is 3 modulo 4.
Solve the simultaneous conditions
`Bt ≡ s + pₛ − A mod pₛ²`.
Each has a solution because `B` is a unit modulo `pₛ²`. The moduli
are pairwise coprime, so CRT puts all solutions in one index class.
Starting sufficiently far along the class makes every residual positive,
and each then has exact valuation one at its assigned prime.
Duplicate shifts require one congruence and retain separate labels.

The fixture constructs and rechecks this product of coprime periods
on the complete height-28 snapshot (nine labels, eight shifts) inside
`19 + 9ℕ`. It certifies failure of those fixed labels. The growing
original menu includes additional labels along the subprogression.

## Controls and source identity

- The full old height-3 menu contains just shift 2. It fails uniformly
  on `8 + 9ℕ`, since the residual is `6 + 9t`. A shortcut that reuses
  the height-3 menu as the whole menu at target 8 reports a false
  obstruction. The exact original witness is `8 = 0² + 0² + 3 + 5`.
- The authentic shift-2 test at target 29 needs period 81 for its
  certified odd valuation 3. Step 27 would carry the claim to 83,
  where the residual 81 is a square.
- A late-activation row is required to prove its true first active
  target, even when its obstruction at a forged later target is valid.
  A one-active-target row tests the last-index cutoff.
- `3^k + 5^k` yields 2, 8, 34 at the first three indices. A two-point
  shortcut accepts the first two values in `2 + 6ℕ` and fails at the
  third.

The unmodified pointwise checker and fixture producer come from the
[immutable #3449 head](https://github.com/Samsen879/a303656/tree/b76cb0296e58b87ae2611dd3bc35757bff3e321a/analysis/r8-05-original-menu-certificate-kernel).
The adapter verifies the checker SHA-256 before loading it. The demo verifies
the producer SHA-256 before calling its small fixture helpers. The original
producer's height sweep is never called. The two bundled upstream files are:

```text
fe72e8e6ca10aa3322e5e5975ab145f2c4a05c2e65268a2ac6b312e3cb3c6c4e  certificate_verifier.py
2d1c372330b21f7a532b53e3660e82c3739ac60b3d0928b3fad2f66ac8a0e612  make_certificates.py
```

## Cold replay

Use Python 3.10 or newer with the standard library. The exact replay
was run under Python 3.12.16 with optimization enabled.
Run these commands from the extracted directory, with `regenerated`
initially absent:

```sh
sha256sum -c SHA256SUMS
python3 -B -O demo_ap.py --emit regenerated --expect fixtures/expected.json
diff -ru fixtures regenerated
python3 -B -O ap_transport.py fixtures/positive_family.json
python3 -B -O ap_transport.py fixtures/invalid_frozen_menu.json
```

The final command must exit 1 with verdict `REJECTED` and an inventory
mismatch. The checker and controls are exact Python arithmetic. The
general transport, recurrence and CRT arguments above are ordinary
mathematical proofs. This archive contains no Lean compilation or
universal coverage claim for A303656.
