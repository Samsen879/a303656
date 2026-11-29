**可以超过 \(d_i d_j\) 上限，也可以把这类边合并成一个随截点增长的正乘积。** 在原切片的目标 \(32843\) 上，\(443,1847\) 的真实边返还严格超过边缘乘积。把同一个模 \(13\) 分隔坐标用于五条原生行后，条件乘积仍有严格正收益。进一步，对满足私有阶互素条件的行族，我证明了实际整数窗口上的相对截断界。固定分隔坐标时，它可以把截点 \(J^{3/5}\) 的条件乘积降到 \(J^{1/2}\)，其中 \(J\) 是切片中的实际整数数目。

### 从一条真实边到条件乘积

固定实际目标 \(n\) 和核心相位 \(c=c_0+16u,\ d=d_0+144v\)。记 \(I_p=\mathbf1_{\{3^c+5^d\equiv n\bmod p\}}\)，\(\alpha_p=p/(p+1)\)。用独立辅助均匀变量把每行命中抽薄为事件 \(A_p\)，使其边缘缺额为 \(d_p=\alpha_p\mathbb E I_p\)。森林边 \(pq\) 可以安全使用
\[
c_{pq}=\Pr(A_p\cap A_q)=\alpha_p\alpha_q\,\mathbb E[I_p I_q].
\]
证明是逐点的。命中顶点诱导的森林中，顶点数减边数等于连通分量数，只要有命中就至少为 \(1\)。因此实际交集或其可靠下界都可作边返还。正协方差时，这个返还严格超过 \(d_p d_q\)。[#447 的乘积上限及其适用范围](https://github.com/Samsen879/a303656/blob/17b589538c310076d76c22b05b05833fbcc618f8/analysis/tilted_forest_scaling_barrier/README.md)

多行合并时，设分隔状态 \(s=(u\bmod G,v\bmod H)\)，并记
\[
a_p=\operatorname{ord}_p(3^{16}),\qquad b_p=\operatorname{ord}_p(5^{144}).
\]
若各 \(a_p/\gcd(a_p,G)\) 两两互素，且各 \(b_p/\gcd(b_p,H)\) 两两互素，则给定 \(s\) 后，各行私有指数由 CRT 独立。前缀加权允许改变 \(s\) 的分布，条件是给定 \(s\) 后前缀不再读取这些私有坐标。置 \(h_p(s,n)=\Pr(I_p=1\mid s)\)。按每行均匀目标均值归一化后，选定行族 \(\mathcal P\) 的精确合并式是
\[
R_Y(n)=\sum_s \rho(n,s)\prod_{\substack{p\in\mathcal P\\p\le Y}}
\bigl(1+1/p-h_p(s,n)\bigr).
\]
这里 \(\rho(n,\cdot)\) 是相同前缀下的状态概率。公式保留了同一个 \(s\) 上的所有高阶重叠，每个目标在生成单行消息后只需 \(O(GH\,\#\mathcal P_{\le Y})\) 次乘加。无需联合阶数组或边表。 [#438 的前缀加权坐标与抽薄因子](https://github.com/Samsen879/a303656/blob/264daa8/analysis/tilted_tail_blocks/README.md)

### 实际切片上的相对截断界

取任意固定 \(r\bmod216\)，令 \(J>0\) 为 \(X<n\le2X,\ n\equiv r\bmod216\) 中的整数数目。令 \(3\le Z\le Y\) 为整数。假定选入尾部的行 \(Z<p\le Y\) 都有 \(p>71\) 和 \(a_p\ge2G\)。低阶行可保留在精确部分。行集可随 \(X\) 变动，以下估计要求它在给定窗口中独立于目标 \(n\) 选定。定义
\[
V_Z=\frac{4G}{\sqrt Z}\left(1+\frac{16\log3}{\log Z}\right).
\]
对任意 \(\epsilon>0\)，切片中满足 \(R_Y(n)/R_Z(n)\notin[e^{-\epsilon},e^\epsilon]\) 的目标比例至多为
\[
\boxed{\quad GH\,V_Z\left[
\frac{4(7+Y^2/J)}{\epsilon^2}
+\frac{2(1+Y/J)}{\epsilon}
\right].\quad}
\]
该不等式允许 \(\rho(n,\cdot)\) 随实际目标任意变化，只需两个截点使用同一个前缀律。

证明固定状态 \(s\)。写 \(g_p=1/p-h_p(s,n)\)。模 \(p\) 均匀目标下，\(\mathbb E_p g_p=0\)。给定第二轴的值后，第一轴至多有一个命中值，因此 \(h_p\le G/a_p\)，进而
\[
\mathbb E_p g_p^2\le \frac{G}{p a_p}.
\]
在区间 \((y,2y]\) 中，精确阶为 \(d\) 的不同素数的乘积整除 \(3^{16d}-1\)。所以阶 \(d\le\sqrt y\) 对 \(\sum 1/(p a_p)\) 的总贡献至多 \(16\log3/(\sqrt y\log y)\)。阶 \(d>\sqrt y\) 的部分至多 \(1/\sqrt y\)。对 \(y=2^kZ\) 求和即得 \(\sum_{p>Z}\mathbb E_p g_p^2\le V_Z\)。

实际切片写作 \(n=r+216j\)，其中 \(j\) 走过连续 \(J\) 个整数。不同素数的非零傅里叶频率 \(216k/p\bmod1\) 互异，间距至少 \(Y^{-2}\)。用对偶大筛得
\[
\frac1J\sum_n\left|\sum_{Z<p\le Y}g_p(s,n)\right|^2
\le (7+Y^2/J)V_Z.
\]
常数 \(7\) 可直接得到。对间距为 \(\delta\) 的频率，在每点周围取长度 \(\delta\) 的不交区间。把该点的 \(|S|^2\) 用区间均值加 \(\int |(|S|^2)'|\) 控制。将 \(J\) 项的三角多项式频率移到中心后，Parseval 和 Cauchy–Schwarz 给出上界 \((\delta^{-1}+2\pi J)\sum_j|v_j|^2\)。再用对偶性。这一步保留了实际窗口的交叉项。

逐素数数余类另给出 \(J^{-1}\sum_n\sum_p g_p^2\le(1+Y/J)V_Z\)。由于 \(|g_p|\le1/2\)，有 \(|\log(1+g_p)-g_p|\le g_p^2\)。对线性项用平方均值界，对平方余项用 Markov 界，然后对 \(GH\) 个状态取并集。好目标上，每个状态的尾乘积均在 \([e^{-\epsilon},e^\epsilon]\) 内，故以任意非负前缀权重合并后仍满足同一相对界。

固定 \(G,H,\epsilon\) 时，\(Y=\lfloor J^{3/5}\rfloor,\ Z=\lfloor J^{1/2}\rfloor\) 给出 \(O(J^{-1/20})\) 的坏目标比例。固定分隔坐标的原生行族也可以任意长。例如固定 \(\ell=13\)，每次用固定域 Chebotarev 选一条新行，要求 \(p\equiv1\bmod\ell\) 但 \(p\not\equiv1\bmod\ell^2\)，同时让 \(p-1\) 避开已用私有阶的所有素因子及前缀支持。加入 \(\zeta_{\ell^2}\) 后，Kummer 域与圆分域的交仍是其最大阿贝尔子域 \(\mathbb Q(\zeta_\ell)\)。故每个有限步骤的允许集合都有正密度。这个递推只证明可扩展性，没有用到变化数域的均匀性，也未给出截点内能选入多少行的下界。 [无条件 Chebotarev 素数定理](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf#page=5)

### 原生检查

在 \(2^{15}<n\le2^{16},\ n\equiv11\bmod216\) 的 152 个实际目标上，用原相位 \((0,0)\) 和 \(G=H=13\)。五行 \(443,1847,2939,3407,4967\) 的私有阶满足上述条件。对 \(n=32843\)，两行、三行和五行条件乘积超出边缘乘积的差，分别落在以下开区间，单位为 \(10^{-15}\)。

| 行数 | 增益区间 |
|---:|---:|
| 2 | \((85053582,85053583)\) |
| 3 | \((128011466,128011467)\) |
| 5 | \((169444235,169444236)\) |

两行的精确差为 \(3539/41609064289\)。同一切片中该差有 81 个正值和 71 个负值，首个负值是 \(n=33059\) 的 \(-1485/41609064289\)。固定 \(s=(0,0)\) 后，两个线性尾项在实际窗口的交叉项 \(2J^{-1}\sum_n g_{443}g_{1847}\) 为 \(182285/1192024445629\)，严格非零。

### Replay

Run `python conditional_tail.py`. The truncation theorem applies only to a selected family with pairwise-coprime private periods on each axis, not automatically to the full cutoff. Infinite extension has no quantitative claim on how many rows can be selected at a given cutoff.
