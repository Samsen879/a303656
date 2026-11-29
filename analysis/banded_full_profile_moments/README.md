**完整归一化画像可以跨过相距幂次的两个移动截点。** 设 \(J\) 是固定模 \(216\) 切片中的实际整数数目。对 #438 的平方自由惯性模画像，若 \(U\to\infty\)、\(U\le V\) 且 \(\log V=o(\log J)\)，则
\[
\|\Phi_V-\Phi_U\|_{2,\mathrm{actual}}\longrightarrow0.
\]
两张画像分别纳入截至 \(U,V\) 的**全部**惯性行。例如可取 \(U=V^{1/3}\)，此时两截点之间的归一化乘子并不趋于 \(1\)，所以这个结论用到了归一化抵消。在平均核心权重为正的切片上，还得到以旧画像平方为权重的相对转移。

### 实际窗口上的分带比较

固定核心余类 \(b\bmod1728\)。沿用原画像，记
\[
\Phi_A(n)=\sum_\phi w_\phi(b)\,
\mathbb E_{u,v}\prod_{\substack{7\le p\le A\\ p\equiv3\bmod4}}
\left(1+\frac1p-I_{p,\phi}(n;u,v)\right).
\]
同一对指数为所有行生成标签。记 \(W_b=\sum_\phi w_\phi(b)\)，并用实际窗口中的核心纤维大小 \(J_b\) 作外层权重。核心相位、权重和行因子与 [#438 的固定版本](https://github.com/Samsen879/a303656/blob/264daa80aee4bea32c44e911251d8c1e2564d386/analysis/tilted_tail_blocks/tilted_blocks.py) 相同。

比较 \(\mathbb E_\Omega(\Phi_A\Phi_B)\) 的实际值与 CRT 值，其中 \(A,B\le V\)。**CRT 值仍用实际的 \(J_b/J\) 混合**，只在每个核心纤维内将奇素数目标改为均匀 CRT。固定两份相位和指数后，抽出归一化常数 \(C_A C_B\)，其中 \(C_A=\prod_{p\le A,\ p\equiv3(4),\ p\ge7}(1+1/p)\)。余下因子写作 \(1-D_p(n)\)。这里 \(0\le D_p\le1\)，且每个 \(D_p\) 最多支撑在两个模 \(p\) 余类。

把素数分到
\[
\mathcal I_j=(V^{2^{-j-1}},V^{2^{-j}}],\qquad
k_j=2(s+j),
\]
在下端低于 \(7\) 时停止。令 \(T_j=\prod_{p\in\mathcal I_j}(1-D_p)\)，\(U_j\) 是截到偶数阶 \(k_j\) 的 Bonferroni 上式，\(Q_j\) 是其 \(k_j\) 阶基本对称和。软权重版 Bonferroni 可由独立抽薄直接得到，故 \(0\le T_j\le U_j\) 且 \(U_j-T_j\le Q_j\)。逐点有
\[
\prod_j U_j-\sum_j Q_j\prod_{i\ne j}U_i
\ \le\ \prod_j T_j\ \le\ \prod_j U_j.
\]

令 \(m_j=2\sum_{p\in\mathcal I_j}1/p\) 及
\[
\varepsilon=\sum_j e^{7m_j/5}\frac{m_j^{k_j}}{k_j!}.
\]
在 CRT 下，每带 \(\mathbb E T_j\ge e^{-7m_j/5}\)，因为 \(\mathbb E D_p\le2/p\le2/7\)。而 \(\mathbb E Q_j\le m_j^{k_j}/k_j!\)。带间独立，所以两个包络的 CRT 期望与真实 CRT 期望相差至多后者乘 \(\varepsilon e^\varepsilon\)。这个**相对误差**避免了把截断误差再乘一个增长的粗归一化上界。

在实际纤维上，每个平方自由单项的期望与 CRT 期望相差至多 \(2^{\omega(d)}/J_b\)。所有出现的模数满足
\[
d\le M:=V^{4(s+1)},
\]
因为 \(\sum_{j\ge0}2^{-j}k_j=4(s+1)\)。若共有 \(b_V\) 个素数带，包络中每个单项的系数绝对值至多 \(b_V+1\)，且 \(\sum_{d\le M}2^{\omega(d)}\le M(1+\log M)\)。因此每个二阶混合矩有如下有限比较界：
\[
\boxed{
\left|\mathbb E_\Omega(\Phi_A\Phi_B)
      -\mathbb E_{\mathrm{CRT,mix}}(\Phi_A\Phi_B)\right|
\le
\varepsilon e^\varepsilon\,
\mathbb E_{\mathrm{CRT,mix}}(\Phi_A\Phi_B)
+\frac{C_V^2(b_V+1)M(1+\log M)}{J}
 \sum_{b:J_b>0}W_b^2 .
}
\]
这一步同时控制 \(AA,AB,BB\) 三项。实际窗口的交叉矩没有被置零。

### CRT 抵消与相对转移

对固定核心纤维，\(\Phi_U\) 是 \(\Phi_V\) 对截至 \(U\) 的目标坐标的条件期望，因为每个新增归一化行的均值恰为 \(1\)。所以 CRT 的平方差等于两个二阶矩之差。固定两份指数和相位时，双份行的二阶因子为
\[
1+\frac{\mathbf1_{\lambda_p=\lambda'_p}}p-\frac1{p^2}.
\]
固定第二轴和另一份标签后，若要求集合 \(d\) 的每条行都碰撞，第一轴至多有一个模 \(\operatorname{ord}_d(3^{16})\) 的解。把上述因子中的负项去掉以取上界，再展开**至少含一条新增行**的部分，得到
\[
\mathbb E_{\mathrm{CRT},b}|\Phi_V-\Phi_U|^2
\le W_b^2
\sum_{\substack{d\ {\rm 平方自由,\ 惯性支撑}\\\exists\,p\mid d,\ p>U}}
\frac1{d\,\operatorname{ord}_d(3^{16})}
\ll \frac{W_b^2}{\sqrt U}.
\]

最后一个界可直接按阶数分组。阶至多 \(T\) 的 \(d\) 所含素数都整除 \(Q(T)=\prod_{j\le T}(3^{16j}-1)\)，且 \(\log Q(T)=O(T^2)\)。其惯性 Euler 乘积为 \(O(\sqrt{\log(2T)})\)。这可将素数拆在 \(T^2\) 两边，用固定模 \(4\) 的 Mertens 估计处理较小素数、用 \(\log Q(T)\) 处理较大素数。若还要求含有 \(p>U\)，就多得因子 \(\min(1,O(T^2/(U\log U)))\)。按二进阶求和，在 \(T\asymp\sqrt{U\log U}\) 分段，得到 \(O(U^{-1/2})\)。同一计算去掉尾部条件，给出 CRT 二阶矩的一致有界性。 [固定圆分域的无条件素数定理](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf#page=5)

当 \(\log V=o(\log J)\) 时，取 \(s=\lfloor\log J/(32\log V)\rfloor\)。此时 \(s\to\infty\)、\(M\le J^{1/4}\) 最终成立。各带 \(m_j=O(1)\)，故 \(\varepsilon\to0\)。上面的实际矩比较于是给出所述 \(L^2\) 转移。这个证明也适用于相同窗口的任意三组旧、新、交叉矩，未假设实窗上的均匀相关。

单份同理给出 \(\mathbb E_\Omega\Phi_U=\mathbb E_\Omega W+o(1)\)。若核心平均为正，则
\[
\frac{\mathbb E_\Omega[
  \Phi_U^2|\Phi_V/\Phi_U-1|^2]}
     {\mathbb E_\Omega\Phi_U^2}
=\frac{\|\Phi_V-\Phi_U\|_{2,\Omega}^2}
       {\mathbb E_\Omega\Phi_U^2}
\longrightarrow0.
\]
在普通均匀切片上，对 \(\Phi_U\ge\tau>0\) 的目标，相对误差超过 \(\eta\) 的比例也至多为 \(\|\Phi_V-\Phi_U\|_2^2/(\eta^2\tau^2)\)。低画像区域仍需额外控制。

### 原生复验

用 \(2^{15}<n\le2^{16}\)、\(n\equiv11\bmod216\) 的 152 个实际目标。直接枚举全部惯性行截至 \(7,11,19\) 的整张有限画像，并核验每个 CRT 前缀纤维的投影恒等式。

| 截点 | 实际 \(\mathbb E[\Phi_U(\Phi_V-\Phi_U)]\) | CRT 同一交叉项 |
|---|---:|---:|
| \(7\to19\) | \(68190169/1021306255200\) | \(0\) |
| \(11\to19\) | \(2843567879/17553701261250\) | \(0\) |

另用全部截至 \(71\) 的惯性行，在一个有 19 个真实目标的核心纤维上独立核对双份分带包络。以下只用 Python 标准库。

### Replay

Run `python banded_profile_moments.py`. At zero old profile, set the weighted-relative integrand to zero (both cutoffs vanish in that core fibre). This is full squarefree inert-profile L2 transfer within the subpolynomial regime, not an estimate of the actual Gaussian discrepancy or the true exception density.
