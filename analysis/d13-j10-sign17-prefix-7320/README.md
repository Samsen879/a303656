# Original D-13 fixed-U j=10 (1,17), continuation from clip 6392

The preflight holds one ZIP open at a time. It streams each archive and
its manifest members, then verifies every live receipt in original order.
It checks the wrapper hash, both stream commitments, per-mask arithmetic,
packed annotations, geometric endpoints, predecessor folds and block 31.
The prior seam index is checked against the reconstructed boundaries and
range digests through clip 5359 after verifying that prefix. The sixth
archive is fully streamed, and its embedded prior-authentication proof
is compared with the replayed eight-range prefix. No archived native clips are regenerated.

The 900-second guard begins before archive authentication. The lease
uses the largest measured batch of the most recent audited wave,
including the packed endpoints, with a 25 percent margin and a
60-second reserve under an 840-second projection. The first 40 clips
recalibrate the same frozen plan under the same clock. Batches remain
admissible only under the measured safety margin and RSS caps.

For each new clip the two native quotient engines compare terminal bytes
and numeric per-mask products. Packed C++ compares the opening and last
sealed clip. When the last clip precedes the planned closing clip, the
packed comparison may use the terminal bytes retained from the live run
and record a SHA-bound sidecar.

The preflight process has a 96 MiB address-space cap and exits before
the native worker. The coordinator is capped at 48 MiB. One worker
and its one active native child each have a 112 MiB cap.

## Cold normal and omission replay

Extract the raw ZIP. Set these variables to the six immutable
predecessor archives.

| Variable | SHA-256 |
|---|---|
| prior | 54fe66eb9048515bbac772400c9e99f2a5c01e3a8063b360484214b2690beb76 |
| second | c21ab37df327e94c4cf96954893d7c135ff7d7b14c841c0f446e7a28beb354e9 |
| third | dada96fc56e315f3b5f30ab61ff264f88fc3478769f28cd3d32f655b3539c316 |
| fourth | af2a059f8081094fe9f4c6e418f00639287e5f469d49193a844495b71c9449cc |
| fifth | e697665f32bc81d7a4db773e9552aac9dc22d658085c62dae411f926f180cb30 |
| sixth | fa3743964308af4f35e3ff38af36f7800c268a3161eb3089986b36a420c5f058 |

```bash
sha256sum -c SHA256SUMS
args=(--rank rank.json --sample sampled_harness.zip --ledger baseline_ledger.json
      --prior "$prior" --second "$second" --third "$third" --fourth "$fourth" --fifth "$fifth" --sixth "$sixth" --spools evidence)
python3 -IB audit_lease6392.py "${args[@]}" | cmp - range_certificate.json
python3 -IB audit_lease6392.py "${args[@]}" --omit 6392 | cmp - evidence/omission.json
```

The auditor reconstructs signed prefix lanes and each clip's
visits and packed-word counts, then checks seams and folds the
disjoint receipts by clip and by mask. It checks the new-clip
omission separately. The whole gcd stays null. The j=10 ledger
stays at 68 nonempty excluded, five empty and one open.

## Native replay

Use the exact public paths and hashes in PUBLIC_INPUTS.txt.
The package contains the quotient implementation and sampled
harness. The output path must be fresh. The lease size is based
on wall time on the replay host.

```bash
native=(fresh_evidence "$ranked" "$budget" "$native_source" "$sealed" "$initial"
        sampled_harness.zip "$prior" "$second" "$third" "$fourth" "$fifth" "$sixth")
bash replay.sh build "${native[@]}"
bash replay.sh run "${native[@]}"
```


## Public-source scope

This draft contains source, plan, outputs and omission control. It does
not duplicate raw receipts or the sampled harness. The raw archive's
SHA-256 is
`4148341e794f12c1bfd028adffd80f0fe2a2026876ec5926448c2fca9177398f`.
The compact package's SHA-256 is
`3a7883b36174991ba84f081f4f2ac1a6de761d73dbf77bdca6220d6b2f1a5f61`.
The root read-only cumulative and omitted-6392 folds matched byte for byte.
