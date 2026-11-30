# Complete twelfth-layer census for native indices 12 and 14

This extends #730, with pinned inputs from #701, #708, #713, #717, #723, and #730. Use the separately saved `twelfth.py` rather than reconstructing from the historical inline sketch; the published script checks every input SHA and handles the predecessor's exact section marker. The complete local replay exited zero and independently checked both ordered parent ledgers and original-equation positive/negative controls. Neither integer coordinates nor infinite lifting follows.

**第十二层已完整分类。** Index 12 的 17 个第十一层存活父点中，14 个继续存活，3 个整父点灭尽。Index 14 的 11 个全部存活。两份第十一层前驱账本逐键重建，SHA 均匹配。

设 \(p=11\)，\(N_j\) 计固定模 \(121\) 原坐标父点内的模 \(p^j\) 根。

| seed | \(N_{11}\) | \(N_{12}\) | 父点数 |
|---|---:|---:|---:|
| 12 | \(12p^{31}\) | \(2p^{34}\) | 11 |
| 12 | \(p^{26}\) | \(p^{28}\) | 3 |
| 12 | \(2p^{26}\) | 0 | 2 |
| 12 | \(4p^{26}\) | 0 | 1 |
| 14 | \(2672p^{29}\) | \(322202p^{30}\) | 10 |
| 14 | \(2671p^{29}\) | \(322201p^{30}\) | 1 |

Index 12 上轮满足 \(N_{11}=p^3N_{10}\) 的 11 父点族，在第十二层只保留 **原低位子块的 \(1/6\)**。原先的 15,972 个同维子块中，2,662 个新投影门恒零，13,310 个是非零常数。另一条线 \(\alpha=(8,5+2j,j,0)\) 上，\(j=0,1,6\) 继续存活，\(j=2,9,10\) 在本层灭尽。Index 14 的例外是 \(\alpha=(1,47,9,0)\)。

两个字面 seed 的第十二层原坐标根总数分别为 **5,620,487,802,242,657,889,620,129,919,735,001,945** 和 **61,844,537,958,834,851,432,989,801,999,100,334,021**。范围固定为 [#205 的 `532e78ebfe69eb8cc8380ba815dd1624a3e21106`](https://github.com/Samsen879/a303656/pull/205/commits/532e78ebfe69eb8cc8380ba815dd1624a3e21106)，四标签 \((1740,1722,1688,1362)\)、twist \(=1\)，index 12 的 \(x_1=2\) 和 index 14 的 \(x_0=1\)。

### 第十二层进位与精度

在 \(x_{\rm free}=x_*+p^2v\) 的单位隐图中，\(Q\) 仍是六条剩余原行除以 \(p^4\)。本轮需要 **\(Q\bmod p^8\)**，原 33 行的对照独立使用 **模 \(p^{12}\)**。三条字面父点线各自用 924 个 Newton 节点重建。线参数权一，五个 \(v\) 坐标权二，保留总权重至多 11。整数 Newton 差分不需要除以 \(11!\)。固定线参数后，\(Q(X+pu)\bmod p^8\) 仍严格是三次包：原 \(Q\) 四次项含 \(p^4\)，缩放后至少含 \(p^8\)，因此 56 点足够恢复系数。

沿用 \(B,D,H=\partial_\theta P_9\) 及秩 \(r,s,t\)，记 \(\pi=W_DW\)。在一个第十一层通过的仿射子块上，先求 \(\chi=\chi_0+\ker(H)\nu\)，再按系数求两次正规修正，得到真截面 \(L_{11}\)。令 \(\Delta_\rho V\) 表示在旧截面 \(V\) 中把已选 \(\theta\) 再增加 \(p^3\rho\) 产生的位移。实际新门是
\[
H\rho=-\pi Q(L_{11})/p^7\bmod p.
\]
这里 \(\Delta_\rho V\) 含 \(p^5\)，而 \(L_{11}\) 与对应旧 \(V\) 的差含 \(p^3\)，两者的交互项模 \(p^8\) 消失。因此可直接投到 \(H\) 的左核，得到精确的联合参数场门。

固定一个通过该联合门的参数后，两层尾位为
\[
\begin{aligned}
v&=L_{11}+\Delta_\rho V+p^6K\xi+p^7\epsilon+p^8\omega
       &&\pmod{p^9},\\
v&=L_{11}+\Delta_\rho V+p^6K\xi+
       p^7(\lambda_0+K\lambda)+p^8\epsilon+p^9\omega
       &&\pmod{p^{10}}.
\end{aligned}
\]
第一行的 \(\rho,\xi,\epsilon,\omega\) 自由维数分别为 \(5-r-s,5-r,5,5\)。第二行依次由 \(H,D,B\) 解 \(\rho,\xi,\lambda_0\)，留下 \(5-r-s-t,5-r-s,5-r\) 个自由维数，最后两位各自由五维。每个通过参数恰贡献 **\(p^{25-3r-2s-t}\)** 个原坐标根。

这次筛选已经否定了把上轮增长式直接延伸到这整个 11 父点族。要用 Hensel 证明无限提升，仍需一个完整的正规方程组，其归一化单位子式可逆，并且其余原行在精确正规图上由恒等式消去，或另有逐层相容证明。本轮没有建立这样的条件。

### 原式对照与散列

Index 12 的非稳定族在同一个 \(\alpha=(8,5,0,0)\) 父点内有原式正反控。正控通过全部 **33 行模 \(p^{12}\)**，从其模 \(p^{11}\) 截断直接求原 33 行下一位系统也相容。反控通过原 33 行模 \(p^{11}\)，原第 14 行的下一进位为 \(5\)，对全部 32 个下一位的斜率均为零。Index 14 也有同父点正反控，例如 \(\alpha=(1,17,3,0)\) 上反控由原第 15 行进位 \(6\) 否决。

新账本按排序后的 `[模121原坐标, 前层根数, 本层根数]` 散列，保留本层的三个零根父点。

| seed | 第十一层前驱 SHA-256 | 第十二层 SHA-256 |
|---|---|---|
| 12 | `f1ba078c5db70b4256d28f4fbd0eb559525c2d75da09f1494e6ba48f235b9b84` | `830e1abac3a78b1279864b39c75803276119e19741376059357ed58229d75e78` |
| 14 | `dfdabcd5239205e11dc5681028cff8d934bd1b001e4e725a463796b7d72582b5` | `25c9d5019dea78ec397a71cc942f939949a3d2c776bc834f926319ed519064e0` |

### 内联复验

保存为 `twelfth.py`，使用此前内联脚本原文运行。它重新构造三条线，逐键合并账本，并输出完整原坐标正反控。

```text
python3 -B twelfth.py rankzero_sixth.py rankzero_seventh.py eighth.py ninth.py tenth.py eleventh.py /path/to/analysis/r10_three_native_fifth_lift_censuses
```
