# Standalone replay of the high-s one-prime interface

The ScopeEntry and ScopeData files are the exact Lean dependencies from [#3160](https://github.com/Samsen879/a303656/commit/7f4fcbd2d1a17841103352d412e22f741f5f0928), so no patch application is needed in this folder. The two remaining inputs are the immutable caps archive and handoff record named in HIGH-S.md; no archive is duplicated here. The mathematical result isolates the one-prime complement conditional on the original floor and pure-stock exclusion, not its elimination.

```sh
sha256sum -c SHA256SUMS.txt
set -o pipefail
bash replay-high-s.sh ORDER_CAPS_ZIP HANDOFF_JSON | cmp ROOT_REPLAY.txt -
```
