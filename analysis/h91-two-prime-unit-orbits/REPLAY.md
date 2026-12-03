# H91 two-prime oriented unit orbits

The derivation is in the opening docstring of h91_two_prime_unit_orbits.py. Exact valuation at the split prime 1621 and the two split factors above 5 give six distinct allocations. On the specified frozen subfamilies the same residue criterion and positive-unit height descent apply to all six. The odd 90227 control excludes every allocation on its native subprogression. The matched even control only removes that particular local obstruction. The positive example at Z=1008 is explicitly nonfrozen and does not give a tenth frozen witness.

```sh
sha256sum -c SHA256SUMS.txt
set -o pipefail
python3 -I -B h91_two_prime_unit_orbits.py | cmp ROOT_REPLAY.txt -
```
