# Native D=13 fixed-U j=10 (1,1), eighth serial block

The primary range is [11528,12968). The frozen rank has exactly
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
Each next batch must fit before 870 seconds using the maximum
of eight seconds and the slowest observed batch. The coordinator
can terminate the worker process group before 900 seconds.

The first batch includes the opening packed check. Each stage
measures up to four further ordinary batches for its forecast.
Elapsed time includes setup and the opening packed check exactly
once. The forecast charges the maximum ordinary-batch cost per
remaining batch and adds eight seconds for the closing packed
check. This early forecast is diagnostic for the reserved primary
range, which continues in the same process under the hard guard.
An adjacent block can start only after all main receipts
are sealed. Its predeclared limit is 384 clips. It is sized using
the slowest measured main batch, actual elapsed time, and a
60-second reserve under the 840-second forecast target. It then
calibrates under the same guard.

## Cold cumulative fold

From an extraction of this raw archive, point the seven variables
at these immutable previous raw archives.

| Variable | SHA-256 |
|---|---|
| first | 507438b32d59ada78ea7e19755f6a6f403653a925fc5bf67229f76cad268af27 |
| second | 2b68d131521d1561e339328fc6446d52c09db89125c7c967f3b1077594d88d5e |
| third | e0f87ae92dca974c6c7347b25b64a488dcb663bd0fbffd28474e91c7232d2dbf |
| fourth | 5883a2c46dfbfa7135faca144b421cd748d2461e7d72ab71a0a7451a9a376c10 |
| fifth | a808565201d57ab7e159f29bbc85feeee0cf4a51de26cc6d7f03b1c0f1602aab |
| sixth | aa6e1e36006dd4f6077a83d7574f83a6bd09ee75802c33436965c2af4adea852 |
| seventh | 90ad4e74eb911a1ee5d70176a25db8fe6bb0cbeb765f0cc2114e182cd3e2ae45 |

```bash
sha256sum -c SHA256SUMS
audit=(--rank rank.json --sample sampled_harness.zip --first "$first"
       --second "$second" --third "$third" --fourth "$fourth" --fifth "$fifth" --sixth "$sixth" --seventh "$seventh" --spools evidence)
python3 -IB audit_eighth.py "${audit[@]}" | cmp - range_certificate.json
python3 -IB audit_eighth.py "${audit[@]}" --omit 11528 | cmp - evidence/omission11528.json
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
size depends on measured times on the replay host.

```bash
native=(fresh_evidence "$ranked" "$budget" "$native_source" "$sealed" "$initial"
        sampled_harness.zip "$prior_sign1" "$prior_sign17"
        "$first" "$second" "$third" "$fourth" "$fifth" "$sixth" "$seventh")
bash replay.sh build "${native[@]}"
bash replay.sh run "${native[@]}"
```

## Repository scope

The preceding certificate is [PR #2846](https://github.com/Samsen879/a303656/pull/2846).
The sampled harness and raw receipts are separate pinned inputs, not in this
compact source tree. Root cold replay matched both cumulative and omission
folds byte for byte from all eight source spools without native reruns.

- Compact ZIP SHA-256: `fe0ec61540901d5c23d15b9090fb02727e913e214a145411a6f6441055e77617`
- Raw continuation ZIP SHA-256: `edec16b4178bb74996329e217cff5ba66fbdcae0920c8cab6e79992e7f0386fa`
