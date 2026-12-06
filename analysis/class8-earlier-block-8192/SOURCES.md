# Offline replay and exact pins

Run Python 3.10 or later with assertions enabled:

    python -B verify_earlier.py /path/to/common/parent

The parent defaults to the directory containing this folder.
It holds the pinned earlier artifacts. The verifier audits
a303656-balanced-signed-prefix, manifest SHA-256
9b98464350805057e9579f351a47d54fc69138ecd5a71adfb0f89a4422595ef3,
and calls its auditor for the earlier source dependencies.
No remote calls or libraries outside the Python standard
library are used. The separate moment ledgers are in
early_ledger.py and the analytic, typed Rankin and cutoff
tools are in block_tail.py.

The balanced signed coefficients are read at their directed
upper endpoints in the audited replay. The direct variant
recomputes the balanced table for the actual weighted kernel.
ROOT_REPLAY.txt is the exact output of the entry point
from an isolated copy of this source.
