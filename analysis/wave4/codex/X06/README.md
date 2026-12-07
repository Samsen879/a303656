# X06 · Round integration

Round 0 delivers tooling and a synthetic arithmetic fixture. Use a fresh staging
copy for each verification attempt. The coordinator owns live prompts, plans,
and digest publication. The frozen seed and the live Wave 4 working files are
inputs to this exercise.

## Convert and validate a slot

From the repository root, set `X06=analysis/wave4/codex/X06`. The slot command
takes the staging slot, metadata from the coordinator and verifier, the target
registry, and a review file maintained by the verifier.

```sh
python3 -I "$X06/round_tools.py" slot "$slot" "$metadata" \
  analysis/wave4/targets.json "$review"
```

Keep the supplied `card.md` and `report.md`. For the staging `card.md`, extract
the standalone P00 result card and retain the field order and wording. Format
the **Depends on** field as an object with arrays `prs`, `claims`, `repo`
and `external`. Format **Numerical checks done** as an array of objects with
`what`, `command` and `result` strings. Use empty arrays where the source
contains no items. Resolve ambiguous dependencies, missing commands and other
content issues with the coordinator and record them in the log. The converter
preserves multiline statements and hypotheses as single array items. The
metadata supplies actual session, referee and ledger fields. The live schema
validator runs before any replay and again on the final card. Validator
diagnostics identify formatting and content problems. Keep the source and log
when validation fails.

Use the review's `assignment` array for the planned lane, sub-task and target.
Use `drift_reason` for an explicit reviewer finding that the card's content
does not address its sub-task. An unregistered target, assignment mismatch or
reviewer finding marks `ledger.status` as `DRIFT` and produces one DRIFT
event. Keep the files and exclude DRIFT from referee queues, accepted frontier
entries and target changes. Replay authorization is evaluated independently.

## Review and replay

Use [the fixture review](fixtures/review.json) as the review format. Before
creating an approval, inspect the command, arguments, entry point, imports and
all input files. Hash the exact bytes reviewed and record the expected stdout
including its trailing newline. Confirm that this output corresponds to the
card's stated result. Record a reviewer for each check. Use a JSON `null`
entry for each blocked or unreviewed check. Keep the review outside the
submission's control.

The runner accepts `python3 -I code/<entry-point>` with literal arguments.
Shell syntax is never interpreted. Unsupported commands require a separately
inspected, sandbox-compatible replay and an explicit workflow deviation in
the round log. For `INDEPENDENT_REPLAY`, provide `checker_command` and list
only the independently written checker's reviewed inputs. The verifier
confirms that this checker shares no implementation with the original and
checks the same result. For `SELF_CHECK`, use the card's reviewed code.
All checks must reproduce for a card-wide replay status. Mixed successful
methods yield `SELF_CHECK`. A blocked or failed check yields `NONE`, with
command, outcome and available output in the JSON Lines `replay.log`.
The slot command exits 1 for incomplete replay and 2 for invalid input or a
tooling error. Keep each attempt's log.

Prepare the pinned image once before running the fixture or replay.

```sh
docker pull python@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016
python3 -I analysis/wave4/codex/X06/test_round_tools.py
```

The runner uses local Docker with pulling disabled at execution time. It
streams at most 4 MiB of reviewed inputs into an 8 MiB container tmpfs, with
no host mounts or network, a read-only root filesystem, an unprivileged user,
dropped capabilities and no new privileges. It limits memory to 128 MiB,
CPU to one core with a process CPU limit of five seconds, processes to 16,
wall time to 20 seconds, and captured output to 64 KiB per stream. Sandbox
startup failure is logged. Each attempt uses a fresh container and removes
it when the command exits or times out.

## Seal and open a round PR

After finalizing cards and replay logs, seal the staged round folder. Use a
fresh reviewed seal if any file changes.

```sh
python3 -I "$X06/round_tools.py" seal "$round_dir"
python3 -I "$X06/round_tools.py" verify-seal "$round_dir"
(cd "$round_dir" && sha256sum --strict -c SHA256SUMS)
```

For an actual round, use one `wave4/RNN` branch from the intended
`wave4/integration` revision. Inspect the exact diff and check the frozen seed,
the seal and the cards. Run the public repository verifier, Gmail privacy
scan, identity gate from `.github/workflows/verify.yml`, and live fibrekit
regression suite as specified in protocol §11. Commit with GitHub noreply,
push the round branch without force, and open its single PR against
`wave4/integration`. Include verification outcomes, blocked checks,
DRIFT/INCOMPLETE slots, escalations, seal verification and the task card.
Confirm the base, head and required checks before merging. Referee state
remains in the card and is separate from the PR checks. Record any
workflow deviation. This R0 implementation uses the X06 branch and an
implementation PR.

## Frontier, targets and owner logs

Keep the [five frontier sections](templates/frontier.md), in sequence, for
each live lane. Enter statements with claim IDs in **Accepted** for
`ACCEPTED`, or for `ACCEPTED_WITH_CORRECTIONS` after a second referee or
Codex numerical re-check. Confirm §7 replay and referee requirements for
the claim type and target tier. Keep candidates and corrections awaiting
re-check in **Under review**. Give `REJECTED` and `UNJUSTIFIED` claims one
line each in **Failed or rejected approaches** with the reason. Number at
most eight open sub-questions and keep each lane note under about two pages.

A suggested status in a card is a proposal. Apply a registry status change
only with qualifying acceptance or a gate decision, including the target's
own acceptance conditions. Refer any proposed target statement change to
the owner and apply it only through an owner-approved gate decision. Re-render
using `python3 -I analysis/wave4/tools/render_targets.py TARGETS OUTPUT` and
review the JSON and rendered diff together. Escalate claims of progress on
N-FULL, Y-STRONG or Y-WEAK, claimed errors in frozen results, budget overruns,
and two consecutive rounds of DRIFT or INCOMPLETE in a lane under §12.
Pause the affected lane pending the owner's decision.

Prepare one [round log row](templates/round-log.md) and one daily
[digest block](templates/digest.md) of at most 15 lines for the coordinator.
Put pending escalations at the top of the digest. Include accepted claims,
failures, owner decisions needed, and authorized target status changes.

=== TASK CARD ===
Task: X06 · Round integration
Result (one sentence): Round 0 delivers card validation, reviewed sandbox replay, DRIFT logging, round checksums, and integration procedures and templates.
Exact scope computed or checked: Synthetic R00 arithmetic fixture plus seed, schema, and repository checks on the pinned integration base.
Certificates and independent checks: Separate fixture checker, replay log assertions, and SHA256SUMS checked by X06 and sha256sum.
Mismatches / failures / UNKNOWN items: The fixture covers the supported Python replay format. Other commands require manual reviewed sandbox handling.
How to verify (one command): python3 -I analysis/wave4/codex/X06/test_round_tools.py
Cost (wall clock, peak memory): 7.24 s wall, 16,768 KiB peak child RSS for the fixture suite (host measurement).
Out-of-scope leads (at most 3 lines): None.
=== END CARD ===
