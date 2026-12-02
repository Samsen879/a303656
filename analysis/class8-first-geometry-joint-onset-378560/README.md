# Standalone replay from two exact public source trees

This increment reuses unchanged text rather than duplicating it. Obtain
the [pinned #2901 subtree](https://github.com/Samsen879/a303656/tree/abcad7c9f7f7648eae00bb44e38af6c96dec5b22/analysis/class8-signed-endpoint-joint-onset-404540).
Then run:

```sh
python3 -B assemble.py PATH_TO_2901_SOURCE NEW_OUTPUT_DIRECTORY
cd NEW_OUTPUT_DIRECTORY
sha256sum -c SHA256SUMS
python3 -B first_geometry_verify.py | cmp - ROOT_REPLAY.txt
```

The assembler checks each exact target file and rejects missing or modified
inputs. `SHA256SUMS` describes all 80 assembled source files, not just the
increment tracked in this draft. No external input archive is required.
