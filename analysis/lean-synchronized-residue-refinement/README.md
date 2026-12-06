# Synchronized residue refinement

This Lean 4.28.0 Std-only bundle uses one complete chart from A303656
draft #3563, head 4aa5f66b167ed03eefc2000f4f4ecaa66a6d4e60 on frozen
main 21ca85cc4eb2058ea165ceedabeb60425532a54d. SOURCE_PINS.txt records the
immutable source files, Git blob IDs and independently calculated SHA-256
digests.

## Proof interface

A row is one synchronized triple of canonical residues. A layer has positive
periods (p,q,h) and a Boolean gate on that triple. The layer is valid for a
solution predicate when every exact solution passes the gate on its canonical
reductions. The old state must contain the canonical reduction of every exact
solution. The checker takes the coordinatewise LCM of the old moduli and the
periods, enumerates every canonical lift of each old row, and filters by the
gate. Theorems mem_refine and refine_preserves prove exact finite membership
and preservation of the solution invariant. empty_replay excludes solutions
if the final row list is empty.

period_mod supplies the readout premise from a deterministic orbit with an
exact return to its full initial state after a certified period. A return
need not be minimal. Tail offsets are part of the chart. In this adapter
the checker indices are (a−8,b−3,j), so the starts are 3^8 and 5^3 and the
actual exponent masks translate to the two initial rows (3,59,0) and (3,19,0).
The shift readout uses the first coordinate, and the period certificate checks
the full ordered pair.

## Native replay

For the chart (112,5812) Lean checks all eleven layers at moduli
8, 61, 7, 31, 27, 275, 19, 41, 433, 81, 1009. Its counts are
2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0. The penultimate moduli are
(1080,2160,1260), with row (1075,2159,419) in the checker coordinates and
(3,2,419) in the published coordinates. At modulus 19 a one-step mutation
sends the initial pair (17,17) to (17,14). The first-coordinate check would
accept, and the full-state period check rejects.

The compiled exclusion has the explicit hypotheses a≥8, b≥3, a≡3 mod 4,
b≡2 or 22 mod 60, and 3^a+5^b=S_j, where S is the integer recurrence with the
pinned seed. Lean proves the modular power and shift readouts from those exact
definitions. The source reduction from the original integer square condition
to the chart, the low-exponent cases, and the other three charts are outside
this bundle.

To transfer the tool, supply the source-to-chart implication, initial masks,
seeds and finite return witnesses. Prove the modular readout for each exact
sequence. A valid chain with an empty final list then excludes that chart;
any surviving row is only a necessary residue condition.

## Cold replay

With official Lean 4.28.0 installed, run `bash replay.sh` from the unpacked
directory. Set LEAN_BIN to a specific Lean executable when using a direct
installation. The script checks the manifest and compiles from a fresh source
directory, then compares the declaration-level axiom log. The verified release
was Linux x86-64, Lean commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b.
The log lists at most propext, Classical.choice and Quot.sound. Finite
checks use kernel reduction with decide.
