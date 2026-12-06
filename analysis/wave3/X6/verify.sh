#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
sha256sum -c SHA256SUMS
lake exe cache get \
  Mathlib.Algebra.Polynomial.Roots \
  Mathlib.FieldTheory.Finite.Basic \
  Mathlib.RingTheory.RootsOfUnity.PrimitiveRoots
lake build
lake env lean -DwarningAsError=true Axioms.lean | diff -u axioms.txt -
