# Sharp Hall expansion for the native nine-shift box

For all finite sets of actual nonnegative integer sums of two squares,
the full c,d≤2 label box expands even sources by a sharp 68/27 and odd
sources by a sharp 83/27, with the two ceiling bounds adding. Both sharp
sets have 27 elements and can be combined. The finite modular flow
uses necessary local predicates only; capacities lift to each actual
target because a shift has exactly one actual predecessor.

The proof gives a deterministic individual-window lower bound from
inner-source counts, not a global threefold theorem. A separate true
integer replay disproves multiplying the nine marginal empty-window
probabilities, and verifies the exact geometric H≥12 union threshold.

- `node verify_r7p6.js` regenerates both integer flows, checks all row
  and column sums and sharp sets, and independently checks window
  controls including the finite base scan. See
  `proofs/sharp_transport_proof.md` for the proof.
- `c++ -O3 -std=c++20 reference/native_gate_extended.cpp -o native_gate`
  followed by `./native_gate 10000000` checks both candidate stronger
  bounds on the complete stated finite height range, with two
  arithmetic sources of the actual indicator. Neither finite check
  proves the candidate universally.
