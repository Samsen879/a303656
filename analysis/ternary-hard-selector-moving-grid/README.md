# A portable ternary hard-selector estimate, counterexample, and repair

The [common-grid lemma](ABSTRACT-TERNARY-SHIFT.md) counts the same incidence in both directions and gives a signed saving on a defined toy hard interval. Its [moving-grid extension](MOVING-TERNARY-GRIDS.md) supplies an explicit signed collapsing-chirp counterexample and a sufficient condition on the recentered inverse residue multiplicity. The two applications are synthetic independent transfer tests, not a native A303656 signed-sum or Boolean result.

Run both standard-library checkers in sequence, retaining the literal interval endpoints:

    python3 -IB check_abstract_ternary.py
    python3 -IB check_moving_ternary_grids.py

The exact endpoint, phase, and residue checks are finite controls. The analytic bounds come from the two proofs.
