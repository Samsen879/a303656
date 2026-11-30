# Both original native seeds at exact eleventh precision

**第十一层灭尽了 index 12 的五个完整模 \(121\) 父点。** Index 12 的 22 个第十层父点中有 17 个存活，index 14 的 11 个全部存活。两个 seed 的第十层账本均已逐键重建，SHA 与上轮一致。

设 \(p=11\)，\(N_j\) 计固定模 \(121\) 原坐标父点中的模 \(p^j\) 根。

| seed | \(N_{10}\) | \(N_{11}\) | 父点数 |
|---|---:|---:|---:|
| 12 | \(12p^{28}\) | \(12p^{31}\) | 11 |
| 12 | \(21p^{24}\) | \(p^{26}\) | 3 |
| 12 | \(21p^{24}\) | \(4p^{26}\) | 1 |
| 12 | \(10p^{24}\) | \(2p^{26}\) | 2 |
| 12 | \(10p^{24}\) | 0 | 5 |
| 14 | \(370p^{27}\) | \(2672p^{29}\) | 8 |
| 14 | \(370p^{27}\) | \(2671p^{29}\) | 1 |
| 14 | \(371p^{27}\) | \(2672p^{29}\) | 1 |
| 14 | \(381p^{27}\) | \(2672p^{29}\) | 1 |

Index 12 的零根父点恰为未约化图 \(\alpha=(8,5+2j,j,0)\) 上的 \(j=3,4,5,7,8\)。另一个 11 父点族全部满足 \(N_{11}=p^3N_{10}\)，其投影尾门在全部 **15,972** 个六维子块上恒零。两个 seed 的第十一层原坐标根总数分别为 **25,336,545,204,417,254,926,477,750,111,979,423** 和 **46,623,216,553,167,308,863,614,709,193,451,381**。

### 第十一层精度与权重

继续用 [#205 冻结提交 `532e78ebfe69eb8cc8380ba815dd1624a3e21106`](https://github.com/Samsen879/a303656/pull/205/commits/532e78ebfe69eb8cc8380ba815dd1624a3e21106) 的四标签 \((1740,1722,1688,1362)\)、twist \(=1\)，以及 index 12 的 \(x_1=2\)、index 14 的 \(x_0=1\)。下文行号从零开始。

单位隐图仍写成 \(x_{\rm free}=x_*+p^2v\)，剩余六行除以 \(p^4\) 得 \(Q\)。模 \(p^{11}\) 的图使用 **10,252 个权重至多 10 的 Newton 节点**，得到 \(Q\bmod p^7\)。缩放包 \(Q(X+p\,\cdot)\bmod p^7\) 仍严格为三次。原 \(Q\) 的四次项含 \(p^4\)，缩放后至少含 \(p^8\)，五次项的赋值更高。三次包用 56 点恢复，三次系数含 \(p^5\)。正规位的求解及除法均在系数层面执行。

沿用旧块上的 \(B,D,H=\partial_\theta P_9\)，记秩为 \(r,s,t\)，\(K\) 为 \(B\) 的右核，\(R\) 为 \(D\) 的右核，\(\pi=W_DW\) 为前两次左核投影。固定第十层尾门的一个仿射子块，用 \(b\) 参数化其低位，写 \(\eta=\eta_0(b)+S\nu\)，其中 \(S=\ker H\)。解掉第十层两次正规位后，得到截面 \(L_{10}(b,\nu)\)。

令 \(\Lambda_\chi\) 为在旧截面 \(V\) 中将 \(\theta+p\eta\) 改为 \(\theta+p\eta+p^2\chi\) 产生的位移。第十一层的第一个新方程恰为
\[
H\chi=-\pi Q(L_{10})/p^6\pmod p.
\]
因为 \(\Lambda_\chi\) 含 \(p^4\)，而 \(L_{10}-V(a,\theta+p\eta)\) 含 \(p^3\)，它们的交互项模 \(p^7\) 消失。于是第十一层联合门就是
\[
W_H\pi Q(L_{10}(b,\nu))/p^6\bmod p.
\]
代码在所有被检查子块上逐系数验证联合门次数低于 11，足以使用有限域平移商进行精确计重。

固定 \((b,\nu)\) 后，第十层自由尾位是
\[
v=L_{10}+\Lambda_\chi+p^5K\zeta+p^6\epsilon+p^7\omega\pmod{p^8}.
\]
第十一层的完整尾位是
\[
v=L_{10}+\Lambda_\chi+p^5K\zeta+
   p^6(\lambda_0+K\lambda)+p^7\epsilon+p^8\omega\pmod{p^9}.
\]
第十一层依次由 \(H,D,B\) 解 \(\chi,\zeta,\lambda_0\)。相应自由维数为 \(5-r-s-t,5-r-s,5-r\)，最后两位各自由五维。故每个通过新门的 \((b,\nu)\) 恰贡献 **\(p^{25-3r-2s-t}\)** 个原坐标根。这解释了有限层计数的增长，未判定无限提升。

### 原式对照与 SHA

两组正控都通过全部 **33 行模 \(p^{11}\)**。将正控截断到模 \(p^{10}\) 后，另用对 32 个原坐标逐列差分得到的下一位系统直接求解，也相容。反控通过全部 33 行模 \(p^{10}\)，但相应原行的下一位斜率全部为零：

- Index 12 的正控在 \(\alpha=(8,2,0,7)\)，反控在 \((8,5,0,0)\)，反控原第 14 行进位为 \(4\bmod p\)。
- Index 14 的正反控同属 \(\alpha=(1,2,0,0)\)，反控原第 15 行进位为 \(10\bmod p\)。

账本按排序后的 `[模121原坐标, 前层根数, 本层根数]` 散列。第十一层账本保留全部五个零根父点。

| seed | 复验的第十层 SHA-256 | 第十一层 SHA-256 |
|---|---|---|
| 12 | `57ab00afe8434e23fc636ae63ee7ce7b78b7d17ea3d16da98b0a58c71b5f5a86` | `f1ba078c5db70b4256d28f4fbd0eb559525c2d75da09f1494e6ba48f235b9b84` |
| 14 | `41caae2fd5ff70b23dda69c0bb245cd69fd190e7f5492c2654cd1a4ceea1b471` | `dfdabcd5239205e11dc5681028cff8d934bd1b001e4e725a463796b7d72582b5` |

### 内联复验

保存为 `eleventh.py`，使用此前内联脚本原文运行：

```text
python3 -B eleventh.py tenth.py ninth.py eighth.py rankzero_sixth.py rankzero_seventh.py /path/to/analysis/r10_three_native_fifth_lift_censuses
```

增量代码保留冻结输入的 SHA 检查和旧分块，输出完整 32 坐标正反控。

See `eleventh.py`.

结论截至这两个冻结 gauge 的模 \(11^{11}\) 原方程。第十二层及 \(\mathbb Z_{11}\) 点或整数 Gram 的存在性仍未判定。

Use the exact `tenth.py` from #723 with the earlier pinned predecessors. The checked tenth hash is embedded in the script. The precision of the normalized Q and of original ambient controls is kept separate.
