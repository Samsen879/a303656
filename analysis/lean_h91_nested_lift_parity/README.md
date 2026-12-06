# Finite nested-lift parity completeness

This flat Lean 4.28.0 Std development keeps the earlier affine-lift modules and 823 seed byte-identical to [#3096 at 8ae1e5e9cf1c18e285623885e9e871773fdf200c](https://github.com/Samsen879/a303656/tree/8ae1e5e9cf1c18e285623885e9e871773fdf200c/analysis/lean_h91_signed_affine_lift).

## Geometry and valuation contract

A branch consists of one root class, its starting depth, and finitely many successive children. `Nested` checks positive periods, divisibility of each child period by its parent period, and agreement of the two residues modulo the parent period. Lean proves child inclusion, terminal inclusion, and monotonicity of the periods through the entire branch.

The explicit `Calibrated` premise is local to each parent. Every address in a parent has valuation at least its depth, and membership in its child is equivalent to valuation at least the next depth. Thus the parent minus its child has exactly the parent depth. A physical address remaining in the terminal class is unresolved and has the last certified depth as a lower bound.

When any checked period exceeds the diameter `U-L` of the signed inclusive window `[L,U]`, the terminal period still exceeds it. Distinct congruent physical points differ by at least that period, so the branch contributes at most one unresolved address. Equivalently, the period can equal the inclusive width `U-L+1`. The endpoint control places both endpoints in the same class when the period only equals the diameter.

## Count certificate

Use a duplicate-free list of physical addresses for cardinalities. Let `O` be the optimistic candidates, `K` the known-odd union within `O`, `U` the unresolved union within `O`, and `P` the literal passes. The source contract says that each actual odd valuation remaining in `O` belongs to a calibrated branch of its prime. A sound prefilter may reduce an original finite domain to `O`.

Lean proves the exact sandwich

```
|O| - |K| - |U \ K| <= |P| <= |O| - |K|
```

The upper bound excludes every known odd point. Any other failure in `O` must be unresolved. The unresolved union counts each physical address once and is bounded by the sum of branch contributions. When every root branch has crossed the diameter, the branch count bounds the total unresolved union and may be used in the lower bound. An empty effective unresolved union makes the subtraction exact. These are finite statements about counts and require no enumeration of a large window.

In the synthetic fixture four terminal branches contribute two distinct unresolved addresses. One is already known odd. The effective unresolved set has one address, and two admissible completions attain the lower count 2 and upper count 3.

## Pinned 823 control

The [original #3089 padded-window control](https://github.com/Samsen879/a303656/blob/3d7853489a2eca4ddbd705894323ea560426ac4f/analysis/h91_literal_boundary_parity_shifts/replay.py) at `-338825050` uses parent `9999385 mod 69764887` and child `777413142 mod 57416502001`. Lean checks the nested relation, the odd depth-three shell at the recorded address, and that the child misses every index in `[-342904757,343015868]` by the exact quotient bounds 0 and -1. This branch contributes no unresolved index in that interval.

The affine theorem supplies the child threshold once the raw Pell orbit correspondence is provided. The valuation-to-divisibility equivalences at depths three and four remain explicit source premises. The native control covers one branch. Panel completeness and the actual whole-window count remain external.

## Cold replay

Apply the flat patch in an empty directory. Use the included Elan marker or set `LEAN` to a Lean 4.28.0 release binary.

```sh
bash replay.sh
```

This checks source hashes, compiles from a fresh directory, and audits 27 new declarations and the 32 inherited declarations. Closed controls use kernel reduction.
