# Native D=13 fixed-U j=10 (1,1), seventh serial block

The primary range is [10088,11528). The frozen rank has exactly
16,001 clips. The coordinate endpoints, sign-1 branch, masks,
3,635-bit stock cover from block 31, and both original anchors
are inherited from that rank. The signed nonsquare control also
replays in each native setup.

Both established native paths compare entire terminal streams
and each per-mask modular product for every clip. The receipts
store the two stream hashes, exact per-mask counts and products,
scalar coordinate check hash, and original inclusive endpoints.
The direct packed path checks the first and last reached clip
of each admitted block.

The 900-second guard starts before the predecessor cold fold.
One worker runs at a time. The coordinator soft address-space
cap is 48 MiB and its hard limit remains available to the child.
The worker and its one active native child each have 112 MiB.
Work admission stops at 870 seconds and the coordinator can
terminate the worker process group before 900 seconds.

The initial probe sealed 40 clips. Its forecast charged the
opening packed check once and used the next four ordinary
batches, but the slowest ordinary batch put the projection
over the 840-second target. Its full receipts, source, and
timing are included under the probe spool. The serial recovery
verifies all 40 exact receipts and resumes at 10128 without
any rescanning. The guard charges both the actual probe wave
and the gap through the start of recovery, with a one-second
safety allowance. Recalibration uses five ordinary batches
and an eight-second allowance for the final packed check.

An adjacent block can start only after the primary interval
completes. Its size uses the worst measured batch of either
attempt and a 60-second fresh-setup allowance against the
840-second forecast, subject to the 900-second guard. If a
repeat forecast can only afford a prefix, the recorded budget
endpoint bounds that prefix in whole eight-clip batches.

## Cold cumulative fold

From an extraction of this raw archive, point the six variables
at these immutable previous raw archives.

| Variable | SHA-256 |
|---|---|
| first | 507438b32d59ada78ea7e19755f6a6f403653a925fc5bf67229f76cad268af27 |
| second | 2b68d131521d1561e339328fc6446d52c09db89125c7c967f3b1077594d88d5e |
| third | e0f87ae92dca974c6c7347b25b64a488dcb663bd0fbffd28474e91c7232d2dbf |
| fourth | 5883a2c46dfbfa7135faca144b421cd748d2461e7d72ab71a0a7451a9a376c10 |
| fifth | a808565201d57ab7e159f29bbc85feeee0cf4a51de26cc6d7f03b1c0f1602aab |
| sixth | aa6e1e36006dd4f6077a83d7574f83a6bd09ee75802c33436965c2af4adea852 |

```bash
sha256sum -c SHA256SUMS
audit=(--rank rank.json --sample sampled_harness.zip --first "$first"
       --second "$second" --third "$third" --fourth "$fourth" --fifth "$fifth" --sixth "$sixth" --spools evidence)
python3 -IB audit_seventh.py "${audit[@]}" | cmp - range_certificate.json
python3 -IB audit_seventh.py "${audit[@]}" --omit 10088 | cmp - evidence/omission10088.json
```

The auditor reproduces the preceding certificate from immutable
archives, then folds the new receipts both by clip and by mask.
The omission control removes the first new clip from the fold
while leaving its historical timing evidence intact. The whole
gcd stays null while any original clip is missing.

## Native replay

The public source paths are listed in the fourth package's README.
Exact file hashes are in PUBLIC_INPUTS.txt. Native replay uses
Python 3.10+, C++17 with GMP and x86 POPCNT. The two older signed
receipts are inputs used for pin validation. The optional work
size depends on measured times on the replay host. The
historical 40-clip probe and guard charge are loaded from the
bundled receipt files. Use a fresh output directory.

```bash
native=(fresh_evidence "$ranked" "$budget" "$native_source" "$sealed" "$initial"
        sampled_harness.zip "$prior_sign1" "$prior_sign17"
        "$first" "$second" "$third" "$fourth" "$fifth" "$sixth")
bash replay.sh build "${native[@]}"
bash replay.sh run "${native[@]}"
```

## Repository scope

The preceding certificate is [PR #2841](https://github.com/Samsen879/a303656/pull/2841).
This draft contains source, exact plan and normal/omission receipts. The sampled
harness, retained probe spool, and raw archives are separate pinned inputs.
Root cold re-extraction and receipt folding matched both certificates byte for
byte without rerunning either native engine.

- Compact ZIP SHA-256: `2d913a2b5be0996d0c6582a0a20ef30a4b9f32ea1f0e2ac67afce6a11eeb0db6`
- Raw continuation ZIP SHA-256: `90ad4e74eb911a1ee5d70176a25db8fe6bb0cbeb765f0cc2114e182cd3e2ae45`
