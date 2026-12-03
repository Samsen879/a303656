# Boundary keys for observable prefixes

The standalone `BoundaryKey.lean` defines observable paths through
arbitrary finite layers. A source key is sufficient if any two states
in its fiber can reach exactly the same set of next keys. Those next
keys then have to satisfy the same condition at the following layer.
The proof allows two representatives to realize a next key through
different concrete targets.

`frontier_trace_iff` and `prefix_iff` prove both directions of exact
reachability with only the keys retained. They preserve empty prefixes
and the least empty prefix. A finite pool containing one representative
per queried key suffices for evaluating any quotient step.

`signature` computes the Boolean incidence vector of observable next
keys. Equality of signatures is the coarsest equivalence that preserves
all subset queries on the offered target keys. It is also the coarsest
equivalence preserving all observable prefix languages if subsequent
gates satisfy their read conditions. The one-step prefix already
distinguishes every different signature. A fixed Boolean terminal
question can admit a coarser key.

## Native signed CRT window

The original j=1 key (148417,17), state 77, comes from the
[#3318 manifest at 010c2775406278920d79e4fc65dbf2b66d6d02e3](https://github.com/Samsen879/a303656/blob/010c2775406278920d79e4fc65dbf2b66d6d02e3/analysis/d13-j1-148417-17-local-order/SHA256SUMS.txt).
The receipt SHA-256 is
`3e578500adf1ed05058a966209908e0395e9f0bf59f37c69f3751051c930b8a5`.
The separately pinned F34 input supplies the original receiver, factors
and signed L window. The [#3016 handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)
supplies the original positive scale and physical e endpoints.
`export_148417.py` verifies the bytes and reconstructs the original
CRT slice and its three controls.

The closed u window has first 922457103054520213585361, last
942295795319282153068145, stride 3627936 and 5468313736725770 projected
addresses. It is precisely the original state-77 signed chart
intersected with u = 723 modulo 8398. Lean preserves the phase 17,
height and literal complementary quotient e*k=N with e=E*u.

| Projected u | k mod 142766 | Trace mod 8398 | Trace mod 142766 | Lower square mod 289 |
|---:|---:|---:|---:|---:|
| 922457103054520213585361 | 106641 | 3346 | 112520 | 85 |
| 922457103054520228097105 | 106641 | 3346 | 129316 | 0 |
| 922457103054520289772017 | 106641 | 3346 | 129316 | 0 |

The first two addresses have identical full coarse projected input,
so both squared-root tables and the coupled coarse checks agree. At
the fine precision the first has no lower square because 85 has
valuation one at 17. The second has the canonical coupled signed
pair (5474,7944). Lean checks the same inverse quotient digits and both
doubled norms at that fine pair. If a coarse-key compressor keeps the
first representative, it falsely prunes this local continuation.
The fine trace residue safely merges the second and third addresses
for the displayed gate, and for every projected receiver input whose
padded modulus divides 142766. It is a sufficient coordinate, with
the exact successor signature giving the minimal quotient for the
specified observations.

Lean also excludes original signed roots under e*k=N throughout the
first address's fine u class. All three displayed addresses have
nonzero N mod e, so their checked quotient digits are modular
projections. No stock membership, native witness, or full key
assertion follows from the controls.

## Cold replay

Use Lean 4.28.0 Std, Python 3, unzip and sha256sum.

```sh
sh replay.sh Q6cSignedDigitCRT-Std.zip Q6cJointReceiverCut-Std.zip \
  Q6cReceiverReconstruction-Std.zip Q6cNativeF34-Std.zip
```

The script verifies the input archives, regenerates the chart byte
for byte, compiles from a fresh directory and audits 33 declarations.
The allowed axioms are `propext`, `Classical.choice`, `Quot.sound`.
