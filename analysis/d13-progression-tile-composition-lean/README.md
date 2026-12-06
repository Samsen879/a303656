# Packed progression tile composition in Lean 4.28.0 Std

`tile_correct` proves that the checked mathematical model of a
degree-$d$ progression tile returns the exact modular product of all
$n$ terms, for $d=2^{\mathrm{depth}}$ and positive modulus. It uses the
unchanged interpolation, packed-convolution, and retiling theorems.
`tiled_residue_retile` composes such checked tiles over the exact
residue classes, including their unequal lengths.

At level $r$, the modeled node vector represents
$P_h(d i)$ for $h=2^r$. The right shift recovers $P_h(dj+h)$.
The left shift recovers $P_h(dj)$ for new indices. Indices $j\le h$
reuse the old sample. The product is $P_{2h}(dj)$. The final level
requests exactly $\lfloor n/d\rfloor$ values. The tile folds those
groups and the scalar tail of length $n\bmod d$.

`diagonal_shift` is the new link between the two prior mathematical
models. At diagonal $h+j$, the packed weighted-sample list ends at
$i=h$. Extra terms are zero and the remaining inverse-array index
is exactly $h+j-i$. The integer amount in the word slice, reduced
modulo the stock, thus supplies the weighted sum used by the
interpolation theorem.

## Exact certificate boundary

| Item | What Lean establishes | Input or external link |
|---|---|---|
| Units | It checks all inverse equations for factorials, the shift scale, and active batch denominators. Node-difference invertibility follows from the interpolation proof. | Inverse witnesses are supplied for each active shift. Unit availability for a native tile and the behavior of GMP inversion need evidence from the caller. |
| Initial values and schedule | The model defines the two degree-one samples directly. The other samples follow by induction through the doubling stages, including the shortened final output count. | A compiled execution must agree with the initialization, right and left shift parameters, degeneracy handling, and final scalar fold. The engine requires $M>1$, positive first term and step, a power-of-two degree, and full-group count at most $d+1$. The seam reporter also requires at least two full groups. |
| Nonnegative, reduced coefficients | The model constructs the lists by canonical reduction of signed weights and inverses and proves every representative lies in $[0,M)$. | The actual C++ input arrays must represent those lists. |
| Buffer arithmetic | The preceding carry-free theorem gives the radix and sufficient capacity. Here the exact index, required padded length, word bounds, and integer packing equality are checked. At that length every requested slice fits. | The buffer words must represent the product of the modeled packed arrays. Native integer widths, allocation, byte/word conversion, GMP behavior, and any external report of the buffer remain outside this proof. |
| Tile receipt | `clip_product_from_tile` turns a checked tile and an equality to the reported residue into the precise product equation for the earlier ledger. | That equality and authentic receipt identity must be established for the actual execution. |

The trace checker verifies supplied mathematical integer products
and inverse equations. Native trace emission and linkage to published receipts remain external. No native products
were computed.

## Exact control

The fixture has modulus $221=13\cdot17$, first term 1, step 13,
degree 4 and 13 terms. It uses both doubling levels, a real extra
left shift, and a one-term tail. The three full block residues are
$92,66,1$, the tail is $157$, and the total is $131$ modulo 221.
The kernel accepts the inverse witnesses and the three exact
packed buffers. Incrementing just one coefficient in the last
right-shift buffer preserves its length and all inverse witnesses,
but the checker rejects the buffer and the resulting tile differs.

## Pins and replay

The sources from the three earlier bundles are copied byte-for-byte.

| Earlier source bundle | SHA-256 |
|---|---|
| `D13-composite-interpolation.zip` | `7645c5f92c4d39901e1103882b45e591c9313ce2b70b0c50c2e0b8374a1c3f59` |
| `D13-packed-convolution.zip` | `c7e3c4917d69335dc17f2bf07963e6825d3e9687668ee0d6733730699a36a689` |
| `D13-progression-retiling.zip` | `c47b51e84011701507b59e12ab5b0b4ac22d71bfc1f1d51ad972931edc72b344` |

The reference implementations are `fast_progression.cpp`
(SHA-256 `f882f65610fe05f9fffa3a17b6dcb2bb88fbf1bbe6b1532baf635d117c5a2608`)
and `progression_seams.cpp`
(SHA-256 `05195b57cbae3cf4d2556b9f56bae6c7cb83876806b9dac87335cd046f5b275f`).
[Progression source in #2957](https://github.com/Samsen879/a303656/pull/2957/files)
and [closure source references in #2968](https://github.com/Samsen879/a303656/pull/2968/files).

With Lean 4.28.0 on PATH, run `bash replay.sh`. With elan:

```sh
elan toolchain install "$(cat lean-toolchain)"
bash replay.sh
```

The toolchain marker is in `SHA256SUMS`. Replay checks the manifest,
builds from empty compiled-source state, and audits the theorem
declarations against the standard axiom allowlist.
