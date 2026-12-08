# R05 X06 verification

**Escalation.** S4 computational output remains quarantined for the owner after the intake-reported 240-billion-scan G2 proxy overrun. It was not consumed by any checker. The separate paper memo supplies a literature comparison only. Exact pointwise endpoint coverage remains unverified. The S5 referee's reported 7,800,716-label replay is archival and supplied no X06 evidence.

## Intake and custody

- Base `694ff99b521e1af2af843942ad4f29b334addb31`. Validated the 420729-byte attachment against SHA-256 `62c407e25b96bd28a829b3eaf93a7bbccfd92f2429a34b0950f2aca26fd32395`.
- Audited all 38 outer members as unique, scoped regular files, totaling 1,065,151 uncompressed bytes. Added 23 missing intake paths. Fourteen bundled frozen reference, dispatch and prompt files matched the base bytes. The mutable bundled digest differed (SHA-256 `2c7b8f20fc331823d80ebf44be4a6a232aaa8eb8d2b49d9b5818c914d7003b56`) and served only as a comparison for the HKT entry.
- All 15 original hashes, six dispatch hashes and five card schemas passed. The intake and its conversation receipts are preserved byte-exact.
- Excluded opaque artifact `W4-R05-S4-verifiers.zip`. Intake records 438817 bytes and SHA-256 `c4aa1868c661441c4e73d8b00ef2f9dd7a77a580d51496c25739b61befde5bd3` with separate coordinator custody. Its bytes were absent from the attachment, so X06 did not independently hash or inspect it.

## Independent checks and remaining scope

| Slot | Verified component | Remaining scope and referee state |
|---|---|---|
| S1 | Three exact margins from the quoted bounds, including the conditional count allowance `2257747/68890500000`. | First ACCEPT WITH CORRECTIONS on R04 D-ARITH. Correction scope awaits a separate recheck and second referee. Quoted premises and mixed G6 were not recomputed. |
| S2 | 60 small scalar splits, two CRT triples with repeated prime factors, two native log valuations (1 and 2, cofactor 1), 4,000 integer cofactor maxima and four rationally enclosed cutoff signs. | Tier A 0/2. The general scalar proof, growing depth and cutoff applicability await referees. The finite examples do not establish a global inequality for native primes. |
| S3 | Both (p_*) label-to-phase assignments, crossed hits only at 29 and 209, explicit residue mismatch at 134, and 54 versus 0 survivors over the 144 unit phases on the fixed 11-head table. | First ACCEPT WITH CORRECTIONS on R04 fixed mixed-315 only. General EQBASE, parity-10 equality and larger searches remain unreplayed. |
| S4 | Custody and schema only. | Computational claims quarantined, zero replay attempts. The literature comparison has no independently verified endpoint or citation. |
| S5 | Empty-lower-family negative control with three double-active top primes. On the fixed targets, full phase counts are 15/15 and 15/15 for the two added-prime cases, and 59/75 for the base case even though both axial sections are 15/15. | Full-layer premise remains required. First ACCEPT WITH CORRECTIONS on R01 expanded DESCENT only. The frozen W3-N2a B0 verdict is unchanged. The large reported replay was not attempted. General DESCENT remains PARTIAL. |

X06 supplies no mathematical referee vote. No claim was accepted or promoted and the target registry is unchanged. There is no card-wide independent replay claim. No external citation was independently checked.

## Receipt verification

The nine runs used separately written exact checkers. Only those checker bytes entered the established isolated runner. No author code was executed. The runner had no network, credentials or host mounts, with 128 MiB memory, 5 CPU seconds and 20 wall seconds per run. The verification phase was capped at 30 minutes. Every attempted check exited zero. The execution log records exact commands, UTC starts, image and source pins, times, exit codes and output.

```sh
d=analysis/wave4/rounds/R05/X06
python3 -I "$d/verify_receipts.py"
python3 -I "$d/run_checks.py" "$d/review.json" "$d"
python3 -I analysis/wave4/codex/X06/round_tools.py verify-seal analysis/wave4/rounds/R05
```

=== TASK CARD ===
Task: X06 · R05 bounded independent replay and one archival PR
Result (one sentence): R05 preserves the five intakes and registers nine bounded exact checks for coordinator review.
Exact scope computed or checked: 38 outer entries audited, 14 pinned comparisons, 15 byte-exact originals, six dispatch hashes and five valid cards.
Certificates and independent checks: S1 rational margins, S2 splits/valuations/cofactor, S3 phase pairing and 54/0, S5 full-layer premise and 15/15, 15/15, 59/75.
Mismatches / failures / UNKNOWN items: All nine component runs exited zero. S4 is quarantined. Mixed G6, parity-10 equality, global proofs and the large S5 replay remain unreplayed.
How to verify (one command): python3 -I analysis/wave4/rounds/R05/X06/verify_receipts.py
Cost (wall clock, peak memory): 30 s from first run launch to last receipt, 3m56s including intake and checker preparation. Peak memory unmeasured. Per-attempt caps 128 MiB, 5 CPU s and 20 wall s.
Out-of-scope leads (at most 3 lines): Existing owner holds, mathematical referee review and general DESCENT remain open.
=== END CARD ===
