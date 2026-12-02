# Complete residue-lane cover

This source-only increment uses the interval, modular fold and block-33 projection modules from the existing #2991 Lean patch. The SHA-256 of that base patch is `4838eb34f21a979d43eb9c4d33842993adcf717371ece501889fc83033023bd6`.

From an empty directory apply the base patch and this delta, then change to the assembled directory. Use the pinned Lean Std 4.28.0 Elan marker or set `LEAN` to the full path of the release binary.

```sh
git apply --whitespace=error /path/to/D13-j9-block33-six-lean.patch
git apply --whitespace=error /path/to/D13-complete-lanes-lean.patch
cd D13-j9-block33-six-lean
bash replay_complete_lanes.sh /path/to/pinned-3010
```

The #3010 input directory needs two exact public files. To obtain them from the immutable head, use the following commands. Replay with a local copy of those files is offline.

```sh
url=https://raw.githubusercontent.com/Samsen879/a303656/74c86da46574743ff48cd1477424fcec8ce6be8f/analysis/d13_j9_factor33_from_0b741ed9
mkdir -p pinned-3010
for file in SHA256SUMS fold.json; do
  curl -fsSL "$url/$file" -o "pinned-3010/$file" || exit
done
bash replay_complete_lanes.sh pinned-3010
```

| Public #3010 input | SHA-256 |
| --- | --- |
| `SHA256SUMS` | `778c5b213ef15e1c7bf2de8ef47fedac98047bf3861c6777d6b171598c90c602` |
| `fold.json` | `6b6df01b17252c0296811923c71f47d381481e26a07e9759f6461efd1042f941` |

`CompleteLanes.chain_iff_empty` identifies the exact adjacent-interval condition with valid ordered intervals and an empty half-open complement. Given receipt faithfulness, `faithful_fold` identifies the receipt fold with the true progression product modulo the stock. Then `true_units` establishes gcd one for that true product on each accepted lane. `excludes` requires that every eligible source candidate supply an in-range lane term above one that divides the stock. The checker operates on supplied receipts. Authenticity of the native receipt products and the source-to-lane implication are explicit premises.

The synthetic control uses residues mod 2 to cover the integer interval `[2,11)` under composite modulus 143. The even lane uses tile lengths 3 and 2, the odd lane uses lengths 3 and 1. Lean checks all four literal receipt residues against the true factors and proves exclusion. Ending the even lane's shortened tile one index early leaves `[4,5)`, namely the integer term 10. Both bounded lane folds still have gcd one, and the whole cover is rejected.

The native negative uses the exact receipt index rows from the hash-pinned #3010 fold. Geometry-only local ordinals preserve their order and endpoints. Lean checks eight nonempty lane tails, 8,522,825,728 covered addresses and 2,189,003,335 remaining, and proves whole-branch rejection for every possible residue assignment. The lane-3 tail alone is `[1006632960, 1338978633)`. The published bounded gcd is one. No residue from #3010 needs to be imported or recomputed for this negative. Raw receipt provenance and the GMP products remain external, and the native branch stays open.
