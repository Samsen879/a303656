# Exact public replay
Take the pinned [#2967](https://github.com/Samsen879/a303656/tree/1a2d2433952577eb08a02be0fea971c5c6022020/analysis/class8-balanced-signed-prefix-16384) subtree as `a303656-balanced-signed-prefix`; assemble all its pinned dependencies in the same common parent using its README. Keep the ordinary manifests intact.
```sh
sha256sum -c SHA256SUMS.txt
python3 -B verify_earlier.py COMMON_PARENT | cmp - ROOT_REPLAY.txt
```
Only standard-library Python and exact ordinary files are needed.
