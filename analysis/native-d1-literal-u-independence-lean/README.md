# Lean proof for the literal seven-remainder multiplicative independence

**Lean 4.28.0 now checks the literal \(U\) construction and discharges both remaining hypotheses.** `SevenRows.Native.literal_independent` proves that every signed multiplicative relation among the seven fixed remainders \(25+U^2-3^{E_j}-5^2\) has all exponents zero. The theorem takes no residue, positivity, primality, or valuation assumptions.

Lean reconstructs \(U\) from the original integer constants using exact arithmetic. It checks that the 80-entry cyclotomic table contains every proper divisor exactly once for each row, verifies the exact product identities, and proves uniqueness for the recursive quotient formula. It also checks every final division, all seven \(U\bmod p^2\) residues, positivity of all seven remainders, and the height bound. Python independently replayed the construction and agreed on the residues.

A fresh extraction passed with `Std` alone. Lean rejected removing \(46512=139536/3\) from the table. It also proved that increasing the literal denominator of \(d\) by one leaves remainder `282561595884458528464018640850905069`. The residue, exact-division, and height checks have no axiom dependencies. The final theorem reports `propext`, `Classical.choice`, and `Quot.sound`. This closes the fixed certificate’s literal-input boundary. No GitHub writes were made.


Run `sh replay-literal.sh` with Lean 4.28.0 on PATH. The Sol runner performed the Lean run; the root verified the exact new artifact and reran the portable Python crystal-control arithmetic. This is an end-to-end check for the specified multiplicative-independence theorem at the fixed literal integer, not a Lean check of every geometric/inert condition or a proof of the pointwise conjecture. Follow-up to #2208, #2239, #2243, and #2247.
