# Exact all-depth square-content descent on a frozen H91 branch

The proof is in h91_even_branch_content_descent.py. Four authenticated base roots at 20278919 lift uniquely at each successive depth on the original frozen even subprogression. Any odd valuation excludes the entire bounded norm. At depth 2h, every putative full certificate must absorb exactly h factors of the inert prime into its square content. Reduction preserves the original orientation; the depth-two and depth-four congruence controls are not complete roots of the remaining global cofactor.

```sh
sha256sum -c SHA256SUMS.txt
set -o pipefail
python3 -I -B h91_even_branch_content_descent.py | cmp ROOT_REPLAY.txt -
```
