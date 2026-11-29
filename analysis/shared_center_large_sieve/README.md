**共享中心素数可把大筛的窗口损失从 \(p^2Y^2/J\) 降到 \(pY^2/J\)。** 对单个中心，这使所选星形交互的叶截点达到 \(o((J\log J)^{2/3})\)。对一个二进区间内的惯性中心取平均，叶截点可与 \(J\) 同阶，实际平方均值仍趋零。后一个结论也适用于按实际目标选择的中心混合，只要每个中心的权重至多是均匀权重的固定倍数。

### 共享中心的频率界

设 \(\Omega=\{X<n\le2X:n\equiv r\bmod216\}\)，\(J=|\Omega|>0\)。固定中心素数 \(p>71\)，叶素数 \(q\le Y\) 互异且均不等于 \(p\)。用 \(\alpha\) 标记相位和共享状态，取各自模素数目标上零均值的消息 \(f_{q,\alpha}\)。令
\[
T_{p,\alpha}(n)=
\sum_q c_{pq,\alpha}f_{p,\alpha}(n\bmod p)f_{q,\alpha}(n\bmod q),
\qquad
\Gamma_q(\alpha,\beta)=\mathbb E_{a\bmod q}
f_{q,\alpha}(a)f_{q,\beta}(a).
\]
系数 \(c_{pq,\alpha}\) 固定。若实际目标权重满足 \(\lambda(n)\lambda(n)^{\mathsf T}\preceq H\)，其中 \(H\) 是固定半正定矩阵，则
\[
\boxed{
\|\lambda^{\mathsf T}T_p\|_{2,\Omega}^2
\le
\left(7+\frac{pY^2}{J}\right)
\sum_q\sum_{\alpha,\beta} H_{\alpha\beta}
c_{pq,\alpha}c_{pq,\beta}\Gamma_p(\alpha,\beta)\Gamma_q(\alpha,\beta).
}
\]
这里保留了完整的相位 Gram。原因是两个既约频率 \(a/(pq),b/(pq')\) 的差可写为 \((aq'-bq)/(pqq')\)。在 \(n=r+216j\) 上，乘 \(216\) 保持各分母，非零循环间距仍至少为 \(1/(pY^2)\)。对 \(H^{1/2}T_p\) 使用对偶大筛，再用 CRT 与 Parseval 计算各叶的能量。常数 \(7\) 可由不交频率区间上的均值加总变差界得到，因为 \(2\pi<7\)。 [Montgomery–Vaughan 的经典大筛](https://www.cambridge.org/core/journals/mathematika/article/abs/large-sieve/2B0269C6D6662EED351C6C06AA8D62ED)

**实际中心纤维还有一个可计算的版本。** 令 \(J_t=\#\{n\in\Omega:n\equiv t\bmod p\}\)，并允许支配矩阵为 \(H_t\)。在每个 \(J_t>0\) 的纤维内，大筛只需分离叶频率，间距至少为 \(Y^{-2}\)。因此可把右端替换为
\[
\frac1J\sum_{t:J_t>0}(7J_t+Y^2)
\sum_{q,\alpha,\beta}(H_t)_{\alpha\beta}
c_{pq,\alpha}c_{pq,\beta}
f_{p,\alpha}(t)f_{p,\beta}(t)\Gamma_q(\alpha,\beta).
\]
它只使用实际窗口里出现的中心余类及其真实计数。

### 原生阶数与中心平均

对原生命中消息取 \(f_{q,\alpha}=1/q-h_{q,\alpha}\)。给定共享状态后，若私有指数均匀、第一轴冻结模数为 \(G\)，则
\(\Gamma_q(\alpha,\alpha)\le G/(q a_q)\)，其中 \(a_q=\operatorname{ord}_q(3^{16})\)。这是因为固定第二轴后，第一轴轨道至多有一个命中值。 [原生消息与前缀坐标](https://github.com/Samsen879/a303656/blob/264daa80aee4bea32c44e911251d8c1e2564d386/analysis/tilted_tail_blocks/README.md)

这里可以多保留一个对数。置 \(K=16\log3+2\log2\)，则对整数 \(V\ge3\)，
\[
\sum_{V<q\le2V}\frac1{q a_q}\le\frac{K}{\sqrt V\log V}.
\]
对 \(a_q=d\le\sqrt V\)，该阶素数的乘积整除 \(3^{16d}-1\)，每个 \(d\) 对和式贡献至多 \(16\log3/(V\log V)\)。对 \(d>\sqrt V\)，用 \(1/d<1/\sqrt V\)，再用区间中素数的乘积整除 \(\binom{2V}{V}\le4^V\)。

若 \(|c_{pq,\alpha}|\le1\)，且概率权重满足 \(\lambda_\alpha(n)\le C\nu_\alpha\)，则可取 \(H=C\operatorname{diag}\nu\)。对 \(Z<q\le Y\) 按二进区间求和得到
\[
\|\lambda^{\mathsf T}T_p\|_{2,\Omega}
\le G\sqrt{CK}
\left[
\frac{c_0 Z^{-1/4}}{\sqrt{p a_p\log Z}}
+\frac{c_1Y^{3/4}}{\sqrt{J a_p\log Y}}
\right],
\]
其中
\[
c_0=\frac{\sqrt7}{1-2^{-1/4}},\qquad
c_1=\frac{2}{1-2^{-3/4}\sqrt{1+\log2/\log3}}.
\]
第一项按二进区间递减。第二项从最大区间反向求和，相邻项之比至多是 \(c_1\) 分母中减去的那一项。故固定 \(G,C\) 时，\(Z\to\infty\) 且 \(Y=o((J\log J)^{2/3})\) 足以令单个星形和趋零，对中心 \(p\) 一致成立。

进一步，若中心取遍 \((U,2U]\) 的惯性素数，叶截点 \(Y=2U\)，则
\[
\frac1{\#\{U<p\le2U:p\equiv3\bmod4\}}
\sum_{\substack{U<p\le2U\\p\equiv3\bmod4}}
\|\lambda^{\mathsf T}T_p\|_{2,\Omega}^{\,2}
\ll G^2C\left[
\frac{1}{U^{3/2}\sqrt Z\log Z}
+\frac{U}{J\log U}\right].
\]
证明是平方后使用上述阶数和，以及 \(\sum_{U<p\le2U}1/a_p\le2K\sqrt U/\log U\)。中心数的估计只用固定模 \(4\) 的素数定理。若目标相关的中心概率权重最多为均匀权重的 \(D\) 倍，Jensen 将右端乘 \(D\) 即可控制混合。特别地，固定 \(G,C,D\) 时允许 \(U\asymp J\)。这是中心**平均或概率混合**的界，未给未归一化的全中心和式同样的估计。 [固定圆分域的素数定理](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf#page=2)

### 原生窗口与间距对照

仍用原来的 152 个实际目标 \(2^{15}<n\le2^{16}\)、\(n\equiv11\bmod216\)，中心 \(443\)，叶 \(647,1259\)。复验保留相位 \((0,0),(0,5)\) 和两个模 \(17\) 共享状态。按 \(n\bmod16\) 选择相位时，通用大筛上界除以共享中心上界的比值向下取整为 **442**，共享中心上界除以实际纤维上界的比值向下取整为 **5**。跨相位的不同叶交叉项在完整 CRT 上为零，在实际切片上为 \(4965672529/9269651063858442704408\)。

最小间距本身也有精确对照。在 \(j=(n-11)/216\) 上，两个原生分母含有频率
\[
\frac{610}{286621},\qquad \frac{1187}{557737},
\]
间距恰为 \(1/(443\cdot647\cdot1259)\)。单相位、单状态的三个原生消息都是非恒定有理表。素数周期的这类表在每个非平凡谐波上都非零，否则其有理系数多项式将是 \(\Phi_p\) 的常数倍，迫使整张表为常数。因此这两个频率确实在该原生星形项的支撑中。这个对照限制的是**仅依靠最小间距**的改进，未给这两个谐波的振幅下界。

### Replay

Run `python shared_center_large_sieve.py`. The result treats selected stars and normalized center averages. It does not apply at the same scale to an unnormalized sum of all pair contributions.
