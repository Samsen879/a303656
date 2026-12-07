# Wave 4 · Gates, kill rules and stop conditions

Decisions at gates follow the rules written here. Invested effort is not a
reason to continue. The synthesis session (`prompts/SYNTHESIS_GATE.txt`)
applies these rules and writes `analysis/wave4/gates/G<n>.md`.

**Approval.**

- G0, G1 and G2 decisions take effect 12 hours after posting unless the owner
  vetoes or edits them.
- G3 and G4 decisions, and every STOP or PUSH decision, need explicit owner
  approval.
- Escalations (`04_ROUND_PROTOCOL.md` §12) always wait for the owner.

**Quantities used below.**

- **Accepted** means the referee requirements of `04_ROUND_PROTOCOL.md` §7
  are met.
- **Inflation** `ι_k` = (measured `E_{P_{k−1}}[α_k²]` minus the diagonal) /
  `M(k)²`, taken from X02 for a given coordinate order and `δ` schedule.

---

## G0 · end of R0 (setup)

All of the following must hold before any Pro session is spent:

1. The seed is committed at `analysis/wave4/_seed/`, and its `SHA256SUMS`
   verifies.
2. `python3 -I analysis/wave4/tools/test_fibrekit.py` prints `ALL PASS`.
3. X00 delivers its core module and tests (`codex/X00_fibrekit.md`, part 1).
4. The four R1 prompts are assembled, saved as `prompt.txt`, and pass a dry
   read by dots.

If any item fails: fix it first. Do not start R1.

## G1 · after R6 (is the main bet standing?)

**Inputs:**

- LIT memo and verdict;
- D-CRIT and D-INC cards with referee states;
- SIM report (X02);
- INC-CENSUS (X01);
- EQBASE status;
- first X03 results;
- the B0 referee of N2a.

| Case | Condition | Decision |
|---|---|---|
| G1-a confirmed | D-CRIT ACCEPTED (corrections allowed), and some coordinate order and `δ` schedule in SIM give `ι_k ≤ 3` for every round beyond the head | Phase 2 with A at 2 slots plus first claim on the flex slot. Sub-tasks A3 → A4 → A5. |
| G1-b doubtful | D-CRIT stated, but `ι_k` grows with `k` for every tried order | Lane A gets R7–R8 for repairs (A3 variants: prime-power order, exact conditioning on shared small primes, weighted distortion). If there is still no order with bounded `ι_k` at R8, A drops to 1 slot and the synthesis considers an early G3. |
| G1-c literature decides | LIT finds (N) proved, disproved, or equivalent to a known theorem or known open problem | Escalate; the owner re-plans before R7. |
| G1-d cover found | X03 or lane C finds a native cover | Escalate. C3 (converse verification) and an independent Codex check take priority; lane A pauses until verification. |
| G1-e criterion not formulable | D-CRIT has no explicit `Φ_k` after three sessions | Lane A drops to 1 slot (A2, A8 only). Lane B gets one B1 attempt. Run G3 early at R12. |

**Other G1 rulings:**

- Lane L closes after the LIT memo is spot-checked; later it gets targeted
  questions only.
- Lemmas from B0 that lane A can use move to `frontier/A.md`. DESCENT goes on
  HOLD unless B0 judged B1 within reach.
- E runs its first memo in R5 or R6.

## G2 · after R12 (is D-TAIL in sight?)

| Case | Condition | Decision |
|---|---|---|
| G2-a | D-TAIL already ACCEPTED | Start Phase 3 early: A6 (head) plus A7. |
| G2-b | D-CORR ACCEPTED, and D-ARITH ACCEPTED at least in a labelled conditional (GRH) form | 2 A slots on A5 (target D-TAIL by R18); 1 slot on A6 head design; N-COND drafting allowed. |
| G2-c | D-CORR or D-ARITH only CANDIDATE, under review | Keep 2 A slots to R18; no new lanes; referees first. |
| G2-d | No Tier-A sub-target accepted | Lane A to 1 slot; start the write-up path (W session, below). G3 will probably decide CONSOLIDATE or STOP. |

## G3 · after R18 (push, consolidate or stop)

| Decision | Condition | Phase 3 content |
|---|---|---|
| PUSH | D-TAIL ACCEPTED by two referees, and a certified head scheme (A6) exists whose Codex cost estimate fits the budget | A at 2–3 slots on A6 and A7; referees; Codex X05 at full capacity |
| CONSOLIDATE | At least one of D-CRIT+D-INC, D-TAIL, N-COND or R-FAMILY accepted, but the N-FULL path is not feasible | 1 slot for manuscript integration (W session), 1–2 slots to strengthen (N-COND, R-FAMILY), referees; stop after R30 or earlier |
| STOP | No Tier-A target accepted; or the LIT verdict places (N) at least as hard as a recognized open problem and SIM evidence is negative | Final report and handoff note; wave 4 pauses |

## G4 · after R30 (closure)

- **If an N-FULL candidate exists:** freeze it. Build an external-review
  package (statement, proof, certificates, replay commands). The owner seeks
  human review. Attack lanes stop until that review returns.
- **Otherwise:** finish the manuscript and the handoff note. The owner decides
  whether to keep a maintenance cadence of one referee and one lane-A session
  per day.

## W session (write-up)

When CONSOLIDATE or STOP is chosen, one slot per round produces, in English:

- the updated manuscript (the wave 3 W conditional theorem, Proposition H, and
  every accepted wave 4 result);
- a two-page "state of (N)" note.

Both must cite the claim IDs and their referee cards.

---

## Lane kill rules (apply every round)

| Rule | Trigger | Effect |
|---|---|---|
| K1 | Two consecutive rounds in which a lane produces no accepted claim and no claim under review tied to its targets. Lane A in Phase 1 gets three rounds. | Lane on HOLD (0 slots) until the next gate |
| K2 | The same approach is rejected twice | Archived in "Failed or rejected approaches"; it may return only with a new idea stated in the prompt |
| K3 | Two consecutive DRIFT outputs from one lane | dots rewrites the lane template and logs the change before the next session |
| K4 | One sub-task takes three sessions without a candidate claim | The sub-task stops; the synthesis decides at the next gate |
| K5 | A Codex task exceeds twice its estimate, or 24 hours | The task pauses; escalate |

## Program stop conditions

1. N-FULL or Y-STRONG is accepted. Attack lanes stop; verification and
   write-up start; the owner seeks human review.
2. A human reviewer finds a fatal error in A2 or V. Everything that depends on
   them pauses, and the owner re-plans.
3. G3 decides STOP.
4. The owner decides to stop.
