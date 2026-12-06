# Rational-function obstruction on the native even branch

The proof is in the opening docstring of h91_even_branch_rational_norm_obstruction.py. It preserves the original frozen depth-two branch of [#3205](https://github.com/Samsen879/a303656/pull/3205), all six allocations, and the new precise orientation after inert content removal. It rules out bounded-coefficient rational charts, not arbitrary integral cofactors. The two literal local controls are not frozen witnesses.

```sh
sha256sum -c SHA256SUMS.txt
set -o pipefail
python3 -I -B h91_even_branch_rational_norm_obstruction.py | cmp ROOT_REPLAY.txt -
```
