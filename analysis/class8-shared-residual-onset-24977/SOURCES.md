# Source pins and offline entry point

Run with Python 3.10 or later and assertions enabled from this directory.

    python -B -I -c 'import sys; sys.path.insert(0, "."); import shared_residual_verify; shared_residual_verify.main()'

An independent small-case check can also be run as

    python -B quotient_control.py

It recomputes the two signed differences of actual finite
quotients from canonical norm counts. QUOTIENT_REPLAY.txt holds
its deterministic output.

The entry point audits the 132 files from the frozen common-order
predecessor, then recomputes the new rational allowances and exact
endpoint ledger. The predecessor manifest in sources has SHA-256
bcfc48b12b26dfac48b7d13a2f3711585696730b1537222a170af23f714b6ee8.
Its original proof, source note, replay and the three edited
modules are preserved with the COMMON_ORDER_ prefix in sources.

The mathematical antecedents are the frozen score and local pair
kernel in frozen_input.py and pair_input.py, the signed restriction
and first-moment penalty in signed_endpoint.py, the exact r=1
replacement in symmetric_linear_compare.py and the two signed
common-order tail matrices in common_order.py. Their corresponding
pinned proofs are in sources. The q=14 changes to endpoint_budget.py,
first_geometry.py and repeat_uniform.py only admit an earlier range
for their existing formulas. Analytic applicability for that range
is checked in the new driver and proved in PROOF.md.

The additional mathematical source is shared_residual.py. The driver
also runs small native controls. ROOT_REPLAY.txt is the isolated
entry-point output. SHA256SUMS.txt covers all source and replay
files in this directory.
