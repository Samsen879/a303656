**相对 \(L^2\) 可以按真实后验的导子拆开。** 在 \(m_Y\ge Y^{-\beta}\) 的前缀上，凡尾部交互读到一个大于 \(Y\) 的新指数素因子，其总相对能量为 \(O_\beta(\log Y/Y)\)。高阶部分也可统一剔除。剩下的进入门集中在两个底数均只读共享指数素因子、且阶数较小的导子上。

有限前缀方面，分数矩可以用后验碰撞 \(\sum_t a_t^2\) 代替最坏上界 \(1\)，双 Wieferich 行的额外损失也可单列。尚未证明真实剩余导子的能量趋零，也未证明前缀沿实际历史具有更小的碰撞预算。 [#1084 的混合轮廓](https://github.com/Samsen879/a303656/pull/1084) · [#1085 的阶数预算](https://github.com/Samsen879/a303656/pull/1085)

### 1. 真实 \(F_Y\) 的导子分解

固定 \(r=10\) 或 \(14\bmod24\)。固定 \(p\le Y\) 的目标坐标，令 \(w=w_Y\) 为**真正全精度**前缀在共享指数上的权，\(m=\int w>0\)，\(\mu=w/m\) 为指数后验。\(F_Y\) 仍读取所有 \(p>Y\) 的惯性目标模 \(p\) 坐标。用 \(\widehat\mu_\lambda(a/d)=\mathbb E_\mu e(a\lambda/d)\) 表示原生标签 \(\lambda=3^c+5^d\) 的 Fourier 系数。则
\[
\mathbb E\!\left[\left|F_Y/m-1\right|^2\mid\text{前缀}\right]
=\sum_{\substack{d>1\ {\rm 平方自由}\\p\mid d\ \Rightarrow\ p>Y,\ p\equiv3(4)}}E_d(\mu),
\qquad
E_d(\mu)=\frac1{d^2}\sum_{\substack{a\bmod d\\(a,d)=1}}
                   |\widehat\mu_\lambda(a/d)|^2 .
\tag{1}
\]
模 \(p\) 核 \(1+1/p-\mathbf1_{p\mid x}\) 的常数 Fourier 系数为 \(1\)，其余系数为 \(-1/p\)。有限尾取乘积并用目标坐标的 CRT 正交性，即得 (1)。无限尾由有限尾的 \(L^2\) 收敛得到。式中所有指数期望都使用同一个 \(\mu\)。

令 \(C_\mu(d)=\mathbb P_{\mu\otimes\mu}(\lambda\equiv\lambda'\bmod d)\)。由 Parseval，\(E_d\le C_\mu(d)/d\)。还有一个只读**相关指数边际**的界。对 \(b=3\) 或 \(5\)，令 \(o_b=\operatorname{ord}_d(b)\)。把该底数的指数模 \(o_b\) 的条件分布记为 \(\nu_{b,o_b}\)，条件是另一个指数的完整值。则
\[
C_\mu(d)\le \min_{b=3,5}\mathbb E_\mu\|\nu_{b,o_b}\|_{\ell^2}^2.
\tag{2}
\]
固定两个陪伴指数后，碰撞等式在两个底数幂轨道之间定义一个部分一一对应。Cauchy–Schwarz 给出两个条件分布的 \(\ell^2\) 范数之积，再对两个陪伴指数积分即得 (2)。这个界允许把同一个后验中与当前导子无关的尖峰完全积分掉。

**新指数位和高阶部分的总预算。** 记 \(f_b\) 为 \(o_b\) 中所有大于 \(Y\) 的素数幂的乘积。在真正前缀中，各行只读 \(Y\)-光滑的指数周期。因此在 (2) 的条件分布内，新坐标仍然均匀，给出 \(C_\mu(d)\le1/f_b\)。另记 \(K_\mu=\int(w/m)^2\)。均匀指数下，固定一条标签后，另一条的碰撞行和至多 \(1/o_b\)。对称性和 \(2xy\le x^2+y^2\) 给出 \(C_\mu(d)\le K_\mu/o_b\)。由此得到
\[
\begin{aligned}
\sum_{\exists b:\, f_b>1}E_d(\mu)
    &\ll \frac{\log(2K_\mu Y)}Y,\\
\sum_{\max(o_3,o_5)>T}E_d(\mu)
    &\ll K_\mu\frac{\log(2T)}T.
\end{aligned}
\tag{3}
\]
证明对两个底数分别计账。阶至多 \(L\) 的 \(d\) 均整除 \(\prod_{j\le L}(b^j-1)\)，所以其平方自由倒数和为 \(O_b(\log(2L))\)。第一式在 \(o_b=K_\mu Y\) 分段，低段用 \(1/Y\)，高段用 \(K_\mu/o_b\) 后按阶二进求和。第二式直接对高段求和。

当 \(m\ge Y^{-\beta}\)，前缀核的上界给出 \(K_\mu\ll Y^\beta\sqrt{\log Y}\)。取任意固定 \(\eta>0\) 和 \(T=Y^{\beta+\eta}\)，式 (3) 的两项均趋零。因此进入门现在只需检查
\[
\sum_{\substack{d>1,\ p\mid d\Rightarrow p>Y,\ p\equiv3(4)\\
                 d\ {\rm 平方自由},\ f_3=f_5=1\\
                 \max(o_3,o_5)\le Y^{\beta+\eta}}}E_d(\mu)
\longrightarrow0
\tag{4}
\]
是否在足够多的高质量二进前缀上成立。原先的总密度比只用于丢掉高阶尾，低阶共享部分现在可用真实边际或精确导子能量。第一尾段 \(Y<p\le2Y\) 的 \(p-1\) 没有大于 \(Y\) 的素因子，所以只做新指数位分离无法解决这段。 [Williams 的算术级数 Mertens 乘积](https://doi.org/10.1016/0022-314X(74)90032-8)

### 2. 带后验碰撞的前缀分数矩

按素数递增揭露**有限前缀**。可提升行用未被此前各行读取的指数 \(p\)-主坐标平均。双 Wieferich 行若只读模 \(p\)，也有同一行比
\[
R_p=1+1/p-a_{N_p\bmod p},\qquad \sum_t a_t=1,
\]
其中 \(a_t\) 是此前真实共享后验的标签箱重。写 \(\chi_p=\sum_t a_t^2\)，\(A=1+1/p\)。任意 \(s>0\) 都有
\[
\boxed{\displaystyle
\mathbb E(R_p^{-s}\mid\text{此前历史})
\le A^{-s}+\frac{sA^{-s-1}}p
+\frac{\chi_p}{p}\bigl(p^s-A^{-s}-sA^{-s-1}\bigr).}
\tag{5}
\]
展开 \((A-a)^{-s}\) 的幂级数。二阶及以上系数均为正，且在 \(0\le a\le1\) 有 \(a^k\le a^2\)。平均 \(a=a_{N_p}\) 即得 (5)。

例如，**若**固定前缀后的全部可达历史都有 \(\chi_p\le\rho\)，取 \(s=u/\log Y\)，迭代 (5) 给出的条件负矩上极限至多
\[
\exp\!\left(\frac{\rho}{2}\int_0^1\frac{e^{uv}-1}{v}\,dv\right).
\tag{6}
\]
这里用 \(\sum_{p\le Y,\ p\equiv3(4)}(p^{u/\log Y}-1)/p\to \frac12\int_0^1(e^{uv}-1)\,dv/v\)，其余一阶误差求和为 \(o(1)\)。固定初始正质量的 \(-s\) 次幂趋于 \(1\)。对最终总低于 \(Y^{-\beta}\) 的事件，条件 Fatou 给出由 (6) 再乘 \(e^{-u\beta}\) 的概率上界。当 \(\beta>\rho/2\)，选充分小的 \(u>0\) 可使上界严格小于 \(1\)。对固定前缀逐步取极限，便排除该事件。这是有限前缀的条件指数改进。无条件可用的仍是 \(\rho=1\)，即此前的 \(1/2\) 门槛。 [固定模素数定理](https://doi.org/10.1007/BF01218882)

**完整双 Wieferich 行的额外成本。** 给定当前模 \(p\) 类，设 \(a=a_{N_p}\)，单位贡献 \(U=A(1-a)\)。完整行比至少为 \(U\)，而同一后验的模 \(p\) 行比为 \(U+a/p\)。若此前历史满足 \(\max_t a_t\le1-\delta_p\)，由均值定理，完整行相对 (5) 的额外条件负矩至多
\[
\frac{s}{p^2(A\delta_p)^{s+1}} .
\tag{7}
\]
其中一个 \(1/p\) 来自模 \(p\) 行权，另一个来自 \(\mathbb E a=1/p\)。例如，若双 Wieferich 行上有确定的 \(\delta_p\ge p^{-\gamma}\)、\(\gamma<1\)，则在 \(s=u/\log Y\) 时这笔额外总成本为 \(o(1)\)。真实历史上的这条约束尚未证明。式 (5)–(6) 无条件适用于双 Wieferich 行只读模 \(p\) 的混合前缀；式 (1)–(4) 则直接适用于真正的 \(F_Y\)。

### 3. 精确原生复验

前两行输出分别给出模 \(49\) 真权后验下，\(19\)、\(31\) 和 \(19\cdot31\) 的三个导子能量，并验证分数矩界严格优于把 \(\chi_{19}\) 置为 \(1\)。末两行保留 \(19/191\) 反控：独立控制 \(23\) 保留 \(1/19\) 的提升均值，\(191\) 的两个真实目标把同一均值分别改成 \(1/3457\) 和 \(192/3457\)。


Run `python3 -I -S -B replay.py` to reproduce the exact shared-period kernel and mixed conductor controls.
