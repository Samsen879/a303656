**可以把真实整数上的 Gaussian 协方差估计转成整个原生标签族的布尔下尾估计。** 截掉表示重数 \(R>(\log X)^\beta\) 的部分，若 \(\beta>\log 2\)，损失的平均 Gaussian 质量有对数幂次节省。所得布尔下尾尺度为 \((\log X)^{2-\beta}\)。反过来，若 \(\beta<\log 2\)，同一硬截断会删掉几乎全部 Gaussian 平均质量。因此 \(\log 2\) 是这条硬截断路线的严格门槛。

## 全标签下尾不等式

取整数 \(X\)，在实际窗口 \(\Omega_X=(X,2X]\cap\mathbb Z\) 上均匀平均。令
\[
L=\log X,\qquad M=\frac{L^2}{\log3\log5},\qquad
\Lambda_X=\{(c,d)\ge0:3^c+5^d\le2X\}.
\]
保留全部指数对，包括同一数值的重复标签。写 \(h_\lambda=3^c+5^d\)，并定义
\[
 B(n)=\sum_{\lambda\in\Lambda_X} b(n-h_\lambda),\qquad
 G(n)=\frac1M\sum_{\lambda\in\Lambda_X}R(n-h_\lambda).
\]
\(b\) 为真两平方指示，含 \(b(0)=1\)。对正整数 \(m\)，\(R(m)=r_2(m)/4\)；在 \(m\le0\) 上取 \(R=0\)。

固定 \(\beta>\log2\)。选 \(t>0\) 使 \(\delta=t\beta-(2^t-1)>0\)。则对所有 \(u\ge0,\eta>0\)，有
\[
\boxed{\quad
\mathbb P_X\!\left(B\le uM/L^\beta\right)
\le \mathbb P_X(G\le u+\eta)+O_\beta(L^{-\delta}/\eta).
\quad}
\tag{1}
\]
这是对实际 \(B\) 的不等式。高重数项单独在真实窗口上付账。

它能直接使用有符号协方差。对任意模数 \(Q\)，令 \(\mu_r,v_r,w_r\) 分别为实际非空余类纤维上 \(G\) 的均值、方差及纤维权重。右侧的 Gaussian 下尾可用
\[
\sum_r w_r
\begin{cases}
1,&\mu_r\le u+\eta,\\[2pt]
\dfrac{v_r}{v_r+(\mu_r-u-\eta)^2},&\mu_r>u+\eta
\end{cases}
\tag{2}
\]
替换。这里使用逐纤维的单边 Cantelli 界，且 \(Q\) 可以随 \(X\) 增长。令 \(P_Q\) 是按实际纤维大小计算的条件期望，\(R_\lambda(n)=R(n-h_\lambda)\)，则
\[
\sum_r w_r v_r
=\frac1{M^2}
 \sum_{h_\lambda\ne h_\mu}
 \left\langle (I-P_Q)R_\lambda,(I-P_Q)R_\mu\right\rangle_X
 +O(L^{-1}).
\tag{3}
\]
因此只需支付不同数值标签之间的**带符号协方差总和**。同值部分的 \(O(L^{-1})\) 对 \(Q\) 一致。每个数值至多有两个标签，因为每个表示至少有一项位于 \([h/2,h]\)，而每种底数在该区间至多有一个幂。再用下述 \(t=1\) 的矩估计即可支付这些对。

例如，若已有真实整数估计给出 \(\mathbb P_X(G\le a)\le\rho+o(1)\) 对某个固定 \(a>0\) 成立，则对每个固定 \(\beta>\log2\)，
\[
\mathbb P_X\!\left(B\le (a/2)M/L^\beta\right)\le\rho+o(1).
\]
这把同一个 Gaussian 小值预算转到超对数个**真实布尔标签**的下尾。本轮没有给出一个新的 \(\rho\)，也没有证明 (3) 的全体异值协方差趋零。

## 高重数的支付与门槛

