# Reconstruct a bounded H91 norm witness from one complete modular root

The derivation is in h91_ideal_lattice_reconstruction.py. On the original frozen branch with even content at 90227, an explicit square-content divisor and a root of 11 modulo the entire residual norm are a necessary and sufficient certificate. The fixed 48-vector search starts from the exact index-N quadratic ideal and uses Gauss reduction. It does not search the original R height window.

The native replay constructs both ideals at the actual split divisor 1621. It does not have a root modulo the whole frozen cofactor. The composite positive control at Z=3504 is nonfrozen. Scope and prior orientation are inherited from [#3205](https://github.com/Samsen879/a303656/pull/3205) and [#3208](https://github.com/Samsen879/a303656/pull/3208).

```sh
sha256sum -c SHA256SUMS.txt
set -o pipefail
python3 -I -B h91_ideal_lattice_reconstruction.py | cmp ROOT_REPLAY.txt -
```
