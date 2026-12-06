# Two exact surviving lines in the fixed index-14 j=9 source chart

Continues [#814](https://github.com/Samsen879/a303656/pull/814). The parent replay of the complete 121-block chart and both raw controls passed. The optional `--cert` adds coefficient slope checks; the parent's full run used the default exact census. This establishes a finite count for one source chart only, not the full j=9 key or index 14.

**Index 14 的 \(j=9\) 指定源图已完整推进到 \(11^{15}\)。** 原第 28 行的下一位把 121 个互斥终端块分成 **100 个灭绝块和 21 个存活块**。整图有 \(11^{36}\) 个模 \(11^{14}\) 根，其中恰有 \(21\cdot11^{32}\) 个可提升，各有 \(11^5\) 个孩子。因此整图的模 \(11^{15}\) 根数为 **\(21\cdot11^{37}\)**。

范围固定为 catalog index 14、twist one、零起算 gauge \(x_0=1\)。源图的 \(\alpha=(1,47,9,0)\)，首位键为 \((8,10,3,0,5)\)，未约化中心 \(X=(41,32,3,0,5)\)，`thirteenth` 截面原点为 \((2,0,\ldots,0)\in\mathbb Z^9\)。结论只覆盖这个源图的 121 块。该首位键下的其他源图及整个 \(j=9\) 父球仍未分类。[冻结原式 #205](https://github.com/Samsen879/a303656/pull/205/commits/532e78ebfe69eb8cc8380ba815dd1624a3e21106) · [冻结图与计重前驱 #756](https://github.com/Samsen879/a303656/pull/756/commits/aca1af9dfa9ed6cf0d67c7cd0e3e21c5bafd5aea)

### 原行哨兵给出两条存活线

令 \(p=11\)，\(q\) 为上一轮终端块的整数截面索引。取
\[
a=q[0]+4q[1],\qquad b=q[2]+2q[1]\pmod p .
\]
121 个块恰好遍历 \(\mathbb F_p^2\) 一次。在每个块的**全部**第十四层原坐标根上，零起算原第 28 行满足
\[
F_{28}/p^{14}\equiv(a+b+3)(a+4b-3)\pmod p .
\]
两个因子给出相交于 \((6,2)\) 的两条直线。线外的 100 块由这一条原方程否决，线上恰有 \(11+11-1=21\) 块。

计算先用旧门的单位系数 \(7\) 消去 \(t_{11}\)，再加入四个新的 \(\theta\) 位。校正原正规位后，第十五层投影门逐系数为
\[
\bigl(
7t_{14}+R(t_0,\ldots,t_{13}),\
(a+b+3)(a+4b-3),\
0,0,0
\bigr).
\]
稀疏复验逐块检查了余下的高位：任意 \(p^7\) 的 \(u\) 扰动都保持原第 28 行，下一 \(\theta\) 位与 \(p^8\) 正规位保持投影门，且该正规位在原枢轴上有单位斜率。高精度投影采用整数点积后按目标模数规约。

因此线上每块有 \(p^{14}\) 个场参数解。折回 \(v\bmod p^{13}\)，四个自由方向各留下五个尾位，秩一方向留下三个，权重为 \(p^{23}\)，即每块 \(p^{37}\) 个原坐标根。原 Jacobian 模 \(p\) 的秩在固定种子上恒为 27，所以每个可提升的第十四层根恰有 \(p^5\) 个孩子。这给出每个存活块 \(p^{32}\) 个可提升父根的精确计数。

| 收据 | SHA-256 |
|---|---|
| 原第十四层 121 门 | `6258c51730aeea3c49cfc943b64cc992ceea19e0b6c906c37b1c21dc84e25851` |
| 有序 `(终端索引, F28/p^14 mod 11)`，密集与稀疏复验一致 | `5512a0d1293f37b4868bae2c1f6449856895c24bbd3a8dfdfee28755ef387665` |
| 稀疏第十五层系数与计数账本 | `5975ac2b9a0e44d8f8918cc1c6cea9fdbf281ad3803c0f72f0c4ddf528de6c2e` |

### 真实原坐标正反控

两个控制都属于上述源图。冻结原求值器和独立有理数卷积在原点及 32 个下一位单位扰动上逐项匹配全部 33 行。

| 原图的未约化 \(v\) | 原方程结果 |
|---|---|
| `(1378602084461,679501085,127205268,24813624,18062192)` | 33 行全过 \(11^{14}\)，\(F_{28}/11^{14}=2\bmod11\)，Jacobian 秩 27、增广秩 28 |
| `(2098293175437,236657057,44301876,8644515,58580494)` | **33 行全过 \(11^{15}\)**，原坐标 SHA-256 `50ff9fdb3d01855b15b7184aa615a054139491b42dd3264c0b4900804add7f7e` |

### 固定源复验

运行 `python -B replay9_p15.py "$D"`，其中 `D` 为本地固定 #771 证据目录。默认重放完整 121 块和正反控，追加 `--cert` 可逐系数复核高位斜率。默认密集回放已整图通过，高位斜率用稀疏实现逐块通过，另用密集实现复核了首块。[#771 固定依赖](https://github.com/Samsen879/a303656/blob/b5297aa0d37c536c679196bbed794c2ffc8abc77/analysis/r12-native-index12-thin-fourteenth-lifts/README.md)


