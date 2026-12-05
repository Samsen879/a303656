# K02-{{PART}} — Blind second classification of a sample (ledger pass 2)

- Branch: `consolidation/K02-{{PART}}` **from the tag `consolidation-seed`**, so that no pass-1 output is present.
- Output folder: `analysis/consolidation/K02-{{PART}}/`
- Timebox: 4 hours.

## Goal

Classify the PRs listed below from scratch, with the same rules as K01, without seeing pass 1. Root fills `{{PRS_JSON}}`
from `K03/crosscheck_parts.json` (the part `{{PART}}`).

```json
{{PRS_JSON}}
```

## Steps

1. Save the JSON above as `/tmp/work/part.json` in the form `{"{{PART}}": [ ...PR numbers... ]}`.
2. `python3 analysis/consolidation/_seed/tools/extract_batch.py --prs-file /tmp/work/part.json --part {{PART}} --out /tmp/work`
3. Classify exactly as in K01 steps 2–3, with `"pass": 2` and `classified_by` = `K02-{{PART}}/<session>`. Write the rows to `analysis/consolidation/K02-{{PART}}/rows_pass2.jsonl`.
4. Validate (0 errors, 0 warnings):
   ```bash
   S=analysis/consolidation/_seed
   python3 $S/tools/validate_ledger.py --seed $S/seed/ledger_seed.jsonl.xz --digests $S/seed/digests.jsonl.xz \
     --prs-file /tmp/work/part.json --part {{PART}} --repo . analysis/consolidation/K02-{{PART}}/rows_pass2.jsonl
   ```
5. README (Chinese) with counts and every hard case, then `REPLAY.md`, `SHA256SUMS`, PR.

## Do not

- Do not fetch or read `consolidation/integration` beyond the tag, and do not look at any `K01-*` or `K03` output, including on GitHub.
