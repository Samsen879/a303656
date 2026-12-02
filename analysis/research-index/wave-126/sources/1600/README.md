# Bound the within-bit inert interaction tail uniformly over prime panels

得到一个按交互阶压缩的精确展开。对固定旧模数 \(q\)，截掉高阶交互的相对 Haar 平方误差有一个**对新增惯性素数个数一致**的上界。保留项的一阶、二阶矩在实际整数窗内都有显式 CRT 误差。原生切片 \(71\bmod216\) 的复验显示三阶能量严格为正，二阶压缩确实留下剩余。

### 精确展开与一致尾界

设 \(216\mid q\)，固定旧目标地址 \(r\bmod q\)，其中 \(r\equiv3\pmod4\)。记 \(h=H_q(r)\)，即按真实最终指数周期平均的模 \(q\) 归一化平方格计数。若 \(h>0\)，以旧格点核重加权共同指数对，得到后验 \(\pi\)。令 \(P\) 为任意有限集，由与 \(q\) 互素、满足 \(p\equiv11,19\pmod{20}\) 的素数组成，令 \(m=\prod_{p\in P}p\)。

旧模 \(4\) 支撑强制 \(c\) 为偶数。在每个新增 \(p\) 上，\(3^c\) 与 \(5^d\) 都是非零平方。由于 \(-1\) 为非平方，标签 \(\lambda_p=3^c+5^d\bmod p\) 从不为零。记
\[
a_p=1-\frac1{p(p-1)},\qquad b_p=1+\frac1p,\qquad
u_p(t)=
\begin{cases}
b_p&t=0,\\
a_p&t\ne0.
\end{cases}
\]
惯性格点核为 \(\nu_p(t-\lambda)=1+1/p-\mathbf1_{t=\lambda}\)。令 \(U=\prod_{p\in P}u_p\)，以及
\[
z_p(t,\lambda)=\frac{\nu_p(t-\lambda)-u_p(t)}{u_p(t)},\qquad
f_S(t)=\mathbb E_\pi\prod_{p\in S}z_p(t_p,\lambda_p).
\]
于是
\[
\frac{H_{qm}}{hU}=\sum_{S\subseteq P}f_S,\qquad
F_k=hU\sum_{|S|\le k}f_S.
\]
\(h=0\) 时由非负性可直接令两侧轮廓为零。每个 \(f_S\) 只查阅 \(d_S=\prod_{p\in S}p\) 上的联合标签边际。若 \(S\) 中有零位，\(f_S=0\)；其余地址的公式为
\[
f_S(t)=\frac1{\prod_{p\in S}a_p}
\sum_{R\subseteq S}(-1)^{|R|}
\pi(\lambda\equiv t\bmod d_R)
\prod_{p\in S\setminus R}\frac1{p-1}.
\]
对每个坐标，\(z_p\) 在各自零／非零纤维内均值为零。因此不同 \(S\) 的项在 Haar 下正交，固定任意完整 bit 向量后也正交。

**尾界。** 设 \(L=\operatorname{ord}_{q/3^{v_3(q)}}3\)，约定 \(\operatorname{ord}_1 3=1\)。对所有整数 \(k\ge0,\ z\ge1\)，
\[
\boxed{\quad
\mathbb E_{\rm Haar}\left|\frac{H_{qm}-F_k}{hU}\right|^2
\le \frac{5L\,80^z z!}{z^{k+1}} .
\quad}
\]
改用 \(h\) 作分母，右侧乘 \(2\) 即可。量词包括每个有 \(h>0\) 的旧地址，以及任意有限新增面板 \(P\)，无须给旧后验设置最小质量。对固定 \(q\)，取 \(z=\lfloor k/\log k\rfloor\)，尾界为 \(L\exp(-k\log k+k\log\log k+O(k))\)。

