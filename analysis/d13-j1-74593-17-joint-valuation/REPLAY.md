# Joint simple-root valuations with signed endpoints
Supply the inherited target inputs using the overlay in [#3342](https://github.com/Samsen879/a303656/pull/3342); place its script and receipt and the pinned [#3303](https://github.com/Samsen879/a303656/pull/3303) and [#3314](https://github.com/Samsen879/a303656/pull/3314) receipts next to this checker under the exact names it reads. The docstring gives the joint first-divergence rule; an exact zero is handled separately.
```sh
sha256sum -c SHA256SUMS.txt
set -euo pipefail
python3 -I -B d13-j1-74593-17-joint-valuation.py "$INPUTS" "$PR3158" "$PR3285_PROOF" "$PR3038_REPLAY" | cmp d13-j1-74593-17-joint-valuation-receipt.json -
```
This reduces an original projection and supplies a deep independent local control, not an integer witness or a signed key closure.
