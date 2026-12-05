# K06 — Draft integration PR of the spine into main

- Run only after gate G2 (the owner approved the spine list and `K04/integration_plan.json`, possibly edited).
- Branch `consolidation/spine` from `main`. Timebox 4 hours.

## Steps

1. For each approved PR in `integration_plan.json`, in topological order: `git checkout <head_sha> -- <added paths>`. Bring only the paths the plan lists. Stop and report on any collision that the plan did not resolve.
2. Add `analysis/consolidation/final/`: the frozen ledger (`ledger.jsonl`, `ledger.csv`, `STATS.md`), the K04 outputs, the K04b route summaries, the W2 state-of-knowledge documents and the W3 referee card, each copied from the integration branch with its `SHA256SUMS`.
3. Checks (record commands, return codes and durations in `analysis/consolidation/final/INTEGRATION_LOG.md`):
   - `python3 scripts/verify_public_repository.py`;
   - each approved PR's `verify_cmd`, with a 30-minute timeout each; a timeout is reported as UNKNOWN, not as failure or success.
4. Open a **draft** PR to `main` titled `[consolidation] Spine integration: <N> PRs, ledger and state of knowledge`. The body lists every included PR with its `head_sha`, every check result, and states: "No status change: A303656 remains UNRESOLVED."
5. Do not mark the PR ready and do not merge.
