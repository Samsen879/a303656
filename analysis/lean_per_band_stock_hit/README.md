# Per-band stock hitting cover

This flat Lean 4.28.0 Std certificate has no project imports. Its only public data dependency is for optional regeneration of the small incidence input.

## The theorem

The allowed allocations of a band are exact lists of labels. `Realizes stock u a` means that `a` is nonempty and for every block label `b` on it, the source supplies a divisor `p > 1` with `p ∣ u` and `p ∣ stock b`. A prime witness supplies exactly the divisibilities used by the proof. The quantified condition must hold at every label because the cover can select any shared label.

The Boolean check requires a hit on every allowed list in every band of the group. When the actual allocation is in its band's list, pick a shared label `b` and its divisor `p`. Because `u` occurs in the true factor list, `p` divides the batch product. Because `b` occurs in the selected cover, `p` also divides the selected stock product. Lean proves that the true product, and hence any faithful modular residue of it, has gcd different from one with the stock product. `exclude_if_routed` adds the explicit source premise that every admitted candidate has such a band, is present in that group's true factor list, and realizes an allowed allocation. Receipt faithfulness is the separate equality `residue = product factors % modulus stock selected`.

The data retains the orientation of an edge and repeated entries, including `[29,29]`. Hitting needs only membership. The synthetic repeated-label test realizes `[29,29]` at `u=2` with stock 6 and prime 2 for either occurrence. It confirms that neither `2²` nor `6²` has to divide `u`.

## Pinned #3056 control

The [original (693617,17) receipt](https://github.com/Samsen879/a303656/blob/75e87bd4c609526b75b59a12cf36723983299708/analysis/d13_j9_693617_17_full_multicover/receipt.json) supplies exactly 84 live band IDs with two distinct lists of oriented allocations. The compact input groups identical lists without changing any band's membership. Lean verifies disjoint IDs, the exact 70/14 split, and both per-band covers `[29]` and `[29,32]`. Deleting 32 leaves the actual allocation `[31,32]` in band 35 unhit.

A separate synthetic batch checks the residue of `7·11` modulo `6·5`. With block 32 omitted, a synthetic candidate `u=35` realizes `[31,32]` and has unit gcd with the wrong stock 6, yet the checker rejects the cover. The published-data check covers incidence only. Original candidate routing, stock divisibilities, membership in the native factor lists, and faithfulness of their native residues are external premises. The 56 earlier-covered bands and original-key exclusion are outside this replay.

## Replay

```sh
bash replay.sh
```

Use the included Elan marker or set `LEAN` to a Lean 4.28.0 release binary. The replay checks source hashes, compiles in a fresh directory, and audits all 12 theorem declarations.

Optional byte-exact regeneration from the [pinned #3056 directory](https://github.com/Samsen879/a303656/tree/75e87bd4c609526b75b59a12cf36723983299708/analysis/d13_j9_693617_17_full_multicover) needs only `SHA256SUMS` and `receipt.json`. SHA-256 values are in the extractor. It reads only band IDs, orientations, and selected labels from the receipt. The replay uses no native arithmetic engine.

```sh
set -o pipefail
python3 -IB extract_cover.py SOURCE_3056_DIR | cmp Native3056.lean -
```
