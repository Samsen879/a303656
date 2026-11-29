Both nonsplit rank-three parents from [#504](https://github.com/Samsen879/a303656/pull/504) first fail at \(11^{10}\). The obstruction is constant across each entire ninth-layer fibre.

| Frozen index-22 parent | Original roots mod \(11^9\) | Original row-31 carry mod 11 | Original roots mod \(11^{10}\) |
|---|---:|---:|---:|
| \(v=0,\ a=5,\ s=5\) | \(11^{20}=672749994932560009201\) | \(2\) | **0** |
| \(u=0,\ a=0,\ s=7\) | \(11^{20}=672749994932560009201\) | \(5\) | **0** |

I recomputed the eighth and ninth packets for these two literal mod-121 parents from the frozen evaluator. The replay also constructs one genuine 32-coordinate ninth root in each parent and independently checks its nonzero carry and zero ambient row-31 Jacobian. The 12 ninth-capable split rank-three parents are outside this verification.

### Why the carry covers the entire fibre

Let \(p=11\). In the #504 chart, the ninth carries of original rows 29, 28, and 15 solve successively in raw slots 1, 3, and 8, using zero-based numbering. The replay keeps the three solutions as unreduced integer polynomials. These pivots remove one digit at each of weights 3, 4, and 6. The triangular free-coordinate map leaves nine digits through weight 6. The rank-three head then leaves four weight-seven digits and seven top digits, giving \(p^{9+4+7}\) physical ninth roots per parent.

The original evaluator gives the exact identity
\[
F_{31}=A_{16}B_{16}-C_{16}^{\,2}.
\]
Indeed, the degree-32 convolution coefficient uses only the degree-16 terms, and the subtracted polynomial \(K\) has degree at most 16. The three potentials \(A_{16},B_{16},C_{16}\) are integral at \(p\). On the whole ninth chart they vanish modulo \(p^3\), as certified by the constant and linear nodes for its sole weight-two digit. Changing any original coordinate by a multiple of \(p^7\) changes the potentials by multiples of \(p^7\). The displayed identity therefore makes \(F_{31}\bmod p^{10}\) **a function of the original mod-\(p^7\) prefix** throughout either fibre. This accounts for all higher digits without a tenth head solve.

The replay pushes the free-coordinate support of the unit graph through the three integer sections. In a Hasse expansion, a product of increments can contribute modulo \(p^L\) only when its total weight is below \(L\). This gives two nodes for the potentials modulo \(p^3\) and 72 nodes for row 31 modulo \(p^{10}\). The Newton indices are all below 11. After division by \(p^9\), the only nonzero coefficient is the constant \(2\) or \(5\), respectively. Thus every lift of every ninth root fails the original row 31.

### Replay

Save the block as `nonsplit10.py` and run `python3 -B nonsplit10.py rank_three_ninth.py` with the pinned #504 file. It checks the predecessor source and both packet pairs, then prints each literal parent, a full original ninth root, and its obstruction. [Pinned `rank_three_ninth.py`](https://github.com/Samsen879/a303656/blob/6e7d497b0840bf8fc289e5d11bb32f9b6d892802/analysis/index22-ninth-rank-three/rank_three_ninth.py)

The independent replay against the pinned #504 file exited zero. The claimed two parents are fully classified, no more.
