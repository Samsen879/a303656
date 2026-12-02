# D-13 fixed-U j=10 (1,1), final serial interval

The assigned half-open clip range is [14656,16001). The preflight
checks the original rank, the exact last exponent of the preceding
clip and the exact first exponent of this continuation. The last
batch holds only clip 16000. That clip has 213,650,946,233 positions,
compared with 549,755,813,888 per full clip, and ends at physical
index 8,796,306,673,154,232 inclusive.

The two pinned native engines compare all terminal bytes and the
numeric per-mask products for each clip. The direct packed path
compares the first and final clips. The cover is the exact same
3,635-bit block 31 throughout. The original rank, anchors and
signed nonsquare control are replayed by the native setup.
 
The 900-second guard starts before the predecessor cold fold.
The coordinator soft address-space cap is 48 MiB. One worker and
its one active native child each have 112 MiB. The calibration
charges the closing packed check once and counts the shorter
last batch as one conservative full-batch estimate. Each next
batch must fit before 870 seconds using the maximum of eight
seconds and the slowest observed batch.

## Cold cumulative and independent flat folds

The recursive receipt fold recovers the pinned [0,14656) prefix.
The independent flat fold reads every authoritative receipt from
the nine predecessor archives and this raw spool. It checks
receipt self-hashes, plan hashes, the identical physical row,
the exact original clip indices and exponents, all seams, and
each modular product. Retained calibration copies must match
the authoritative receipt bytes and contribute no additional
coverage. Both folds must agree on counts, products and omissions.
The original window is excluded only if all 16,001 clips are
present and the whole block-31 gcd is 1.

The ledger comes from the pinned rank and earlier whole-window
receipts in ledger_inputs. The rank embeds the complete
(1326817,17) control. The last phase ledger counts excluded
nonempty, empty and open windows independently of the current
sign-1 fold. No (1,17) scan is part of this package.

From an extraction of the raw archive, assign the following
variables to immutable local predecessors.

| Variable | SHA-256 |
|---|---|
| first | 507438b32d59ada78ea7e19755f6a6f403653a925fc5bf67229f76cad268af27 |
| second | 2b68d131521d1561e339328fc6446d52c09db89125c7c967f3b1077594d88d5e |
| third | e0f87ae92dca974c6c7347b25b64a488dcb663bd0fbffd28474e91c7232d2dbf |
| fourth | 5883a2c46dfbfa7135faca144b421cd748d2461e7d72ab71a0a7451a9a376c10 |
| fifth | a808565201d57ab7e159f29bbc85feeee0cf4a51de26cc6d7f03b1c0f1602aab |
| sixth | aa6e1e36006dd4f6077a83d7574f83a6bd09ee75802c33436965c2af4adea852 |
| seventh | 90ad4e74eb911a1ee5d70176a25db8fe6bb0cbeb765f0cc2114e182cd3e2ae45 |
| eighth | edec16b4178bb74996329e217cff5ba66fbdcae0920c8cab6e79992e7f0386fa |
| ninth | 17ec8afc1fab3d952b7325f941827ec452e644d47c91333fb4216e0a8e78f66b |

```bash
sha256sum -c SHA256SUMS
args=(--rank rank.json --sample sampled_harness.zip --first "$first"
      --second "$second" --third "$third" --fourth "$fourth" --fifth "$fifth"
      --sixth "$sixth" --seventh "$seventh" --eighth "$eighth" --ninth "$ninth" --spools evidence)
omit=$(python3 -IB -c 'import json; print(json.load(open("evidence/omission.json"))["omitted_control_clip"])')
python3 -IB audit_tenth.py "${args[@]}" | cmp - range_certificate.json
python3 -IB audit_tenth.py "${args[@]}" --omit "$omit" | cmp - evidence/omission.json
```

## Native replay

The public source paths are listed in the fourth package's README.
Exact file hashes are in PUBLIC_INPUTS.txt. Native replay uses
Python 3.10+, C++17 with GMP and x86 POPCNT. The earlier signed
receipts supply immutable input pins.

```bash
native=(fresh_evidence "$ranked" "$budget" "$native_source" "$sealed" "$initial"
        sampled_harness.zip "$prior_sign1" "$prior_sign17"
        "$first" "$second" "$third" "$fourth" "$fifth" "$sixth" "$seventh" "$eighth" "$ninth")
bash replay.sh build "${native[@]}"
bash replay.sh run "${native[@]}"
```

## Repository scope and replay

The preceding partial certificate is [#2852](https://github.com/Samsen879/a303656/pull/2852).
The sources, exact plans, baseline ledger inputs, and normal/omission
certificate are included. The sampled harness and raw receipt archives
remain pinned separate inputs, not in this compact source tree.

- Original compact ZIP SHA-256: `351185c4e26c7201e90fd507c8f817cf181fc923b72be06a9d85fb611bda2ed6`
- Raw final archive SHA-256: `561980df1369213be47b0fc08639d4e6e7f2265804d5af40b9b82f26327230cc`
- Exact full certificate SHA-256: `9086fe8aed56c48c61fd215066151a2ea68c85c3b3b647aeca796f01bf803e2f`
