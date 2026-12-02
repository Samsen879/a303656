# Certified next conditioning branch

A standalone Lean 4.28.0 Std extension of the finite A303656 conditional toolkit. This bundle uses an independently pinned **synthetic** model.

## Interface

A proposal supplies a branch predicate and a box enclosing its exact numerator and denominator masses within the current parent branch. For a box `[Nlo,Nhi] × [Dlo,Dhi]` with nonnegative lower numerator and positive lower denominator, the verified score interval is

```text
[Nlo / Dhi, Nhi / Dlo]
```

The readiness check verifies both mass enclosures, nonnegative model weights, unique branch keys, and that the caller's anchor has a greatest certified lower score endpoint. `plan` then chooses the first rival in the supplied order with a closed overlap. Its theorem identifies the skipped prefix and gives the anchor's lower endpoint as an exact common point in both intervals. The chosen rival is a branch to refine. When there is no overlap, the theorem proves that the anchor's true conditional score strictly exceeds every rival's. Invalid inputs return no decision. `certifiedPlan` accepts an existing readiness proof so it can skip runtime validation.

## Ineligible mass

The result carries the exact complement of the chosen eligibility predicate within the parent. It retains both the event numerator and the eligible denominator on that complement. Lean proves that splitting the eligible part again and then adding both children and the untouched complement recovers the parent masses. When old and new boxes both enclose the same eligible masses, their axis-wise intersection remains valid and ordered after adding the exact ineligible reserve. The theorem covers the new ratio interval as well through `Box.score_sound`.

## Independent control

The seven-row `pinned-synthetic.csv` was fixed before the Lean fixture and checked independently with Python's exact `Fraction` arithmetic. Its SHA-256 is `0021e7f6fb477c2e16df2b9cdb266a18053e6f802311728014a89211d8c895e8`. Lean checks that the file represents the typed model used in the proofs.

The synthetic order is anchor A, then rivals C and B. A has score interval `[5/7,17/19]`, C has `[1/3,13/31]`, and B has `[3/5,11/13]`. The selector skips C and chooses B, with a shared point at `5/7`. B's split gives masses `(3,3)` and `(2,4)`, and adding the unchanged ineligible `(2,8)` recovers the parent `(7,15)`. The refined whole-model interval is exactly `[7/15,7/15]`.

The controls cover touching closed intervals, strict separation, reversed denominator endpoints, an invalid anchor, and an empty eligible branch. A valid box corner also demonstrates that dividing a lower numerator by a lower denominator can give an invalid lower bound. The file-based replay rejects changing a pinned atom weight.

## Replay

Use Lean 4.28.0 Std, commit `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`. The verified binary path in the selected environment was

```text
/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean
```

Set `LEAN` to that binary or another installation of the same build and run `./replay.sh`. The replay verifies checksums, builds from clean sources, audits theorem dependencies, and runs the file-based positive and tamper checks. Python is optional and only used for the independent reference check.

```sh
python3 -B check_fixture.py pinned-synthetic.csv
```

The theorem and the model concern finite conditional weights only.
