# Original D13 (1,1) signed Gaussian witness bridge

`D13Gaussian.Native.original_sign1_witnesses` gives the exact
`D13Gate19.Equations` witnesses used by the previous source bridge. It takes
the original oriented Gaussian corner representation and the complementary
split `d = H*(F*u)` at a sign-1 physical exponent in the fixed upper cut.
It produces `k,T,L,M` as natural numbers, proves `t = 3^22610*k` and `T > 0`,
and supplies all four equations. It takes no transformed height or
square-witness hypothesis.

## Derivation

Take the four Gaussian corners based at `z=x+iy` with steps
`a(3−2i)` and `d(2+3i)`. Their doubled norms are
`U−B, U−C, U+C, U+B`, with `2A=B−C`, `2S=B+C`, `ab=A` and `dt=S`.
Subtracting the base norm from the two adjacent norms and cancelling the
positive steps yields

```text
2(3x−2y) = b−13a
2(2x+3y) = t−13d
```

Squaring the two left sides adds to `52(x²+y²) = 26(U−B)`.
Replacing the first right side by `b+13a` increases its square by `52A`.
Take the absolute value of `2(3x−2y)` for the left natural square root
and take `b+13a` for the right one.

From `dt=S`, `d=He` and `S=(HG)N`, positivity of `H` gives `et=GN`.
Since `e≡1 (mod 96)`, `e` is coprime to `G=3^22610`. Thus `t=Gk`
and `ke=N`. The source's bound `13H EU²<GN` and `e≤EU` give
`13He<Gk`. This makes the second signed trace exactly the positive
natural height `T=Gk−13He`. The reusable proof allows a general
power `G=3^n`.

## Pinned controls

The archived first anchor with tag `1694572635` is checked in full in
Lean. The kernel checks all four original corner norms, the two
axis products, the signed traces and signs, and `H∤d` at this anchor.
That anchor sits outside the required complementary split. It is a
control for the geometry, with its original identity certified by the
exporter's SHA-256 check of the full `U`. Lean also checks the actual stock
split and fixed positive-head inequality with the full extracted integers.

The small positive control recovers a natural witness from a signed
layout with negative left trace. Two failures exercise distinct
necessary hypotheses. At `e=3` the exact layout and positive head hold
but `k*3=43` has no solution. In the other case the layout and sign-1
phase hold, but the trace is `−4` and the natural height equation is
impossible.

## Source boundary

The nested `verify_top_layer.py` gives the original corners, axis
products and anchor orientation. The `verify_qp3_j12_full.py` verifier
uses `e=F*s*u` at `s=1` and asserts the positive upper-head bound.
`SOURCE-PINS.json` fixes those bytes and the exact axis, weighted
ancestor, and stock inputs. `extract_anchor.py` recomputes one saved
anchor and the constants from those pinned inputs. It reads archived
source as bytes and uses no native scan.

Supplying the signed Gaussian representation, the specific
complementary split and the physical and phase restrictions for each
eligible candidate remains at the source interface. In particular the
proof makes no eligible-candidate stock-support, route/prime allocation,
terminal-capture or authentic-receipt claim. The quotient and signed
square witnesses are the new kernel implication. The previous receipt
theorem is outside this independent module.

## Replay

Use Lean 4.28.0 Std release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b` and Python 3.9 or later.
Run `bash replay.sh --lean-only` after extracting the ZIP.
For direct source regeneration run `bash replay.sh ANCESTRY_ZIP NATIVE_VERIFIER`. The exact original input names and digests are in `SOURCE-PINS.json` (PR #2757).

Both modes compile from fresh sources. `Audit.lean` checks the new public
declarations for `propext`, `Classical.choice`, and `Quot.sound` only.
The exact original data checks use kernel reduction.
