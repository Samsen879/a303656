All **22 ninth-capable split rank-three branches** at frozen index 22 are classified. **Fourteen branches in ten literal mod-121 parents reach \(11^{10}\)**. Each contributes \(11^{23}\) original-coordinate roots. The other eight branches fail by a constant nonzero carry in original row 30.

| Split family | Tenth-capable branches for \(s=0,\ldots,10\) | Total |
|---|---|---:|
| \(v=0,\ a=6\) | \(0,1,2,0,0,0,1,1,0,2,0\) | 7 |
| \(u=0,\ a=9\) | \(0,0,1,2,2,0,1,0,0,0,1\) | 7 |

The split rank-three total is **\(14\cdot11^{23}=12\,536\,023\,405\,573\,323\,211\,451\,434\)**. On each surviving branch, \(11^{16}\) ninth roots extend, each with \(11^7\) children. Together with the earlier rank-two count and the two nonsplit exclusions, this gives **\(264\cdot11^{30}+14\cdot11^{23}=4\,606\,642\,211\,522\,034\,937\,672\,847\,402\,454\,898\)** tenth roots on the frozen seed, in 32 literal mod-121 parents. The classification is at finite precision in the frozen gauge. [Ninth-layer partition in #504](https://github.com/Samsen879/a303656/pull/504)

### Prefix test and tenth-layer proof

The row-31 prefix criterion applies to all 22 branches. On each ninth chart, the two nodes for its weight-two digit show \(A_{16},B_{16},C_{16}\equiv0\pmod{11^3}\). The identity \(F_{31}=A_{16}B_{16}-C_{16}^2\) then makes \(F_{31}\bmod11^{10}\) invariant under all original-coordinate increments divisible by \(11^7\). The weighted residual packet checks row 31 without any restriction on the higher physical digits. Its tenth carry is **identically zero** on every split branch.

The ninth chart uses rows 28 and 15 to solve one weight-three and one weight-six digit. Keeping both solutions as unreduced integer polynomials leaves 11 free lower digits. The tenth replay then solves the rank-three head in the weight-seven digit, leaving four kernel digits. The head support takes 58 or 70 Newton nodes, and the tenth residual support takes 106 or 127. These bounds come from substituting the literal sections into the free-coordinate supports and retaining products of total \(11\)-weight below the target precision. All coordinate indices are below 11.

Original row 30 is constant on each resulting branch. On the 14 zero branches, rows **29, 28, 15**, in that order, each have a constant unit pivot and are independent of the later pivots. The pivot positions are checked per branch. This leaves \(11+4-3=12\) free digits. The weight-eight head kernel contributes four further digits, and the top original digit contributes seven, giving \(11^{23}\). The weight-eight head correction leaves the residual packet unchanged because its rows have zero divided first derivative modulo 11 on the literal parent.

The rejected scalar branches below use #504’s \(z\) coordinates reduced modulo 11. The two branches at \(v=0,s=4\) and the two at \(u=0,s=8\) account for all ninth roots in their respective parents, so those parents close entirely.

| Family | \(s\) | \(z\) | \(F_{30}/11^9\bmod11\) |
|---|---:|---|---:|
| \(v=0\) | 4 | \((7,1,0,0,0)\) | 2 |
| \(v=0\) | 4 | \((0,5,0,0,0)\) | 7 |
| \(v=0\) | 7 | \((9,0,0,0,7)\) | 7 |
| \(v=0\) | 9 | \((4,8,0,0,0)\) | 6 |
| \(u=0\) | 4 | \((6,1,0,0,0)\) | 9 |
| \(u=0\) | 8 | \((3,9,0,0,0)\) | 3 |
| \(u=0\) | 8 | \((1,4,0,0,0)\) | 5 |
| \(u=0\) | 10 | \((4,10,0,0,0)\) | 5 |

I ran the original-coordinate controls across all 22 branches. For each surviving branch, the replay constructs a genuine tenth root and a rejected ninth root with the same mod-\(11^7\) prefix. For each dead branch it constructs a genuine ninth root and checks the nonzero row-30 carry against its full ambient Jacobian row.

### Pinned replay

Save as `split10.py` and run `python3 -B split10.py rank_three_ninth.py`. The script regenerates all 264 split eighth branches, filters the 22 ninth branches, and checks packet hashes that bind their literal parents, scalar branches, and eighth through tenth coefficient data. [Pinned #504 evaluator and replay](https://github.com/Samsen879/a303656/blob/6e7d497b0840bf8fc289e5d11bb32f9b6d892802/analysis/index22-ninth-rank-three/rank_three_ninth.py)

The full tenth-layer count combines [#526](https://github.com/Samsen879/a303656/pull/526) and [#534](https://github.com/Samsen879/a303656/pull/534). The pinned replay was independently rerun with the predecessor evaluator in an isolated namespace.