证明从真实两标签的中心碰撞式开始。取独立的两份**整对**后验指数 \(\lambda,\lambda'\)，则
\[
e_S=\|f_S\|_2^2=
\frac{ \mathbb E_{\pi^2}
\displaystyle\prod_{p\in S}
  \left(\mathbf1_{\lambda_p=\lambda'_p}-\frac1{p-1}\right)}
 {d_S\prod_{p\in S}a_p^2}.
\]
积内各行保留共同指数。对任意 \(R\)，条件在旧两轴指数周期和完整第二轴上，第一轴在 \(d_R\) 上仍均匀走过 \(o_R/\gcd(o_R,L)\) 个互异幂，其中 \(o_R=\operatorname{ord}_{d_R}3\)。故 \(\pi^2(\lambda=\lambda'\bmod d_R)\le L/o_R\)。

逐因子用 \(|I-c|\le I+c\)，再交换有限子集和，得到
\[
\sum_S z^{|S|}e_S
\le e^{z/8}\frac{100}{81}\,L
  \sum_{\substack{d\ {\rm squarefree}\\(d,3)=1}}
  \frac{z^{\omega(d)}}{d\,\operatorname{ord}_d3}.
\]
这里用了 \(\prod_{p\in P}a_p\ge9/10\)。为了核算最后的常数，阶至多 \(t\) 的 \(d\) 都整除 \(D_t=\prod_{1\le j\le t}(3^j-1)\)。用 #376 的 Euler 乘积界和 \(1+zx\le(1+x)^z\)，其不含阶分母的带标记和至多 \([35(1+\log4+2\log t)]^z\)。积分 \(dt/t^2\) 得上式最后一和小于 \(4\cdot70^z z!\)。正交性给出所报尾界。对 \(U^2\) 加权后仍正交，且每项的平方均值最多乘 \(\prod_p\mathbb E u_p^2=\prod_p(1+1/[p^2(p-1)])<2\)。[#376 的阶尾源证书](https://github.com/Samsen879/a303656/pull/376/files)

### 实际窗口误差

在任意实区间 \((X,2X]\) 的上述旧切片取均匀平均，设其中有 \(N>0\) 个整数。令 \(G_k=F_k/h\)、\(B=\prod b_p\)、\(A_k=\sum_{j=0}^k2^j\binom{|P|}{j}\)。则
\[
\left|\mathbb E_XG_k-1\right|\le BA_k/N,\qquad
\left|\mathbb E_XG_k^2-\mathbb E_{\rm Haar}G_k^2\right|
\le B^2 A_k^2/N.
\]
证明时令 \(\Delta_p=\nu_p-u_p\)。一个活动坐标满足 \(\sum_t|\Delta_p|\le2\)，两个项共享的活动坐标由 Cauchy–Schwarz 得 \(\sum_t|\Delta_p(t,\lambda)\Delta_p(t,\lambda')|\le1\)。其余因子 \(u_p\) 或 \(u_p^2\) 可拆成常数和非负零位系数，系数和分别为 \(b_p,b_p^2\)。每个展开项是一条精确 CRT 进程，两端取整与长度背景差小于一个点。逐项用上述局部系数预算即可。实际求值只需低阶边际和各零位，计算无需完整 \(m\) 表。

### 原生复验

在 \(q=216,\ r=71,\ P=(11,19,31),\ X=65537/2\) 上，旧轮廓是 \(5/6\)，实际窗有 152 个点。度 \(1,2,3\) 能量乘 \(10^{12}\) 向下取整分别为 **787334541、9686709、31358**。两个截断的真实窗误差均非零。以下代码用有理数复验，也用原格点乘积检查若干 CRT 地址。

Run `python3 -I -B verify.py`.

实跑输出为：

```text
[1000000000000, 787334541, 9686709, 31358]
1 152 542290510 1165914328
2 152 823689694 1731923380
```

**有限转移仍缺一项。** 实际窗估计覆盖 \(F_k\) 自身的矩。要把 Haar 截断节省用于零事件，还需约束实际 Gaussian 计数与 \(F_k\) 的窗内混合项，或直接约束低代理值事件上的实际余项。当前的 \(L\) 依赖也须随旧模数增长显式支付。因此本轮没有推出更低的 \(X_0\) 或新的 Boolean 例外率，亦未将 #1596 的分裂素数增益计入此惯性块。 [#1596 冻结提交](https://github.com/Samsen879/a303656/commit/8a81baa7fe8360ea6e97b963cee7155e6f27da8d)
