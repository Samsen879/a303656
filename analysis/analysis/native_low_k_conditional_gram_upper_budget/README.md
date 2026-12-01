得到一条通向实际 A303656 零事件的**条件二阶上界**，并算清了它与现有零率证书的差距。原两个低 \(K\) 标签族在任意固定惯性 CRT 单元上的二阶上筛常数是完整局部 Gram 的 \(\pi/2\) 倍。带外真标签对只贡献 \(o(1)\) 的归一化二阶量。因此，限制到低 \(K\) 不会自动消去 \(\pi/2-1\) 的残差预算。

[#1754](https://github.com/Samsen879/a303656/pull/1754/files) 已证明每个 \(71/179\bmod216\) 对数短窗有正比例的真实可表示目标，并保留全部标签重数。这里的新点是固定 CRT 单元内的**精确归一化、低 \(K\) 二阶保留、以及可直接比较零率证书的残差常数**。没有改动总体或逐切片零率纪录。

### 实际零事件与条件残差

沿用 [#1819](https://github.com/Samsen879/a303656/pull/1819) 和 [#1823](https://github.com/Samsen879/a303656/pull/1823) 的原生矩形 \(\mathcal S_X,\mathcal T_X\)。令 \(L=\log X\)，固定 \(A>0\)，取 \(I=(x,x+Y]\subset[X/2,X]\)，\(Y\ge X/L^A\)。固定只含 \(p\equiv3\bmod4,\ p\ge7\) 的模数 \(Q\)，允许素数幂。单元 \(C\) 指 \(n\equiv r\bmod216,\ n\equiv a\bmod Q\)，其中 \(r=71,179\)。下文 \(\mathbb E_C\) 均按**实际窗内的单元点数**归一化。定义
\[
U_i(n)=\frac{\sqrt L}{|\mathcal L_i|}
       \sum_{s\in\mathcal L_i}\kappa(n-s),
\qquad (\mathcal L_1,\mathcal L_2)=(\mathcal S_X,\mathcal T_X).
\]
只要 \(U_i(n)>0\)，就有一条实际非负整数表示 \(n=a_1^2+b_1^2+3^c+5^d\)。这是逐点蕴含，原全标签零事件包含于 \(\{U_1=U_2=0\}\)。

记
\[
P=\prod_{\substack{p\ge7\\p\equiv3(4)}}(1-p^{-2}),\qquad
b_Q=2\sqrt P\prod_{p\mid Q}(1-1/p)^{-1}.
\]
令 \(\sigma_i(C)\) 是第 \(i\) 族满足 \((a-s,Q)=1\) 的极限比例，按共享指数周期计数。则 \(\mathbb E_C U_i=m_i+o(1)\)，其中 \(m_i=b_Q\sigma_i(C)\)。

对 \(h\ne0\)，定义
\[
k_p(h)=\frac{1-(2-\mathbf1_{p\mid h})/p}{(1-1/p)^2}.
\]
令 \(\mathcal G_{ij}(C)\) 为下式的极限。求和保留整个原标签矩形，只删去对角和在 \(Q\) 上关闭的标签：
\[
\frac{b_Q^2}{|\mathcal L_i||\mathcal L_j|}
\sum_{\substack{s\in\mathcal L_i,\ t\in\mathcal L_j,\ s\ne t\\
                 (a-s,Q)=(a-t,Q)=1}}
\prod_{\substack{p\ge7,\ p\equiv3(4)\\p\nmid Q}}k_p(t-s).
\tag{1}
\]
设 \(B_{ij}^{\rm low}(n)\) 是 \(U_iU_j\) 中保留 \(\big|\omega_1(n-s)+\omega_1(n-t)-\log L\big|\le\eta\log L\) 的部分，固定 \(0<\eta<1/2\)。则一致于上述物理窗，
\[
\mathbb E_C[U_iU_j-B_{ij}^{\rm low}]=o(1),\qquad
\limsup_{X\to\infty}\big(\mathbb E_C B_{ij}^{\rm low}-\mathcal G_{ij}(C)\big)
\le(\pi/2-1)\mathcal G_{ij}(C).
\tag{2}
\]
因此以有限单元首矩 \(m_i m_j\) 中心化时，协方差上界由两项组成，分别为局部投影贡献 \(\mathcal G_{ij}-m_i m_j\) 和 (2) 的实际剩余预算。这里没有推出实际剩余的符号。

### 常数与余项的推导

**一阶常数。** 奇数 \(\kappa\) 的 Dirichlet 级数是 \(\prod_{p\equiv1(4)}(1-p^{-s})^{-1}\)。在 \(s=1\) 提取平方根奇点，得到奇数计数常数平方 \(\frac18\prod_{p\equiv3(4)}(1-p^{-2})\)。原标签使两余量在模 \(216\) 上为单位且为 \(1\bmod4\)。在开放的模 \(216Q\) 单元，主特征与 \(\chi_4\) 同号，条件归一化乘子是 \(2\cdot216Q/\phi(216Q)\)。乘入 \(p=3\) 因子 \(1-1/9\) 后，恰得 \(b_Q^2=4P\prod_{p\mid Q}(1-1/p)^{-2}\)。固定模展开取阶数大于 \(A+1\)，在两个实际平移端点相减，误差一致为 \(o(Y/\sqrt L)\)。[固定进程首矩的端点处理，#1754](https://github.com/Samsen879/a303656/pull/1754/files)

**逐差值真 \(\kappa\) 上筛。** 对两个开放标签，令 \(T_C=|I\cap C|\)。在惰性 \(p\nmid216Q\) 上排除 \(p\mid(n-s)(n-t)\)，坏根数是 \(\nu_p=2-\mathbf1_{p\mid h}\)。取 Selberg 支撑 \(D=\lfloor\sqrt{T_C}/(\log T_C)^5\rfloor\)。它的分母为
\[
G_h(D)=\sum_{\substack{d\le D\\d\ {\rm squarefree}}}
          \prod_{p\mid d}\frac{\nu_p}{p-\nu_p},
\]
只含所筛素数。展开平方权时，模 \([d,e]\) 的实际端点误差至多 \(2^{\omega(d)+\omega(e)}\)。用 \(|\lambda_d|\ll(\log D)^2\) 和 \(\sum_{d\le D}2^{\omega(d)}\ll D\log D\)，总误差为 \(O(D^2(\log D)^6)=o(T_C/L)\)。

写 \(F_h(v)\) 为 \(G_h\) 系数的 Dirichlet 级数。其在 \(v=0\) 的留数 \(A_h\) 满足
\[
A_h^{-1}
 =\prod_p\frac{1-\nu_p/p}{1-1/p}
 =\frac{\pi}{4}\,b_Q^2\!
   \prod_{\substack{p\ge7,\ p\equiv3(4)\\p\nmid Q}} k_p(h),
\tag{3}
\]
非筛素数取 \(\nu_p=0\)，乘积按相同素数截止理解。将分裂和惰性因子用 \(L(1,\chi_4)=\pi/4\) 配对即可核对，特别是 \(2,3\) 和 \(p\mid Q\) 都未重复付款。

这里需要随 \(h\) 一致的 \(G_h(D)\sim A_h\log D\)。相对于无碰撞级数，修正因子的对数从 \(v=0\) 到 \(v=u/\log D\) 的变化为
\[
O_u\!\left(\frac1{\log D}\sum_{p\mid h}\frac{\log p}{p}\right)
=O_u(\log L/L).
\]
最后一步在 \(L^2\) 截开，小素数用 Chebyshev 界，大素数用 \(\sum_{p\mid h}\log p\le L\)。故 \(F_h(u/\log D)/(A_h\log D)\to1/u\) 一致成立。一个直接的 Tauber 步是把归一化系数乘 \(d^{-1/\log D}\)，放到 \(x=d^{-1/\log D}\in[0,1]\)。其 \(k\) 阶矩趋于 \(1/(k+1)\)，于是弱收敛到均匀律。在 \([e^{-1},1]\) 上乘回 \(1/x\) 后，质量趋于 \(1\)，即所需截断和。由 \(\log D\sim L/2\) 和 (3)，每对实际真命中的上界系数恰为 \((\pi/2)b_Q^2\prod k_p(h)\)。

**全矩形与低 \(K\)。** 固定素数面板时，(1) 的截断核是两个有限条件首矩的内积，使用同一实际标签的共享指数周期。它的尾部可在全矩形上统一删去。因为 \(k_p=1+O(p^{-2}+\mathbf1_{p\mid h}/p)\)，[#1823](https://github.com/Samsen879/a303656/pull/1823) 的差值指数矩给出一致可积性，而其小阶计数给出 \(\mathbb E\sum_{p>M,p\mid h}1/p\ll M^{-1/3}+o(1)\)。先令 \(X\to\infty\)，再令 \(M\to\infty\)，即得 (1)。这个论证也给出 \(\mathcal G_{\lambda\lambda}\ge m_\lambda^2\)，其中下标 \(\lambda\) 表示两个族的固定非负线性组合。

最后，对异值标签用 \(\kappa(u)z^{\omega_1(u)}\) 的联合上界，取 \(z=1\pm\eta\)。带外指数为 \(-1-J(1\pm\eta)\)，其中 \(J(w)=1-w+w\log w>0\)。差值因子仍可用同一个指数矩平均。对角归一化后为 \(O(L/|\mathcal L_i|)=o(1)\)。故低 \(K\) 带保留整个真实二阶主尺度，得到 (2)。[判别式一致上界及其修正](https://arxiv.org/pdf/1102.1643#page=7)；[勘误](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0BD208D979495FE06B8192209E710EA/S0305004114000280a.pdf/nairtenenbaum_uniform_with_respect_to_the_discriminanterratum.pdf)

### 对已证零率的定量比较

令 \(W=\lambda_1U_1+\lambda_2U_2\)，\(\lambda_i\ge0\)，且 \(m_\lambda>0\)。上面的实际表示蕴含和 Cauchy–Schwarz 给出
\[
\limsup \Pr_C(\text{A303656 零事件})
\le 1-\frac{2}{\pi}\frac{m_\lambda^2}{\mathcal G_{\lambda\lambda}(C)}.
\]
这条证书所能输出的最小上界为 \(1-2/\pi\)，约 \(36.34\%\)。与已审计的 [#1560](https://github.com/Samsen879/a303656/pull/1560/files) 逐模 \(216\) 的 \(226.89\) ppm 相比，即使在最有利的 \(\mathcal G_{\lambda\lambda}=m_\lambda^2\) 情形，要靠同一个二阶不等式达到相同数值，也要从当前上筛二阶预算中至少扣掉 **\(0.5705\,m_\lambda^2\)**。这量化了需要的真实带符号节省。


## Reproduce

Run `python3 -I -B verify.py` for the true exact shared Gram and source-coordinate fixtures and rational threshold comparison. The constant is an upper-sieve certificate relative to a full local conditional Gram, not an actual residual estimate with known sign; no zero-rate record was improved. Dependencies: #1560, #1754, #1819, #1823.
