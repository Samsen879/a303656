# Exact order at the native Pell modulus

Lean 4.28.0 Std. `NativePellOrder.lean` proves that for the original
matrix T = [[4,3],[5,4]] and every natural m ≥ 2, the full matrix returns
modulo y_m occur exactly at multiples of 2m. In particular its least
positive order is 2m.

The file defines the coefficients of (4 + sqrt(15))^m by the original
two-coordinate integer recurrence. Lean proves the full matrix shape,
the norm-one identity, strict growth of y, and 3y_m < x_m−1 < 4y_m for
m ≥ 2. The norm-one identity supplies an integral witness for the return
at 2m. A smaller positive exponent below m would force y_m to divide
y_v from the two off-diagonal entries. At m, the strict diagonal bounds
exclude divisibility. The reusable `half_period_exact` theorem handles
indices beyond the first half by reducing the known return modulo a
hypothetical intermediate return. The m=1 control has y_1=1, the
diagonal lower bound is an equality, and the return at index 1 holds.

`NativeOrderRepair3665.lean` connects this proof to the existing
two-column evaluator. It proves the least order 23782 of the literal
modulus y_11891 and the isolated repair on the original labels. The
exact source index j = 529409247004 is a full return with the original
depth-one witnesses at 211, 23, and 107. At this index the three residual
digits are 92·211 modulo 211², 6·23 modulo 23², and 13·107 modulo 107².
All three signed residuals are positive and excluded as sums of two
integer squares. The result concerns the native order formula and this
fixed finite repair.

## Replay

Run `bash replay.sh --core` for the standalone theorem with the already
checked matrix source bundled in `prior/`. Run `bash replay.sh UNIFORM NESTED CLASSIFICATION MENU SPARSE NORM FRESHNESS CLOCK FAMILY ORDERBOX REPAIR`
for both the theorem and the original repair. Each input is the exact public source directory (see SOURCE_PINS.txt) or the authentic original ZIP. Set
`LEAN_BIN` to a direct official binary when appropriate. Both modes
check the source hashes, compile in a clean temporary directory,
and compare the declaration-level axiom logs. The audit permits
`propext`, `Classical.choice`, and `Quot.sound`.
