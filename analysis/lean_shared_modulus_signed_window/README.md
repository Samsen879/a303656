# Signed-window CRT with a shared modulus

This is a flat Lean 4.28.0 Std replay. It includes byte-identical `SparseWheel.lean` and `PeriodicWheel.lean` from [#3051 at c50f7a8155c599ee3d97266766c17c80dbca0301](https://github.com/Samsen879/a303656/tree/c50f7a8155c599ee3d97266766c17c80dbca0301/analysis/lean_periodic_sparse_crt_wheel). The former comes from [#3045](https://github.com/Samsen879/a303656/pull/3045).

For positive moduli `M,N`, let `g=gcd(M,N)`, `m=M/g`, and `q=N/g`. A signed address has the unique chart `x=r+g*z` with `0 ≤ r < g`, `r=x mod g, and `z=(x-r)/g`. The residue of this address modulo `g*d` is exactly `r+g*(z mod d)`. Thus only canonical input residues with the same remainder modulo `g` can match. The quotient table of a bucket stores `a/g` for each canonical input `a` with `a mod g = r`.

The inclusive signed window `[lo,hi]` is equivalent to `ceil((lo-r)/g) ≤ z ≤ floor((hi-r)/g)`. Lean proves exact output membership and no duplicates across buckets, with duplicate-free input tables for the latter. It also proves the quotients are positive and coprime, and takes the explicit inverse witness `m*inv mod q = 1` when `q>1`. For `q=1<m` the code swaps the moduli and uses inverse 1. When both are one the code emits the signed quotient window if both tables contain zero. Reversed endpoints emit an empty list.

Lean proves the total size is the sum of the sizes of the buckets. The #3045/#3051 branch uses the translated period from the lower endpoint. Its exact size is the number of full periods times the one-period size, plus the number of one-period offsets strictly below the tail width. This also applies to the swapped branch when the remaining modulus exceeds one. The slice specification in Lean is list-based. Equivalence to a separate binary-search implementation and its performance remain outside this proof.

## Frozen H91 controls

The arithmetic data comes from [#1434 at 66300dd3286810e938bd60a940e7662cab56aa15](https://github.com/Samsen879/a303656/tree/66300dd3286810e938bd60a940e7662cab56aa15/analysis/h91-frozen65000-exact-sparse-density). The optional extractor pins the original two source files and executes only four selected orbit rows and the two small lift computations. The signed endpoints are the supplied test window, independent of the upstream verifier.

- The root periods `12899` and `25799` give the exact 16 signed addresses in `[-332904757,333015868]`. Lean checks the full point list up to permutation. There are two full periods of eight addresses and zero matches in the final clipped slice of length `358024`.
- For the lifted 25799 row modulo `332781301`, the shared bucket keys are `[8970,7923,14480,2413]`. The companion row allows `[17502,25190]`. The clipped join is empty on every signed window.
- For the 839/45307 pair, `[23081,47402]` modulo `351541` reduce to `[428,418]` modulo `839`, disjoint from `[408,438]`. The join is empty on every signed window.
- Synthetic checks cover two nonempty shared buckets, the excluded endpoints `-8` and `16` for `[-7,15]`, and both modulus-one cases.

The H91 orbit and lift source extraction is external to Lean. The replay proves finite arithmetic on the pinned inputs. It does not invoke the full panel evaluator or native stock tests.

## Cold replay

```sh
bash replay.sh
```

Use the included Elan marker or set `LEAN` to the Lean 4.28.0 binary. This verifies hashes, compiles from flat source in a fresh directory, and audits 30 named declarations. Closed arithmetic tests use kernel reduction. The native sorted table is validated by a sorted-permutation witness for the #3045 slice, using the same mechanism as #3051.

Optional byte-exact provenance replay from the pinned #1434 directory containing `verify.py` and `base_plane_verify.py`

```sh
set -o pipefail
python3 -IB extract_h91.py SOURCE_1434_DIR | cmp H91SharedData.lean -
```
