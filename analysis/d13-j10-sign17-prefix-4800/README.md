# Original D-13 fixed-U j=10 (1,17), measured continuation

The cold preflight reproduces the pinned [0,3440) certificate from
its three raw archives. It separately authenticates six disjoint
receipt ranges in order, including the retained 40-clip probe,
its resumed calibration, the frozen-plan tail and the last
adjacent block. Every physical seam and each plan hash is checked.
The authentication record commits to each range's receipt bytes
and terminal count. Archived clips are read only.

The single new immutable plan starts at 3440. Its size is between
1,200 and 1,600 clips in eight-clip batches. The admission decision
uses the maximum ordinary-batch duration over the authenticated
previous tail and adjacent run, charges all elapsed time, and
reserves 60 seconds under the 840-second forecast target. The
batches containing the earlier packed seams are identified
separately. The new opening check is paid once, and the new
40-clip calibration reserves a separate closing check.

The guard starts before archive authentication and ends by 900
seconds. The coordinator has a 48 MiB cap, and one worker and
its one active native child each have a 112 MiB cap. The worker
requires available time before the 870-second batch admission
stop and verifies measured RSS. The signed route, physical
indices and block-31 modulus are the original ones. The six-gate
and eight-gate engines compare every terminal byte and every
numeric per-mask product.

Packed C++ checks the new opening and planned end. If the run
stops early with enough budget for a packed call, the worker
compares packed bytes against the retained terminal stream of
the actual last sealed clip. That proof is a sidecar bound to
the immutable receipt hash. It does not rescan either terminal
engine or rewrite a sealed receipt.

## Cold normal and omission replay

Extract the raw ZIP. Set these variables to the three immutable
predecessor archives.

| Variable | SHA-256 |
|---|---|
| prior | 54fe66eb9048515bbac772400c9e99f2a5c01e3a8063b360484214b2690beb76 |
| second | c21ab37df327e94c4cf96954893d7c135ff7d7b14c841c0f446e7a28beb354e9 |
| third | dada96fc56e315f3b5f30ab61ff264f88fc3478769f28cd3d32f655b3539c316 |

```bash
sha256sum -c SHA256SUMS
args=(--rank rank.json --sample sampled_harness.zip --ledger baseline_ledger.json
      --prior "$prior" --second "$second" --third "$third" --spools evidence)
python3 -IB audit_lease17.py "${args[@]}" | cmp - range_certificate.json
python3 -IB audit_lease17.py "${args[@]}" --omit 3440 | cmp - evidence/omission.json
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
        sampled_harness.zip "$prior" "$second" "$third")
bash replay.sh build "${native[@]}"
bash replay.sh run "${native[@]}"
```

## Public-source scope

This draft contains source, exact plan, summaries and omission control.
The raw receipts and sampled harness are not copied here.
The raw archive is pinned at SHA-256
`af2a059f8081094fe9f4c6e418f00639287e5f469d49193a844495b71c9449cc`.
The compact package is pinned at SHA-256
`b221e86ca22bb57d16eecf718cee77580f904bcabb382fd681a26d2024a78ce3`.
A fresh read-only replay authenticated the inputs and reproduced both
the full cumulative report and omission of clip 3440 byte for byte.
