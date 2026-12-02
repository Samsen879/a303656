# Native D=13 fixed-U j=10 (1,1), fifth serial block

The assigned half-open main range is [6888,8328). All bounds
come from the pinned original positive sign-1 row. Original clip
count, width, signed maps, masks, and the 3,635-bit block-31 stock
cover are inherited literally. No other native row is scanned.

The inherited scan-only six-gate engine and standard eight-gate
engine use the same original rank and projections. Each new clip
compares the entire terminal stream and numerical per-mask
products. The stored receipts retain their separate stream hashes,
per-mask numerical residues, scalar-coordinate check hash,
inclusive endpoints, and original cover. Packed direct-coordinate
checks also compare the full stream and numerical products at
the first and last reached assigned endpoints. Both seven-row
anchors and the true signed nonsquare replay in each native setup.

The first guarded startup ended before native computation because
the worker inherited the coordinator's hard address-space ceiling.
The corrected coordinator keeps its soft ceiling while preserving
the inherited hard limit. That startup, and the original 32-clip
calibration [6888,6920), are preserved separately. The calibration
forecast had charged the one-time first packed boundary cost to
every batch. Production validates those 32 receipts and copies
their bytes without rescanning. Their full elapsed wave time and
the failed startup time are charged to one combined clock. It then
recalibrates with four ordinary batches starting at clip 6920 and
adds an explicit eight-second allowance for the final packed
control. The 900-second guard is shared across these attempts.

Only after the main interval completes can an extra adjacent
block be admitted. Its size is a multiple of eight and at most
384 clips, using the maximum measured eight-clip batch and a
60-second fresh-setup allowance against the 840-second forecast.
The extra worker has its own direct packed checks and 32-clip
calibration within the same global guard. One worker runs at a
time. The address-space caps are 48 MiB for the coordinator and
112 MiB each for one worker and its active native child.

## Cold fold

Extract the raw archive and point the four variables below to
the existing unmodified predecessor raw ZIPs.

| Variable | SHA-256 |
|---|---|
| first | 507438b32d59ada78ea7e19755f6a6f403653a925fc5bf67229f76cad268af27 |
| second | 2b68d131521d1561e339328fc6446d52c09db89125c7c967f3b1077594d88d5e |
| third | e0f87ae92dca974c6c7347b25b64a488dcb663bd0fbffd28474e91c7232d2dbf |
| fourth | 5883a2c46dfbfa7135faca144b421cd748d2461e7d72ab71a0a7451a9a376c10 |

```bash
sha256sum -c SHA256SUMS
args=(--rank rank.json --sample sampled_harness.zip --first "$first"
      --second "$second" --third "$third" --fourth "$fourth" --spools evidence)
python3 -IB audit_fifth.py "${args[@]}" | cmp - range_certificate.json
python3 -IB audit_fifth.py "${args[@]}" --omit 6888 | cmp - evidence/omission6888.json
```

The auditor first replays all earlier exact receipts and matches
the prior certificate, then folds by clip and independently by
mask. The packed boundary at 6888 in the retained seed can be
omitted from the fold without changing the historical calibration
or moving the boundary. A whole gcd is undefined until each of
the original 16,001 clip indices is present.

## Regenerating the native receipts

The immutable public source paths are listed in the fourth
package's README. Verify the exact hashes in PUBLIC_INPUTS.txt.
The two older signed receipts are inputs for native pin validation.
Building needs Python 3.10+, C++17 with GMP, and x86 POPCNT.
The bundled original sample spool and startup probe seed the
guard and make the 32 already verified clips replayable without
native duplication. Use a fresh output directory. Optional
workload admission on another host depends on measured runtime.

```bash
native_args=(fresh_evidence "$ranked" "$budget" "$native" "$sealed" "$initial"
             sampled_harness.zip "$prior_sign1" "$prior_sign17" "$second" "$third" "$fourth")
bash replay.sh build "${native_args[@]}"
bash replay.sh run "${native_args[@]}"
```

## Repository scope

The predecessor is [PR #2831](https://github.com/Samsen879/a303656/pull/2831).
This small source tree carries the source, exact plans and cold fold results.
The startup and forecast sample spools and the sampled harness referenced in
the original bundled replay are supplied by the pinned archives, not this
compact source tree. Root verified both workspace archives and independently
refolded the raw receipts (normal and omission), byte-for-byte, without
rerunning the two native engines.

- Original compact ZIP SHA-256: `3a4163bf604ef5046dd20ef28844a767c0dac6f5b8b62cc58a042751a4859e6c`
- Raw continuation ZIP SHA-256: `a808565201d57ab7e159f29bbc85feeee0cf4a51de26cc6d7f03b1c0f1602aab`
