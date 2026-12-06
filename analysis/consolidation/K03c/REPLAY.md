# Reconstruct K03c

Use the exact merged integration checkout, plus a Git source store with the
immutable historical refs/blobs required by the frozen seed and all G1 receipts.
The runner checks all pinned frozen validator inputs.

```sh
C=analysis/consolidation
python3 -I -B "$C/K03c/replay_k03c.py"   --consolidation "$C" --history /path/to/historical-git --owner "$C/G1-owner" --out /tmp/k03c-replay
(cd "$C/K03c" && sha256sum -c SHA256SUMS)
cmp "$C/K03c/ledger.jsonl" /tmp/k03c-replay/ledger.jsonl
```

The runner uses the frozen `_seed/tools/apply_decisions.py` on
`K03a/ledger.jsonl` and `W1/decisions.jsonl`, then frozen
`merge_batches.py` to regenerate the original af44fecc… K03c candidate.
It reproduces the original strict receipt byte-for-byte; the only
subsequent edits are the three approved dependency fields, with source
metadata preserved in the merged G1 archive. It applies the locked
85-edge exceptions without changing the original validator.

With `--owner`, the same run calls the frozen `apply_decisions.py` a second
time and adds only the three separately proven #2091 receipts. Without this
option it regenerates the 588bf412… interim snapshot. Final SHA-256:
`33280214373a7a0e988c30490a9c6b68dfdf78ad0173ea2ec725169ee716f28c`.
