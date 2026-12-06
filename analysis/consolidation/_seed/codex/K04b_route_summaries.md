# K04b-{{GROUP}} — Route summaries

- Run after gate G1. Branch `consolidation/K04b-{{GROUP}}`; folder `analysis/consolidation/K04b-{{GROUP}}/`. Timebox 4 hours.
- Routes in this group: {{ROUTES}} (see `manifest.json`).

## Goal

One `ROUTE_SUMMARY_<ROUTE>.md` per route (Chinese, technical terms in English), so the owner can see what each line
of work did and where it stands without reading its PRs.

## Inputs

The frozen ledger `analysis/consolidation/K03c/ledger.jsonl`, `K04/route_frontier.json` if it exists (otherwise
compute the frontier: non-superseded `SPINE_CANDIDATE` or `SUPPORTING` rows with claim type `PROVED`, `CONDITIONAL` or
`FINITE`), the seed digests, and the PR files at `head_sha` for the PRs you cite.

## Template (per route)

1. **What the line is**: 3–6 sentences, from the PR texts.
2. **Timeline and counts**: first and last PR, number of PRs, counts by `status`, `claim_type`, `polarity`.
3. **Strongest results**: at most 10, each with PR, claim type, conditions, key numbers, verification and one verbatim quote.
4. **Negative results and barriers**: what the line showed cannot work.
5. **Frontier**: the latest non-superseded results.
6. **Relation to the core obstacles**: LP and the count of joint-nonregular primes, the covering problem (N) and Proposition H, the pointwise every-n statement. Say "none" when there is none.
7. **Line status**: `ACTIVE`, `EXHAUSTED`, `CLOSED-BY-DECISION` or `UNCLEAR`, with the PRs that support it.
8. **Suggested disposition**: which PRs to integrate (spine), keep as record, or archive. A suggestion only; the owner decides at G2/G3.

## Rules

- Every statement about a result cites a PR; every strongest result has a verbatim quote of at most 25 words.
- Use the ledger as given. If you disagree with a row, list it under "ledger disagreements" with the reason; do not edit the ledger.
- README with one line per route (status and one-sentence verdict), `SHA256SUMS`, TASK CARD.
