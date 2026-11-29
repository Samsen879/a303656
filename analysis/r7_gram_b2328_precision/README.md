# Fixed-anchor Gram precision boundary at B2328

For the original fixed-anchor four-row D16/e8 system, with parameters
and prescribed root ball as defined in the proof, there is a true Gram
solution modulo 11^9 but none modulo 11^10 anywhere in that whole root
ball. Higher root and coordinate digits are not truncated away.

Run, in order, with Node.js and no third-party packages:

    node R7_P3_short_replay.js
    node R7_P3_initial_gate.js
    node R7_P3_2328_full_replay.js --full-phase
    node independent_2328_gram10.js

The short replay checks existence and one smaller fixed-coordinate ball
negative control. It is not a full-ball proof. Full phase mode recomputes
2662 possible lower coordinate classes: 2640 fail the nine-level
conditions; the 22 remaining checked classes all fail at degree 10 in
the modulus, with all seven lower directions and 64 higher corrections
retained. The independent program rechecks those 22 complete terminal
cases; see the proof for how the coverage and terminal checks compose.

This is not a classification of every S1 root ball or a solution of the
determinant-only, exact local, real, or integer global problem.
