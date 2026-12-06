# Exact mixed-reader decoupling and lower-tail control on a shared finite grid

This uses [#1221](https://github.com/Samsen879/a303656/pull/1221). Target rows, but not their underlying addresses, are independent. The 0.85 threshold is for a selected finite Haar grid; it is not a bound for actual integer Boolean sieve outcomes or the all-prime limit.

**联合位移判据可以直接控制混合阶面板的下尾。** 当跨组的两行联合读取能区分任意两个活地址时，所有跨组二阶项都化为同一个地址对角量。这样可以用各组的条件均值近似完整存活量，并精确支付交互误差。原生 \(11\times7\) 例中，固定真实 463 排除目标后，这个方法证明
\[
\Pr(R>0.85)>0.9988,
\]
而只用完整方差的单边界仅给出约 \(0.8843\)。这里 \(R\) 是**有限共享 Haar 网格上的归一化存活量**。 [原五行种子](https://github.com/Samsen879/a303656/pull/367)

### 跨组解耦判据

固定此前所有实际目标，令 \(E\) 为剩余地址集，权重 \(w_x\) 总和为 1。后续目标按各自素数均匀独立，所有行仍读取同一个地址。把后续行分成若干组 \(G_b\)，记完整及分组的归一化存活量为 \(R,R_b\)。定义
\[
a_p=\frac{p(p-2)}{(p-1)^2},\qquad
z_p=\frac1{p-2},\qquad
A_b=\prod_{p\in G_b}a_p,\qquad
K_b=\prod_{p\in G_b}(1+z_p),\qquad A=\prod_b A_b.
\]
若任意跨组行对 \((p,q)\) 的联合读取 \(x\mapsto(\lambda_p(x),\lambda_q(x))\) 在 \(E\) 上单射，令 \(\rho=\sum_xw_x^2\)，则
\[
\boxed{
ER^2=A\left[
1+\sum_b\left(\frac{ER_b^2}{A_b}-1\right)
+\rho\left(\prod_bK_b-1-\sum_b(K_b-1)\right)
\right].}
\]

证明是对同一对地址逐目标积分。单行贡献为 \(a_p(1+z_p I_p)\)，其中 \(I_p\) 是两地址在该行读取相等的指示。展开后，任何跨组项都包含一对跨组读取。由单射性，该项的碰撞概率恰为 \(\rho\)。其余项完全留在各组，所以由原组内二阶矩支付。

这也适用于近似单射。若每个跨组行对的碰撞概率至多为 \(\rho+\epsilon\)，用 \(\rho+\epsilon\) 替换公式末项即得上界。对于最大地址原子 \(w_{\max}\)，若混合阶位移判据给出至多 \(C\) 个无序非对角碰撞，则可取 \(\epsilon=2Cw_{\max}^2\)。

真正用于下尾的是加性投影
\[
M=1+\sum_b(R_b-1),\qquad
D=E(R-M)^2=ER^2-1-\sum_b(ER_b^2-1).
\]
最后的恒等式来自 \(E(R\mid G_b\text{ 的目标})=R_b\) 和不同目标组的正交性。对任意 \(\tau>0\)，
\[
\boxed{\Pr(R\le a)\le \Pr(M\le a+\tau)+D/\tau^2.}
\]
\(M\) 的分布可由各组直方图卷积。若右端严格小于 1，就得到定量的正存活概率。若某个规定目标事件 \(B\) 上恒有 \(M>a+\tau\)，还可用 \(D/(\Pr(B)\tau^2)\) 控制该事件内的条件下尾。这个结论保留此前的真实目标限制，无须在剩余地址上假设行标签独立。

### 原生检验

沿用相位 \((0,5)\)、五行种子目标全为 3，以及 \(u=8+945i,\ v=165j\) 的 \(11\times7\) 网格。固定排除 \(463=106\) 后剩 75 点。后续单行组为 4159、43、34651，提升阶分别为 \((11,1),(1,7),(11,7)\)。任意两行的联合读取均单射，且这一性质在删除活地址后保留。

取 \(a=0.85,\ \tau=0.01\)。卷积仅用三个三值计数直方图，共 27 项。

| 量 | 精确值或定向上界 |
|---|---:|
| \(D\) | \(10702901907277/143032280600307656250\) |
| \(\Pr(M\le0.86)\) | \(2688867/6196880887\) |
| 解耦后 \(\Pr(R\le0.85)\) 的上界 | \(0.001182193\) |
| 只用完整方差的 Cantelli 上界 | \(0.115704830\) |
| 独立合并真实命中集得到的精确下尾 | \(2684719/6196880887\) |

末行仅作对照。它把未命中的目标合并成空命中集，逐一合并 7,200 个命中集组合。证书本身只用 27 项卷积与交互能量。该判据控制的是随机剩余目标的下尾，未推出逐目标存活或实际整数 Boolean 结论。

### 精确复验

以下标准 JavaScript 用 `BigInt` 核对跨组单射、两种交互能量算法和实际下尾。

The [exact replay](verify.js) checks the 27-term convolution, interaction energy, and independent hit-mask control.

实跑确认 `75 7200`、向上取整界 `1182193 115704830`，以及精确下尾 `2684719/6196880887`。未写入 GitHub。
