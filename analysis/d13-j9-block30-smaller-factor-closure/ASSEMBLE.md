# Assemble the exact public closure
Download the ordinary files of the [pinned #2980 subtree](https://github.com/Samsen879/a303656/tree/15e4f72199a70dda3013a99d17bf88fdc5bd7acc/analysis/d13-j9-block30-next-24-factor-tiles) to a directory. Then run:
```sh
python3 -B assemble.py DIRECTORY_OF_2980_FILES NEW_EMPTY_OUTPUT
cd NEW_EMPTY_OUTPUT
sha256sum -c SHA256SUMS
```
Now run the normal and omission commands in REPLAY.md. This supplement does not duplicate unchanged ancestor files; the assembler checks every reconstructed byte. No raw archive is needed.
