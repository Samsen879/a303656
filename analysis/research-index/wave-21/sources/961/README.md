# Preserve the composite modulus in the native first-side divisor switch

Uses #958 on the specified interior shoulder. The comparison with classical Weil completion is a method-specific estimate, not a lower bound on the real signed sum. The exact replay confirms a false window hit if the integrality component of the composite modulus is dropped.

**先平均第一枚读素数 \(p\) 时，换元会留下一个明确的复合模数。** 我核对了保留两侧符号和原 Vaughan 权的精确转移，并消去了这一换元下的周期密度项。对实际占用，直接用 Weil 完成仍有至少 \(0.116\) 个指数的缺额，即使给它最有利的公因子约化和无权矩形。 [#958 的实际占用剩项](https://github.com/Samsen879/a303656/pull/958/files) [Weil 的原始界](https://doi.org/10.1073/pnas.34.5.204)

### 换出第一侧余因子

固定原生低模类 \(D'=\rho+CZ\)，其中 \(C=cL_0\)，\(L_0\) 固定。先固定两条实际 \(e_i\) 和第二枚读素数 \(q\)，让第一枚 \(p\) 变化。仍可展开 \(e_i=h_i v_i\)，对 \(h_1,h_2\) 施加独立的 Vaughan 素数截断并保留 \(\log h_1\log h_2\)。

写
\[
k=\frac{D'e_1+w}{cp},\qquad
\mu=\frac{\rho e_1+w}{c},\qquad m_1=L_0e_1 .
\]
原两条除法等价于
\[
pk\equiv\mu\pmod{m_1},
\qquad
cpke_2+w(e_1-e_2)\equiv0\pmod q.
\tag{1}
\]
第一条正是 \(Z\) 为整数的条件。对 \(e_1\ne e_2\)，第二条的目标余类是单位，因为 \(0<e_i<q\) 且原门保证 \(q\nmid cw\)。第一条中的 \(p\) 也为单位。置 \(g=(m_1,\mu)\)，则 \(k=gk'\)，约化后两条合为
\[
pk'\equiv R\pmod{M_*},\qquad
M_*=(m_1/g)q,\qquad (R,M_*)=1 .
\tag{2}
\]
从 (2) 恢复 \(Z=(pk-\mu)/m_1\) 即可逐字施加原肩部端点。两侧 \(\chi_4\) 符号、真实伴随素数和独立 Vaughan 因子都留在原和中。

对实际整数窗 \(A<Z\le B\)，给定 \(p\) 后，\(k'\) 的窗口为
\[
\frac{\mu+m_1A}{gp}<k'\le\frac{\mu+m_1B}{gp}.
\]
所以该行的周期密度恰为 \((B-A)/(pq)\)。先对实际 \(p,r_1\) 带符号求和，固定乘积低模类上的反号配对使这项有任意对数幂节省。这个消去发生在第一枚素数的平均中。实际占用与该密度的差仍须估计。 [原固定模素数输入](https://github.com/Samsen879/a303656/pull/894/files)

### 这个平均需要什么尺度

在代表盒，\(p,q\asymp X^{.428}\)、\(e_i\asymp X^{.375}\)，肩部长 \(V\asymp X^{.526}\)。设 \(g=X^\gamma\)。则
\[
M_*=X^{.803-\gamma+o(1)},\qquad
|I_{k'}|=X^{.473-\gamma+o(1)}.
\]
因此连无权矩形的面积尺度也只有
\[
\frac{P|I_{k'}|}{M_*}=X^{.098+o(1)}.
\]
对单位乘积同余作两轴经典 Weil 完成，矩形误差预算为 \(M_*^{1/2+o(1)}\)。要低于上述面积尺度，需要 \(\gamma>.607\)。实际 \(g\le m_1=X^{.375+o(1)}\)，所以最有利时误差指数仍为 \(.214\)，超出目标 \(.116\)。此外，若第一 Vaughan 素数 \(h_1\mid e_1\) 且 \(h_1\nmid L_0w\)，则 \(g\mid L_0w\) 保证 \(h_1\) 完整留在 \(m_1/g\) 中。这个缺口是所述完成方法的上界缺口，原带符号和仍可能更小。

一个足够的后续估计是，对每个实际 \(q,e_1,e_2\)，在 (2) 的**移动端点**下，对带原 \(\chi_4(p)\) 和伴随素数权的 \(p\)-和证明
\[
\left|\sum_p \chi_4(p)
  \sum_{r_1}\frac1{r_1}
  \left(\#\{k'\in I_{k'}(p):pk'\equiv R\bmod M_*\}
          -\frac{B-A}{pq}\right)\right|
\ll_A (V/Q)(\log X)^{-A}.
\]
在原 \(e_i\) 进程和 \(q\) 上求和，保留 Vaughan 权与 \(\chi_4(q)\)，即可支付这一盒的 \(VJ^2\) 预算。该估计尚未证明。

### 内联原生对照

同一原生肩部中，真实余因子 \(3107565109\) 通过两条同余。将它加上 \(gq\) 后，仍在同一有限肩部的余因子窗内，也仍通过第二条同余，但第一条余 \(14280431\)。因此仅保留模 \(q\) 的换元会纳入窗内的假地址。

