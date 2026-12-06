# Exact replay

Prepare the public historical source overlay under ROOT as described in
[#3286](https://github.com/Samsen879/a303656/pull/3286) and use the byte-pinned
Wave 461 and 462 Python checkers from [#3291](https://github.com/Samsen879/a303656/tree/243a3897ea4e89ff25c17128645666d227fd442f/analysis/wave462-joint-head-earlier-windows)
at the root of that overlay. The optional SCORES input in the command below
is the immutable slice-totals JSON linked from #3286.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B A303656_Wave463_joint_head_earlier.py "$ROOT" --scores "$SCORES" | cmp ROOT_REPLAY.txt -

The numeric results are for s=73 and s=74 only. The lower rows checked only
for eligibility are explicitly marked as such and are not numerical bounds.
