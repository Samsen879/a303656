# Exact #2825 two-direction branch transfer

The upstream input is the offline replay at #2825 head
`56b5ee79ad2493a6b79a790645b6267e2c804ef9`. Nine Python modules, the root
replay log, and the upstream manifest are bundled under `pinned/`.
[Source proof](https://github.com/Samsen879/a303656/blob/56b5ee79ad2493a6b79a790645b6267e2c804ef9/analysis/phase-polygon-certificate-mod60-8/PROOF.md)

## Regeneration and proof

`python3 -B export_native.py` writes the exact `NativeData.lean` to standard
output. It first verifies the upstream manifest digest and every bundled
Python or log digest. It then runs the pinned prefix and kernel routines in
class 8, chooses the branch at `(-3/20,9/20)`, and solves and evaluates that
branch using the pinned exact polygon optimizer. It checks the formula
`H^{-1}h` and the original directed value. It compresses the prefix to the
three groups on which both directions are constant and checks that the
full and compressed contractions have identical coefficients. The four
tail types retain their original eight-by-eight tables and exact row
selections.

Lean independently contracts the compressed prefix and the selected tail
entries. It checks every coefficient against the Python export, the exact
Cramer formula, both centering equalities, strict positivity of the first
pivot and determinant, all eight strict weight constraints, and the strict
side tests for the three published vertices. It proves the centered maximum
with the previous quadratic library. The value at the exact stationary
point equals the replayed rational value and lies in
`[0.000031255556441, 0.000031255556442]`.
The exact coordinates are in `NativeData.lean`, with outward brackets

```text
s in [-0.145498855289, -0.145498855288]
t in [ 0.452247746242,  0.452247746243]
```

The selected row entries are checked as members of the finite menu of
37 empty, singleton, and two-column choices. Lean proves the selected
branch is an upper bound for the finite directed score, allowing either
5-part kernel for each type. It evaluates the finite maximum over row
choices and over the two kernel types and checks exact contact both at
the seed and at the stationary point. Consequently
`finite_directed_maximum` certifies the finite rational optimum for the
imported data. Moving the first coordinate by `1/1000000` fails the exact
centering check.

## External inputs and scope

- The imported prefix and its three-group compression, phase masses,
  directions, and integer kernel tables come from the pinned Python
  replay. Lean checks the contractions and uses the tables as finite inputs.
  The divisor-prefix extraction, kernel provenance and phase law remain
  external.
- The four outward rational tail factors are supplied inputs. Their
  analytic validity, infinite tail estimate, and transfer to the physical
  windows remain external. The optional upstream replay compares the
  published arithmetic log.
- The Lean envelope is defined by explicit finite menus. The Python
  implementation evaluates row maxima by sorting the positive losses.
  Equality between the two computations is checked at the stationary
  point against the replayed value. An all-input verification of the
  Python program remains external. No contact hypothesis is assumed for
  the Lean finite-envelope theorem.

## Replay

Run `sh replay.sh` from the extracted directory. This verifies manifests,
regenerates `NativeData.lean` and compares it byte-for-byte, builds Lean
from fresh sources, audits 42 declarations, and runs the
executable control. The optional `--upstream` flag also compares the full
ordinary Python log to the pinned root log. The included `lean-toolchain`
selects Lean 4.28.0. The retained binary on the original machine is available
as follows.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean sh replay.sh --upstream
```

The two generic Lean modules are byte-for-byte copies of the checked
quadratic certificate archive. The Lean audit permits only `propext`,
`Classical.choice`, and `Quot.sound`.
