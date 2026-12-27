# R06 X06 bounded checks

**Owner holds.** Existing holds on A5, conditional global substitutions and opaque prior evidence remain in force. This archive records intake and exact bounded checks. No gate, promotion, registry update or new mathematical referee vote is included.

## Custody

The 231879-byte intake ZIP matched SHA-256 `7eb73f056357628dc261f3a5b268b806e9b4cf6b3051702eeb694d57bb480698`. All 38 unique entries were audited as regular scoped files. Thirteen supplied seed, reference-tool and dispatch files matched the pinned repository bytes. Twelve originals, four normalized cards, the receipts, intake and its manifest were preserved byte-exact. All four schemas and both manifests passed. The five reference-only/X03 files were excluded.

S4's normalized short subtask alias `REF-EQBASE-CORR` denotes the report's `REF-EQBASE-CORRECTION`. It rechecks W4-R05-S3's correction to W4-R04-S4. The correction recheck adds zero referee votes.

## Component receipts

| Scope | Independently verified | Pending or unreplayed |
|---|---|---|
| S1 D-ARITH | Exact 128-term rational log intervals for endpoint depths 25 and 35, with caps, errors and resulting layer cutoffs 78 and 104. | General intermediate-depth proof and other author checks. The author reports a 22.431 s complete run. X06 did not run it. Tier A 0/2. |
| S2 R-FAMILY | At parity (0,1) and fixed labels (0,10,20,20) on (7,11,31,71), periods give a 105 by 15 torus. Kernels are {7} and {7,31}, joint {7}. All 1,575 points yield 872 avoiders on exactly six mod-(3,3) seeds. All nine seeds, all fifteen rows and the centered unit split 17+11 of 48 checked. | General kernel proof and scope of infinite subfamilies. Tier A 0/2. |
| S3 D-ARITH referee | Two named primes have m=1 and exact depths 1 and 2, both error digit 2. Both signed twists fail the intended guard. The Q=5 toy example gives proper bound 5 and an inapplicable refined bound 3. | First ACCEPT on R05 S2 brings it to 1/2. Full earlier proof and remaining numerical panel await review. |
| S4 EQBASE correction | At the fixed p-star, each corrected label hits its four listed phases, and the crossed pairings hit only 29 and 209. Full order-factor screen and fixed 11-head 54/0 over 144 unit phases passed. | Zero additional votes. Parity-10 equality, coupling exemplars, larger panels and general EQBASE were not replayed. |

## X03 fixed default N=3465

The reference bundle was a first-result candidate. The separately written checker recomputed the exact gcd of `9^3465-1` and `25^3465-1` as `67432891366981272208804931905977154764648501356852250248`. Trial division and reconstruction gave 24 distinct prime factors, with exactly 18 inert primes greater than 3. The final receipt records those primes, their two orbit lengths and all four fibre maxima in order 00, 01, 10, 11.

A packed carry-free cyclic convolution counts each sum in the native torus. Both native periods divide 3465, so each native fibre has the same density upon lifting to the fixed common period. Summing each prime's maximum fibre density bounds the bad union for every fixed target table. The exact sums are `169402/266805`, `2133958/2401245`, `1652/1815`, and `1774706/2401245`. Each is below 1, giving no cover in the fixed scope. This computation uses no SAT, extension or additional period search.

Two preliminary X03 runs exited 1. The first checker incorrectly expected 25 distinct factors. The second confused the largest single-axis order, 1155, with the largest native joint lcm, 3465, attained at 34651. The corrected run exited 0 and matched all four candidate sums. The failed receipts retain their source pins, and the verifier reconstructs both earlier assertions from the final source.

## Replay

The documented X06 runner used its pinned image, no network, credentials or host mounts, 128 MiB, 5 CPU seconds and 20 wall seconds per invocation. No author verifier ran. The JSONL records exact commands, checker hashes, UTC starts, elapsed time, exit status and output. Seven checks passed after the two checker corrections, within the 30 min verification phase. Peak memory was unmeasured. No card-wide independent replay is claimed.

```sh
d=analysis/wave4/rounds/R06/X06
python3 -I "$d/verify_receipts.py"
python3 -I "$d/run_checks.py" "$d/review.json" "$d" s1_log s2_kernel s3_guards s4_pairing s4_head s4_order x03_fixed_3465_final
python3 -I analysis/wave4/codex/X06/round_tools.py verify-seal analysis/wave4/rounds/R06
```

=== TASK CARD ===
Task: X06 · R06 bounded independent checks and archival PR
Result (one sentence): R06 preserves the four intakes and records seven successful component checks, including the independently derived fixed N=3465 calibration.
Exact scope computed or checked: 38 ZIP entries, 13 pinned comparisons, 12 byte-exact originals, four valid cards, and the fixed checks above.
Certificates and independent checks: exact rational endpoint logs, 1,575-point torus projection, m=1 and guard/Q=5 controls, p-star and 54/0, and four exact fibre sums.
Mismatches / failures / UNKNOWN items: two corrected X03 checker assertions exited 1. General proofs, parity-10 equality and larger numerical panels remain pending.
How to verify (one command): python3 -I analysis/wave4/rounds/R06/X06/verify_receipts.py
Cost (wall clock, peak memory): per-invocation elapsed seconds in REPLAY.jsonl. Peak memory unmeasured. Caps 128 MiB, 5 CPU seconds, 20 wall seconds, and 30 minutes total verification.
Out-of-scope leads (at most 3 lines): Existing holds, referee review and general (N) remain open.
=== END CARD ===
