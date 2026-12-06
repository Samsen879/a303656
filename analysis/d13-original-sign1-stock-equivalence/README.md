# Original D13 (1,1) split-to-stock bridge

`StockSplit.lean` is standalone Lean Std. `NativeStock.lean` binds it to
the original `D13Gaussian.Native` anchor and to the pinned original
phase-10 sign-1 row. The old Gaussian source is used by SHA-256 without
changing its proof bodies or its anchor definitions.

## Exact result

With `e=F*u` and `F=q*p3`, the original candidate keeps `d=H*e` explicit.
From `dt=S` and the original block identity `S=(H*C)*N`, the checked
signed quotient argument gives `e ∣ N`. The signed row has step
`32*3^21`, physical residue `290568067681` modulo that step, and
`e % 96 = 1`. The original positive-head inequality is inherited from
`D13Gaussian.Native.original_stock_and_head`.

Lean checks the original `N=f[28]*P*R` and `R=F*(p2*R1)` identities and
coprimality across the blocks. It also checks that the six original
reduced block factors multiply to `R1` and that `EU < f[28]`.
`original_sign1_stock_iff` then proves that exact stock support
`gcd(e,R)=e` holds iff the known part `gcd(e,P)` is 1, given the original
split, product, upper cut and the recorded prime-block condition for
`f[28]`. The generic `stock_support_iff` expresses the exact criterion
with both complementary blocks exposed.

The `f[28]` prime-block condition is an explicit Lean premise. The
pinned 192-bit ancestor records its 11-step elliptic certificate.
This increment pins the certificate source and checks the exact upper
cut. Primality itself is supplied by that external certificate.

`original_sign1_reduced_stock_iff` gives the corresponding exact
criterion `u ∣ R1` when `u` is also coprime to `p2`. This retains the
original distinction between the stock `R` and the six reduced blocks.
The result stops at divisibility by the product of the six reduced blocks.

## Controls

- The archived in-height mixed divisor
  `6065816916062199861209125813070686788456503315399162885777`
  has positive head and contains `F`. Its sign is 17. Lean checks that
  its whole quotient `e/F` lies in `P` and `gcd(e,R)=F<e`.
- The distinct archived sign-1 divisor with quotient phase
  `k % 864 = 305` has positive head and passes the interval,
  yet lacks `F`. These two controls test different missing
  requirements. Neither is asserted to lie on the original j=10
  sign-1 row.
- The original Gaussian anchor still has `H ∤ d`. The positive
  structural control `e=F` has full stock support below the physical
  lower bound.
- The synthetic composite block `194` shows that an upper cutoff
  alone cannot discard a block. The sign-1 exponent `97` fits below
  it and divides `194*5`, while `gcd(97,5)≠97`.

## Boundary and replay

Connecting each eligible Gaussian candidate to the complementary split,
the fixed native row and the known-part label remains external.
The `f[28]` primality premise and, for reduced stock, exclusion of
`p2` remain explicit. Route and prime allocation, terminal capture,
and authentic receipt products stay outside this increment.
The pinned extractor reads source as bytes and checks fixed arithmetic.
It performs no terminal or native scan.

Run `bash replay.sh --lean-only` after extraction with Lean 4.28.0
Std release commit `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b` and Python
3.9 or later. Both modes build from fresh sources. Set GAUSSIAN_DIR to the [exact PR #2871 source
directory](https://github.com/Samsen879/a303656/tree/8533b00733389f06655547bfc8bd6b94253e4cdf/analysis/d13-signed-gaussian-witness-equations).
The replay validates every used upstream file against
`UPSTREAM.sha256`. A complete pinned input replay is
`bash replay.sh ANCESTRY_ZIP NATIVE_VERIFIER RANK_RAW_ZIP`.
No original evidence archives are bundled in this increment.

`SOURCE-PINS.json` identifies the exact rank, ancestor and members.
The declaration audit permits only `propext` and `Quot.sound` for this
increment.