由 Jacobi 公式，\(R\) 在分裂素数幂上的值为 \(R(p^a)=a+1\)，在惯性素数处为偶赋值指示，在 \(2\) 处恒为 \(1\)。[Jacobi 两平方公式的直接证明](https://doi.org/10.1080/00029890.1985.11971686)

对固定 \(t>0\)，有非负卷积分解 \(R^{1+t}=R*g_t\)，左侧是逐点幂。\(g_t\) 仅由分裂素数支撑，且
\[
g_t(p^a)=(a+1)^{1+t}-2a^{1+t}+(a-1)^{1+t}\ge0\qquad(a\ge1).
\]
这是一阶 Euler 因子相除后得到的二阶差分。由格点计数 \(\sum_{m\le Z}R(m)\ll Z\)，再用 \(g_t(p)=2^{1+t}-2\) 和分裂素数 Mertens 估计，
\[
\sum_{m\le Z}R(m)^{1+t}
\ll_t Z\prod_{\substack{p\le Z\\p\equiv1(4)}}\left(1+\frac{2^{1+t}-2}{p}+O_t(p^{-2})\right)
\ll_t Z(\log(2Z))^{2^t-1}.
\tag{4}
\]
The standard fixed mod-4 Mertens estimate also follows by comparing the Euler products of ζ(s) and L(s,χ₄) at s=1+1/log(2Z), with Chebyshev's prime upper bound controlling the cutoff error.

令 \(H(n)=M^{-1}\sum_\lambda R(n-h_\lambda)\mathbf1_{R(n-h_\lambda)>L^\beta}\)。对每条标签，其真实残量窗都包含于 \([1,2X]\)。式 (4) 逐标签求和给 \(\mathbb E_X H\ll_\beta L^{-\delta}\)。逐点则有
\[
G\le L^\beta B/M+H.
\]
Markov 给出 (1)。零残量只增加右侧的布尔计数。由于 \((2^t-1)/t\to\log2\)，每个 \(\beta>\log2\) 都可选到这样的 \(t\)。

**反向门槛也可以用实际整数证明。** 在 \(1\le m\le Z\) 上按 \(R(m)\) 加权，令 \(W(m)\) 数整除 \(m\) 的分裂素数 \(p\le Z^{1/4}\)。设 \(S(Z)=\sum_{m\le Z}R(m)=\pi Z/4+O(\sqrt Z)\)。对分裂 \(p\)，整除权的精确和为 \(2S(Z/p)-S(Z/p^2)\)。两个不同的分裂素数同时整除时，应用两次同一算子。因此，在该加权空间中
\[
\mathbb E W=\log\log Z+O(1),\qquad
\operatorname{Var}(W)=O(\log\log Z).
\]
具体地，单素数的主权为 \(2/p-1/p^2\)，双素数主权为乘积。双素数格点误差除以 \(S(Z)\) 后求和为
\(O(Z^{-1/2}(\sum_{p\le Z^{1/4}}p^{-1/2})^2)=O(Z^{-1/4})\)。

正权点上 \(R(m)\ge2^{W(m)}\)。故对任意固定 \(\beta<\log2\)，Chebyshev 给出
\[
\sum_{\substack{m\le2X\\0<R(m)\le L^\beta}}R(m)
\ll_\beta X/\log\log X .
\]
逐标签平移后，保留的归一化 Gaussian 均值为 \(O_\beta(1/\log\log X)\)。而未截断的 \(\mathbb E_XG\to\pi/4\)，因为 \(\#\{\lambda:h_\lambda\le X/2\}\sim M\)，每条这样的标签都读取一个完整长度 \(X\) 的正残量窗。由此可见，把硬截断降到 \(\beta<\log2\) 会丢掉主阶均值。这一障碍的范围是**原始表示重数的硬截断**。

## 真实窗口复验

取 \(X=2^{15}\)，用格点直接构造 \(R\)，并在模 \(216\) 的实际纤维上作精确有理计算。阈值取 \(R>8\)、\(B\le3\)、高重数预算 \(12\)。复验同时检查重复标签 \(28\) 以及零残量。

Run `python3 -I -S -B verify.py`.

实跑输出 `76 68828 3 6084 1262 15024`，依次为标签数、高重数总质量、真实布尔下尾数、Gaussian 下尾数、高重数超预算点数和逐纤维 Cantelli 上界。这个有限控制核对了转移的方向与归一化。渐近节省来自 (4)，总体例外界仍取决于真实 Gaussian 小值或其有符号协方差输入。