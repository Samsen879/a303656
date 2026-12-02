# Exact public replay
Take the pinned [#2972](https://github.com/Samsen879/a303656/tree/2bf5d805c45d6b1613f7f7298ffa2747bcea1299/analysis/class8-earlier-block-8192) subtree as `a303656-earlier-block`. Its README links the exact preceding archived source directories; assemble them as sibling directories under a common parent, keeping each source manifest intact.
```sh
sha256sum -c SHA256SUMS.txt
python3 -B verify_joint_rows.py COMMON_PARENT | cmp - ROOT_REPLAY.txt
```
The replay uses standard-library Python and ordinary source files only.
