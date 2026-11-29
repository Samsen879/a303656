**七条原生 3/5 尾行可以用稀疏树消息精确合并。** 在原相位和目标 \(32843\) 上，中心行 \(443\) 连接 \(13^2\) 与 \(17^2\) 个状态。稀疏消元只需两条消息和 110 个命中项，独立的 \(48\,841\) 格 CRT 枚举得到相同结果。进一步，只读取中心行的两个边缘投影，就能在原切片的 152 个实际目标中，对 151 个严格排除三种断边乘积。

### 稀疏消元与断边误差

设树的顶点状态独立，每个顶点有非负一元消息。每条边的因子为
\[
B(s,t)=c-D(s,t)\ge0,\qquad D\ge0.
\]
若 \(A(s)\) 是吸收了一元因子及子树消息之后的值，则向父节点发送
\[
M(t)=c\,\mathbb E_s A(s)
-\sum_{s:(s,t)\in\operatorname{supp} D}\mu(s)A(s)D(s,t).
\]
先计算常数项，再遍历稀疏支撑更新，得到精确消息。在单行消息和稀疏表生成之后，计算树的完整乘积均值需要
\[
O\!\left(\sum_v (1+\deg v)|S_v|+\sum_e\operatorname{nnz}(D_e)\right)
\]
次算术操作。原生行积分掉私有 CRT 坐标后，\(D\) 是条件命中率。对固定目标，每个第一轴值至多匹配一个第二轴值，反向亦然。因此若该行两轴阶为 \(a_p,b_p\)，则 \(\operatorname{nnz}(D)\le\min(a_p,b_p)\)。可以遍历两个幂轨道生成这些项。普通树消息沿用 [sum-product 算法](https://doi.org/10.1109/18.910572)。项目此前的 [#70](https://github.com/Samsen879/a303656/pull/70) 处理精确可行性消息，本次计算的是正权乘积及断边误差。

对一条边，令 \(x(s),y(t)>0\) 为吸收其他因子后的两侧消息，\(Z=\mathbb E[xBy]\)。用两个边缘保留该边的一阶效应，得到
\[
Z_*=\frac{\mathbb E[xB]\,\mathbb E[By]}{\mathbb E B}.
\]
令 \(u=x/\mathbb E x-1,\ v=y/\mathbb E y-1,\ \mu=\mathbb E D,\ m=c-\mu>0\)。精确余项是
\[
\frac{Z-Z_*}{\mathbb E x\,\mathbb E y}
=-\mathbb E[Duv]-\frac{\mathbb E[Du]\,\mathbb E[Dv]}m .
\]
对两项分别用带权 Cauchy–Schwarz，得
\[
\boxed{\quad
|Z-Z_*|
\le \mathbb E x\,\mathbb E y\,
  (1+\mu/m)\sqrt{\mathbb E[Du^2]\mathbb E[Dv^2]} .
\quad}
\]
右侧只需 \(D\) 的两个边缘投影。它保留两侧消息的一阶修正，剩余误差由两侧波动的乘积控制。若依次断开多条树边，把每条 \(B\) 换成 \(B_S(s)B_T(t)/m\)，同一不等式适用于每次替换前的两侧消息。把各步相对误差界 \(\eta_e<1\) 相乘，得到总相对区间 \([\prod_e(1-\eta_e),\prod_e(1+\eta_e)]\)。这里必须使用每一步实际的两侧消息，或对这些消息均成立的包络。

还有一个**全有理的投影区间**。把 \(D(s,t)\mu_S(s)\mu_T(t)\) 看成质量为 \(\mu\) 的测度。仅给定它的两个边缘，\(\mathbb E[Dxy]\) 的最大值由 \(x,y\) 的加权分位数同向配对取得，最小值由反向配对取得。证明是对 \(x,y\) 的阈值集合做层饼积分。两个阈值集合的相交质量在 \(\max(0,a+b-\mu)\) 和 \(\min(a,b)\) 之间，两种配对分别同时取到这两个端点。从 \(c\,\mathbb E x\,\mathbb E y\) 中扣除即得 \(Z\) 的区间。排序后只需一次累计质量扫描。该区间在只约束两个边缘、允许任意非负耦合的类里是最优的。原生单元格上限可能进一步收紧它。

### 原生窗口复验

使用 \(2^{15}<n\le2^{16}\)、\(n\equiv11\bmod216\)、核心相位 \(c=16u,\ d=144v\)。两侧行分别为 \((1847,2939,3407)\) 和 \((647,1259,2687)\)，中心行是 \(443\)。消去私有阶后，左消息读取 \((u,v)\bmod13\)，右消息读取 \((u,v)\bmod17\)。这些行的阶与原四个前缀分量互素，所以前缀加权保留这两个状态的均匀独立基准律。所有因子用 \(1+1/p-h_p\) 的归一化。 [原前缀坐标与权重](https://github.com/Samsen879/a303656/blob/264daa8/analysis/tilted_tail_blocks/README.md)

在目标 \(32843\)，精确值减去三种断边乘积的差如下，单位为 \(10^{-15}\)。三种乘积对应同时断开两侧、只保留左侧连接、只保留右侧连接。

| 比较值 | 精确值减比较值所在区间 |
|---|---:|
| 两侧均断开 | \((846756199,846756200)\) |
| 保留左侧连接 | \((674517812,674517813)\) |
| 保留右侧连接 | \((172182672,172182673)\) |
| 双边缘公式 \(Z_*\) | \((-55831,-55830)\) |

同一窗口中 \(Z-Z_*\) 有 81 个正值和 71 个负值，所以双边缘公式本身不能作为单侧界。Cauchy–Schwarz 区间在 150 个目标上排除全部三种断边乘积，分位数区间在 151 个目标上做到这一点。

### Replay

Run `python sparse_tree.py`. For repeated edge replacement, measure each relative error against the corresponding pre-replacement value before multiplying ratio bounds. These checks concern seven selected actual rows, not the complete inert-tail product.
