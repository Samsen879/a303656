# D13 j=1 reviewed signed-key status
The current ledger is **44 open**, 25 nonempty exclusions, and five initially empty. The sole removals after the 45-key anchor come from [#3351](https://github.com/Samsen879/a303656/pull/3351): (693617,1) closes; (443713,17) remains open at state 1. The earlier 45-key machine-readable anchor is retained to replay the change. [#3353](https://github.com/Samsen879/a303656/pull/3353) is an authentic negative witness control, not a ledger change.
```sh
sha256sum -c A303656_Wave473_SHA256SUMS.txt
sha256sum -c A303656_Wave473_3351_SHA256SUMS.txt
python3 -I -B A303656_Wave473_3351_replay.py | cmp A303656_Wave473_3351_receipt.txt -
```
For the extended audit, supply the immutable published #3351 release files via `--source-dir` and the pinned #3323/#3329 receipts via `--carried-dir`, then compare stdout with `EXTENDED.txt`.
