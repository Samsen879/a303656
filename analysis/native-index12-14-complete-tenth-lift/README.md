# Complete exact tenth precision for native indices 12 and 14

**两个冻结 seed 的 33 个第九层存活父点均到达第十层。** Index 12 的 22 个、index 14 的 11 个已逐键复验，第九层账本 SHA 均与上轮匹配。没有重开此前已否决的分支。

设 \(p=11\)，\(N_j\) 计固定原坐标模 \(121\) 父点内的模 \(p^j\) 根。

| seed | \(N_9\) | \(N_{10}\) | 父点数 |
|---|---:|---:|---:|
| 12 | \(12p^{25}\) | \(12p^{28}\) | 11 |
| 12 | \(p^{23}\) | \(10p^{24}\) | 7 |
| 12 | \(p^{23}\) | \(21p^{24}\) | 4 |
| 14 | \(42p^{25}\) | \(370p^{27}\) | 9 |
| 14 | \(42p^{25}\) | \(371p^{27}\) | 1 |
| 14 | \(42p^{25}\) | \(381p^{27}\) | 1 |

两个字面 seed 的第十层原坐标根总数分别为 **19,037,228,424,889,973,265,081,826,082,206** 和 **53,514,996,289,702,715,758,344,881,234,422**。范围固定为 [#205 的 `532e78ebfe69eb8cc8380ba815dd1624a3e21106`](https://github.com/Samsen879/a303656/pull/205/commits/532e78ebfe69eb8cc8380ba815dd1624a3e21106)，四标签 \((1740,1722,1688,1362)\)、twist \(=1\)，以及 index 12 的 \(x_1=2\)、index 14 的 \(x_0=1\)。坐标和行号从零开始。

### 第十层尾门与权重

沿用 \(x_{\rm free}=x_*+p^2v\) 的单位隐图，剩余六条原行除以 \(p^4\) 得 \(Q\)。本轮模 \(p^{10}\) 图使用 **5,830 个**权重至多 9 的 Newton 节点。固定旧 \(v_0,D\) 子块后，\(Q(X+p\,\cdot)\bmod p^6\) 是**三次**，可以用 56 点重建。缩放后的三次系数含 \(p^5\)，四次项消失。

沿用 \(B,D\) 的右核 \(K,R\) 和左核投影 \(W,W_D\)，记 \(r=\operatorname{rank}B,\ s=\operatorname{rank}D\)。把第九层联合门写为
\[
P_9(a,\theta)=W_DW\,Q(V(a,\theta))/p^4\bmod p.
\]
这里 \(a\) 参数化旧 \(z\bmod p\) 子块，\(\theta\) 参数化 \(p^2KR\) 的最低位。在 \(P_9=0\) 的一个仿射子块上，先按系数解第九层正规位，得到
\[
L=V+p^3K\psi_0+p^4\chi_0.
\]
令 \(H_\theta=\partial_\theta P_9\)。第九层二次门的公共根基保证它在这个子块恒定。定义
\[
\Delta_\eta V=V(a,\theta+p\eta)-V(a,\theta).
\]
则第十层的实际尾门为
\[
H_\theta\eta=-W_DW\,Q(L)/p^5\bmod p.
\]
原因是 \(L-V\) 与 \(\Delta_\eta V\) 都含 \(p^3\)，展开差分时二者的交互项在模 \(p^6\) 消失。**这里取的是 \(\theta\) 偏导。** \(a\) 已经固定 \(z\bmod p\)，其升位方向已经包含在 \(R\) 中。

固定通过第九层的 \((a,\theta)\) 后，两层的完整尾位是
\[
\begin{aligned}
v&=L+\Delta_\eta V+p^4K\xi+p^5\epsilon+p^6\omega
      &&\pmod{p^7},\\
v&=L+\Delta_\eta V+p^4K\xi+p^5(\lambda_0+K\lambda)
          +p^6\epsilon+p^7\omega
      &&\pmod{p^8}.
\end{aligned}
\]
第一行中 \(\eta,\xi,\epsilon,\omega\) 的自由维数分别为 \(5-r-s,5-r,5,5\)。第二行中 \(\eta\) 解秩 \(t=\operatorname{rank}H_\theta\) 的尾门，\(\xi\) 解秩 \(s\) 的旧投影方程，\(\lambda\) 有 \(5-r\) 个自由坐标，\(\epsilon,\omega\) 各有五个。因此每个相容的第九层 \((a,\theta)\) 恰贡献 **\(p^{25-3r-2s-t}\)** 个原坐标根。

系数上，\((L-X)/p\) 的四段 \(U_0+pU_1+p^2U_2+p^3U_3\) 的次数界分别为 \(1,3,6,7\)，来自逐次正规求解。代入缩放三次包后，总次数至多 9，可以严格使用导数公共核作平移商。实际计算的第十层投影门至多二次。例如 index 12 的 \((r,s,t)=(0,0,2)\) 共 **15,972** 个三维子块，投影门全部恒零，每块的 \(p^3\) 个参数均相容。

### 原式对照与 SHA

两组正控均核验全部 **33 行模 \(p^{10}\)**，并从模 \(p^9\) 截断独立解原 33 行的下一位系统。反控均通过全部 33 行模 \(p^9\)，再直接核验所有 32 个下一位斜率：

- Index 12 的正控取 \(\alpha=(8,2,0,7)\)。反控取 \((8,5,0,0)\)，原第 14 行进位为 \(10\bmod p\)，全部下一位斜率为零。
- Index 14 的正反控同属 \(\alpha=(1,2,0,0)\) 的模 \(121\) 父点。反控由原第 15 行进位 \(10\bmod p\) 否决。

账本按排序后的 `[模121原坐标, 前层根数, 本层根数]` 散列。

| seed | 复验的第九层 SHA-256 | 第十层 SHA-256 |
|---|---|---|
| 12 | `fa6a0eb764d3082c8e00663f9989805bb8a90a591d65a252219b614f112d1c4d` | `57ab00afe8434e23fc636ae63ee7ce7b78b7d17ea3d16da98b0a58c71b5f5a86` |
| 14 | `445ccdf303594d252882af1f0ef1e1e834515fc1b7916b80fa4eceb41a2bb313` | `41caae2fd5ff70b23dda69c0bb245cd69fd190e7f5492c2654cd1a4ceea1b471` |

### 内联复验

保存为 `tenth.py`，运行 `python3 -B tenth.py ninth.py eighth.py rankzero_sixth.py rankzero_seventh.py /path/to/analysis/r10_three_native_fifth_lift_censuses`。使用此前内联脚本的原文，保留冻结输入 SHA 检查。输出包括完整 32 坐标正反控。

See `tenth.py`.

结论止于两个冻结 gauge 的模 \(11^{10}\) 原方程。更高层提升、\(\mathbb Z_{11}\) 点和整数 Gram 的存在性仍未判定。

Use pinned #717 `ninth.py`, #713 `eighth.py`, corrected #701 `rankzero_sixth.py`, and #708 `rankzero_seventh.py`. Finite exact replay retains canonical Q modulo p^6 separately from the p^10 raw check.
