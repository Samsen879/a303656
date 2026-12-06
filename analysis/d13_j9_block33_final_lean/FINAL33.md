# Original fixed-U j=9 (1,17) block-33 receipt closure

This delta applies the exact [#3012 checker](https://github.com/Samsen879/a303656/pull/3012), head `1c7cf761ce9e30f6c2a3d39b59010738eab191d5`, to the [#3016 certificate](https://github.com/Samsen879/a303656/pull/3016). The checker file `CompleteLanes.lean` hashes to `083ce049c3c06869794116784df83f26293f7085e8617112073fe8988bd861a4`.

From an empty directory apply the local Lean patches in this order, then apply the final delta. Each patch adds files beneath `D13-j9-block33-six-lean`.

1. `D13-j9-block33-six-lean.patch`
2. `D13-j9-block33-round24-lean.patch`
3. `D13-j9-block33-next32-lean.patch`
4. `D13-j9-block33-after3001-lean.patch`
5. `D13-complete-lanes-lean.patch`
6. `D13-j9-block33-final-lean.patch`

Use the Lean Std 4.28.0 marker or set `LEAN` to the full path of the installed release binary. The offline replay in the assembled source directory is

```sh
bash replay_final33.sh /path/to/next32 /path/to/after3001 /path/to/last /path/to/clipped /path/to/final
```

Each argument takes the corresponding published compact directory in the table below. The two base patches already carry the earlier compact receipts. The following commands can fetch the remaining files from the immutable heads. Only the named compact inputs are read, and the replay runs none of the published arithmetic scripts.

```bash
root=https://raw.githubusercontent.com/Samsen879/a303656
fetch() {
  local dest=$1 head=$2 dir=$3 count=$4 file
  shift 4
  mkdir -p "$dest"
  for file in SHA256SUMS plan.json fold.json "$@"; do
    curl -fsSL "$root/$head/analysis/$dir/$file" -o "$dest/$file" || return
  done
  for ((i=0; i<count; i++)); do
    printf -v file 'tile-%02d.json' "$i"
    curl -fsSL "$root/$head/analysis/$dir/$file" -o "$dest/$file" || return
  done
}
fetch next32 08bcccce3c09e63e5299ad3080d3f88ed10ae879 d13_j9_factor33_next32 32 omit.json controls.json
fetch after3001 a3d5e0cc6a34b57a5bf729436f15d5bc92153316 d13_j9_factor33_after3001 32 omit.json controls.json
fetch last 74c86da46574743ff48cd1477424fcec8ce6be8f d13_j9_factor33_from_0b741ed9 32
fetch clipped eb0eb2a4eadad9ed71cbbe89a0e2977545cfc80d d13_j9_factor33_from_6b6df01 32
fetch final 1a43c693f52966548e453250017e3fd3d3be2db7 d13_j9_factor33_final_signed_window 1 omit.json controls.json handoff.json
bash replay_final33.sh next32 after3001 last clipped final
```

| Input | Manifest SHA-256 | Main fold SHA-256 |
| --- | --- | --- |
| #3001 | `cb8f222ca3f91a30fd78fa4beaab5212c4d8c05645f01470ce5226bf746c2fb1` | `0b8d7c53ffbc025756c1ecde0c1657e328bf4f19662b4c934b1cafac6b732443` |
| #3007 | `d9095552ec28ea04550fb60fe85133b9e4548fc46fc74cd8de90fe723dd1d8e4` | `0b741ed9c172a9dd857edbd64e39ec0bd503d3707199e3249e66de6565b2c222` |
| #3010 | `778c5b213ef15e1c7bf2de8ef47fedac98047bf3861c6777d6b171598c90c602` | `6b6df01b17252c0296811923c71f47d381481e26a07e9759f6461efd1042f941` |
| #3013 | `e84b320e206d37ff2699b9939e70e6b4aa264d2593f3469fdfac67a969a8d248` | `55197cba26a00dc4e628b0e29f8d565f86c0288072d7a2ecb63a07c46a0bcb14` |
| #3016 | `8759300e3e6a2d844b77aae64b0bece473d1a650a0dd64cf132ff241d1a1d6d7` | `a0bb357eb751973d1b291b3f405669a180d9ecb7b478993f784d1f035cd7eb37` |

The exporter binds the ordered receipt hashes and half-open intervals at each handoff and derives literals from the pinned files. The published #3016 omission is the exact #3013 carry. The numeric proof starts at the imported #3007 fold, appends the #3010 and #3013 residue lists, and checks the resulting clipped value against the literal #3016 omission value. It next appends the single final residue and checks the literal complete value and gcd. The cumulative lowercase hex commitments are `2499cdd4bf4fe0a81d39d044df5700a3396063154ecb1baeb3735bbfc971a54d` and `09579c5fbd561c896859f3711e8b44535e5315dddfdee14518648204244c44df`, respectively.

Lean proves every lane's complement is empty with all 160 receipts and the total is 10,711,829,063. Omission restores exactly lane 14's `[1275068416,1338978632)`, leaving 63,910,216 open and 10,647,918,847 covered. The omitted checker rejects despite the clipped fold's gcd of one. The full checker derives each lane's gcd from its inclusion in the checked aggregate.

The conditional theorem requires every literal residue to equal its true modular progression product. It then gives a unit true product on each lane and a unit true aggregate. The source-facing theorem applies only to the already structured block-31/33 pair using the existing signed projection. The original allocation edges `{30,31}`, `{31,33}`, earlier residual prime floor 296,728,550,909, eligibility for the original source equations, and native block-30 and block-31 exclusions remain external to this delta. Receipt provenance and GMP faithfulness remain external as well. This is a block-33 check, with no wider j=9 or D13 conclusion.
