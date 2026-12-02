# Original D-13 fixed-U j=10 (1,17), serial continuation

The assigned interval is [960,2400). Each receipt keeps the original
physical u and e maps and binds to its own immutable plan hash.
The preceding [0,960) remains under its original plan and is
cold-verified before native execution. The new lower packed seam
is clip 960 and the planned upper packed seam is clip 2399.
No other rank row or sign is part of this run.

The six-gate and eight-gate engines compare all terminal bytes and
per-mask products for every newly scanned clip. The scalar and
compressed native projections must agree on the signed route, and
the exact 3,635-bit block-31 cover is recomputed. The cold auditor
also reconstructs the 2,304 aligned starts and each clip's exact
visits and packed-word count from the signed gate data.

A stage-directory startup error produced no receipts. After it
was corrected, the upstream forecast helper rejected the longer
range, after 40 clips had already sealed with both engines and
the opening packed control. The final worker verifies those
same-plan receipts byte for byte and resumes at 1000. The
startup and probe records are included. Both earlier elapsed
times and the intervening time were charged to the same guard.
The retained receipt files are counted once in the live spool.

Production is serial under the same 900-second hard guard.
The coordinator has a 48 MiB cap and the worker and one active
native child each have a 112 MiB cap. Each new batch must fit
before 870 seconds using the maximum of the observed batch
cost and eight seconds. The conservative primary forecast is
reported after the first 40 newly scanned clips. A single small
adjacent interval can start only after full primary coverage
and a separate admission decision under the same clock.

## Cold replay

Extract the raw ZIP. Let prior name the immutable preceding archive
whose SHA-256 is
`54fe66eb9048515bbac772400c9e99f2a5c01e3a8063b360484214b2690beb76`.
Its certificate SHA-256 is
`5b85406a983edb7b9f10d803687e193524f2019e91d297daf872ca5aeef24f95`.

```bash
sha256sum -c SHA256SUMS
args=(--rank rank.json --sample sampled_harness.zip --ledger baseline_ledger.json
      --prior "$prior" --spools evidence)
python3 -IB audit_continue17.py "${args[@]}" | cmp - range_certificate.json
python3 -IB audit_continue17.py "${args[@]}" --omit 960 | cmp - evidence/omission.json
```

The cold audit reproduces the preceding certificate from the pinned
archive bytes. It then folds the fresh contiguous receipts by clip
and by mask, including exact physical adjacency to clip 959.
Omitting clip 960 leaves an explicit one-clip gap. The whole gcd
stays null because other original clips remain open.

## Native replay

Use the original public input paths and hashes in PUBLIC_INPUTS.txt.
The included quotient-wheel implementation and sampled harness
supply the other pinned engine inputs. Native replay requires a
fresh output path and charges the historical startup and recovery
amount in the archived identity. Its measured coverage can vary
with the host.

```bash
native=(fresh_evidence "$ranked" "$budget" "$native_source" "$sealed" "$initial"
        sampled_harness.zip "$prior")
bash replay.sh build "${native[@]}"
bash replay.sh run "${native[@]}"
```

## Repository scope

The preceding original-sign certificate is [#2861](https://github.com/Samsen879/a303656/pull/2861).
The compact source tree includes signed plans, calibration summaries and exact
normal and omission certificates. The raw inputs, retained probe archive and
sampled harness are pinned separately. Root verified fresh archive manifests
and reproduced both cold folds without launching native engines.

- Compact ZIP SHA-256: `c3304f58583ee019545947f25cffa52b0e7cd7273dd8e42cce8010b0f5518325`
- Raw receipt ZIP SHA-256: `c21ab37df327e94c4cf96954893d7c135ff7d7b14c841c0f446e7a28beb354e9`
