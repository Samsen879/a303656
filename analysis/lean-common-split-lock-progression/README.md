# One progression for the three split labels

Lean 4.28.0 Std, using the checked split-label classification and reflected-prime freshness modules. The new source consists of three flat Lean files.

`NestedSplit3557.three_locks` takes any index progression e+k·ℕ with k>0, a finite forbidden list, and any pointwise predicate already true on the progression. It returns i and h>0 and three fixed prime and odd-depth pairs for 34, 52 and 754. Every index e+k(i+h r) obeys the inherited predicate and all three exact valuations, with positive residuals. The primes are pairwise distinct and avoid the original list. The proof first passes to a tail above 754, then passes the accumulated conjunction to each of the three refinements. It uses the original square roots 30, 120 and 2850.

`NestedSplit3557.all_split_labels_on_returns` preserves the entire original matrix return modulo m. The hypotheses say that both columns return at e and k. Both columns return at the refined origin e+k i, at the refined step k h, and at every point. It further covers every original label (A,B) with s=3^A+5^B>32 and 15(s−4)(s−32) an integer square. The imported classification identifies precisely (2,2), (3,2) and (6,2). The same selected witness for each label works at every point. The original equations, ordinary coprimality and positive full ordered-state returns come from the imported checked reflection theorem. There is no external arithmetic-premise argument to the three-lock theorem.

`PellBinary3557` proves that the logarithmic modular evaluator computes the full Pell action. The two coefficients represent a I+b U with U²=15 I. `NativeSplit3557` uses this readout on the actual #3557 origin E=347536890 and stride D=89256597474000. Both matrices are the identity modulo 30. All six rows have the stated initial residue p·w modulo p², and T^D is the identity modulo each p².

| Shift | p | w | Exact depth |
| ---: | ---: | ---: | ---: |
| 2 | 47 | 13 | 1 |
| 6 | 59 | 22 | 1 |
| 10 | 251 | 191 | 1 |
| 34 | 67 | 54 | 1 |
| 52 | 11 | 10 | 1 |
| 754 | 47 | 44 | 1 |

The concrete `actual_fresh_extension` retains the three base locks and refines the same return progression to use three new pairwise distinct primes outside {47,59,251}. The adverse stride D+1 is rejected at the first coordinate of the first column modulo 30.

The universal refinement concerns the three strict split labels. The 2, 6 and 10 locks are proved on the archived control progression and retained wherever supplied as an invariant. Their existence on an arbitrary full-return progression is unproved here. The outputs are exact prime-valuation witnesses. The arbitrary-prime conversion to nonrepresentation by two squares and exclusion for the entire original growing shift menu are outside this bundle.

## Cold replay

Place the two pinned dependency ZIPs beside the extracted directory and run `bash replay.sh` from the extracted directory, or pass the two dependency ZIP paths to the script in classification, freshness order. Use official Lean 4.28.0 on PATH or set LEAN_BIN. The script checks both archives and their source manifests, builds the needed files afresh, and checks the declaration-level axiom log. The audited axioms are `propext`, `Classical.choice`, and `Quot.sound`.


For a Git checkout, use the two directories below from the pinned PR heads (not from main); the script also accepts those directories in the same order and verifies their source manifests before compiling.

1. [Classification source](https://github.com/Samsen879/a303656/tree/f11183a12389ff8662b000f7310f55f533f279a4/analysis/lean-complete-split-label-classification)
2. [Reflected freshness source](https://github.com/Samsen879/a303656/tree/fe85cc7da047d5754922c836209a894b5d95aa86/analysis/lean-inert-prime-reflection-freshness)

Run `bash replay.sh /path/to/lean-complete-split-label-classification /path/to/lean-inert-prime-reflection-freshness`.
