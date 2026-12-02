**删掉已证的 \(3/5/13\) 频率包后，原归一化下仍有严格为正的布尔谱能量。** 在 #553 的实际切片上，这个遗漏还给出一个正的混合协方差投影项。它是实际协方差的一个正交分量，其余分量仍可能抵消它。 [#553 的真实窗口、支撑及归一化](https://github.com/Samsen879/a303656/pull/553/files)

### 一个实际遗漏分量

取较大标签块 \(X^{1/2}<t\le X^{3/4}\)，较小标签块 \(s\le X^{1/4}\)。高轴读 \((n-t)/4\)，低轴读 \((n-s)/4\)，保留原素数带、对数权、奇指数和模 \(16\) 活跃支撑。两轴都取空掩码，排除原余量被 \(5\) 或 \(7\) 整除的项。令 \(S_H,S_L\) 为这两个真实布尔标签和，均乘原归一化 \(\sqrt{\log X}/M_X\)。设
\[
Q=432\cdot5\cdot49,\qquad Q'=11Q,\qquad D=P_{Q'}-P_Q,
\]
其中两次条件期望都用 \(X<n\le2X,\ n\equiv4\bmod216\) 内的**实际纤维大小**。

记 \(K\) 为 Landau–Ramanujan 常数，并置
\[
J_H=\sqrt{1/3}-\sqrt{3/10},\qquad
J_L=\sqrt{9/10}-\sqrt{4/5},\qquad
\kappa_H=\frac{5KJ_H}{21},\quad
\kappa_L=\frac{KJ_L}{21}.
\]
则
\[
\boxed{\quad
\lim_{X\to\infty}\langle DS_H,DS_L\rangle
\ \ge\ \frac{\kappa_H\kappa_L}{2\,722\,500}>0 .
\quad}
\]
对两条单轴也分别有 \(\lim_X\|DS_A\|_2^2\ge \kappa_A^2/2\,722\,500\)。把 \(S_A\) 换成删包后的 \((1-\Pi_{\mathfrak M})S_A\)，这些结论保持成立，因为上一轮的硬权谱范数界给出 \(\|\Pi_{\mathfrak M}S_A\|_{2,\Omega}=o(1)\)，而 \(D\) 在实际窗口上是收缩。这个 \(11\)-进分量的极限剖面确实读到包外坐标：它的周期字符含非平凡 \(11\) 分量，与已删包中心的距离 \(\gg_Q(\log X)^{-4}\)，大于本标签块的包宽。

### 从真布尔首项到正混合项

在固定目标类 \(r\bmod Q\)，令 \(N_x(r)\) 计数通过活跃支撑及空掩码、且标签为 \(x\bmod11\) 的完整指数地址，\(\mathcal D\) 是地址总数，\(A_r=\sum_xN_x(r)\)。两个高度块的归一化指数地址分布相同。它们各自的矩形面积比例为 \(5/16\) 和 \(1/16\)，奇指数再给 \(1/4\)。

对每个带内分裂素数 \(p\)，换元用精确的 \(b(pz)=b(z)\)。\(p\) 随 \(X\) 增长，最终与固定模数 \(Q'\) 互素；两条真实窗口端点换元后仍有固定幂裕量，故固定模布尔首项可对带内 \(p\) 一致使用。模 \(Q/4\) 上，空掩码活跃类的首项因子为 \(2(4/3)(8/7)=64/21\)。新增惯性素数 \(11\) 的因子为
\[
\beta_{11}(u)=1+\frac1{11}-\mathbf1_{11\mid u}.
\]
零类的因子 \(1/11\) 可由真布尔恒等式 \(b(11z)=\mathbf1_{11\mid z}b(z/11)\) 核对。对素数带分部求和给 \(J_H,J_L\)。这就得到，在目标地址 \((r,x)\) 上，
\[
DS_A(r,x)\longrightarrow
-\kappa_A\left(\frac{N_x(r)}{\mathcal D}-\frac{A_r}{11\mathcal D}\right).
\]
因此两轴在**每个**旧目标类上的极限混合贡献非负。共享指数对的删除也不改变这个投影首项，每对的固定纤维均值乘积为 \(O(1/\log X)\)，而这类对只有 \(O((\log X)^3)\) 个。 [Balog–Wooley 固定模两平方计数](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

在 \(r=4\) 的旧纤维中，实跑得到
\[
\frac1{11}\sum_x
 \left(\frac{N_x(4)}{\mathcal D}-\frac{A_4}{11\mathcal D}\right)^2
=\frac{49}{272250}.
\]
该旧纤维占整个切片的渐近比例 \(216/Q=1/490\)，给出所报下界。对任意固定的同型 \(Q\)，同一现象也可定性证明。选一个有可用标签地址的空掩码纤维，再取一个大于旧地址总数且不整除 \(Q\) 的固定惯性素数 \(\ell\)。完整指数地址可按两个模 \(\ell\) 阶扩展，这两个阶都整除 \(\ell-1\)。通过旧纤维的地址总数不被 \(\ell\) 整除，所以在新增 \(\ell\) 个地址上不可能均匀。这里按整模周期计数，保留了共享指数相位。

### 精确复验


Run `python -I -S check.py` for the exact periodic cells. It gives the contribution bound `1/2722500` before the positive axis constants. Since the projections are nested on the actual window, their residuals are orthogonal there. A positive projection component can still be canceled by the complement; it does not imply positivity of the aggregate.
