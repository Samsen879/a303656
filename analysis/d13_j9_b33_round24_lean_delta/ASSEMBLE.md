# Assemble the exact Lean delta from pinned source PRs

Obtain the Lean base from [#2997](https://github.com/Samsen879/a303656/pull/2997)
at commit `918e5c086fd3af2feace875ba9c0752688c17d47`,
directory `analysis/d13_j9_b33_six_lean_batch`. Obtain the numerical
receipts from [#2996](https://github.com/Samsen879/a303656/pull/2996)
at commit `e0245aa90e0752779e85f1c877278c81b6a7c7a9`,
directory `analysis/d13_j9_factor33_round24`. This PR adds only
the following overlay. Use the plain-text directories, not a raw archive.

```sh
dest=$(mktemp -d)
cp -R "$base_src/." "$dest/"
cp "$this_src/"{BatchJoin.lean,RoundData.lean,Round24.lean,ROUND24.md,ROUND24.sha256,export_round24.py,replay_round24.sh} "$dest/"
mkdir "$dest/round24"
for f in SHA256SUMS controls.json fold.json omit.json plan.json; do
  cp "$numeric_src/$f" "$dest/round24/"
done
cp "$numeric_src"/tile-[0-9][0-9].json "$dest/round24/"
(cd "$dest" && bash replay_round24.sh)
```

`ROUND24.md` describes the result and the alternate patch-form
workflow from its original development. The public workflow above
uses the same input hashes and needs no patch files. Authenticity
and GMP progression-product faithfulness are explicit premises.
