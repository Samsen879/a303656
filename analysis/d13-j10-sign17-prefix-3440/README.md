# Original D-13 fixed-U j=10 (1,17), frozen tail and adjacent block

The original plan [960,2400) keeps its exact bytes and SHA-256.
The raw archive for [960,2336) is authenticated before scanning.
Its certificate is reproduced in a cold fold. The authentication
record commits to the immutable archive manifest, the exact plan,
and all 1,376 archived receipts in clip order.

Only [2336,2400) may be scanned under that original plan. The tail
retains the original direct packed closing check at clip 2399.
The first exponent after each seam is exactly one physical stride
past the preceding endpoint. Each dual-engine receipt binds
the original physical coordinates, signed route and numerical
per-mask product to its plan hash. The stock modulus is the same
3,635-bit block 31 throughout.

The next permissible plan is exactly [2400,3440). It can open only
after the tail seals completely and passes the packed closing check.
Admission charges the slowest measured tail batch across the
proposed interval, with a 60-second reserve, and requires a
forecast below 840 seconds under the same 900-second hard guard.
The new plan checks packed clips 2400 and 3439, and recalibrates
after 40 clips. Its repeated cost excludes the one-time opening
packed check and reserves time for the closing check.

One worker uses one active native child at a time. The coordinator
has a 48 MiB cap, the worker and native child each have 112 MiB caps.
Every attempted batch needs enough time before the 870-second
admission stop. The original startup stopped before scanning
because the native tuple tags were compared with JSON list tags.
The corrected worker compares canonical bytes and charges the
startup and recovery interval to the one shared guard. The failed
startup record contains no clip receipts.

## Cold replay

Extract the raw ZIP. Set prior and second to the two immutable
predecessor archives. Their SHA-256 hashes are

| Variable | SHA-256 |
|---|---|
| prior | 54fe66eb9048515bbac772400c9e99f2a5c01e3a8063b360484214b2690beb76 |
| second | c21ab37df327e94c4cf96954893d7c135ff7d7b14c841c0f446e7a28beb354e9 |

```bash
sha256sum -c SHA256SUMS
args=(--rank rank.json --sample sampled_harness.zip --ledger baseline_ledger.json
      --prior "$prior" --second "$second" --spools evidence)
omit=$(python3 -IB -c 'import json; print(json.load(open("evidence/omission.json"))["omitted_control_clip"])')
python3 -IB audit_resume17.py "${args[@]}" | cmp - range_certificate.json
python3 -IB audit_resume17.py "${args[@]}" --omit "$omit" | cmp - evidence/omission.json
```

The auditor checks both predecessors, reconstructs all signed
prefix lanes from the physical gate data, and folds the new
disjoint receipts by clip and by mask. It recomputes each clip's
visit and packed-word counts and the exact physical seams.
The whole gcd stays null. The j=10 ledger stays at 68 nonempty
excluded, five empty and one open.

## Native replay

Use the original public paths and hashes in PUBLIC_INPUTS.txt.
The included quotient implementation and sampled harness supply
the remaining pinned engine inputs. The replay uses a fresh
output path and charges the archived startup amount.

```bash
native=(fresh_evidence "$ranked" "$budget" "$native_source" "$sealed" "$initial"
        sampled_harness.zip "$prior" "$second")
bash replay.sh build "${native[@]}"
bash replay.sh run "${native[@]}"
```

## Public-source scope

This draft contains the source, exact plans, outputs, and the negative
control. The full offline fold requires the named archives; the receipt
payloads and sampled harness are not copied into this draft. The
pinned raw archive SHA-256 is
`dada96fc56e315f3b5f30ab61ff264f88fc3478769f28cd3d32f655b3539c316`.
The compact package SHA-256 is
`7b8ebca34142e5c0a8c5fb94dee2bc1d98e1874333f21a715fdc615c499fb917`.
A new extraction replayed both the cumulative fold and the exact gap from
omitting clip 2399, producing byte-identical certificates. The native
engines were not rerun by this readback.
