# A native modular H91 veto without expanding the frozen height

Use the two actual linked progressions tabulated in [#3218](https://github.com/Samsen879/a303656/pull/3218), including the exact starting points and moduli written in check.py. Both preserve the original Pell exponent E+S*(t0+T0*u), exact q=2017 valuation one and exact p=20278919 valuations two or four. This replay uses the explicit coordinate u=u0+T*j from those receipts.

At r=25799, 11 is nonsquare, so any nonzero value of the original integer norm X²−11Y² must have even r-adic valuation. The original norm equals 25W; the prime does not divide any extracted stock. A genuine odd valuation of W therefore rules out every height and every original signed allocation at that native parameter.

The exact Pell step closes modulo r after d=12899 steps. A complete small modular cycle yields four base roots on each original progression. At depth two the d-step is identity plus r times a nonzero coefficient, so binomial expansion shows W/r varies affinely with the lift digit. Each base root has a nonzero slope and exactly one child can reach depth two, verified to be exactly depth two at both sets of four children. The other r−1 children have odd valuation one. This excludes exactly 4*(r−1) parameter classes modulo d*r by this test, which is density 8/25799 *within each selected progression*; it is not a statement about all H91 or A303656 density. No full native integer root is supplied.

Replay python3 -I -B check.py; the exact cycle, lifts, original p/q phase preservation and depth-two controls all use small modular reads. The original height A is never expanded.
