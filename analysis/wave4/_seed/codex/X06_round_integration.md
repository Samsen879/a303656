# X06 · Round integration (runs every round)

**Target:** TOOLING. **Starts:** R0, and runs every round.

## Per round

1. **Cards.**
   - For each slot folder, convert `card.md` to `card.json` (schema
     `_seed/schema/result_card.schema.json`).
   - Run `python3 -I analysis/wave4/tools/validate_card.py card.json analysis/wave4/targets.json`.
   - Fix only formatting. Never change content; flag content problems in the
     log.
2. **Replays.**
   - Run every command listed under "Numerical checks" in each card, and record
     the outputs in `replay.log`.
   - Set `verification` to `SELF_CHECK` if the session's own code reproduces,
     or `INDEPENDENT_REPLAY` if a separate X0n checker reproduces.
3. **DRIFT.** Mark any card whose target is not registered, or whose content
   does not address its sub-task, as `ledger.status = DRIFT`. Keep the files,
   and add one log line.
4. **PR.**
   - Open one PR per round, `wave4/RNN`, into `wave4/integration`.
   - Merge once the checks pass. Referee state stays inside `card.json` and
     does not block the merge.
5. **Frontier notes.**
   - Update `analysis/wave4/frontier/<lane>.md` with the five fixed sections
     (`04_ROUND_PROTOCOL.md` §9).
   - Only claims with referee status ACCEPTED, or ACCEPTED_WITH_CORRECTIONS
     after the re-check, enter "Accepted".
   - Rejected or UNJUSTIFIED claims enter "Failed or rejected approaches" as
     one line with the reason.
6. **Targets.**
   - Status changes take effect only after acceptance or a gate decision.
   - Re-render `02_TARGETS.md` with `tools/render_targets.py`.
7. **Logs.** Append the round row to `ROUND_LOG.md` and the daily block to
   `DIGEST.md`, with escalations at the top.

**Done when** (each round): all cards are validated, replays are logged, the PR
is merged, the frontier notes and logs are updated, and the SHA256SUMS of the
round folder are written.
