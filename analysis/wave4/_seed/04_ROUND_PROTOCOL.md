# Wave 4 · Round protocol

How one round runs, end to end. dots follows this file literally. If
something here conflicts with a tool's behaviour, dots records the deviation
in the round log and carries on.

## 1. Roles

| Role | Who | Does |
|---|---|---|
| Owner | Samsen | Approves gate decisions, receives escalations, routes cross-model referees (Claude), contacts human reviewers |
| Orchestrator | dots | Plans rounds, assembles prompts, runs sessions, collects cards, dispatches Codex, keeps the log |
| Pro session | ChatGPT web Pro, one chat per slot | Works on one sub-task and ends with a RESULT CARD |
| Codex | cloud Codex, ≤ 6 concurrent | Tooling, computations, verification, integration PRs |
| Cross-model referee | a Claude session opened by the owner | Second referee on Tier-S/A claims |

## 2. Branch and paths

- Create `wave4/integration` from the latest `main` after the overnight archive
  merge has finished. Never push to `main` in wave 4. Never edit `STATUS.md`,
  `README.md`, `docs/`, `.github/` or `scripts/`.
- Layout on `wave4/integration`:

```
analysis/wave4/
  _seed/                      this package, frozen (sha256 in _seed/SHA256SUMS)
  targets.json, 02_TARGETS.md live registry (re-render with tools/render_targets.py)
  ROUND_LOG.md                one row per round
  DIGEST.md                   at most 15 lines per day for the owner
  frontier/A.md … E.md        live lane state (§9)
  rounds/R01/S1-A-D-CRIT/     prompt.txt, report.md, card.md, card.json, code/
  referee/<claim-id>/         R1.md, R1.card.json, R2.md, …
  codex/X01/ …                outputs of Codex tasks
  gates/G1.md …               synthesis decision cards and owner rulings
  tools/                      fibrekit and extensions (tests must keep passing)
```

- Claim IDs: `W4-R<round>-S<slot>` (for example `W4-R03-S2`). Card files carry
  this ID.

## 3. Round lifecycle

| Step | What | Who | Time |
|---|---|---|---|
| 1 Plan | Choose sub-tasks per slot (§4); fill templates; write `rounds/RNN/plan.json` and a log row with status PLANNED | dots | 10 min |
| 2 Dispatch | Open one new Pro chat per slot; paste the assembled prompt; attach the files listed in §5; start Codex cards | dots | 10 min |
| 3 Work | Sessions run; at most four follow-up turns each (§6); hard cap 120 min wall clock | Pro | ≤ 120 min |
| 4 Collect | Save the final answer as `report.md` and the card as `card.md`; save any code the session wrote | dots | 15 min |
| 5 Verify | Convert `card.md` to `card.json`; run `tools/validate_card.py`; replay computations; set `verification` | Codex (X06) | 30 min |
| 6 Integrate | One PR per round into `wave4/integration`; merge after Codex verification (referee status lives inside `card.json`, not in the merge decision) | Codex (X06) | 15 min |
| 7 Queue referees | Add each claim that needs refereeing (§7) to the next round's referee queue | dots | 5 min |
| 8 Update | Frontier notes, `targets.json` statuses, `ROUND_LOG.md`, `DIGEST.md` | Codex (X06) + dots | 20 min |
| 9 Gate check | If the round closes a phase, run the synthesis session (`SYNTHESIS_GATE.txt`) and wait for the owner | dots | — |

A round normally takes 2–3 hours. Codex computations may span several rounds;
their results enter the round in which they finish.

## 4. Slot allocation

Default allocations (4 concurrent slots; S5 is queued and runs when a slot
frees up):

| Phase | S1 | S2 | S3 | S4 | S5 (queued) |
|---|---|---|---|---|---|
| 1 (R1–R6) | A | A | L in R1, then R | C in R1, then L follow-up, C or R | B0 in R1, then R |
| 2 (R7–R18) | A | A | R | flex: B, C, E, or second R | R or A |
| 3 (R19–R30) | A | A or R | R | flex | R |

Rules:

1. **Referees first.** Tier-S/A claims from the previous round take referee
   slots before new attack sessions in flex or R slots. If more than two claims
   wait, the oldest Tier-S/A claim goes first, and a lane-A slot may be
   converted to a referee slot.
2. A lane on HOLD gets no slot. A lane may not take more than three of the four
   concurrent slots in one round.
3. Lane E runs once every 4–6 rounds, in the flex slot.
4. Synthesis sessions take S1 in the gate round; the other slots run normally.

## 5. Prompt assembly

Concatenate, in this order:

1. `prompts/P00_common_rules.txt` (verbatim).
2. The lane template from `prompts/`, with placeholders filled:
   `{{ROUND}}`, `{{SLOT}}`, `{{TARGET_ID}}`, `{{SUBTASK}}`, `{{TASK}}`.
3. `== FRONTIER NOTE ==` followed by the current `frontier/<lane>.md`
   (the whole file; it is kept under about 2 pages).
4. `== TASK ==` followed by the round-specific instructions: one paragraph,
   plus explicit inputs.
5. `== ATTACHMENTS ==` followed by the list of attached files.

