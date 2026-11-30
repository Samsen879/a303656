# Ramanujan far layers and the fixed-address full-conductor obstruction

**近全导子内部可以严格分离两块。** 合并原始频率后，Ramanujan 展开的远层在 #945 的原盒中贡献 \(O(VJ^2X^{-.005})\)，包括 \(d=m\) 的远层。另一方面，在一个固定的真实双命中上，**整个 \(d=m\)、非零 \(q\) 分量**为 \(\varphi(m)/m+o(1)\)。这给出一个具体的方法边界：固定真实地址以后，不能指望 \(r\) 内部相消来支付这部分。余下仍需跨实际 \(p,q,e_1,e_2\) 的带符号平均。 [#964 的混合导子展开](https://github.com/Samsen879/a303656/pull/964/files) [#945 的指数盒](https://github.com/Samsen879/a303656/pull/945/files)

### 近全导子内部的精确分解

沿用实际余因子硬窗 \(I(p)\) 和两条同余 \(k'\equiv\kappa_m\bmod m\)、\(k'\equiv\kappa_q\bmod q\)。记 \(b=m/d\)。对每个 \(t\mid d\)，令 \(h=d/t\)，并令 \(N_h\) 为 \(I(p)\) 内通过 \(h\)-条件的数目，\(N_{hq}\) 为同时通过 \(q\)-条件的数目。合并全部原始 \(d\) 频率及非零 \(q\) 频率，得到精确恒等式
\[
F_d=\sum_{t\mid d}\frac{\mu(t)}{bt}
       \left(N_{hq}-\frac{N_h}{q}\right).
\tag{1}
\]
这是 \(c_d(x)=\sum_{h\mid(d,x)}h\mu(d/h)\) 在实际硬窗上的直接应用。原两侧符号、内部 Vaughan 权和真实伴随素数权均乘在式 (1) 外面。

取 \(R=X^{.2028}\)。对 \(bt\ge R\)，在式 (1) 的单层内完成模 \(hq\)。归一化后，实际硬窗几何和的系数总量为 \(O((bt)^{-1}\log(hq))\)。固定合并频率后，非零 \(q\) 相位仍通过真实 \(p\) 地址 \(\lambda_0\bar p\bmod q\) 读取第二侧。对这些地址用模 \(q\) 正交，第一侧 \(p\) 的求和代价为 \(O(\sqrt{P(P+q)J})\) 乘对数幂。这里第二侧系数仍是独立 Vaughan 真素数窗中的原权，固定低模分支后，伴随素数的联合排除逐项保留。

因此，对实际近全导子 \(b<R\) 中的所有 \(bt\ge R\) 层求和，归一化预算至多为
\[
X^{o(1)}\frac{PQ}{V\sqrt J\,R}
\le X^{.1955-.2028+o(1)}.
\]
这给出所报节省。**这里扣除的是近全导子自身的 Ramanujan 展开项**，其中包括 \(d=m\)，并未重复扣除已经支付的低 \(d\) 导子。

### 真实双命中上的严格边界

若同一个真实 \(k'\in I(p)\) 通过完整的 \(m,q\) 两条同余，则每个 \(bt<R\) 的子进程都包含那个点。该进程在提升后的 \(Z\) 坐标上相邻地址相距 \(pq/(bt)\)，而实际窗长为 \(V\asymp pq/X^{.330}\)。因此这些层上 \(N_{hq}=1\)，且
\[
\frac{N_h}{q}=\frac{bt\,V}{pq}+O(1/q).
\]
这里用实际连续端点之差定义 \(V\)。对 \(bt\ge R\)，任意整数窗上都有 \(|N_{hq}-N_h/q|\le1\)，因为在 \(h\)-进程中 \(q\) 只选一个余类。于是同一真实双命中上，
\[
F_d=\frac{\varphi(d)}m+
 O\!\left(\tau(d)\left(R^{-1}+\frac{V}{pq}+\frac1{bq}\right)\right).
\tag{2}
\]
特别是 \(d=m\) 时，主项为正，且远大于误差。乘回原权后，该块保留实际 \(\chi_4(pq)\) 的符号。式 (2) 排除了逐真实地址靠 \(r\)-相消支付全导子的做法，**并不排除不同地址之间的抵消**。

剩余输入现在是 \(bt<R\) 上的带符号短进程平均。每个子进程在实际窗内至多命中一次。必须同时处理真双命中的 \(\varphi(d)/m\) 质量，以及只命中 \(h,q\) 的投影地址，保持原伴随素数和 Vaughan 权。本次没有证明这一平均的节省。


## Replay

Run `node replay.mjs`. This reproduces an exact finite hard-window native double hit, its signed full-conductor projection, and an opposite Ramanujan sign at a projection-only address. The finite control is separate from the stated analytic bound. The true short-progression signed cross-address average and the global optimum remain open.
