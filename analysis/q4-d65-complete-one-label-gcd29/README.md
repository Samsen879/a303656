# Exact all-frequency completion at one original moving reflection label

This is scoped to fixed d=65 and gcd(Q+,Q−)=29, specified moving J(r), and the pure Poisson×Poisson contribution over the original representative interval. The general hard-window problem, other labels or common factors, and independent subtraction terms are not settled. Antecedent #2531.

固定真实 \(\gcd(Q_+,Q_-)=29\) 和原指定 \(J(r)\) 后，补齐了两块：**中心整数包上的互补 \(t\) 集**，以及**原代表区间内的非中心 \(n\) 段上的全部 \(t\)**。两块均达到 \(X^{-3/10+\varepsilon}\) 的原预算。新增证明先合并两侧原 Poisson 权，再带符号完成 \(t\)，其中 \(BJ(r)\bar A t\) 始终保留。

### 全 \(t\) 的带符号完成

固定 \(j,r,h'\)，记 \(q_i=Q_i(r)\)、\(Q=(q_+/29)(q_-/29)\)、\(W\asymp TX^{-1/4}\)。令 \(\mathcal N\) 为一段实际硬整数区间，在其中 \(n\bmod q_+\) 和 \(J(r)-n\bmod q_-\) 都无重复。原代表区间的交集、中心段及两侧非中心段都满足这一条件。

在每侧固定的 \(x=b_i+Mz\) 类中，提出 Poisson 权的载波 \(e_{q_i}(-\bar M b_i n)\)，余包络为
\[
 P_i^0(n)=q_i^{-1}\sum_z c_i(z)e_{q_i}(-zn).
\]
这里 \(c_i(z)\) 保留原留数权和相位，模至多 \(1\)。原支撑只有 \(O(\sqrt X)\) 个 \(z\)，且 \(|z|\ll\sqrt X\)。模 \(q_i\) 的 Parseval 给出
\[
 \|P_i^0\|_2\ll W^{-1/2},\qquad
 \|\Delta P_i^0\|_2\ll W^{-3/2},\qquad
 \|P_i^0\|_\infty\ll W^{-1}.
\]
因此，把两个原权合并为
\[
 U(n)=\mathbf1_{\mathcal N}(n)P_+^0(n)
                  \overline{P_-^0(J(r)-n)},
\]
可得 \(\|U\|_1\ll W^{-1}\)、\(\|\Delta U\|_1\ll W^{-2}\)。后一界包含硬区间的两个跳变。这一步容许原单位筛或素数留数支撑，也容许非中心的次峰。

把 \(U\) 切成长度至多 \(\lceil W\rceil\) 的整数块。对切点偏移作有限平均，可选一个偏移，使新增跳变总量 \(\ll\|U\|_1/W\)。记每块的质量和差分量为 \(U_b,V_b\)，于是
\[
 \sum_b (U_b+WV_b)\ll W^{-1}.
\]
对每块取整数基点 \(n_b\)。提出 \(e_Q(n_bt)\) 后，其 Fourier 包络在每个离载波 \(2^k/W\) 的二进频带上，振幅与总变差之和为 \(O(U_b+WV_b)\)。这是分别对 \(U(n)\) 和 \((n-n_b)U(n)\) 作离散分部求和得到的。

剥去共享 \(29\) 后，余模的精确谱相位是
\[
 \mathbf1_{(t,Q)=1}
 e_Q\!\left(BJ(r)\bar A\,t+D_0h'A\bar t\right).
\]
所以每个块使用的是带原线性系数 \(n_b+BJ(r)\bar A\) 的不完整 Kloosterman 完成。共享 \(29\) 的各个有限 Fourier 模式只移动包络的载波。逐频带完成，再用上面的块范数总和，给出
\[
 \left|\sum_{n\in\mathcal N}
 P_+(n)\overline{P_-(J(r)-n)}
 K_{q_+}(\cdots)\overline{K_{q_-}(\cdots)}\right|
 \ll_\varepsilon
 X^\varepsilon\frac{\sqrt Q}{W}\sqrt{(h',Q)} .
\]
这里消去了的是完整的带符号 \(t\) 和。Parseval 控制的是原 Poisson 权，不需要对共振包质量作估计。

### 支付范围

- **非中心 \(n\)。** 对原代表区间中去掉中心段后留下的两段分别应用上式，包含全部 \(t\)，保留各段的原整数端点。
- **中心互补 \(t\)。** 先在同一个原 \(x,y,h',r\) 子族和同一个共享谱模式上取**全 \(t\)** 的中心和，再减去上一轮已付的精确 \(\mathcal R_{xy}\) 和。该减法在原加权 \(h',r\) 求和之后进行。由此支付的是实际 \(t\notin\mathcal R_{xy}\)，包括主频带之外的 \(t\)。
- **外层原权。** \(\sqrt Q/W\asymp\sqrt X\)。保留实际 \(53/77\) 扭转、硬差频权和两个字面物理端点，完成后才用端点振幅上界 \(O(\omega_j^2)\)。按原非零 \(h'\)、移位和任意硬 \(q\) 前缀汇总，两块各得
  \[
  O_\varepsilon\!\left(
       X^{-3/10+\varepsilon}
       \sum_{q_j\le u\ {\rm retained}}\omega_j^2
       \right).
  \]

这样，固定子族的指定 \(J(r)\) 在原代表区间内的 Poisson×Poisson 项已没有中心与非中心的预算缺口。**独立余项**仍有其它标签、其它小共享层，以及原大分母投影的零频与一般扣项。物理端点原子按原归属单列。此处也没有取得低于 \(X^{-3/10}\) 的幂节省。


Run `python3 -I -B check_full_representative.py` from this directory.
