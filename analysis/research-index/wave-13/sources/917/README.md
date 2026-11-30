# Cancel the two same-side Type II conductor classes

Scope: same-side conductor components of the complete four-prime expansion on the stated interior window. The test preserves actual phase, endpoints and spectator alternatives; it is not an asymptotic test. Run `python3 -I -S -B verify.py`.

**#914 的整类同侧双素数导子可以结清。** 在原四素数 CRT 展开中，导子恰为 \(K_1=\ell_1r_1\) 或 \(K_2=\ell_2r_2\) 的项，在 #914 的实际硬带内窗上合计为
\[
O_A\!\left(H(E/c)^2(\log X)^{-A}\right)
\qquad\text{对每个固定 }A>0.
\]
节省来自先对另一侧的真实素数对作带符号平均。证明保留原 Vaughan 权、真实 Boolean 门、四素数互异及两个目标端点。跨两侧各取一枚素数的导子仍未结清。 [#905 的四素数展开](https://github.com/Samsen879/a303656/pull/905/files) [#914 的精确 CRT 完成](https://github.com/Samsen879/a303656/pull/914/files)

### 先合并导子内频率，再求另一侧

沿用 \(e_1=e,\ e_2=e+cj\)、\(V_i=De_i+w\)、\(c=qa/g\)。固定原生标签和 \(q,a,g,j\)。取 #914 的内窗，保留
\[
X<4gV_i+s\le2X,\qquad c\mid V_i,\qquad
2K_i>\frac{2X-s}{4qa}.
\]
候选 \(K_i=\ell_i r_i\) 仍须通过原素数区间、模 \(216/16\) 及空掩码。于是 \(K_i\mid V_i\) 当且仅当 \(V_i=cK_i\)。以下用 #914 的单位支撑 \(e_i<\min_{\nu\mid K_1K_2}\nu\)、\((cw,K_1K_2)=1\)。

设 \(\mathfrak c_k(z)=\sum_{u\bmod k}^{*}\mathrm e_k(uz)\)。在模 \(K_1K_2\) 的精确展开中，导子恰为 \(K_1\) 的全部频率，在同一个 \((D,e)\) 地址上合为
\[
\frac{\chi_4(\ell_1)\chi_4(\ell_2)}{K_1K_2}\,
\mathfrak c_{K_1}(De_1+w).
\tag{1}
\]
这里使用了 \(D+w\bar e_1\equiv V_1\bar e_1\bmod K_1\) 和 Ramanujan 和的单位不变性。原来的非零 \(D\) 相位由 \(\mathfrak c_{K_1}(V_1)\) 精确保留。此时应对所有合格的 \(K_2\) 求和。等式 \(K_2=V_2/c\) 由**完整**频谱恢复，若在单个导子分量里额外施加它，就会丢掉这一步的带符号平均。

具体说，有限低模条件只读 \(K_2\) 的乘积余类。令 \(W\) 为含 \(4\) 的固定低模，例如复验用的 \(W=\operatorname{lcm}(216,16,5,7)=15120\)。对任意原尺度素数区间、任意实际乘积截断、任意准许的乘积余类集合，另一侧满足
\[
\sum_{\ell_2<r_2}
  \frac{\chi_4(\ell_2)}{\ell_2r_2}
  \mathbf1_{\{\text{该侧候选门均通过}\}}
=O_A((\log X)^{-A}).
\tag{2}
\]
固定两个单位余类 \(u,v\bmod W\)，对两条素数轴先后用固定模素数定理及分部求和。该余类对的无符号主项只依赖几何域。对固定 \(r_2\)，\(\ell_2\) 的真实区间由本轴端点、\(r_2\) 以及乘积端点除以 \(r_2\) 决定。所得积分在有限个单调段上具有一致有界的总变差，所以第二次分部求和保留任意对数幂误差，即使区间很短。余类对 \((u,v)\mapsto(-u,-v)\) 保持乘积余类和几何主项，并翻转 \(\chi_4(u)\)。排除 \(K_1\) 的两枚素数以及分割所需的 \(cw\) 素因子，也只删除 \(O(1)\) 枚原尺度素数，谐和权代价为 \(O(X^{-5/12}\log X)\)。因此 (2) 对固定第一侧一致。 [#894 使用的固定模有符号素数输入](https://github.com/Samsen879/a303656/pull/894/files)

### 归一化和权重

另一侧的符号和付完以后，对第一侧用
\[
\frac{|\mathfrak c_{\ell r}(V_1)|}{\ell r}
\le \frac1{\ell r}
+\frac{\mathbf1_{\ell\mid V_1}}r
+\frac{\mathbf1_{r\mid V_1}}\ell
+\mathbf1_{\ell r\mid V_1}.
\]
\(0<V_1\ll X\) 只有 \(O(1)\) 枚大于 \(X^{5/12}\) 的素因子。末项至多命中一次，因为它强制 \(\ell r=V_1/c\)，且 \(\ell<r\) 唯一确定有序分解。前几项用谐和和即得
\[
\sum_{K_1}\frac{|\mathfrak c_{K_1}(V_1)|}{K_1}\ll(\log X)^2.
\]
故 (1) 对每个真实 \((D,e,j)\) 地址求完两组素数后已有任意对数幂节省。Vaughan 权始终是 \(B(e)B(e+cj)\)，仅在最后用精确恒等式 \(0\le B(v)\le\sum_{d\mid v}\Lambda(d)=\log v\) 支付其大小。两个端点、硬带，以及固定 \(m,a\) 时的 \(b(m)b(a)\mu(d)\) 和原互素门，都可留在外层，因为它们在此求和次序中与候选 \(K_2\) 无关。对 #905 式 (2) 的区间指示权，地址数至多 \(O(H(1+E/c)^2)\)，且原尺度 \(E/c\gg1\)。换边即付完 \(K_2\) 导子。这个结论只扣掉两类同侧导子，尚未给出整个式 (3) 的估计或新的 Boolean 上界。

### 原生复验

每行有一个真正的第二侧命中和一个同余类、反符号的真实候选。后一候选是在精确展开中出现的地址，其第二根由其余频率共同恢复。复验也显示两个候选的有限净和仍可异号，渐近节省确实需要 (2) 的整块平均。

