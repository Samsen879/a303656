# Odd inert valuations exclude two integer squares

Lean 4.28.0 Std. Three new Lean files connect the archived square-factor descent to the nested #3557 return progression. The descent module under `prior/` is byte-identical to the corresponding file in the checked #3534 proof (#3532 is an upstream input).

## Exact arithmetic theorem

`OddInertNorm.odd_depth_natAbs` takes an integer n≥0, an ordinary natural prime p with p%4=3, and an odd natural exponent e. Its exact-depth premise is p^e ∣ n.natAbs and p^(e+1) ∤ n.natAbs. It proves ¬∃ x y : Int, n=x*x+y*y. `depth_iff_natAbs` identifies this premise with ordinary signed divisibility by the same powers. The zero boundary proves that zero is represented by (0,0) and has no finite exact depth.

The new modular ingredient proves that −1 has no square root modulo any positive p congruent to 3 mod 4. A hypothetical root acts by multiplication on the nonzero residues. Its square sends x to p−x, so its fourth iterate is the identity and its second iterate fixes no residue. Deleting each orbit of four gives cardinality divisible by four, contradicting p−1≡2 mod 4. The prime hypothesis enters in the Bézout step, which converts a nonzero partner in a square sum to such a root. Thus p dividing a sum of squares forces p to divide both squares' coordinates. For odd e, the target factors as p·c·u² with p not dividing c; the checked natural descent excludes the representation.

## Pell application

`SplitNoTwoSquares3557.split_exclusions_on_returns` takes a positive stride and both-column return data at the original origin and stride. It returns a single positive-stride refinement that keeps the supplied invariant and the full matrix returns, and at every refined address the residuals for shifts 34, 52 and 754 are positive and admit no two integer squares. The imported strict split classification gives the same result for every original exponent label satisfying that split equation above 32.

`archived_split_exclusions` specializes this to the already checked modulus-30 return at origin 347536890 and stride 89256597474000. The earlier witnesses for 2, 6 and 10 stay on the same refined progression. The theorem concerns those split residuals and the same original indices. The universal claim for the original growing menu remains outside this result.

## Cold replay

Put the three pinned dependency ZIPs next to the extracted directory and run `bash replay.sh` there. The script also accepts their paths in nested, classification and freshness order. Use official Lean 4.28.0 on PATH, or set LEAN_BIN to its executable. Replay verifies the dependency and source hashes, builds everything from source in a fresh temporary directory, and compares the declaration-level axiom log. The audited declarations use at most `propext`, `Classical.choice` and `Quot.sound`.


For public Git source replay, the script also accepts these directories from their fixed draft heads:
1. [Nested split locks](https://github.com/Samsen879/a303656/tree/0068f858c69aa084b13c7b4e2dc87563ed259612/analysis/lean-common-split-lock-progression)
2. [Strict split-label classification](https://github.com/Samsen879/a303656/tree/f11183a12389ff8662b000f7310f55f533f279a4/analysis/lean-complete-split-label-classification)
3. [Reflected freshness](https://github.com/Samsen879/a303656/tree/fe85cc7da047d5754922c836209a894b5d95aa86/analysis/lean-inert-prime-reflection-freshness)

Run `bash replay.sh /path/to/nested /path/to/classification /path/to/freshness`. The vendored [square descent](https://github.com/Samsen879/a303656/blob/c0185726fa1a3a86807528d54c93e4b05550bd6e/analysis/lean-inert-square-descent-source-veto/InertSquareDescent.lean) already ships in this package.
