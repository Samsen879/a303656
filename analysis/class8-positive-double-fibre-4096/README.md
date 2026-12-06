# Exact public replay
Take the pinned [#2976](https://github.com/Samsen879/a303656/tree/4fa2e2498a6950b401cd64a0b82f40b8e56b983c/analysis/class8-terminal-mark-joint-signed-4096) subtree as `a303656-joint-signed-rows`. Assemble its pinned public antecedents as sibling directories under the same common parent, following the parent READMEs and keeping all manifests.
```sh
sha256sum -c SHA256SUMS.txt
python3 -B verify_positive_cover.py COMMON_PARENT | cmp - ROOT_REPLAY.txt
```
The replay needs ordinary pinned source files and standard-library Python only.
