# Original D-13 fixed-U j=10 (1,17), first bounded block

The fresh plan covers at most the original half-open clip interval
[0,960). Its only native row is (1,17). The original window has
16,001 clips. Its rank, exact stock cover, native source hashes,
and phase and route are pinned in evidence/plan.json.

The physical quotient is u = a + b i in increasing native index
i, and e = F u. The immutable signed rank has
a = 136908315864042726590460840497, b = 334731302496,
and 8796306673154234 positions. Its e values are 17 modulo 96.
The native u coordinate is 5 modulo 9. Clip width is 2^39,
and the last clip in the original full window is shorter.
The exact opening, calibration end, assigned end, next seam and
original final inclusive endpoints are in the frozen plan. The
shorter original final clip is outside this bounded job.

The two native projection paths must reconstruct the same
signed (1,17) row. The aligned prefix modulus is 323323, with
mask alignment modulo 323. The scan-only six-gate path and the
standard eight-gate path use the gate order pinned from the
original row. They compare every terminal byte and every
numeric per-mask product. An independent scalar pass checks
the original physical u coordinate and gate residues. The
prepared native model recomputes the cover and verifies that
both original allocation edges meet the 3,635-bit block 31.
The cold auditor independently regenerates the 2,304 aligned
starts from the recorded signed gate data and tag classes, and
checks the original prefix rank and every clip's visit count
and packed-word count.

The first 40 clips are a bounded calibration in eight-clip
batches. After calibration, the opening packed check compares
its bytes with the retained paired-engine stream and checks
the original (1,17) rank control. Production through clip 959
requires the forecasts before and after the opening packed
check to stay under 840 seconds, including a reserve for the
packed checks. The closing clip also gets a packed direct check.
The coordinator has a 48 MiB address-space cap. One worker
and its one active native child each have a 112 MiB cap.
Observed per-process RSS peaks and the conservative combined
RSS bound must fit the same limits. Each later batch must fit
the admission stop at 870 seconds. The hard guard is 900
seconds from one shared monotonic clock.

## Cold replay

Extract the raw ZIP and run the commands below. The compact ZIP
contains the same plan, inputs, source and summary certificates.
The separate raw ZIP supplies the per-clip receipt files.

```bash
sha256sum -c SHA256SUMS
args=(--rank rank.json --sample sampled_harness.zip
      --ledger baseline_ledger.json --spools evidence)
omit=$(python3 -IB -c 'import json; print(json.load(open("evidence/omission.json"))["omitted_control_clip"])')
python3 -IB audit_sign17.py "${args[@]}" | cmp - range_certificate.json
python3 -IB audit_sign17.py "${args[@]}" --omit "$omit" | cmp - evidence/omission.json
```

Every receipt binds to one plan hash. The auditor verifies
chronological physical seams, absence of duplicate clips,
products by clip and mask, and missing intervals. A covered
product can have gcd 1 while the original window stays open.
The whole gcd in both certificates is null. The phase ledger
remains 68 nonempty excluded, five empty and one open.
The previous (1,1) completion supplies the baseline ledger only.

## Native replay

Use the immutable public paths recorded in the prior packages
and the source hashes in PUBLIC_INPUTS.txt. Native replay uses
Python 3.10+, C++17 with GMP, and x86 POPCNT. The included quotient-wheel source is checked by hash before
building. The sampled harness supplies the pinned original
(193,1) whole receipt as a local input. Use a fresh output path.

```bash
native=(fresh_evidence "$ranked" "$budget" "$native_source" "$sealed" "$initial"
        sampled_harness.zip)
bash replay.sh build "${native[@]}"
bash replay.sh run "${native[@]}"
```

## Repository scope

The baseline is [#2858](https://github.com/Samsen879/a303656/pull/2858), which
closes only the other signed key. This source tree includes the original
(1,17) signed plan, route, normal/omission summaries and source. The raw
receipts and sampled archive are separate pinned inputs. Root verified both
fresh archive manifests and reproduced the exact normal and omission39 folds,
without launching native engines.

- Original compact ZIP SHA-256: `f41a8cb304a73f51a79c98924fa46d41e47b1d4ba203388b02468942a99dee41`
- Raw receipt ZIP SHA-256: `54fe66eb9048515bbac772400c9e99f2a5c01e3a8063b360484214b2690beb76`
