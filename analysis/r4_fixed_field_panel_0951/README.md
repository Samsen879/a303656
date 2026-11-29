# Full exact phase panels through 0.951 log N using fixed fields

For the constructed pairs in the fixed phase 3^(5+18u)+5^(200+9v), every observed exact inert valuation matches across the entire ordinary domain and both have genuine norms. At the explicit cutoff 0.951 log N their first ranks are 1 and eventually at least 1+(log N/loglog N)*sqrt(logloglog N)/120000. The finite field is chosen before height grows. The proof also gives the full strict sufficient range in [the main note](FINITE_HIERARCHY_GROWTH.md). This improves the explicit cutoff and coefficient of [#144](https://github.com/Samsen879/a303656/pull/144), not the prime-classification identity of [#143](https://github.com/Samsen879/a303656/pull/143).

Verification commands (standard Python, assertions enabled):

    python3 euler_moment_fixedpoint.py
    python3 screen_order_correction.py
    python3 screen_constant_rational.py
    python3 kummer_hierarchy_group.py

The exact arithmetic verifiers check the finite Euler bound, order correction and group counts (including a false-order negative control); they are not a numerical search for an asymptotic witness. A separate finite positive/negative control is [#137](https://github.com/Samsen879/a303656/pull/137). The uniform circle-box lemma and primary Weil source are provided in [#144](https://github.com/Samsen879/a303656/pull/144/files). No conclusion on the original N0, a prescribed n, or an effective start height.
