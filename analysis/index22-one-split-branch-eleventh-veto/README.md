The split rank-three branch \(v=0,\ a=6,\ s=1,\ z=(10,10,0,0,0)\) has **\(11^{23}=895430243255237372246531\) original roots modulo \(11^{10}\) and zero roots modulo \(11^{11}\)**. Original row 31 has the constant carry \(10\) on the entire tenth-layer branch. This is the sole tenth-capable branch in that literal mod-121 parent, so the parent closes at layer eleven. The other 13 tenth-capable split branches and the rank-two parents remain outside this calculation.

The literal parent is
```text
(1,45,4,104,47,59,99,0,30,67,48,72,56,60,110,0,
 38,100,90,26,81,119,66,0,119,54,49,27,45,112,55,0)
```

### Precision contract and certificate

Suppose \(A,B,C\) are integral polynomial functions over \(\mathbb Z_p\) and all three are divisible by \(p^\nu\) on a branch. For \(L\ge 2\nu\), their residues modulo \(p^{L-\nu}\) determine \(AB-C^2\bmod p^L\). Equivalently, compute the product of the normalized potentials modulo \(p^{L-2\nu}\). The difference of two products has a factor of valuation at least \(\nu\) multiplying each potential difference, so an original-coordinate prefix modulo \(p^{L-\nu}\) suffices.

Here original row 31 is \(A_{16}B_{16}-C_{16}^2\). Four weighted nodes certify that the three potentials vanish modulo \(11^4\) on the tenth chart. With \(L=11\) and \(\nu=4\), the **original mod-\(11^7\) prefix** therefore suffices. In particular, the weight-seven pivot and all subsequent head corrections can be left out of the evaluation of this row.

After the literal tenth-pivot substitutions, the weighted support through precision \(11^7\) takes 29 nodes. The normalized potentials \((A_{16},B_{16},C_{16})/11^4\bmod 11^3\) have these exact Newton coefficients, where \(X,Y\) are free chart coordinates 0 and 2:

| Term | \(A_{16}/11^4\) | \(B_{16}/11^4\) | \(C_{16}/11^4\) |
|---|---:|---:|---:|
| \(1\) | 154 | 121 | 374 |
| \(X\) | 649 | 880 | 1320 |
| \(Y\) | 605 | 121 | 847 |
| \(\binom X2\) | 1089 | 484 | 726 |

Multiplication modulo \(1331\) gives the constant \(1210=10\cdot11^2\) for the normalized norm difference. Thus \(F_{31}\equiv10\cdot11^{10}\pmod{11^{11}}\). The replay constructs a genuine tenth root and independently obtains carry \(10\) and a zero ambient row-31 Jacobian from the original evaluator. The polynomial certificate extends that rejection to every tenth root in the parent.

### Pinned replay

Save as `split11.py` and run `python3 -B split11.py rank_three_ninth.py`. The replay pins the predecessor source and all three branch packets, then prints the original 32-coordinate tenth root and its rejection. [Frozen #504 evaluator and ninth replay](https://github.com/Samsen879/a303656/blob/6e7d497b0840bf8fc289e5d11bb32f9b6d892802/analysis/index22-ninth-rank-three/rank_three_ninth.py)

Independent pinned replay exited zero. This is a one-parent result.
