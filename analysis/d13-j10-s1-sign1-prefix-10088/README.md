# Native D=13 fixed-U j=10 (1,1), sixth serial block

The primary range is [8472,9912). The frozen rank has exactly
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

The first batch includes the opening packed check. Each stage
measures up to four further ordinary batches for its forecast.
Elapsed time includes setup and the opening packed check exactly
once. The forecast charges the maximum ordinary-batch cost per
remaining batch and adds eight seconds for the closing packed
check. An adjacent block can start only after all main receipts
are sealed. Its predeclared limit is 384 clips. It is sized using
the slowest measured main batch, actual elapsed time, and a
60-second reserve under the 840-second forecast target. It then
calibrates under the same guard.

## Cold cumulative fold

From an extraction of this raw archive, point the five variables
at these immutable previous raw archives.

| Variable | SHA-256 |
|---|---|
| first | 507438b32d59ada78ea7e19755f6a6f403653a925fc5bf67229f76cad268af27 |
| second | 2b68d131521d1561e339328fc6446d52c09db89125c7c967f3b1077594d88d5e |
| third | e0f87ae92dca974c6c7347b25b64a488dcb663bd0fbffd28474e91c7232d2dbf |
| fourth | 5883a2c46dfbfa7135faca144b421cd748d2461e7d72ab71a0a7451a9a376c10 |
| fifth | a808565201d57ab7e159f29bbc85feeee0cf4a51de26cc6d7f03b1c0f1602aab |

```bash
sha256sum -c SHA256SUMS
audit=(--rank rank.json --sample sampled_harness.zip --first "$first"
       --second "$second" --third "$third" --fourth "$fourth" --fifth "$fifth" --spools evidence)
python3 -IB audit_sixth.py "${audit[@]}" | cmp - range_certificate.json
python3 -IB audit_sixth.py "${audit[@]}" --omit 8472 | cmp - evidence/omission8472.json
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
        "$first" "$second" "$third" "$fourth" "$fifth")
bash replay.sh build "${native[@]}"
bash replay.sh run "${native[@]}"
```

## Repository scope

The preceding certificate is [PR #2838](https://github.com/Samsen879/a303656/pull/2838).
The raw receipt spools and sampled harness are separate pinned inputs, not
part of this source tree. A fresh root-side replay verified both archived
manifests, read the six original receipt spools, and matched the full and
omission fold JSON byte for byte without rerunning native engines.

- Original compact ZIP SHA-256: `3175c0339ea6319f68551ca4a4447f2ced4af7e8f6cd470a29c8efed87500836`
- Raw continuation ZIP SHA-256: `aa6e1e36006dd4f6077a83d7574f83a6bd09ee75802c33436965c2af4adea852`
