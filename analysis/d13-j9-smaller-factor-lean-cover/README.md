# D13 j=9 smaller-factor progression exclusion

This source-only Lean 4.28.0 Std bundle proves the factor-to-receipt
implication for the original `j=9, (s,sign)=(1,17)` window in
[#2957](https://github.com/Samsen879/a303656/pull/2957).

## Theorems

- `SmallerFactor.ExactWindow.address_iff` characterizes exactly which
  values in an inclusive window occur in a progression. A checked first
  term and the adjacent endpoints give precisely the zero-based range
  `[0,count)`. `SmallerFactor.smaller_address` uses `x ≤ y`,
  `x*y ≤ cutoff`, and `cutoff < (upper+1)^2` to put the smaller
  factor in this window.
- `SmallerFactor.no_factor_of_reportUnit` uses the checked, disjoint
  half-open clip chain to find the clip containing that term. Receipt
  authenticity gives equality to the exact modular product for the
  clip. The term divides that clip residue and the stock modulus, so
  the grouped modular product cannot have gcd one.
- `D13J9.smaller_factor_branch` uses the exact pair
  `e = F·p·q`, with `p` in block 31 and `q` in block 30 or 33.
  Coprimality makes the smaller factor unique. Lean transfers the
  original physical cut to `u=pq`, derives the outer strides from
  the half-period and exact orders, then combines the signed mod-9,
  mod-32 and order-implied mod-323 conditions to get the pivot class.
  `D13J9.exclude_original` uses `reportAll` for authenticated
  complete products on all three branches.

| Smaller block | Residue | Step | First | Last | Count |
|---|---:|---:|---:|---:|---:|
| 30 | 1 | 5472 | 296728551649 | 373968869095009 | 68288037381 |
| 31 | 56849 | 93024 | 296728570193 | 373968869086193 | 4016943376 |
| 33 | 1 | 16416 | 296728557121 | 373968869089537 | 22762679127 |

## Exact boundary

The native source must supply `CandidatePair` for each original
candidate. This includes the exact two-prime allocation, prime floor,
signed phase from the original equations, membership in the authenticated
stocks, primewise orders and the outer Euler half-period
`3^((q-1)/2) % q = 1`. Block coprimality is a separate premise.
Lean derives the block-31 Fermat period from primality and the floor.

The Boolean reporter checks index coverage, a positive nontrivial
modulus and the gcd of the fold of claimed clip residues. The separate
`Authentic` proposition binds every residue to the exact progression
product for its labeled block and interval. Authenticity of published
artifacts and the interpolation implementation that supplies the
residues are external. The bundle evaluates only small toy products and
native endpoint arithmetic. Whole-window j=9 exclusion remains conditional.

The synthetic all-unit fixture covers both allocations using two
adjacent clips per branch. Its changed block-31 stock admits the exact
pair (5, 13). Skipping the initial term 5 leaves an authentic unit
product with a gap. Restoring it completes the cover and gives gcd 5.
The native 16,777,233-term block-31 prefix is rejected as a full branch
independently of the claimed residue.

## Source pins

Public source head `71b9bf73d04458f783ba9549efe8ff7236ca5084`.
The published file digests match the archived source. Only the metadata
needed for the proof is transcribed in `D13J9.lean`.

| Source | SHA-256 |
|---|---|
| `D13_j9_factor_min_source.zip` | `4556a8084ab91981bd24a9f22b99af66a77ce5fe2b1795999059982172f53fb0` |
| `README.md` in that archive | `58cfc1845b3f9b487483ebe8755fd97340e1ab4a4215d28bfed5c18e025fb4ce` |
| `expected.json` | `2eaf96622276432c4daf7059e678f885f2be17af9d99be0fbcacbb6c1cbb1ba5` |
| `factor_min.py` | `1107c9ab2e6ecf0367e385df9640fc6ec4483c9272f2d92e1e41fdd6365bf12c` |
| `native_window.py` | `a9f119ed5441603d602bd3068de4d7ba80a4a6eb3dcaf1c3a9692ec76e144dce` |
| `fast_progression.cpp` | `f882f65610fe05f9fffa3a17b6dcb2bb88fbf1bbe6b1532baf635d117c5a2608` |
| Phase projection archive | `008c0c01e07e9a940d2c252018624489d565711eee608882e6ccb44cfc199741` |
| Phase projection JSON member | `82e0ef40d83058c0ca1f12aef98e6fb51f0e816da1769b31df046e119fe7d034` |
| Original stock seal, as cited by #2957 | `1e0fd451fb8047fe786066815058b35bd0460b83ab2aaad3f049df2d31b4cc1d` |

`IntervalChain.lean`, `ModularFold.lean`, `PrimeSupport.lean`,
`OrderBridge.lean`, and `Fermat.lean` are unchanged dependencies from
the earlier D13 Lean tools. The full bundle is pinned by `SHA256SUMS`.

## Replay

Run from the unpacked directory with Lean 4.28.0 on PATH, or supply the
known binary directly.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean bash replay.sh
```

The script checks source digests, compiles in a fresh temporary directory,
and audits 25 declarations. Its allowlist is `propext`,
`Classical.choice`, and `Quot.sound`. Closed arithmetic fixtures use
kernel reduction through `decide`.
