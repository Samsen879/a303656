# K07 — Label plan (plan only)

- Run after gate G1. Branch `consolidation/K07`; folder `analysis/consolidation/K07/`. Timebox 1 hour.

## Steps

1. `python3 analysis/consolidation/_seed/tools/labels_plan.py analysis/consolidation/K03c/ledger.jsonl --out analysis/consolidation/K07/labels_plan.json`
2. `LABELS_PLAN.md` (Chinese): the labels to create, counts per label, 20 example PRs per status label, and the exact apply command for root.
3. README, `SHA256SUMS`, TASK CARD.

## Never

Do not run with `--apply`. Applying labels is a root action after gate G3, with the owner's explicit approval:

```bash
python3 analysis/consolidation/_seed/tools/labels_plan.py analysis/consolidation/K03c/ledger.jsonl \
  --out labels_plan.json --apply --repo Samsen879/a303656 --i-have-owner-approval
```

Closing PRs is not part of this phase.
