# Lean check of a true original D=13 five-row anchor

Lean 4.28.0 reconstructed the published original-orientation \(D=13\) anchor with \(U\bmod 2^{32}=3368738971\) from its cyclotomic products. It checked the exact divisions, both coordinate numerators, all four Gaussian norm identities, and the two representations of \(25+U^2\) with exponent pairs \((184756,2)\) and \((45220,2)\). The pinned Python replay independently recovered the same anchor. [Published #2242 fixture](https://github.com/Samsen879/a303656/blob/4d94dadc3a0798f26c9d5550df808a4575796eb0/analysis/analysis/o6-d13-five-row-trace-neighborhoods/trace13.py)

Lean verified both physical heads, \(U\bmod13^4=19040\), the ordinary height band, and the reported height quotient \(17502\). It checked all 49 marked valuations and all 42 inert-panel nondivisibilities. Exactly the rows at \(73,1181,29,5501,53\) pass. `lift_at_anchor` specializes the all-depth trace theorem to this literal anchor.

The negative control transfers \(647\) from \(b\) back to \(a\). This preserves \(ab\), but the original coordinate numerators become \(14\) and \(8\bmod26\). The fresh pinned replay rejected the mutated gate. The numerical height, allocation, and mutation theorems report no axiom dependencies. The representation and trace theorems report `propext`, `Classical.choice`, and `Quot.sound`. This certifies one fixed five-row integer. The sixth-row problem remains open. No GitHub writes were made.


Copy these two files beside the exact source sets in #2254, #2260, #2265 and `D13.lean` from #2271. Run `sh replay-anchor.sh` with Lean 4.28.0. The staged pinned Lean runner verified the formal source; root independently replayed the actual anchor and checked its portable delta. This is a single five-row integer, not a sixth row or a conjecture proof.
