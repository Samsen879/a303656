# Composite-stock progression interpolation in Lean 4.28.0 Std

## The theorem

Take any integer modulus $M>1$ and
$P_h(X)=\prod_{i=0}^{h-1}(a+b(X+i))$.
Given the $h+1$ samples $v_i\equiv P_h(g\lambda i)\pmod M$,
let $t=\alpha+\lambda j$ and $D_i=t-\lambda i$.
Supply inverses for $\lambda$, $i!$, and the entries $D_i$ modulo $M$.
Then `shift_formula_progression` proves, for every requested output
index $j$,

$$
P_h(gt)\equiv
(\lambda^{-1})^h
\left(\prod_{i=0}^h D_i\right)
\left(\sum_{i=0}^h
     v_i\,(-1)^{h-i}\,(i!)^{-1}\,((h-i)!)^{-1}\,D_i^{-1}\right)
\pmod M .
$$

The theorem accepts residue representatives and verifies their
inverse equations as hypotheses. The proof works in integer
congruences over composite stock. The general `interpolation` theorem
also allows arbitrary finite node lists with invertible differences.
Its uniqueness proof factors the anchored difference of an
expression of degree at most $h$ and cancels the invertible differences
at the remaining nodes. This uses no field assumption.

## Link to the GMP algebra

These are the mathematical parts of the published engine:

- `nodal_factorial` proves the consecutive-grid signed denominator
  $(-1)^{h-i}i!(h-i)!$. `factorial_inverse_step` checks the downward
  inverse-factorial recurrence, and `factorial_weight_inverse` checks
  its resulting signed weights.
- `batch_inverse_step` proves that an inverse of a prefix times the
  next denominator supplies both the entry inverse and the inverse
  of the shorter prefix. `inverse_power` checks the scale
  $(\lambda^{-1})^h$. `rolling_factor_step` checks the algebra for
  replacing the outgoing denominator by the incoming one.
- `shift_index` identifies the exact inverse-array index
  $h+j-i$ of each summand in the coefficient at $h+j$.
  `shift_formula_progression` proves the resulting scalar weighted
  sum times the scaled denominator product.
- For tile width $D$ the right call uses
  $(\alpha,\lambda,g)=(h,D,1)$, yielding $P_h(Dj+h)$.
  The extra left call uses $(h+1,1,D)$, yielding $P_h(D(h+1+j))$.
  `stage_double` proves the last multiplication
  $P_h(X)P_h(X+h)=P_{2h}(X)$ modulo the stock.

The preceding `Denominators.lean` gives the exact list of factorial,
scale and batch factors for the unit premise and its one-gcd
criterion. The new interpolation theorem takes inverse witnesses
for that arithmetic. Implementation correctness of `mpz_invert`,
packed-radix convolution, GMP import/export, integer widths and
bounds, binary execution, and validation of production samples and
output receipts remain external. No native products were rerun.

## Controls

Modulo $35=5\cdot7$, the fixture uses $h=2$, tile width 4, and
$P_2(X)=(2+3X)(5+3X)$. Lean applies the quantified shift theorem
to both output indices, verifies the supplied inverses, and
computes residues 18 and 5 at $X=2$ and $X=6$.

Modulo 15, the factorial and scale are still units but the
target denominator 6 has no inverse. Substituting zero for the
unavailable inverses produces 0 at $X=6$, while the actual translated
product reduces to 10.

## Source and replay

Source reference SHA-256 values from the previous compact bundles:

| Source | SHA-256 |
|---|---|
| `fast_progression.cpp` | `f882f65610fe05f9fffa3a17b6dcb2bb88fbf1bbe6b1532baf635d117c5a2608` |
| `progression_seams.cpp` | `05195b57cbae3cf4d2556b9f56bae6c7cb83876806b9dac87335cd046f5b275f` |
| `D13-progression-retiling.zip` | `c47b51e84011701507b59e12ab5b0b4ac22d71bfc1f1d51ad972931edc72b344` |

The reference stages are in the [#2957 progression source](https://github.com/Samsen879/a303656/pull/2957/files)
and the earlier source used by the [#2968 replay](https://github.com/Samsen879/a303656/pull/2968/files).
`ModularFold.lean` and `Denominators.lean` are unchanged from the
retiling bundle. No C++ sources or native arithmetic data are needed.

With Lean 4.28.0 on PATH, run `bash replay.sh`. With elan, use:

```sh
elan toolchain install "$(cat lean-toolchain)"
bash replay.sh
```

`SHA256SUMS` includes the toolchain marker and all sources. The
replay verifies them, builds in an empty directory, and audits 33
declarations. Only standard Lean kernel axioms are allowed.
