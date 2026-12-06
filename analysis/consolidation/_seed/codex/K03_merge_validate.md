# K03 — Merge, validate, sample, compare, finalize (three stages)

Each stage is its own Codex task and its own PR. Folders: `analysis/consolidation/K03a/`, `K03b/`, `K03c/`.
Set `S=analysis/consolidation/_seed`, `C=analysis/consolidation`, `SEED=$S/seed/ledger_seed.jsonl.xz`,
`DIG=$S/seed/digests.jsonl.xz`.

## K03a — merge pass 1 and draw the cross-check sample

Run after every K01 batch PR is merged into the integration branch. Timebox 2 hours.

1. `python3 $S/tools/merge_batches.py --seed $SEED --out-dir $C/K03a "$C/K01-*/rows.jsonl"`
2. `python3 $S/tools/validate_ledger.py --seed $SEED --digests $DIG --full --repo . --json $C/K03a/validation.json $C/K03a/ledger.jsonl`
3. Missing PRs: write `$C/K03a/remainders.json` as `{"R01": [...], "R02": [...]}` (at most 60 PRs each) for root to dispatch as K01 remainder batches. Conflicting rows for one PR: list them; root decides which batch re-runs.
4. Collect every "#A may supersede #B" line from the K01 READMEs into `$C/K03a/xsup_candidates.md`, one entry per pair with both titles, URLs, main documents and the quoted reason. Do not decide them; W1 does.
5. `python3 $S/tools/sample_crosscheck.py $C/K03a/ledger.jsonl --parts 0 --rate 0.08 --seed 20261205 --out $C/K03a/crosscheck_parts.json`
6. README (Chinese): counts from `STATS.md`, validator summary, remainders, number of supersession candidates, sample sizes per part; TASK CARD.

If remainder batches run, repeat steps 1–2 after they merge (same folder, new commit in a new K03a PR) before step 5.

## K03b — agreement and adjudication packets

Run after all K02 PRs are merged (one per part in `crosscheck_parts.json`). Timebox 1 hour.

1. `python3 $S/tools/agreement.py $C/K03a/ledger.jsonl "$C/K02-*/rows_pass2.jsonl" --out-dir $C/K03b`
2. `mkdir -p $C/K03b/packets && python3 $S/tools/make_packets.py $C/K03b/disputes.jsonl --digests $DIG --size 25 --out-dir $C/K03b/packets`
3. Copy `$C/K03a/xsup_candidates.md` into packets of at most 25 pairs, `$C/K03b/packets/W1_xsup_NN.md`.
4. Quality flag: if `status` agreement is below 0.80 overall, or below 0.70 in a route with at least 10 compared rows, name the route in the README under "re-run candidates". Root decides at gate G1 whether those K01 batches run again.
5. README (Chinese) with the agreement table per field and per route, the number of disputes and of spine disputes, the packet list; TASK CARD.

## K03c — apply decisions and freeze the ledger

Run after root has committed the W1 decisions to `$C/W1/decisions.jsonl` (one JSON line per PR, format in
`tools/apply_decisions.py`). Timebox 2 hours.

1. `python3 $S/tools/apply_decisions.py $C/K03a/ledger.jsonl $C/W1/decisions.jsonl --out $C/K03c/adjudicated.jsonl`
2. `python3 $S/tools/merge_batches.py --seed $SEED --out-dir $C/K03c "$C/K01-*/rows.jsonl" $C/K03c/adjudicated.jsonl`
3. `python3 $S/tools/validate_ledger.py --seed $SEED --digests $DIG --full --strict --repo . --json $C/K03c/validation.json $C/K03c/ledger.jsonl`
   must exit 0. Fix only mechanical problems (for example a missing inverse link); any semantic problem goes back to root as a W1 follow-up.
4. `GATE_G1.md` (Chinese, at most 2 pages) for the owner: final counts by route and status, the list of `SPINE_CANDIDATE` rows (PR, route, one-line headline, claim type, verification), agreement figures, open problems, re-run candidates.
5. README, `REPLAY.md`, `SHA256SUMS`, TASK CARD.

`$C/K03c/ledger.jsonl` is the frozen ledger for K04, K04b, K06 and K07.
