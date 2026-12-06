# Exact lcm composition of Pell return orders

`PellOrderLcm.lean` uses Lean 4.28.0 Std and the bundled, unchanged
matrix and native-order proofs. Full identity modulo lcm(M,N) is the
intersection of the two full entrywise congruences. If the least
positive orders are k and l, the least positive order at the lcm
modulus is lcm(k,l). The proof also gives the exact divisor test for
every return index and extends to finite lists.

For every m ≥ 2, the constructor realizes the target even order 2m
with any supplied finite list of positive local moduli. It takes
the lcm with y_m, preserving divisibility by each local modulus.
It preserves the target order exactly when each local modulus
accepts 2m as a return. The native divisors specialization lets each
local modulus be y_d with d ≥ 2 and d dividing m. A negative
control excludes retaining order 6 while including a local modulus
of order 4.

## Pinned #3676 case

At M = lcm(y_3,y_47,y_89,y_709) the exact order is 17,794,482.
Lean checks the literal CRT index J = 21303273738657963871406136 and
period L = 58648119272133496437784914. It checks the given prime
p = 4446926947 with a bounded kernel trial certificate and uses
binary modular matrix arithmetic for the residues. For every
nonnegative r, J+Lr is a positive full-return index with exact
depth one at shift 6 modulo p² and shift 10 modulo 1187². The
digits are 1194898582·p and 20·1187, respectively. Both positive
residuals are excluded as sums of two integer squares.

The original phase and reflected phase are checked roots of
the shift-6 residual, with residues 39 and 13 modulo 53. The
published index and required joint 211/1187 address agree modulo 27 and 11.
`NativePhase3676` also proves the stronger obstruction for every
j ≡ 3 modulo 53. It derives the scalar quadratic from the
integer Pell recurrence, factors it at the pinned prime, and
checks the two character values against the forced value by
proved binary modular exponentiation. On the native modulus
the return condition and the original shift-2 phase table
force j ≡ 56 modulo 106, hence j ≡ 3 modulo 53. The phase
theorem concerns the specific finite prime. The source
infinite-prime construction remains external.

## Cold replay

Run `bash replay.sh --core` for the standalone theorem. Run
`bash replay.sh UNIFORM NESTED CLASSIFICATION MENU SPARSE NORM FRESHNESS CLOCK FAMILY NATIVE` for the native case as well.
Each input is the immutable public source directory (see SOURCE_PINS.txt) or its authentic ZIP. `LEAN_BIN` can name the official Lean binary directly. The
script checks hashes, builds in a fresh directory and compares the
audited declarations with the included output logs.
