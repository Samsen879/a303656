# A303656 consolidation phase — task specs for dots

Prepared on 2026-12-05 from a snapshot of all 3,734 PRs (up to #3737, taken 11:06 UTC), `main` @ 21ca85c and
`wave3/integration` @ b8c83cd.

> 给 Samsen：这一阶段不做新研究，只做整理。先给 3,734 个 PR 每个建一行 ledger，再盲测复核一部分、裁决分歧，然后挑出 spine、写各条线的总结和 state of knowledge，最后开一个 draft PR，只把 spine 合进 main。主力是 Codex（40 个 batch），web Pro 只用在三处：争议裁决、ppm 链条解析前提的审查、最终综述。所有改动 GitHub 状态的动作（合进 main、打 label）都放在 gate 上，由你拍板；关 PR 不在这一阶段。整理期间建议先暂停 swarm。

## What this phase is for

- **C1 Ledger.** One validated row per PR: route, claim type, polarity, status (spine candidate, supporting, superseded, duplicate, drift, abandoned, infra), load-bearing dependencies, supersession, verification and verbatim evidence.
- **C2 Cross-check.** A blind second pass on a sample (every spine candidate, superseded, duplicate and drift row, plus 8% of each route), then adjudication of every disagreement.
- **C3 Spine.** The dependency graph of the load-bearing results and an integration plan.
- **C4 Synthesis.** A summary of every line of work, and a state-of-knowledge document (English for outside readers, Chinese for the owner).
- **C5 Selective merge.** One draft PR that brings only the approved spine into `main`.
- **Side lane.** Referee the analytic premises of the ppm chain. Wave 3 X5 replayed its numbers; nobody has refereed the premises.

Out of scope: new research, proving or repairing claims, raising thresholds or decimals, closing PRs.

## Why classify each PR from its own text

- 3,664 of the 3,667 open PRs are drafts; 66 PRs are merged. Merging everything would mix superseded, negative and off-route results into the curated `main`.
- Wave 3 X1 (#3721) showed that citation closure does not isolate a spine: shared baseline links put 3,713 PRs into one closure. The ledger therefore judges each PR on its text, with verbatim evidence that a validator checks.

## Layout

| Path | Use |
|---|---|
| `manifest.json` | Machine-readable list of all tasks, gates, batches and dispatch order |
| `schema/LEDGER_SPEC.md` | The ledger fields and decision rules, with worked examples. Every classifier reads it first |
| `schema/ledger_row.schema.json` | JSON Schema of one row |
| `schema/route_taxonomy.json` | 19 route ids with descriptions and the seed patterns |
| `seed/ledger_seed.jsonl.xz` | Read-only seed fields for all 3,734 PRs, with `seed_route` and `batch_id` |
| `seed/digests.jsonl.xz` | One digest per PR (metadata, body head, main-document lines 1–60, claim-marker lines, `#N` references) |
| `seed/batches.json`, `seed/SEED_SUMMARY.md` | The 40 batches; how the seed was built and its caveats |
| `tools/` | Standard-library Python tools: `extract_batch.py`, `validate_ledger.py`, `merge_batches.py`, `sample_crosscheck.py`, `agreement.py`, `make_packets.py`, `apply_decisions.py`, `build_spine_graph.py`, `labels_plan.py`, plus `build_seed.py` and `pr_paths.py` that built the seed |
| `tools/tests/selftest.sh` | End-to-end test of the tools on synthetic rows (not real classifications) |
| `codex/codex_common.md` | Rules every Codex task inherits |
| `codex/K00` … `codex/K07` | Codex task specs |
| `prompts/C00_shared_context.txt` | Shared context for every web Pro session |
| `prompts/C_round_protocols.txt` | Protocol P (one packet per round) and protocol L (long writing or referee sessions) |
| `prompts/W1_adjudication.txt`, `W2_state_of_knowledge.txt`, `W3_ppm_premises_referee.txt` | Web Pro lanes |

## Assembling sessions

- **Codex:** send `codex/codex_common.md`, then the task's spec file with every `{{PLACEHOLDER}}` replaced from `manifest.json`. For K03, say which section (K03a, K03b or K03c) to run.
- **Web Pro:** round 1 = `prompts/C00_shared_context.txt` + the lane file + the inputs the lane lists; later rounds follow the protocol named in `manifest.json` (P for W1, L for W2 and W3).

## Dispatch plan

Concurrency: at most 6 Codex tasks and 4 web Pro sessions; at most 12 open PRs against `consolidation/integration`.

**C1 — start (after K00)**
- Codex: `K05`, `K01-B01` (wave 3), `K01-B05` (local positivity), `K01-B06`, `K01-B07`, `K01-B08` (transfer).

**C2 — rolling**
- Codex: the remaining K01 batches in `dispatch_order`, keeping 6 slots busy. Root merges each PR after the validator passes.
- Web Pro: `W3a` as soon as K05 is merged; `W3b` in parallel if a slot is idle (an independent second referee; never show it W3a's output).

**C3 — after every K01 batch is merged**
- `K03a`, then one `K02` task per part (3–6 parts) in parallel, then `K03b`, then `W1` sessions (one per 10 packets, up to 4 in parallel). Root commits the decisions, then `K03c`, then **gate G1**.

**C4 — after G1**
- Codex: `K04`, `K04b-G1` … `K04b-G5`, `K07`.
- Web Pro: `W2` once K04 and every K04b are merged.

**C5**
- **Gate G2**, then `K06` (draft integration PR). The owner decides about merging it. **Gate G3** (optional): apply the labels of K07.

Rough effort: 40 K01 tasks of up to 4 hours on 6 slots take one to two days of wall-clock time; the whole phase, including gates, about three to four days. Digest text per batch is 100–530 KB, so K01 works in chunks of 15–20 PRs (about 60–80 KB each).

## Accepting a K01 or K02 PR (root)

```bash
S=analysis/consolidation/_seed
python3 $S/tools/validate_ledger.py --seed $S/seed/ledger_seed.jsonl.xz --digests $S/seed/digests.jsonl.xz \
  --batches $S/seed/batches.json --batch B07 --repo . analysis/consolidation/K01-B07/rows.jsonl
```

Merge only with 0 errors and 0 warnings and with a README that has the four lists K01 asks for. Spot-check five
random rows against their digests before merging the first PR of each route.

## Gates

| Gate | Owner sees | Decision |
|---|---|---|
| G1 | `K03c/GATE_G1.md`: counts, every spine candidate, agreement figures, re-run candidates | Accept the frozen ledger, or name routes whose batches run again |
| G2 | `K04/SPINE_REPORT.md`, `K04/integration_plan.json`, `W2/STATE_OF_KNOWLEDGE_zh.md` | Approve or edit the spine list and the integration plan |
| G3 | `K07/LABELS_PLAN.md` | Optional: apply the labels |

## Rules for root

- **No research.** Pause the swarm; dispatch nothing outside `manifest.json`. Remainder batches `R01`… from K03a are the only additions.
- **No spawning.** No task creates tasks.
- **One output per task.** Each Codex task opens one PR against `consolidation/integration`; root commits each web Pro deliverable to its `output_path` in one PR.
- **Blindness.** K02 tasks branch from the tag `consolidation-seed` and never see pass-1 output.
- **GitHub state.** No labels, no closing, and nothing merged into `main` except through the gates.
- **Identity.** Commits use GitHub noreply emails; the repository CI rejects others.

## Exit criteria

1. The frozen ledger has 3,734 rows and `validate_ledger.py --full --strict` exits 0.
2. Status agreement in the cross-check is at least 0.80 overall (or the weak routes were re-run), and every dispute is adjudicated.
3. `SPINE_REPORT.md`, one route summary per route, and `STATE_OF_KNOWLEDGE.md` with its Chinese version exist.
4. W3 has produced a REFEREE CARD on the ppm premises.
5. The draft integration PR is open and not merged.

After the exit, no new research wave starts until the owner decides, based on the state-of-knowledge document.
