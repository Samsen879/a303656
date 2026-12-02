# D13 j=9 block 33 after #3001

Apply the local #2991, #2996 and #3001 Lean patches in order, then this small delta. Alternatively assemble the exact public [#3005](https://github.com/Samsen879/a303656/pull/3005) Lean source at head `8934961850d926c0b0122057460d22a07e966184` as described in its `ASSEMBLE.md`, then add these files to that directory. Its `NEXT32.sha256` hashes to `0769e073702d3910590ae75b85ff16d818dbad3b9605d29a9ed8ba0a58b9d9bd`.

Use Lean Std 4.28.0 with the pinned Elan marker, or set `LEAN` to the full path of the release binary. Pass the two pinned public input directories to `bash replay_after3001.sh`. The replay after obtaining these inputs is offline. The adapter includes only source and hashes.

```sh
root=https://raw.githubusercontent.com/Samsen879/a303656
prior=$root/08bcccce3c09e63e5299ad3080d3f88ed10ae879/analysis/d13_j9_factor33_next32
current=$root/a3d5e0cc6a34b57a5bf729436f15d5bc92153316/analysis/d13_j9_factor33_after3001
for dir in prior current; do
  mkdir -p "$dir"
  url=${!dir}
  curl -fsSL "$url/SHA256SUMS" -o "$dir/SHA256SUMS" || exit
  for file in plan fold omit controls $(seq -f 'tile-%02g' 0 31); do
    curl -fsSL "$url/$file.json" -o "$dir/$file.json" || exit
  done
done
bash replay_after3001.sh prior current
```

The #3007 manifest SHA-256 is `d9095552ec28ea04550fb60fe85133b9e4548fc46fc74cd8de90fe723dd1d8e4`. The #3001 manifest is `cb8f222ca3f91a30fd78fa4beaab5212c4d8c05645f01470ce5226bf746c2fb1` and its fold file is `0b8d7c53ffbc025756c1ecde0c1657e328bf4f19662b4c934b1cafac6b732443`. The exporter checks the handoff, exact compact input bytes and referenced receipt identities, the 32 physical endpoint pairs, and the published numeric fold hashes. The Lean constants are generated afresh.

| Input | Covered | Remaining | Numeric fold SHA-256 |
| --- | ---: | ---: | --- |
| #3007 with the #3001 prefix | 6,375,342,080 | 4,336,486,983 | `09fa8d86689c1fd199de67b0f92060ea5a92666be710d06d7f0f7850a29f3a5d` |
| Actual omission of #3007 tile 00 | 6,308,233,216 | 4,403,595,847 | `b839cfc6c54046fd69c5b530d457c8593b61679a674cd9daa26dc0dab47d6b8a` |

Lean checks the two bounded folds and gcds of one. The new numerical proof starts at the imported #3001 fold. The count proof adds the new spans to the imported #3001 covered total. At each lane seam the checker establishes the prefix's gap-free geometry, then `gaps_resume` computes the new complement from the delta alone. Omitting tile 00 restores precisely lane 3's `[469762048, 536870912)` and preserves all other lane gaps. Every lane still has a tail gap, and every whole-lane reporter rejects.

The modular exclusion theorem takes the prefix and delta product faithfulness as separate explicit premises. Actual GMP execution, raw receipt provenance and original source-to-lane hypotheses remain external. The checkpoint leaves the block-33 branch and the full j=9 exclusion open.
