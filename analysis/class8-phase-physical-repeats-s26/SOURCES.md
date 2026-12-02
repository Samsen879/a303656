# Source pins and cold replay

| Input | Pin |
|---|---|
| a303656-signed-prefix-onset plain-file source | Manifest SHA-256 b3e1a879554d87a1c1e3ec4a198eaca84425b1c0e5ac508a077db17b4a5e5662 |
| a303656-directed-repeats.zip | SHA-256 6993f46a034fb3cc22bcba3ee3d27151877d8a2432342db0ef4f7de6e2b88f8d |

The signed-prefix input supplies the frozen score, adaptive
arithmetic and the exact weighted prefix ledger. The directed
repeat input supplies **diagonal.py** and the classwise norm
majorant. The copied text sources are under **sources/** and
the inherited Python modules retain their exact bytes.
Only **repeat_uniform.py** and **verify.py** are new analysis code.

The build checks the two source pins, copied files and the
directed signed-prefix decimals used in the replay. It then
runs from a clean source-only directory in isolated Python
and compares stdout with **ROOT_REPLAY.txt**.

Run **python3 -B verify.py** and **sha256sum -c SHA256SUMS**.
