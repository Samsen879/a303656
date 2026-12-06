# Original D-13 fixed-U j=10 (1,17), measured continuation

The cold preflight reproduces and authenticates seven disjoint archived receipt
ranges through [0,4800), including the previous measured lease. Each stock,
signed-route and per-range plan binding is exact. No prior native clip is
generated again.

One immutable new plan starts at 4800. The historical admission uses the
largest observed ordinary batch and a 60-second reserve. The first 40 new
clips supply a separate timed calibration, after which the remaining admitted
clips run only under the resulting forecast. Both original native quotient
engines compare terminal bytes and numeric per-mask products in every new
clip. Packed C++ independently checks the opening and actual sealed endpoint.

Archive authentication runs in a serial process with a 96 MiB address-space
limit. The coordinator is capped at 48 MiB. When native computation starts,
one worker and its one active native child each have a 112 MiB limit. A first
preflight reached the inherited 48 MiB archive limit and launched no native
clips. The reconciled guard timing uses the earlier source timestamp as a
conservative upper bound, including the first attempt and relaunch. The
startup-charge record, reconciliation and measured calibration are included
in the receipt. Exact physical endpoints and block 31 use the frozen inputs.

## Cold normal and omission replay

Extract the raw ZIP. Set these variables to the four immutable
predecessor archives.

| Variable | SHA-256 |
|---|---|
| prior | 54fe66eb9048515bbac772400c9e99f2a5c01e3a8063b360484214b2690beb76 |
| second | c21ab37df327e94c4cf96954893d7c135ff7d7b14c841c0f446e7a28beb354e9 |
| third | dada96fc56e315f3b5f30ab61ff264f88fc3478769f28cd3d32f655b3539c316 |
| fourth | af2a059f8081094fe9f4c6e418f00639287e5f469d49193a844495b71c9449cc |

```bash
sha256sum -c SHA256SUMS
args=(--rank rank.json --sample sampled_harness.zip --ledger baseline_ledger.json
      --prior "$prior" --second "$second" --third "$third" --fourth "$fourth" --spools evidence)
python3 -IB audit_lease4800.py "${args[@]}" | cmp - range_certificate.json
python3 -IB audit_lease4800.py "${args[@]}" --omit 4800 | cmp - evidence/omission.json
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
        sampled_harness.zip "$prior" "$second" "$third" "$fourth")
bash replay.sh build "${native[@]}"
bash replay.sh run "${native[@]}"
```

## Receipt seam index

The seam index records each half-open clip range, inclusive physical endpoints,
opening and closing receipt hashes, terminal count, ordered receipt commitment,
plan hash, and archived source pins. The block-31 hash binds all range products
to the same modulus. This index can check seams against authenticated archives
without walking intermediate receipts. The full cold fold still authenticates
every receipt and recomputes the products. Regenerate the index with

```bash
python3 -IB seam_index.py range_certificate.json "$prior" "$second" "$third" "$fourth" | cmp - seam_index.json
```

## Public-source scope

This draft contains source, plan, outputs, omission control and the exact
eight-range seam index. It does not duplicate the raw receipts or sampled
harness. The raw archive SHA-256 is
`e697665f32bc81d7a4db773e9552aac9dc22d658085c62dae411f926f180cb30`;
the compact package SHA-256 is
`4a8974019fb8aa6f2e62bb84e56ad4ea44ed6797ca82667425234d7e9407ecda`.
A fresh read-only cold replay matched the cumulative fold, omit-4800
control and seam index byte for byte, with no native rescans.