Always attach `01_PROBLEM_DOSSIER.md`. For lanes A and C, and for referee and
red-team sessions, also attach `tools/fibrekit.py`. Attach the cards and the
relevant report sections that the task names. **Never** paste whole earlier
reports inline: attach them, and point to section numbers.

`{{ROUND}}` is always two digits (`01`, `02`, …), so claim IDs read
`W4-R01-S1`.

Save the exact assembled prompt as `prompt.txt` in the round folder.

## 6. Session rules (web Pro)

- Use a new chat for every slot; never reuse a chat across rounds.
- Browsing is on only for lanes L and E and for referees checking citations.
- Allowed follow-up turns (at most four), each verbatim:
  - `Continue.`
  - `Please check step <n> of your argument in full detail, including all constants.`
  - `Please run the smallest numerical test that could falsify <claim> and report it.`
  - `Please write the RESULT CARD now, in the required format.`
- If a session asks a question, dots answers only from the package files. If
  the answer is not there, dots replies:
  `Decide yourself, state the assumption explicitly, and continue.`
  dots does not add mathematical hints.
- If the session stops without a card, send the last follow-up. If there is
  still no card, record the slot as INCOMPLETE and re-queue it once.

## 7. Verification and refereeing

| Claim type on target tier | Required before ACCEPTED |
|---|---|
| PROVED / CONDITIONAL / NEGATIVE STRUCTURAL on S or A | Codex replay of all numerics + two independent referee ACCEPTs (one cross-model when possible) |
| Same on B | Codex replay + one referee ACCEPT |
| FINITE | Independent Codex replay with a separate checker; a referee only if the encoding involves a non-trivial reduction |
| HEURISTIC, MEMO | No referee; recorded as is |
| Anything not mapped to a registered target | Recorded as DRIFT; no referee |

The referee prompt (`prompts/REFEREE.txt`) receives the full report, the card
and the dossier.

Card status lifecycle:

```
CANDIDATE → ACCEPTED | ACCEPTED_WITH_CORRECTIONS | UNJUSTIFIED | REJECTED
```

ACCEPTED_WITH_CORRECTIONS counts as accepted only after the corrected
statement has been re-checked by the second referee or by Codex numerics.

## 8. Card and ledger format

- Text card: the format in `P00_common_rules.txt`.
- JSON card: `schema/result_card.schema.json`; validate with
  `python3 -I tools/validate_card.py <card.json> targets.json`.
- Ledger mapping, so that later consolidation can absorb wave 4:

| Card field | Ledger field |
|---|---|
| `ledger.route` | `route` (`LOCAL_POSITIVITY` for lanes A, B, C; `META` for L, S and memos; `TOOLING` for X tooling; `POINTWISE` for E) |
| `claim_type` | `claim_type` (`NEGATIVE_STRUCTURAL` → `PROVED`, with polarity `NEGATIVE`; `MEMO` → `NONE`) |
| `referee.status` | `verification` (`REFEREED` once accepted; `INDEPENDENT_REPLAY` for verified FINITE) |
| `ledger.status` | `status` (accepted on the critical path → `SPINE_CANDIDATE`; accepted otherwise → `SUPPORTING`; rejected → `ABANDONED`; unregistered → `DRIFT`; tooling → `INFRA`) |

## 9. Frontier notes

Each lane has one frontier note, which is the only memory a fresh session gets
about the lane. It has exactly these sections:

1. **Accepted.** Statement and claim ID of every accepted result of the lane;
   one to three lines each.
2. **Under review.** Candidate claims with their current referee state.
3. **Failed or rejected approaches.** One line each: what was tried and why it
   failed. This is the do-not-repeat list.
4. **Open sub-questions.** Numbered; at most eight.
5. **Next suggested sub-task.**

Keep each note under about 2 pages. When it grows, roll older details into
one-line summaries with links. Only accepted results enter section 1.

## 10. Logs for the owner

- `ROUND_LOG.md`, one row per round:
  `| R | date | S1 | S2 | S3 | S4 | S5 | Codex | accepted | rejected | notes |`
- `DIGEST.md`, one block per day, at most 15 lines. It contains:
  - what was accepted;
  - what failed;
  - what is waiting for the owner;
  - what changed in target statuses.

## 11. Commits and CI

- Commit identity: GitHub noreply only (CI checks this).
- Before each push, run:
  - `python3 scripts/verify_public_repository.py`
  - `python3 scripts/privacy_scan.py --reject-domain gmail.com`
  - the identity check from `.github/workflows/verify.yml`
  - `python3 -I analysis/wave4/tools/test_fibrekit.py`
- No force-push, no history rewriting, no labels, no merges to `main`.

## 12. Escalation to the owner

dots pauses the affected lane and writes an ESCALATION block at the top of
`DIGEST.md` when any of these happens:

1. A card claims progress on N-FULL, Y-STRONG or Y-WEAK.
2. A card claims an error in a frozen result: V, A2, P1, L3, L4, SC,
   Theorem A, R(146) or Proposition H.
3. A session or the synthesis proposes changing a target statement.
4. A Codex computation needs more than twice its estimated budget, or more
   than 24 hours.
5. Two consecutive rounds produce only DRIFT or INCOMPLETE in some lane.

Other lanes continue while the owner decides.
