# Four literal Q4 reflection addresses have additional critical sources

Exact finite arithmetic check: three additional nondegenerate stationary points at each of the four genuine physical addresses (not a classification of the whole reflection space). The rho-adic reduced-rank test below is only a sufficient conditional certificate and was not run on the complete native common fiber; no global membership conclusion. Antecedent #2536.

在原 \(m=18\)、\(p=1009\) 的四个相位地址上，**各核实了三处此前两来源表之外的负惯性来源**。每处给两种 Frobenius 符号各 \(72\cdot36^{16}\) 个方向。因此，完整反射空间在每个地址、每种符号上，都比此前两来源的合计至少多 \(216\cdot36^{16}\)。这排除了把两来源直接当作完整层来截断的做法。

| 原相位 \(w\) | 三个额外的临界坐标 \(Z\) |
|---:|---|
| 812 | 784, 876, 430 |
| 197 | 55, 917, 471 |
| 860 | 552, 555, 694 |
| 149 | 605, 1006, 136 |

这些坐标由两个非零系数 \(g,k\) 给出。令 \(\Delta=a_j-a_i\)，则 \(w=4\alpha\Delta(k^2-g^2)\)，\(X=\Delta g^2/(k^2-g^2)\)，\(Y=X+\Delta\)，\(Z=X-a_i\)。在原算术 Fourier 图上，二次系数是 \(-1/(8XY)\)，所以各点都是普通临界点。每处有 \(4\cdot6^{34}\) 个实际标签选择。至少一个平衡行被 Frobenius 无不动点地取补，故两个符号等分。这些都是原完整层在奇点处的局部来源。


 在任意奇 \(\ell\ne p\) 的稳定整数格上，二次扭曲后，用 \(a\) 处驯顺 pro-\(2\) 元素的平均投影 \(P\) 取反射空间。该元素的阶已可从模 \(\ell\) 读出，因为约化核是 pro-\(\ell\)。在 \(P\) 的像上，叠加有限个回路交换子
\[
[P\rho(g)P,\ P\rho(h)P]
\]
以及压到同一空间的禁用惯性关系。真正候选在这个角上只有一条线，因此每个回路都在该线上作标量，所有这些测试都消失。若模 \(\ell\) 的堆叠矩阵秩为 \(R_0\)，则原负型角投影秩至多
\[
3\bigl(\dim \operatorname{im}P-R_0\bigr).
\]
满列秩即可排除整个原负型角投影。这个检验只需一次约化，无需稳定整个几何交换子。所需输入仍是原同一纤维上的有限回路作用，目前尚无实际满秩证书。


Run `python3 -I -B check.py` to reproduce the four tables of critical points.
