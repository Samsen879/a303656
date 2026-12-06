# Public replay of the block-30 closure

Extract the compact package into a fresh directory. The cold replay
needs Python 3 and the bundled arithmetic commitments and receipts.
It needs no raw stock or native projection archive. The inherited
signed arithmetic scope is pinned by the previous verified endpoint
certificate. The replay authenticates and folds all 41 earlier unit
receipts before it checks the new primary and retile products.

```bash
set -euo pipefail
sha256sum -c SHA256SUMS
python3 -B close.py fold --receipts tile-[0-9][0-9].json | cmp fold.json -
keep=()
for receipt in tile-[0-9][0-9].json; do
  if [ "$receipt" != tile-23.json ]; then keep+=("$receipt"); fi
done
python3 -B close.py fold --receipts "${keep[@]}" | cmp omit-short.json -
```

The verifier recomputes both scalar endpoint groups for each numeric
receipt. It also checks the shortened main layout, the sizes and
endpoints of all four shortened residue classes, their combined
product, the exact gcd, and disjoint factor-index coverage. The fast
path uses the numeric products in the receipts.

To regenerate the five numeric products of the shortened tile under
the same cap, use C++17, GMP and Linux prlimit. This invocation submits
only one tile, so its arithmetic result matches its sealed receipt
and its fold still shows a gap for the other 23 new tiles.

```bash
c++ -O3 -std=c++17 ancestor/progression_seams.cpp -lgmpxx -lgmp -o progression_seams
timeout -k 5 900 python3 -B close.py fold --binary ./progression_seams --receipts tile-23.json
```

On a different host, establish memory headroom first with the included
packed multiplication probe. It evaluates no factor addresses. The
admission estimate adds 206595928 bytes of coefficient, packed-output
and framework reserves to 1024 times the reported peak virtual
memory in KiB, which is the third output field. Use a prediction
below 368 MiB before numerical admission. Every arithmetic process
uses a hard 384 MiB address-space cap. The actual run also uses an
overall 900-second guard, serial measured-time admission and observed
memory cutoffs.

```bash
c++ -O3 -std=c++17 ancestor/memory.cpp -lgmpxx -lgmp -o memory
timeout -k 1 25 prlimit --as=402653184:402653184 -- ./memory
scratch="$(mktemp -d)"
timeout -k 5 900 python3 -B close.py run --binary ./progression_seams --out "$scratch"
python3 -B close.py fold --receipts "$scratch"/tile-[0-9][0-9].json | cmp fold.json -
```

The exact exclusion is limited to the committed block-30
smaller-factor progression. Only a complete unit fold closes that
branch. The block-33 allocation and original signed window remain
open.
