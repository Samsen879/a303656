The second rank-two parent, **\(v=0,\ t_{\rm parent}=8,\ s=0\)**, has \(12\cdot11^{30}=209392827226636887822705645045612\) roots modulo \(11^{10}\) and **zero roots modulo \(11^{11}\)**. All twelve conic branches have a nonzero constant carry in original row 28. I verified an original-coordinate tenth root and its eleventh-layer rejection on every branch.

| Conic \(e\) | Both values of \(T\) | \(F_{28}/11^{10}\bmod 11\) |
|---:|---:|---:|
| 1 | 5, 6 | 7 |
| 2 | 5, 6 | 4 |
| 4 | 2, 9 | 5 |
| 5 | 4, 7 | 8 |
| 9 | 4, 7 | 3 |
| 10 | 2, 9 | 6 |

The literal parent is
```text
(1,34,26,93,14,70,11,55,8,34,37,28,45,60,44,99,
 49,1,46,37,103,108,55,33,119,109,104,38,111,2,44,88)
```

### What scales to the other parents

Write \(R_i(h)\) for original row \(i\) on the seven-coordinate regular unit graph, \(p=11\), and \(H=(R_{26},R_{27})^{\mathsf T}\). I checked the following derivative identities modulo \(p^3\) on the whole literal mod-\(p^2\) graph ball of **all 22 rank-two parents**:
\[
D_h\!\left(\binom{R_{28}}{R_{29}}-p\Lambda H\right)=0,
\qquad
D_hR_{30}=D_hR_{31}=0,
\qquad
\Lambda=
\begin{cases}
\begin{pmatrix}8&s\\0&8\end{pmatrix},&v=0,\\[2pt]
\begin{pmatrix}6&s+1\\0&6\end{pmatrix},&u=0.
\end{cases}
\]
The matrices are read modulo 11. On each ball the derivatives modulo \(p^3\) are affine in the first free digit vector. The center and seven \(p^2\)-step coordinate shifts therefore suffice to verify the identity. Each derivative evaluation uses \(p^3\)-step differences modulo \(p^6\). This gives a common **free-coordinate prefix modulo \(p^8\)** for these four corrected rows at precision \(p^{11}\). At a root the head \(H\) vanishes, so the corrected carries are the original carries.

I also shared the expensive graph evaluations across branches. Expanding the eight graph residuals at the parent center \(h_0\) with \(h=h_0+p^2Y\) leaves total degree at most five modulo \(p^{11}\). The unit graph has integral Taylor coefficients, so every term of degree six or higher is divisible by \(p^{12}\). A single **792-node** Newton interpolation therefore gives the exact graph residuals throughout the parent, including at the lower precisions used by #526. The twelve eleventh-layer branch checks used 18,130 digit-grid evaluations of this shared polynomial. They required no separate precision-\(p^{11}\) unit graph solve per branch node.

For the selected parent, the four corrected carries are exactly \((c,0,0,0)\), with \(c\) from the table. The two \(s=0\) rank-two parents are now closed at layer eleven. The derivative identities are verified on the other 20 parents, and their carry packets remain unclassified.

### Pinned incremental replay

Save the block as `rank2_v00_11.py` and run `python3 -B rank2_v00_11.py round9.py batch10.py`. The predecessors load into separate namespaces. During interpolation the temporary graph evaluator supplies only residuals and free coordinates. The original graph is restored for every original-coordinate control. [Pinned ninth source](https://github.com/Samsen879/a303656/blob/fe8074cb631fea86998b7641194d148fac21b6ed/analysis/index22_ranktwo_ninth/index22_ranktwo_ninth.py), [pinned #526 source](https://github.com/Samsen879/a303656/blob/17698d6563de44b8627d40d1e1be4f746655d741/analysis/index22-all-rank-two-tenth/batch10.py)

Independent pinned replay exited zero. Twenty other rank-two parents remain separate.
