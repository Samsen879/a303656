# G1 narrow dependency-policy audit

**Current disposition:** [final three-edge review](final-three/review.md) and new receipts.
The section below records the earlier blocked run and its unchanged receipts.

Frozen W1 integration: `ed34698ca371652f536be4c72ad487fc2eb1c926` (#3786).
Frozen seed: `0edeb6280e93a646435948b27e6ac60c786fc49a`.
The previously staged K03c candidate ledger remains byte-identical:
`af44fecc5b102b94218d11a7be6ccf0857761afe286fc369fc6afc0b284aea3b` (SHA-256).
This archive does not install the overlay into the production workflow, modify any
ledger row or historical validator, promote any theorem, or authorize G2.

The full original strict re-run in a separate Git object store produced exactly
the same report bytes as the earlier independent cloud replay: 3,734 rows,
zero structural errors, zero quote warnings and 88 dependency-status warnings;
exit 1. SHA-256 of `frozen_receipt.json`:
`bec19da719533ce45d405698c7fb2b53c9e6925127bad1f1b42d0535e0467820`.
The exact-edge overlay independently checked the immutable heads, file blobs,
and literal evidence lines for 85 supported exceptions. It still exits 1
with three blocking edges. An additional verifier directly checked the
partition of all 88 warning keys and all 176 cited blob/line pairs from Git.
Passing a dependency receipt is not independent mathematical refereeing.

| Edge | Finding | Current rule |
|---|---|---|
| #1819 → #1803 | Parent names the earlier source. Its exact imported result on the original domain is unsettled. | Still blocks. |
| #2773 → #2765 | Evidence of proof provenance: the full complete-sum proof is given locally and adapted; the old odd-half-gap theorem is not invoked. | Kept unchanged; no waiver. |
| #3661 → #3656 | Explicit comparison of the older upper comparison with the new lower bound; #3653 is the separate native geometry input. | Kept unchanged; no waiver. |

## Reproduce

Run `python3 -B -m unittest -v test_strict_amended` from this archive directory
(13 tests, covering missing, changed, stale, duplicate, malformed or unrelated
diagnostics, plus the actual exit-1 behavior by the CLI below).
Set `FROZEN` to the root of the exact frozen verifier/seed checkout,
`LEDGER` to the previously staged candidate ledger above, and `REPO`
to a Git object store with the immutable historical sources materialized.
A partial clone with omitted historical blobs fails closed.

```sh
python3 -I -B strict_amended.py --seed-dir "$FROZEN" --ledger "$LEDGER" \
    --repo "$REPO" --manifest exceptions.json \
    --manifest-sha256 98d8362f0041c5559dbcfebcebbf8de27455a005c7e76a24056fd7e4bc6fe736 \
    --out /tmp/a303656-g1-amended.json
# Expected status 1. The original unfiltered report is kept alongside it.
cmp /tmp/a303656-g1-amended.frozen.json frozen_receipt.json
cmp /tmp/a303656-g1-amended.json amended_receipt.json
```

The exception manifest hash is an explicit reviewed input. It must not be
regenerated to silently accept edits. The archive targets integration only.
