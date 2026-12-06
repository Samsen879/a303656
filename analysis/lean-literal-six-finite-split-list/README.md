# Literal six-shift exclusions and finite split lists

Two Lean 4.28.0 Std source files. The existing arbitrary-modulus theorem is imported unchanged from #3622. The package replays the pinned dependencies and checks the new declarations from source.

## Archived six shifts

For every j = 347536890 + 89256597474000·r, r ≥ 0, the full Pell matrix returns modulo 30. `LiteralSix3557.archived_six` proves that each residual N(j)−s, with N(j)=70uⱼ²+4, is strictly positive and has no representation by two integer squares for the following literal shifts.

| s | Original exponent label (c,d) in 3^c+5^d |
| ---: | :--- |
| 2 | (0,0) |
| 6 | (0,1) |
| 10 | (2,0) |
| 34 | (2,2) |
| 52 | (3,2) |
| 754 | (6,2) |

`archived_nested_six` proves the same six exclusions on the single nested progression supplied by the general split theorem. It converts the preserved 2, 6 and 10 locks into literal exclusions and retains the earlier locks and both matrix columns. `archived_no_representation` gives the original integer equation with arbitrary signed square coordinates at the displayed labels.

The proof for arbitrary positive-stride full-return progressions remains the inherited #3622 result for the strict split labels. The literal six-shift result is specific to the archived modulo-30 progression. The full representation conjecture ranges over the original growing menu.

## Finite families of certified split shifts

`FiniteSplit3557.finite_lift` accepts a finite ordered list of shifts s>32 supplied with exact roots R of R²=15(s−4)(s−32), any positive-stride Pell index progression, a forbidden-prime list, and any pointwise property already established on that progression. It gives one nested positive-stride progression, a fixed prime and exact odd depth for each input occurrence, and preserves the incoming property at every retained point. Erasing the marks from the returned list recovers the exact input list. The assigned primes are pairwise distinct and all avoid the forbidden list. Repeated shifts can appear in the input.

`original_three_lift` instantiates the list theorem at (2,2), (3,2), (6,2). It derives the three integer-square exclusions on the same progression, with all three distinct marks in the output and the incoming property retained.

## Cold replay

Run `bash replay.sh` from the extracted directory with official Lean 4.28.0 on PATH or with LEAN_BIN set. It expects the four input ZIPs in the parent directory. You can also pass paths in the order norm, nested, classification, freshness. The replay verifies all hashes, builds in a temporary directory, and compares the declaration-level axiom log. The only audited axioms are `propext`, `Classical.choice` and `Quot.sound`.


Public pinned directories accepted in the same order:
1. [Norm obstruction](https://github.com/Samsen879/a303656/tree/c8d3c85d4701985c003dc958411d345ad4f88966/analysis/lean-odd-inert-norm-exclusion)
2. [Common split locks](https://github.com/Samsen879/a303656/tree/0068f858c69aa084b13c7b4e2dc87563ed259612/analysis/lean-common-split-lock-progression)
3. [Classification](https://github.com/Samsen879/a303656/tree/f11183a12389ff8662b000f7310f55f533f279a4/analysis/lean-complete-split-label-classification)
4. [Reflected freshness](https://github.com/Samsen879/a303656/tree/fe85cc7da047d5754922c836209a894b5d95aa86/analysis/lean-inert-prime-reflection-freshness)
