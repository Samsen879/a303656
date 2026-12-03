# H91: uniform clipped-window discrepancy and a false local pass

For the six fixed rows of [#3196](https://github.com/Samsen879/a303656/commit/bd12745e71610544a4963fc626c4efee4a2a49d8), with each positive odd cap set to 1, the actual count of zero-hit positions differs from the window length times the full-period zero-hit fraction by strictly less than 304.379 on every finite integer window. With all caps set to 3 the bound is 2117.518; for caps (1,3,1,3,1,3) the bound is 820. These are bounds for the literal finite panel, not for actual represented norms.

For an aggregate signed residue block with modulus m and weight C, the centered periodic prefix at s in [0,m) is G_m(s)=sum_(a<s)c_a-Cs/m. Thus the centered count is exactly G(h+1)-G(l), with G(t)=sum_m G_m(t mod m). Condition on t modulo 197. Each block is constrained only modulo gcd(197,m), and G_m is affine between recorded jumps. The extrema on each congruence segment lie at its two allowed endpoints. Sum these extrema for a rigorous envelope, without assuming simultaneous attainment. For a specified length N use the linked endpoint phases r and r+N. All numerical bounds are certified by integer arithmetic with one shared denominator.

For the original frozen progression, the exact three t in the half-open window [0,107671037103) congruent to 1175107921 modulo 36516630239 all pass the six-row panel at every positive finite odd cap. Their native valuation tuples are (2,0,0,0,0,0). However, the archived inert prime 1439 has valuation exactly one at all three, excluding the original bounded oriented norm equation for every admissible (R,D). The script uses the necessary norm U^2-11D^2=100W, retains the original height and residue, and derives the contradiction after removing the forced 10079 factor from both coordinates. The same depths persist along the separate exact progression through each point modulo 1032198368578629288920039. This is not a new positive witness; no global norm classification follows.

## Replay

```sh
sha256sum -c SHA256SUMS.txt
set -o pipefail
python3 -I -B h91_survivor_cell_uniform_discrepancy.py | cmp ROOT_REPLAY.txt -
```

Dependencies are exact text overlays from #3196 and are hash-pinned in the script.
