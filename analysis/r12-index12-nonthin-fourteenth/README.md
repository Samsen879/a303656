# The complete index-12 fourteenth-layer count in the fixed gauge

Scope: native catalog index 12, prime 11, twist one, zero-indexed gauge x₁=2. The independent replay exhausts the eleven non-thin parents; [#771](https://github.com/Samsen879/a303656/pull/771) exhausts the three disjoint thin parents. Combining their totals gives 22·11^36 + 12·11^29. This says nothing about other gauges or higher precision. The archived combined fingerprint in the table was reported by the separate expanded engine; this replay pins the eleven-parent fingerprint.

Use the pinned #771 input stack and order; replace `p14.py` by `fourteenth_non_thin.py`. `p14_raw.py` accepts the pinned `twelfth.py` and its inputs in order, and directly checks the original 33 equations and all unit directions for the negative control. The included ledger was emitted by the parent replay after verifying the quartic deletion counts.

**Index 12 的其余 11 个非稀薄父球已全部计到第十四层。** 对 \(\alpha=(8,2+2j,j,7)\)、\(0\le j<11\)，每球恰有 \(2\cdot11^{36}\) 个原坐标模 \(11^{14}\) 根。十一球合计为 **680078971723154797984813764611523973942**。并入此前三个稀薄球后，index 12 的第十四层总数为 **680078990758866364042712657584764432634**。[#756 冻结前驱账本](https://github.com/Samsen879/a303656/pull/756/files)

| 范围 | 根数 | 父账本 SHA-256 |
|---|---:|---|
| 11 个非稀薄球 | \(22\cdot11^{36}\) | `7ff184517d361b7f32fcbfc8ec36366320c9cde301335dd39dd7ab3a4476a136` |
| 全部 14 球 | \(22\cdot11^{36}+12\cdot11^{29}\) | `6e2eb98a34b92945984c13697a1d86ad2b8d4e15c15f5d35cd45a101a3d8fbaf` |

父账本按 `(原模121父坐标,N12,N13,N14)` 排序。十一球各有 121 个独立重建并逐键核对的首位候选键，键账本 SHA 为 `cd4844fd13a37d46df99e8b53fd236ddf7627b9a460859d0c1d61862df197c4f`。合并后去掉 \(N_{14}\) 一列，重新得到 #756 的完整第十三层 SHA `4cdd0ae568cd0362a876495b946921d89f222fea4dbe5b75cc8fe6bcd781af10`。

### 精度捷径与删项反控

令 \(p=11\)，\(R(u)=Q(X+pu)\)。这里原 33 行使用模 \(p^{14}\)，\(R\) 使用模 \(p^{10}\)。设 \(U\) 为固定旧根后的截面，\(S\) 为重解旧 \(\theta\) 位引起的 \(u\) 位移，\(W=W_HW_DW_B\) 取实际整数提升。旧截面的 \(\theta\) 项至少带 \(p\)，故 \(S\in p^5\)。于是

\[
W R(U+S)\equiv W R(U)+W\,D R_{\le2}(U)S\pmod{p^{10}}.
\]

二阶位移项含 \(p^{10}\)，而 \(R\) 的三次以上系数至少含 \(p^5\)，故导数检查只需二次截断。在 \(B,D\) 都为秩零时，如果右端的导数修正为零，可以直接从 \(W R(U)/p^9\) 读取新门。可先按系数施加 \(W\)，再做多项式代入。

全部 242 个实际块的投影差均逐系数为零。另在 \(j=0,7\) 的 44 个块上，我显式形成 \(S/p^5\)，用二次导数检查捷径，并与完整修正后再投影逐系数比较。两个整球的 SHA 均匹配。\(j=0\) 的 22 个块中，单测高精度投影代入，先投影系数耗 CPU 约 0.161 秒，先算六行再投影约 0.303 秒。这个对比限于该代入步骤。

**四次系数的 \(p^9\) 位在这里不可省略。** 完整进位下，242 个终端门全为 14 维上的相容秩二仿射门，每门有 \(p^{12}\) 个场根。枢轴秩为 \((0,0,2)\)，每个场根权重为 \(p^{23}\)。每球 22 门，给出 \(22p^{35}=2p^{36}\)。

只删除 \(R\) 四次系数的 \(p^9\) 位，旧门和旧截面照用，得到的反事实结果为：

| 比较项 | 完整进位 | 删除四次系数的 \(p^9\) 位 |
|---|---:|---:|
| 非空终端块 | 242 | 15 |
| 每个非空块的场根数 | \(p^{12}\) | \(p^{11}\) |
| 同权重总计 | \(242p^{35}\) | \(15p^{34}\) |

删除后，各球的非空块数依 \(j=0,\ldots,10\) 为 \((0,2,4,0,0,0,0,1,3,1,4)\)。我用独立的小枚举复核了全部 242 块：删项差只涉及至多两个场坐标，固定它们后其余坐标由秩二仿射方程决定。完整门里的四次项恰好抵消；删项反而使四次项显露。

### 固定原式对照

在 \(j=0\)、\(\alpha=(8,2,0,7)\) 的同一首位键 \((1,3,5,0,0)\)，固定 #756 源栈独立复跑了整个首位块，得到 \(N_{14}=2p^{35}\)，两块的删项门均为空。以下两点另外用精确有理数卷积重建原 33 行后取模复核：

- **正控** \(v=(3753549636,106802,6528183711,10098,297)\)，通过全部 33 行模 \(p^{14}\)。原坐标 SHA 为 `5de5ed315cb4aece061afda74fe5dca64025b567d64c672a04bbd09b0f821237`。
- **反控** \(v=(22081841,22916,14971214,2024,297)\)，通过全部 33 行模 \(p^{13}\)。零起算第 14 行的下一位为 1，32 个单位方向的斜率均为零，因此该点无模 \(p^{14}\) 孩子。原坐标 SHA 为 `28ec0b464afac9cab2bcf6c76aaef3e95b26230a22d5ed95cc6eb32e10d7ad6b`。

正控的末门参数为 \(q=(6,4,0,\ldots,0)\)。完整门在该点为零，删项门为 \((9,9,1,2)\)。例如，被删的投影部分中 \(q_0^4\) 的系数列为 \((4,5,10,5)\)。


