# R01 · X06 verification

The [intake manifest](../SHA256SUMS.intake) validates all 21 original
card, report, and code files. All five original JSON cards pass the live
validator. The original `SELF_CHECK` fields remain part of those archived
bytes. This record and [the sandbox receipts](REPLAY.jsonl) give the X06
disposition for each check. No slot receives card-wide
`INDEPENDENT_REPLAY`.

## Pins and custody

| Reference | Exact commit |
| --- | --- |
| Founder intake | `0e0e0d0c0b0cd9a020cc402cdb9650c1d95f4999` |
| Integration base | `f89ccb89c7afeb5302b2cb088a0ba002c3efb2ec` |
| X04, PR #3817 | `52b47a0e8cd369716cb5ee2d290e2f1c071312e6` |
| X05, PR #3818 | `4aaf53844391bc42c785eae06db3cec63f498714` |
| X01, PR #3819 | `7d2c9ea0f24c7683281d96dc2d377e95811590de` |
| X02, PR #3820 | `3691190b78033bc3a5ef940af8446fc70fea4f72` |
| Frozen W3 N2a | `eb24e40d765d1a0129b92f494878d22613a6d346` |

The four contributor heads were integrated by regular merge commits on
the founder branch. The X00 census input has SHA-256
`7c94c7a797a83574c09f9a090661590589db394baa9396d492583bee33eefc69`.
The frozen N2a card, report and checker hashes match the B0 intake
receipt, including checker SHA-256
`308b607019a92fbd90a9e534e086c7d2135f4b9e1af2017cd07860343ce8a57f`.
The S1/S2/S3 ZIP member audits verified 103, 101 and 22 listed files,
respectively. The review inspected ZIP member paths, sizes, types and
hashes before reading selected data members. The submitted S1–S5
executables were archived and were not run. The frozen W3 Python checker
was inspected and run in the sandbox in five separate modes.

X06 (Codex) performed these checks. The intake records 6 Pro as the
reporting model in all five cards. Each log entry records the reviewer,
method, exact command and input hashes, pinned sandbox image, UTC
start, elapsed seconds, exit and captured streams. Local Docker 29.9.2
used the documented X06 runner with no pulls during replay, no network,
no credentials injected, no host mounts, a read-only root, an
unprivileged user, 128 MiB memory, 5 CPU seconds and 20 wall seconds per
container, and 64 KiB per stream. After blocked preliminary attempts,
the original exits were kept. The successful coarser-bound scan used a
separately specified finer partition, and the first cubic work unit was
replaced by two smaller exact output units under the same limits.

## Per-check disposition

| Scope | Result |
| --- | --- |
| S1 census and conservative pair bound | **Independent pass.** 332,397 inert primes through `10^7`, 77,648 rounds, 53,393,428 ordered distinct pairs. Exact outward costs `0.892035` (all pairs) and `0.981198` (divisor aggregation). |
| S1 class controls and prefixes | **Independent pass.** Four exact first-round costs; all three Haar prefixes in each class for the four-prime native control, with 662,501 fixed assignments per class and final minima 7,429 / 6,350 / 6,350 / 7,417. Reproduced the `p=31` fixed-target contrast `0` versus `3/200`, the 7/19 combined bad mass `1/81`, and the out-of-cap prime 86,093,443 with both orders `3^16`. |
| S1 sharp schedule C | **Receipt arithmetic only.** The four archived intermediate tables assemble to the outward endpoints `0.305457 / 0.534760 / 0.626804 / 0.442877`. The target-orbit, exact-small and exterior/mixed tables were not rebuilt. The all-target adaptive-kernel maxima, arbitrary head order optimisation, and fixed-target full-panel witness runs remain author evidence. The full tail is open. |
| S2 native incidence | **Independent pass.** `p=127` counts 2/2/3, `p=19` partial count 3/27, full `p=7` zero line and 800 exact ordered-collision identity checks on six tiny primes. The full small-order witness set and other native grids in the report were not replayed. |
| S2 Wronskian and factor pins | **Independent pass** for the finite count of 34,051,653 degree/cell comparisons through 5,000 and the degree-five witness. **Certificate arithmetic pass** for the 49/81 factor bases (1,509 and 9,342 prime entries) and factor support for 1,588 and 10,237 supplied norms. The norms were used as pinned inputs. The Wronskian proof remains for mathematical referees. |
| S2 cubic grid | **Independent pass.** Direct reconstruction matched all 127,692 labelled cells over 3,547 primes through 473,899. Canonical SHA-256 `82f26cc63f03d27b30d3cddd966621f7c9c299cdf92c146cf0ebd878e217a89a`. |
| S2 frozen extended pool | **Receipt reconciliation only.** The two archived streams agree over 19,789 inert primes, 48 shards, 19,451,274 parent quotients and 144 exact first-witness/maxima comparisons. A fresh C++ pool run requires a supported reviewed runner. The full Python HNF/union computation exceeded the approved time budget by its recorded CPU requirement. |
| S3 memo controls | **Independent pass.** 187 six-order prefixes, altered-base nine-cell partition, odd multiset example, 500,000 odd LCMs through `10^6`, first Platt–Trudgian exception through 535,903, 898 scaling-seed choices and 1,116 Sun (iii) endpoint choices. Two high explicit representations verified by substitution. The inert 11-slot prefix replay stopped at exit 137. |
| S3 larger runs and scope | **Open numerical replay.** Full Q2 through `2^36`, full Q7 through 240 billion and the Sun relatives' full scans, Burns full search, and Q8 through `10^8` remain author receipts. The documented multigigabyte bitmaps exceed the container budget. The calculated Sun (iii) endpoint alone supplies no firstness check. Altered-base and other-conjecture claims are DRIFT for A303656. The slot is a LIT MEMO. |
| S4 mixed 315 certificate | **Independent pass.** 33 directions, arbitrary zero-target control, 528 points, 26 small inert primes and 19 composite-support blocks. All 28 residual margins match, with class minima 3 / 52 / 48 / 5. The other structural scopes and their full numerical suite remain for review. |
| S4 bounded-order catalogues | **Independent pass.** All odd orders through 32,767, 3,147 forward and 3,140 reverse, with 2,493 overlapping. Both canonical row hashes match. The 3,794-prime mixed search remains open. |
| S5 frozen W3-N2a | **Frozen replay passes R1–R5.** Separate X06 controls pass for the full-power projection and lift countercontrols, 31051 intercepts, nine/ten-prime fixed rows, two subgrid tilings with full native escape, and the frozen 18-prime density fraction and 0/1/280 row counts. |
| S5 new scopes | **Pending.** Separate checks reproduced all 7,800,716 five-group target choices, 49,815 phases, and 313,600 / 8,780,800 prefix shapes. All 1,771 triples and four modular resultant fingerprints at 31051 also matched. Other lemma-specific numerical obligations and mathematical review remain open. The single B0 verdict is ACCEPT WITH CORRECTIONS for original W3-N2a with its complete real full-layer hypothesis. It does not transfer to general B1 or to new S5 assertions. |

