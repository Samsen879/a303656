# R02 · X06 verification

The attached 16,058,099-byte ZIP had SHA-256
`4f863aa751c8c5bd8cc295e885b625b264630d585606e6078da102a66925b8b8`.
The intake commit archived its 25 files from validated paths. All 15
originals and the intake manifest are byte-identical. The attachment's
completion-state plan is preserved in [plan.intake.json](plan.intake.json).
The canonical plan is the pinned dispatch version, so all six entries of
the existing dispatch manifest still verify. The integration base is
`9f29a785f7bc03297738410e5e9d609a0dedf71a`. PR #3823's exact head
`62b28c126f5915ba66bddd17b1794ae9f6a3714e` is a merge ancestor.
All five JSON cards passed the live validator.

X06 inspected nested ZIP paths, entry types and internal hashes.
The attachment and intake notes supplied mathematical inputs and proposed
checks. The direct R02 request determined which work was authorized.
The nested author programs were left archived. Separate X06 code ran
through the documented runner using the pinned Python image, no network,
credentials or host mounts, 128 MiB memory, five CPU seconds, twenty wall
seconds and 64 KiB per output stream. The [receipt log](REPLAY.jsonl)
records each command, source SHA-256, reviewer, method, image, time, exit
and output. All 14 bounded commands returned zero. One is exact receipt
arithmetic. The other 13 are independent finite controls.

| Slot | Reproduced scope | Open or blocked scope |
| --- | --- | --- |
| S1 · D-CORR | Reconstructed the native fibres and actual kernels for the fixed-target distortions. The product comparisons give 21/17 and 223/208. The common-digit singleton yields absolute factor 729/7 relative to the Haar product of the masses, and the singular actual-marginal ratio reaches 648. | The 26,696,714-pair C++ panel, full stress panels, optimization and other author sweeps were held as heavy replay. The weighted untruncated tail remains open. |
| S2 · D-ARITH | All 217 bounded top-3 candidates, three exact order certificates, both scoped rational upper endpoints, and 172 exponents with two modular nonidentity tests each. | The remaining sieve/packing/primitive-bucket controls and general effective tail have no X06 replay in this round. Global assembly remains held. |
| S3 · referee on R01 S1 | Direct recomputation gives 13/12 in the conditional example and 16/9 for two shared blocks. Exact assembly of the reported component numbers yields 0.305409 / 0.534732 / 0.626787 / 0.442877. The existing sealed R01 aggregate verifier also passed. | The four bounds check is receipt arithmetic. The referee's full new certificate generation and the original sharp intermediate tables have no new X06 run. R01 S1 §10 remains on owner hold. |
| S4 · referee on R01 S2 | Direct gcd 56 in both orientations rules out an ascending native 3×9 candidate. At p=43 the fixed target z=3 shifts the cubic label table and changes the named cell from 2 to 3. | Full native layers, Wronskian, high-rank and labelled-grid suites were not rerun here. Extended HNF/C++ coverage remains archived receipt evidence. |
| S5 · D-INC red team | p=19 full/projected/section/block counts 5/4/3/2 and a three-hit partial layer, p=127 two nonzero witnesses and a zero line, p=4051 two 2/125 witnesses with the same fixed target, and p=1459 all 5,832 fixed nonzero targets in the four parity classes with forward occupancy 27/27. The reverse occupancy control also matched. For the two tested 3×27 parents, the long-side canonical single-trit checks covered 12 and 84 three-hit atoms. | The full native panel, large determinant and product-section counts, all-prime reductions and higher-rank extensions remain author evidence or open. The tested controls distinguish uniform full layers, actual last rounds, prescribed pins and existential projections. |

No card-wide independent replay is recorded. S1 and S2 are pending
mathematical review. S3 and S4 each record the first scoped OpenAI ACCEPT
on the corresponding R01 claim, with the second, cross-model referee
outstanding. The S5 red-team contribution supplies no vote. No A/S
acceptance or target update was made. (N) remains open. X06 did not
independently verify external citations.

Reproduce the archived receipt and member checks from the repository root.

```sh
d=analysis/wave4/rounds/R02/X06
python3 -I "$d/verify_receipts.py"
python3 -I "$d/audit_archives.py"
python3 -I "$d/run_checks.py" "$d/review.json" "$d" s3_common
python3 -I analysis/wave4/codex/X06/round_tools.py verify-seal analysis/wave4/rounds/R02
```

=== TASK CARD ===
Task: X06 · Round integration
Result (one sentence): R02 preserves the pinned intake and contributor head, records bounded finite controls and first referee votes, and seals the round.
Exact scope computed or checked: 25 attached files, 15 originals, five cards, four nested manifests, 13 independent controls and one receipt arithmetic check.
Certificates and independent checks: Exact fixed-target moments, top-3 order certificates and rationals, labelled-grid and occupancy controls, and dispatch, intake and round SHA256 manifests.
Mismatches / failures / UNKNOWN items: Heavy author replays and held global work remain open. R01 D-CRIT and D-INC each have one of two referee votes. S5 supplies no vote.
How to verify (one command): python3 -I analysis/wave4/rounds/R02/X06/verify_receipts.py
Cost (wall clock, peak memory): 2m53s verification including intake setup. Peak memory unmeasured. Each sandbox was capped at 128 MiB and five CPU seconds.
Out-of-scope leads (at most 3 lines): Held global extension, general effective tail and (N) remain open.
=== END CARD ===
