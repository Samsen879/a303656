# Close the fixed-anchor quadratic ramification branch

For the fixed four-label anchored determinant model, matrix degree at most 16 and root degree at most 8, all sixteen signed even reduction seeds arising from a normalization with denominator 2 fail to lift. Twelve fail modulo \(\pi^3\) and four fail modulo \(\pi^5\), with \(\pi^2=11\) and the parity inherited from rational 11-adic coefficients. This is a local determinant exclusion, not closure of the unramified branch or of A303656. The positive norm controls and determinant controls are different assertions.

The [proof](degree_geometry/quadratic_ramification_closure.md) uses the anchored change \(z=t^2+\pi\lambda t\), which preserves constants and shows why a surviving derivative-only odd digit would induce an ordinary quartic lift. The remaining IV obstruction is an explicit Bézout identity over \(\mathbb F_{11}\). Both root signs and both unit-square classes are retained.

From this folder, run these commands normally (do not disable assertions):

    python R6_P3_short_replay.py
    python seed_lifting/census_e4_independent.py
    python degree_geometry/quadratic_descent.py
    python degree_geometry/iv_descent.py
    python independent_research/direct_gate.py
    python independent_research/direct_pi5.py

The short controls, residue census, symbolic reduction, and direct seven-component exhaustive check all passed a fresh root replay. The direct routine checks 14,641 final-digit candidates per IV branch, and all four branches have no lift. The reusable finite-field factor kernel is copied from the earlier public work in [#150](https://github.com/Samsen879/a303656/pull/150); the quartic census does not assume the earlier full root-degree-six classification. The current PR does not assert the full unramified residue lift census.