Initial pair work units 11, 15 and 20 hit exit 137. The initial cubic
work unit exceeded the captured-output cap. The first divisor harness
attempt failed at startup on a Python cache decorator and the corrected
runner inputs were repinned. The inert LIT prefix exit 137 remains
unresolved. No sandbox limit was raised.

B0's observed research window was **19m17s** (07:16:08–07:35:25 UTC)
against a 90-minute goal. The intake records a completed delivery with
no artificial waiting. This is a documented timing exception. X06's
verification is a separate clock.

S1/S2 remain PENDING at 0/2 mathematical referees. S4 and the new S5
scopes remain PENDING at 0/1. S3 requires no referee. (N), general B1,
and every target registry status remain unchanged. The owner is
notified of S1's conditional global discussion and S1/S4's restricted
browsing/source-link deviation. Keep the global extension paused
pending owner review. No citation is independently verified by these
numerical checks. No frozen theorem reversal was identified.

## Reproduce

From the repository root, run the receipt verifier. To rerun a selected
check, stage its reviewed inputs into a fresh folder and use the example
below. The runner requires the pinned local image already present.

```sh
d=analysis/wave4/rounds/R01/X06
python3 -I "$d/verify_receipts.py"
python3 -I "$d/audit_archives.py"
scratch=$(mktemp -d)
python3 -I "$d/prepare_inputs.py" "$scratch/staged"
python3 -I "$d/run_checks.py" "$d/review.json" "$scratch/staged" mixed315-zero
python3 -I analysis/wave4/codex/X06/round_tools.py verify-seal analysis/wave4/rounds/R01
```

The full review includes recorded failed attempts. Supply check IDs to
select a family or individual command. The staged SHA-256 pins are
checked again at each launch.

=== TASK CARD ===
Task: X06 · Round integration
Result (one sentence): R01 originals and four contributor heads are preserved, with bounded independent controls, a referee queue and a sealed round.
Exact scope computed or checked: Five archived slots, S1 finite bounds and native prefixes, S2 incidence and cubic grids, S3 memo controls, S4 mixed 315 certificate and catalogues, and frozen B0 controls.
Certificates and independent checks: 670 indexed sandbox attempts, exact receipt aggregates, 21 intake hashes, five valid cards, and the R01 SHA256SUMS seal.
Mismatches / failures / UNKNOWN items: Sharp S1 ingredients, a fresh S2 extended-pool run, larger S3 scans, some S4/S5 scope-specific checks and all external citations remain open. S1/S2/S4 and new S5 scopes remain PENDING. B0 took 19m17s.
How to verify (one command): python3 -I analysis/wave4/rounds/R01/X06/verify_receipts.py
Cost (wall clock, peak memory): 18m03s wall for verification including setup through the final sandbox receipt. Peak memory was unmeasured. Each sandbox was capped at 128 MiB.
Out-of-scope leads (at most 3 lines): S1 global tail, S4 mixed search, general B1 and (N) remain open.
=== END CARD ===
