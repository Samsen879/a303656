# Exact bounded replay

Under a fresh ROOT/a303656-codex-audit/updates, preserve these paths:

    wave-231/sources/2060/replay.txt
    wave-292/window_family.py
    wave-292/receipts/windows.txt
    wave-292/sources/root_s66_window_replay.py
    wave-292/sources/independent_s66_gate.py

Use the immutable
[#2060 replay transcript](https://github.com/Samsen879/a303656/blob/33075aeebf44e6392d59cb35d9ada86ae17f3936/analysis/shared-43-127-actual-window-224201493278458/replay.txt)
for the first file, and copy the four Wave 292 files from the
[pinned audit tree](https://github.com/Samsen879/a303656/tree/92cbc829fb5eb88adaf74e267c6c582bba410749/analysis/research-index/wave-292).
For the additional audit of all 216 prior base scores, use the
[pinned score JSON](https://github.com/Samsen879/a303656/blob/33075aeebf44e6392d59cb35d9ada86ae17f3936/analysis/shared-43-127-actual-window-224201493278458/sources/2057/slice-totals.json)
as SCORES. It was authenticated directly in the recorded root run.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B A303656_Wave462_joint_head_earlier.py "$ROOT" --scores "$SCORES" | cmp ROOT_REPLAY.txt -

The score flag is optional for reproducing the arithmetic with the
prior aggregate. The verifier pays the exact s=76 and s=75 rows only and does
not rerun the 695,533,608-address old head calculation.
