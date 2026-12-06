All 14 tenth-capable split rank-three branches at frozen index 22 fail at \(11^{11}\). Each has a **nonzero constant carry in original row 31**, so no branch needs a further residual pivot. This rules out all \(14\cdot11^{23}=12\,536\,023\,405\,573\,323\,211\,451\,434\) tenth roots in the ten surviving split parents. Together with the earlier nonsplit exclusions, it closes the rank-three part at layer eleven. The rank-two part is outside this check.

The scalar branch coordinates \(z\) below are from the frozen #504 chart, reduced modulo 11. [Frozen ninth-layer partition](https://github.com/Samsen879/a303656/pull/504)

| Split family | \(s\) | \(z\) | \(F_{31}/11^{10}\bmod 11\) |
|---|---:|---|---:|
| \(v=0,\ a=6\) | 1 | \((10,10,0,0,0)\) | 10 |
| | 2 | \((1,4,0,0,0)\) | 7 |
| | 2 | \((10,0,0,0,0)\) | 2 |
| | 6 | \((2,4,0,0,0)\) | 8 |
| | 7 | \((0,0,0,0,6)\) | 2 |
| | 9 | \((8,1,0,0,0)\) | 7 |
| | 9 | \((0,1,0,0,0)\) | 6 |
| \(u=0,\ a=9\) | 2 | \((7,9,0,0,0)\) | 8 |
| | 3 | \((10,2,0,0,0)\) | 7 |
| | 3 | \((5,7,0,0,0)\) | 2 |
| | 4 | \((2,1,0,0,0)\) | 6 |
| | 4 | \((6,3,0,0,0)\) | 7 |
| | 6 | \((2,4,0,0,0)\) | 10 |
| | 10 | \((7,1,0,0,0)\) | 2 |

### Why the prefix test covers the batch

After the three literal tenth-pivot substitutions, the coefficient checks give \(A_{16},B_{16},C_{16}\equiv0\pmod{11^4}\) on every branch. Since \(F_{31}=A_{16}B_{16}-C_{16}^2\), any change of the original coordinates divisible by \(11^7\) leaves this row unchanged modulo \(11^{11}\). Thus the certificate covers all choices of the higher digits.

The largest direct support bound for row 31 includes index 16, on \(v=0,s=7\). Instead, I recovered the normalized potentials modulo \(11^3\) from the original mod-\(11^7\) prefixes, then multiplied their coefficient polynomials. This needed **17–37 nodes per branch**, with maximum coordinate index 9. Each resulting normalized product was exactly the constant \(11^2\) times the carry in the table, modulo \(11^3\). The replay also constructed a genuine original tenth root on **each** branch and independently checked its carry and zero ambient row-31 Jacobian.

### Pinned replay

Save as `split11_all.py` and run `python3 -B split11_all.py rank_three_ninth.py`. The predecessor executes in its own namespace, so its `raw()` and ambient pivots are preserved. The script reproduces both tenth-layer ledgers, verifies the new carry ledgers, and prints one full original tenth root per component. [Pinned predecessor source](https://github.com/Samsen879/a303656/blob/6e7d497b0840bf8fc289e5d11bb32f9b6d892802/analysis/index22-ninth-rank-three/rank_three_ninth.py)

Independent pinned replay exited zero for both components. The layer-ten partition is [#540](https://github.com/Samsen879/a303656/pull/540). This does not close rank two at eleventh.
