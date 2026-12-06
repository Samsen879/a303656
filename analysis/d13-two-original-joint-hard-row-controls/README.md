# A303656 D=13 joint P/Q fixture

Frozen main 21ca85cc4eb2058ea165ceedabeb60425532a54d. The four
original inputs are SHA-pinned in verify_joint_controls.py. The manifest
also hashes this README, the verifier, the search, and the scope ledger.

Extract the ZIP and run python3 -B verify_joint_controls.py (stdlib only).
It validates original coordinates, heads, ordinary height, both signed
norms, every marked cell, and all 42 inert tests for both old controls and
both new witnesses. Old tags: 2248739291 and 1555109659. New joint P/Q
tags: 3846546331 and 1006844955. Each new point has exactly two marked
rows. The plus divisor is unchanged within each old/new pair.

Optional search replay: python3 -B search_joint.py (NumPy, roughly 600 MB
peak working memory). It exhausts only the anchor cases in scope.tsv,
using the first 44 authenticated minus factors and the same two fixed
plus divisors. It stops after the first successful anchor on each face.

Ledger columns count signed base phase classes, classes in the exact
common height exponent window, ordinary-height points, points passing
both prime-square rows, and points passing all 42 inert tests.
