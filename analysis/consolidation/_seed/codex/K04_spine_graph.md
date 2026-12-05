# K04 — Spine graph and integration plan

- Run after gate G1 (owner accepted the frozen ledger `analysis/consolidation/K03c/ledger.jsonl`).
- Branch `consolidation/K04`; folder `analysis/consolidation/K04/`. Timebox 4 hours.

## Steps

1. `python3 analysis/consolidation/_seed/tools/build_spine_graph.py analysis/consolidation/K03c/ledger.jsonl --out-dir analysis/consolidation/K04`
   This writes `spine.json`, `spine.dot`, `spine.mmd`, `spine_table.md` and `route_frontier.json`.
2. Closure: every load-bearing dependency of a spine PR must be in the spine or explicitly justified. List each exception with the reason found in the PR texts. Do not change the ledger; list proposed status changes for root.
3. `SPINE_REPORT.md` (Chinese, technical terms in English):
   - the spine in topological order; for each PR one paragraph from its own text: the exact statement, claim type, conditions, key numbers, verification and dependencies;
   - all hypotheses of `CONDITIONAL` spine rows, collected and deduplicated, with the PRs that use each;
   - the Mermaid graph from `spine.mmd`;
   - closure exceptions and proposed status changes.
4. Integration plan `integration_plan.json`: for each spine PR not already merged into `main`, the PR number, `head_sha`, the paths it adds (from `git diff --name-status <merge_base> <head_sha>`, added files only), its `verify_cmd`, and every path collision with another spine PR or with `main`. Treat PR #3736 (wave 3 integration) as one unit: if it is in the plan, take its whole `analysis/wave3/` tree.
5. README, `REPLAY.md`, `SHA256SUMS`, TASK CARD.

## Acceptance

- The spine graph has no dependency cycle.
- Every spine PR has a paragraph in `SPINE_REPORT.md` with at least one verbatim quote.
- `integration_plan.json` lists collisions explicitly (an empty list if none).
