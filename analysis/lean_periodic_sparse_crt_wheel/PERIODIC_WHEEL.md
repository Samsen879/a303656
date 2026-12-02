# Sparse CRT wheel joins over arbitrary finite integer windows

The delta imports the exact [#3045](https://github.com/Samsen879/a303656/pull/3045) wheel at head `bc9eedd6425738d4baf0e99c7b2a66c9cb43e8b8`. Its `SparseWheel.lean` has SHA-256 `8c20a1b21a4cc3f0113c7b7a5ee5b612d3474137a8786db37337707cffc5ee5c`. The one-period premises suffice as stated. The extension reuses those theorems and leaves their source intact.

Use any positive natural moduli `m,q` and inverse witness `m*inv % q = 1`. The two input lists contain canonical natural residues. `mem_periodicJoin_iff` proves exact membership for arbitrary signed integer endpoints, inclusive at both ends, using the nonnegative Euclidean residues of each output. `periodicJoin_nodup` also assumes duplicate-free input lists. Reversed endpoints give an empty window.

The natural offset width is `n=(hi+1-lo).toNat`. When `n≤m*q`, the code calls the old clipped prefix join. Otherwise it computes the canonical representatives once for `P=m*q`, lifts them by `k*P` for every `k<n/P`, and uses only the representatives below `n%P` in the final block. The quotient and residue modulo `P` recover the block and its offset, which prevents duplicates across the seams. Integer translation preserves the original residue condition. The output is grouped by period with the existing left-row and cyclic order within a period.

The fixture has `m=3`, `q=7`, and window `[-1,45]`. It checks two full periods, a wrapped row, and a tail of length five. Both seam coordinates 20 and 41 occur with duplicate-free output. The upper successor 46 satisfies the two residue tables and is excluded by height. A valid value 22 is absent from the unlifted period. A separate zero-remainder case checks that the tail emits nothing.

## Replay

Apply the delta in the directory containing the pinned `SparseWheel.lean` and `lean-toolchain`. One way to assemble those files from the exact public source is

```sh
url=https://raw.githubusercontent.com/Samsen879/a303656/bc9eedd6425738d4baf0e99c7b2a66c9cb43e8b8/analysis/lean_exact_sparse_crt_wheel
curl -fsSL "$url/SparseWheel.lean" -o SparseWheel.lean
curl -fsSL "$url/lean-toolchain" -o lean-toolchain
git apply --whitespace=error /path/to/D13-periodic-wheel-lean.patch
bash replay_periodic_wheel.sh
```

The prior local source patch `D13-sparse-wheel-lean.patch` also supplies the same two files. Set `LEAN` to the full path of the Lean Std 4.28.0 release binary if Elan is unavailable. Replay checks all source hashes, compiles in a fresh temporary directory, and audits declarations using the ordinary Lean axioms. The proof and controls use only Lean Std. Native gate generation and engine behavior are outside this increment.
