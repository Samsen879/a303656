# Original D-13 fixed-U j=10 (1,17), final lease from clip 15704

The preflight holds one ZIP open at a time. It streams each archive and
its manifest members, then verifies every live receipt in original order.
It checks the wrapper hash, both stream commitments, per-mask arithmetic,
packed annotations, geometric endpoints, predecessor folds and block 31.
The prior seam index is checked against the reconstructed boundaries and
range digests through clip 5359 after verifying that prefix. The sixth through
sixteenth archives are fully streamed. Each embedded prior-authentication
proof is compared with the independently replayed prefix. No archived native clips are regenerated.

The 900-second guard begins before archive authentication. The lease
uses the largest measured batch of the most recent audited wave,
including the packed endpoints, with a 25 percent margin and a
60-second reserve under an 840-second projection. The first 40 clips
recalibrate the same frozen plan under the same clock. Batches remain
admissible only under the measured safety margin and RSS caps.
The plan covers exactly [15704,16001) if admitted. Its 297 clips
are charged as 38 batches. The last batch contains only the original
shortened clip 16000, with 213,650,946,234 candidate positions.

For each new clip the two native quotient engines compare terminal bytes
and numeric per-mask products. Packed C++ compares the opening and last
sealed clip. When the last clip precedes the planned closing clip, the
packed comparison may use the terminal bytes retained from the live run
and record a SHA-bound sidecar.

The preflight process has a 96 MiB address-space cap and exits before
the native worker. The coordinator is capped at 48 MiB. One worker
and its one active native child each have a 112 MiB cap.

## Cold normal and omission replay

Extract the raw evidence ZIP for this replay. The separate source ZIP
contains only the replay scripts and documentation. Set these variables to the sixteen immutable
predecessor archives.

| Variable | SHA-256 |
|---|---|
| prior | 54fe66eb9048515bbac772400c9e99f2a5c01e3a8063b360484214b2690beb76 |
| second | c21ab37df327e94c4cf96954893d7c135ff7d7b14c841c0f446e7a28beb354e9 |
| third | dada96fc56e315f3b5f30ab61ff264f88fc3478769f28cd3d32f655b3539c316 |
| fourth | af2a059f8081094fe9f4c6e418f00639287e5f469d49193a844495b71c9449cc |
| fifth | e697665f32bc81d7a4db773e9552aac9dc22d658085c62dae411f926f180cb30 |
| sixth | fa3743964308af4f35e3ff38af36f7800c268a3161eb3089986b36a420c5f058 |
| seventh | 4148341e794f12c1bfd028adffd80f0fe2a2026876ec5926448c2fca9177398f |
| eighth | de593480b7168d7fc179b4cc0e6abc1e7115646011a16d563e9b293d16cd6722 |
| ninth | 88ee6e10eddeb1d4054294925c22db2e869823b1617017217df72ae366021a90 |
| tenth | 9c22f0f29c679e0a0be06fd14c26894b19c7e91cdbcc37cbf4b9a477189bd065 |
| eleventh | 895c9d9949dd7b936b04d035aec32e956edcfd14145212d193cf0b633b0f9394 |
| twelfth | 1f520e828e69682c87fafa22809e04ba28cda6f34a06e529cf1e8d149c559553 |
| thirteenth | 1d14c83f5a7bd1154278105889a4bf685c7a6cadfbfc00d614b9c218df3dd1db |
| fourteenth | a492158b649612a8fcd10ce2c97bba1af65755e2b1aa63c62082d1361a05a671 |
| fifteenth | 4a20ba2f9850dd4c1a1d52c886ade59f8cdaa0c6bcc8c7540e787946a10a5221 |
| sixteenth | 806d4099f1015760f662c7bcc710e1cb111483b13eef417e99d00b7b6f9610f4 |

```bash
sha256sum -c SHA256SUMS
args=(--rank rank.json --sample sampled_harness.zip --ledger baseline_ledger.json
      --prior "$prior" --second "$second" --third "$third" --fourth "$fourth" --fifth "$fifth" --sixth "$sixth" --seventh "$seventh" --eighth "$eighth" --ninth "$ninth" --tenth "$tenth" --eleventh "$eleventh" --twelfth "$twelfth" --thirteenth "$thirteenth" --fourteenth "$fourteenth" --fifteenth "$fifteenth" --sixteenth "$sixteenth" --spools evidence)
python3 -IB audit_lease15704.py "${args[@]}" | cmp - range_certificate.json
python3 -IB audit_lease15704.py "${args[@]}" --omit 16000 | cmp - evidence/omission.json
```
An independent verifier recomputes geometry, receipt identities, both
per-mask products and the ledger disposition. Run it against the sealed
local raw evidence before accepting the final ledger.

```bash
verify=(--prior "$prior" --second "$second" --third "$third" --fourth "$fourth"
        --fifth "$fifth" --sixth "$sixth" --seventh "$seventh" --eighth "$eighth"
        --ninth "$ninth" --tenth "$tenth" --eleventh "$eleventh" --twelfth "$twelfth"
        --thirteenth "$thirteenth" --fourteenth "$fourteenth"
        --fifteenth "$fifteenth" --sixteenth "$sixteenth"
        --normal range_certificate.json --omission evidence/omission.json --spools evidence)
python3 -IB verify_close.py "${verify[@]}" | cmp - evidence/j10_ledger.json
```


The auditor reconstructs signed prefix lanes and each clip's
visits and packed-word counts, then checks seams and folds the
disjoint receipts by clip and by mask. It checks the new-clip
omission separately. The omitted-final-clip fold must leave the single
gap [16000,16001) and a null whole-window gcd. The complete fold may
exclude this window only after exact coverage and a unit gcd. The
independent verifier must confirm the disposition before the ledger is emitted.

## Native replay

Use the exact public paths and hashes in PUBLIC_INPUTS.txt.
The package contains the quotient implementation and sampled
harness. The output path must be fresh. The lease size is based
on wall time on the replay host.

```bash
native=(fresh_evidence "$ranked" "$budget" "$native_source" "$sealed" "$initial"
        sampled_harness.zip "$prior" "$second" "$third" "$fourth" "$fifth" "$sixth" "$seventh" "$eighth" "$ninth" "$tenth" "$eleventh" "$twelfth" "$thirteenth" "$fourteenth" "$fifteenth" "$sixteenth")
bash replay.sh build "${native[@]}"
bash replay.sh run "${native[@]}"
```


This source-only GitHub copy deliberately excludes the raw per-clip receipts and sampled harness. The cold-fold commands above apply to the retained evidence ZIP, not this flat source subset.
