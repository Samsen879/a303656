# Two-coordinate quadratic maximum certificate

`Directed.lean` gives the reusable sufficient rule on any feasible domain.
Suppose the directed score is bounded above at every feasible point by a
single branch. If the candidate is feasible, touches that branch, and the
branch's value at the candidate minus its value at any feasible point is
nonnegative, then the candidate globally maximizes the directed score.

`Quadratic.lean` specializes this to two rational coordinates. A branch
has value `k + lx*x + ly*y - Q(x,y)` with
`Q(x,y) = a*x^2 + 2*b*x*y + c*y^2`. The two checked centering equalities
make the branch drop exactly `Q(x-x0,y-y0)`. The PSD test accepts either

- `a > 0` and `a*c-b^2 ≥ 0`
- `a = b = 0` and `c ≥ 0`

For the first case, the square completion is
`a*Q(x,y) = (a*x+b*y)^2 + (a*c-b^2)*y^2`. The test is also necessary for
positive semidefiniteness over the rationals. The proof treats the zero
pivot separately and includes singular positive semidefinite forms.

`Envelope.lean` implements a finite nonempty lower envelope. The checker
`checkCandidate base others chosen candidate` verifies membership, contact,
centering, and the PSD conditions on the chosen branch. Its soundness
theorem concludes global maximality on the entire rational plane.
`maximize_of_quadratic_upper` also accepts a supplied global upper bound
for a directed score on a specified feasible domain.

## Exact controls

- A candidate at `(1,-1)` attains the global maximum `5` even with an
  indefinite competing branch. The envelope is nonconcave. Its values at
  `(0,2)` and `(2,2)` are `-29` and at their midpoint are `-30`.
- The checker rejects four candidates, one each for missing contact,
  indefinite quadratic error, failed centering, and an absent branch.
  Each has an explicit better feasible point.
- A zero-pivot PSD branch has a flat line of maxima at value `4`.
  Additional checks distinguish zero determinant from negative determinant,
  and reject a zero pivot with a nonzero mixed coefficient.

## Replay

Run `sh replay.sh` from the extracted directory. Elan reads the supplied
`lean-toolchain`. On the original machine the retained binary is available
as follows.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean sh replay.sh
```

The script checks the manifest, builds fresh modules, audits 23
declaration axiom lists, and runs the exact fixture executable. It accepts
only `propext`, `Classical.choice`, and `Quot.sound`. The sources depend
only on Lean Std.
