# Exact p-adic square density and signed interval counting
Use the public source overlay as in [#3338](https://github.com/Samsen879/a303656/pull/3338) and the [#3038](https://github.com/Samsen879/a303656/pull/3038) replay. Supply the prior receipts from [#3338](https://github.com/Samsen879/a303656/pull/3338), [#3303](https://github.com/Samsen879/a303656/pull/3303), and [#3314](https://github.com/Samsen879/a303656/pull/3314) locally under the literal filenames read in the verifier. The Python docstring gives the Haar-density and finite-interval formulas; the script authenticates every consumed source.
```sh
sha256sum -c SHA256SUMS.txt
set -euo pipefail
python3 -I -B d13-j1-1649-17-square-density.py "$INPUTS" "$PR3158" "$PR3285_PROOF" "$PR3038_REPLAY" | cmp d13-j1-1649-17-square-density-receipt.json -
```
At auxiliary prime 4297 the two coarse square residues ±1339 in each native band fail all lifts by odd lower valuation. The six-band projected difference does not exclude a whole key or furnish a witness.
