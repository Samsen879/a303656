# An original-order 27-point block for inverse moments

## Status

This is a new continuation refinement, separate from the main `s=76`
theorem.  The derivation, exact standard-library scalar check, and a
separately authored independent audit are complete.  The combined
actual-window gate at `s=75` still fails with these new moments, so
this note claims no additional integer starting point.  The result
is a bound on a CRT martingale inverse moment, not an
integer-exception fraction.

Replacing three consecutive ordinary move factors gives the rational
certificates `K10<7/5` and `K11<15/2`, where
`K_r=E[kappa^(-r)S_35801^(-r)]`.  The latter also uses the newly
recorded original-order coupon gate `K11<77/2` before replacement.
No phase, target, or exponent resampling is introduced.

## 1. The three fresh coordinates

The consecutive inert insertion moves are

    {379,4159}: fresh highest u mod27 digit;
    {1783}:     fresh highest v mod9 digit;
    {163,811}:  fresh highest u mod81 digit.

Their order pairs `(ord_p(9),ord_p(5^18))` are

    379:  (189,7),       4159: (2079,3),
    1783: (297,9),       163:  (81,3),    811: (405,45).

The authenticated #166 ordinary-move freshness proof implies that
immediately before these three moves, after fixing all other
exponent coordinates, these three digits are independently uniform.
Write them `x,y,v in F_3`, where `x` is the new lower u digit, `y`
the new higher u digit, and `v` the new v digit.  They form the
27-point common-exponent grid.  The current nine u values are
indexed by `x+3y mod9`.

The first two row labels depend injectively on `x` and not on `y,v`.
Their independent targets delete coupons among the three `x` values.
If `j` distinct values are deleted, the survivor set `A` has size
`k=3-j` and the conditional exponent law is uniform on
`A x F_3 x F_3`.  The exact probability of each `j` is given by the
two-row ordinary recurrence in `COUPON_INVERSE_MOMENT_PROOF.md`.
The following estimates are uniform in the actual subset `A` and
all other fixed old coordinates.

## 2. The cases k=2 and k=3

The remaining grid has `N=9k` points.  Let `H_p` count the points
deleted by the target in row `p` before union with the other two
rows.  Independently uniform targets give `E H_p=N/p`.

For row 1783, fixing `x` fixes its u term, and its map on `v` is
injective; `y` is unread.  Thus `H_1783<=3k` for every target.
For row 163, its map on the `3k` u values is injective and it does
not read `v`, so its deletion count is exactly 3 for `3k` targets
and zero otherwise.  For row 811, at each fixed `v` its map on all
nine u values is injective, so there are at most three solutions
in the restricted rectangle for any target: `H_811<=3`.

The convex endpoint chord on each bounded interval proves the
following independent convex-order majorants:

    Hbar_1783 = 3k with probability 3/1783, else 0;
    Hbar_163  = 3  with probability 3k/163, else 0;
    Hbar_811  = 3  with probability 3k/811, else 0.    (1)

Each has the exact required mean.  The target residues are
independent, so their sum dominates `D=sum H_p` in convex order.
The actual number of survivors is at least `N-D` by the union
bound.  For `k=2,3`, the maximum possible majorant sum is
`3k+6<N`, so there is no zero denominator or truncation issue.
Writing `U3=product_(p=1783,163,811) p/(p-1)`, a conditional
inverse-moment factor for these three rows is therefore

    F_k=U3^(-r) E[(N/(N-Dbar))^r],   k=2,3.          (2)

The expectation in (2) has exactly eight elementary states.  No
additional native support constant is needed for these cases.

## 3. The case k=1

For one surviving x value, row 1783 deletes at most one of the
three v values, and its exact ordinary coupon factor is

    F_1783=((1782/1783)^r)
                *[1+(3/1783)*((3/2)^r-1)].          (3)

After this row, the remaining v set has size two or three.  The
next two rows are precisely the rectangle from
`RECTANGLE_163_811_PROOF.md`.  Its uniform factor is the closed
expression

    F_rect=U^(-r)*6^r/(163*811) * [
      160*((811-5)/6^r+4/5^r+1/4^r)
      +(3*811-11)/4^r+10/3^r+1/2^r ],
    U=(163/162)*(811/810).                           (4)

Thus `F_1=F_1783*F_rect` is a valid uniform upper bound.  This
deliberately uses the same rectangular bound for both possible
v-set sizes, keeping the certificate short.

## 4. Recombine the exact first two targets

Let `a_j/B` be the ordinary coupon distribution after targets 379
and 4159, and let `U2=(379/378)*(4159/4158)`.  A uniform conditional
factor for the full five-row block is

    F_block=U2^(-r)*sum_(j=0,1,2)
                (a_j/B)*(3/(3-j))^r*F_(3-j).       (5)

This follows first in each fixed native old fiber by conditioning
on the first two targets.  It then holds for an arbitrary old
posterior by convex Jensen for the mixture of the normalized
surviving-mass ratios, whose weights are fixed before the five new
targets.  The common exponent grid is retained throughout.

The target set after the block is exactly the original target set
after these three moves.  All later ordinary and pencil conditional
factors therefore apply unchanged.  There is no reordering argument
to audit.

## 5. Scalar gates and scope

At `r=10`, (5) is approximately `2.3700959541402384`; the product
of the three original ordinary coupon factors is approximately
`8.29734687728784`.  Exact arithmetic proves respectively

    F_block<12/5,       F_old>829/100.

Replacing these explicit factors in the full original-order product
certificate gives

    K10 < (24/5)*(240/829) <7/5.                     (6)

At `r=11`, exact arithmetic proves

    F_block<651/125,    F_old>3343/125,
    K11 <(77/2)*(651/3343)<15/2.                    (7)

The original `K11<77/2` gate uses `M11<1515` and the joint physical
average `H11<127/5000`.  It is checked by argument `11` of
`short_coupon_moment_gate.py`.  Both (6) and (7) replace particular
factors in explicit conditional products; they do not multiply an
unrelated inverse-moment inequality by an empirical ratio.

The shortest extra scalar replay is

    python3 -I -B cube_block_gate.py
    python3 -I -B cube_block_gate.py 11

The script authenticates the original insertion ledger, checks the
three consecutive moves, computes the two coupon coefficients, the
eight-state expectations, and the exact rational gates.  The original
geometry replay and the independent physical histogram remain the
dependencies of the full moment certificate.  The final actual-window
threshold requires all tail, prefix, signed, endpoint, and denominator
payments to be recomputed; no starting point follows from (6) alone.

The independent implementation
`agent_tail/verify_rectangle_cube_independent.py` recomputes the
orders of all preceding inert rows by trial primality and modular
powers, checks the three-coordinate joint freshness, verifies all
three two-column subsets against every unit ratio, and uses an
integer probability-polynomial convolution in place of this
script's eight-mask enumeration.  It reproduces both block factors
and both strict rational gates.

The order of conditioning matters.  After fixing an arbitrary old
target history, the allowed v set in the standalone rectangular
lemma is uniform only inside each fixed old-coordinate fiber; the
mixture weights across fibers can be arbitrary.  The proof uses a
uniform conditional factor and then Jensen.  In the cube proof,
the coupon distribution is exposed anew for the first two targets
inside each fiber, before applying the same mixture argument.
