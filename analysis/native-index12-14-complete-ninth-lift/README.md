# Complete exact ninth-lift census for native indices 12 and 14

**两个冻结 seed 的全部 33 个第八层存活父点都到达了第九层。** Index 12 的 22 个、index 14 的 11 个均已逐键计数。两份第八层账本 SHA 与上轮完全匹配，无需重开此前已否决的初始秩一分支。

设 \(p=11\)，\(N_j\) 计固定原坐标模 \(121\) 父点内的模 \(p^j\) 根。

| seed | \(N_8\) | \(N_9\) | 父点数 |
|---|---:|---:|---:|
| 12 | \(p^{23}\) | \(12p^{25}\) | 11 |
| 12 | \(21p^{20}\) | \(p^{23}\) | 11 |
| 14 | \(42p^{22}\) | \(42p^{25}\) | 11 |

整个字面 seed 的第九层原坐标根数分别为 **14,311,661,577,948,458,920,616,304,973** 和 **50,056,341,458,454,279,583,325,575,962**。范围仍是 [#205 冻结提交 `532e78ebfe69eb8cc8380ba815dd1624a3e21106`](https://github.com/Samsen879/a303656/pull/205/commits/532e78ebfe69eb8cc8380ba815dd1624a3e21106) 的四标签 \((1740,1722,1688,1362)\)、twist \(=1\)，index 12 的 \(x_1=2\) 与 index 14 的 \(x_0=1\) 两个 gauge。下文行号从零开始。

### 联合进位与原坐标重数

沿用 \(x_{\rm free}=x_*+p^2v\) 和 27 行单位隐图。模 \(p^9\) 的图用权重至多 8 的 **3,190 个 Newton 节点**重建。记剩余六条原行除以 \(p^4\) 的包为 \(Q\bmod p^5\)。

固定先前的 \(v_0\bmod p\)，令 \(B\) 为第五层项的 Jacobian，\(K\) 为其右核，\(W\) 为左核投影。设 \(r=\operatorname{rank}B\)。在一个第七层 \(z\) 块上，令 \(D\) 为第七层尾门的 Jacobian，\(R\) 为其右核，\(s=\operatorname{rank}D\)。第八层二次门的公共根基和仿射解把通过的 \(z\) 进一步分成互不相交的子块 \(z=z_*+Na\)。

固定这种子块后，按系数解出正规位 \(k(a),t(a),c(a,\theta)\)，得到第八层截面
\[
V(a,\theta)=X+pKz(a)+p^2\!\left(k(a)+K(t(a)+R\theta)\right)
                 +p^3c(a,\theta),
\qquad X=v_0+ph_0.
\]
第九层联合门是
\[
P_9(a,\theta)=W_DW\,Q(V(a,\theta))/p^4\bmod p,
\]
其中 \(W_D\) 选取 \(D\) 的左核。直接展开给出 \(p^3K\psi\) 在 \(WQ/p^4\) 上的斜率 \(D\)，所以 \(P_9=0\) 恰判定 \(\psi\) 相容。

系数计算在 \(Q(X+p\,\cdot)\bmod p^5\) 中进行。原 \(Q\) 的三次、四次系数分别含 \(p^2,p^4\)，故这个缩放 Taylor 包**严格为二次**，只需 21 次取值。组合正规截面后，联合门总次数至多 6，小于 11，因而可以用多项式导数的公共核作平移商，再解其仿射方向。实际门只有零、多项式常数、一次或二次。

完整的自由尾位如下。固定 \((a,\theta)\) 后，第八层是
\[
v=V+p^3K\psi+p^4\chi+p^5\epsilon \pmod{p^6},
\]
其中 \(\psi,\chi,\epsilon\) 各自自由，维数分别为 \(5-r,5,5\)。第九层是
\[
v=V+p^3K\psi+p^4(\chi_0+K\rho)+p^5\epsilon+p^6\omega
\pmod{p^7}.
\]
这时 \(\psi\) 解秩 \(s\) 的系统，\(\rho\in\mathbb F_p^{5-r}\) 自由，\(\epsilon,\omega\in\mathbb F_p^5\) 自由。**每个通过的 \((a,\theta)\) 恰贡献 \(p^{20-2r-s}\) 个模 \(p^9\) 原坐标根。** 单位隐图将这些自由坐标唯一还原为全部 32 个坐标。

### 原式对照与账本

两组正控均直接检查原 **33 行模 \(p^9\)**，并从模 \(p^8\) 截断独立解原 33 行下一位系统。反控通过原 33 行模 \(p^8\)，然后用对全部 32 个原坐标的差分核对下一位不相容：

- Index 12 的正反控同属未约化 \(\alpha=(8,2,0,7)\) 的一个模 \(121\) 父点。反控由原第 14 行的进位 \(5\bmod p\) 否决。
- Index 14 的正反控共用 \(\alpha=(1,2,0,0)\) 和 \(z=(20,17,2,0,0)\)。反控由原第 15 行的进位 \(6\bmod p\) 否决。

新账本按排序后的 `[模121原坐标, N8, N9]` 散列：

| seed | 第八层前驱 SHA-256 | 第九层 SHA-256 |
|---|---|---|
| 12 | `c87d26a12482e57a82d53103ce98fecac8c62b00e1ca8dca974c8341608503d8` | `fa6a0eb764d3082c8e00663f9989805bb8a90a591d65a252219b614f112d1c4d` |
| 14 | `fcf90e99de6bc2e79bee306da6d4aecdf37f30529a4c9ffaca8ebd67d5d95602` | `445ccdf303594d252882af1f0ef1e1e834515fc1b7916b80fa4eceb41a2bb313` |

### 内联复验

保存为 `ninth.py`。运行 `python3 -B ninth.py eighth.py rankzero_sixth.py rankzero_seventh.py /path/to/analysis/r10_three_native_fifth_lift_censuses`，其中三个脚本为此前内联版本。复用它们的冻结输入 SHA 检查、原评价器和第八层递推。输出包括直方图、两个账本散列及完整原坐标对照。

See `ninth.py`.

结论止于这两个冻结 gauge 的模 \(11^9\) 原方程。第十层及 \(\mathbb Z_{11}\) 或整数 Gram 的存在性仍未判定。

Run against exact #713 `eighth.py`, corrected #701 `rankzero_sixth.py`, and #708 `rankzero_seventh.py`. SHA pins are enforced instead of using an unversioned predecessor.
