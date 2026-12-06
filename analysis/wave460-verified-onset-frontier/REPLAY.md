# Bounded frontier replay

Create a staging directory ROOT. The following paths are relative to
the frozen [index tree](https://github.com/Samsen879/a303656/tree/92cbc829fb5eb88adaf74e267c6c582bba410749/analysis/research-index).
Copy these exact files under ROOT/a303656-codex-audit/updates, retaining
the relative paths:

    wave-362/index/best-onsets.json
    wave-292/receipts/windows.txt
    wave-339/independent.py
    wave-339/receipts/2704.txt

Place the exact [#2981 transcript](https://github.com/Samsen879/a303656/blob/b382c96b921f955832888b1ab9630adcca05c14e/analysis/class8-positive-double-fibre-4096/ROOT_REPLAY.txt)
at ROOT/wave387-input/a303656-positive-double-fibre/ROOT_REPLAY.txt.
The verifier checks these exact bytes before using them. To rebuild
the bounded public comparison:

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B A303656_Wave460_frontier.py "$ROOT" | cmp ROOT_REPLAY.txt -

The optional --profile entry point additionally uses the already
staged authenticated Wave 387 profile overlay from the independent
audit, not merely its single public transcript. ROOT_PROFILE.txt
records the bounded run with that overlay. The default replay does
not require it and does not reexecute the old analytic ledger.
