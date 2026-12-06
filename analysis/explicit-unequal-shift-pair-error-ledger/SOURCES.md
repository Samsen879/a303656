# Source pins and replay

These are the unchanged local archive pins used for the ledger. Included copies of
their relevant proof files and of the original arithmetic modules can be checked
with **sha256sum -c SHA256SUMS**. The table identifies the parent archive bytes.

| Input archive | SHA256 | Included proof |
|---|---|---|
| a303656-effective-completion.zip | 4cc0c65d7412cc00a00648d69c8876f481a96d1cf0e05acf2f8b4a876567dc09 | sources/COMPLETION.md |
| a303656-effective-wedge-cover.zip | fd5e77066b6cc70a21cddd8eaaa439163821dbf7453816c59bdd20add507068f | sources/WEDGE_COVER.md |
| a303656-effective-totient.zip | 4138d24d9eb1a46523d171f3408844f98aa06b20894c32fb3392abf2890c233f | sources/TOTIENT.md |
| a303656-effective-boundary-rows.zip | a32cf57a506a205c9f0908eb5735becf30816eebb93fabdecd7237c565c19d88 | sources/BOUNDARY_ROWS.md |
| a303656-mod60-individual.zip | a4c6606b17774a6d71aaf5d98864c836bfdad0118e1a2a5643dbe16c390aaad3 | sources/PAIR_MOD60.md and sources/PAIR_MOD15.md |
| a303656-active-signed-tail.zip | 3c9334e26213eb5173dde65e0528d2e6f822621332825ced9175281f57f422bd | sources/ACTIVE_TAIL.md and sources/ACTIVE_TAIL_REPLAY.txt |

**ledger.py** and **verify.py** are the new source. **completion.py** and
**boundary.py** are unchanged from the named completion and boundary inputs.
The remaining Python modules are unchanged from the active signed-tail replay,
so the frozen score is reconstructed by its published arithmetic rather than
rounded or reoptimized. The finite verifier uses the standard library, exact
integer or rational arithmetic, and no services or network.

[Public original witness definition](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A303/A303656.seq)
