# Exact D=13 third-row 53 filter

Run python3 -B verify_third53.py after extraction. The standard-library
replay checks the four pinned original inputs, replays the two prior Q-only
and two P/Q controls, verifies the local impossibility table for the two fixed
plus axes, and checks the exact third row and the inert negatives for both
ordinary-height terminals. The older verifier verify_reflected.py independently
replays the three original reflected P/Q positives.

The optional NumPy search_third53.py exhausts the exact 32 blocks of scope.tsv.
The plus divisor is the prior reflected one with v3(d)=22610. Every minus
factor outside the first 48 capacity coordinates retains its reflected
allocation. The first 44 coordinates use the authenticated capacities and
the next four factors 54163, 61561, 68477 and 78031 vary freely. The anchors
are v2(a)=1, vP(a)=vQ(a)=1, both choices at 73. The search adds one parity
coordinate to the P/Q reflection quotient, solves the unique common phase
modulo 50388, and checks the exact row-53 read directly modulo 53^2 before
reconstructing the full integer. It checks all gates on the two terminals.

Totals across the scope are 214500 signed base classes, 669 in the common
phase windows, 619 passing the literal row-53 square test within those
windows, two at ordinary height and exact on all three rows, and zero
passing all 42 inert tests. Both terminals have U=4 modulo 11 and fail
cells (1,11) and (5,11). No additional small row or allocation family is
covered by this all-inert exclusion.
