**得到一条单模证明的硬下限，以及一条绕开共同模数的真实均方公式。** 对当前 \(226.89\) ppm 逐切片目标，即使能精确计算遗漏 Fourier 能量，沿用现有的全局均方立方根预算，也必须取
\[
\boxed{\log q\ge 16\,777\,216.}
\]
因此，缩小乘法阶截断的上界还不足以把这套证明带到可用窗口。新均方公式可以用稀疏导子直接计算，绕开这个共同模数。仍缺的是低轮廓事件在真实窗口中的单边估计。

## 单模架构的必要尺度

写 \(\mathcal E(q)=L/\pi^2-\|H_q\|_2^2\)。这是全目标空间的 Haar 投影误差。对任一奇素数 \(p\ne3,5\)，记
\[
a=\operatorname{ord}_p(3),\qquad b=\operatorname{ord}_p(5),\qquad
h_t=\#\{(i,j)\bmod(a,b):3^i+5^j\equiv t\bmod p\}.
\]
保留实际指数标签的重数。导子恰为 \(p\) 的 Gaussian 轮廓能量是
\[
 e_p=\frac{p\sum_t h_t^2-(ab)^2}{p^2(ab)^2}
 \ \ge\ \frac{p-1}{p^2(ab)^2}
 \ \ge\ \frac1{p^2(p-1)^3}.
\]
第一式由 Gaussian 核的非主 Fourier 系数模长 \(1/p\) 及 Parseval 得到。为证下界，写 \(ab=kp+r,\ 1\le r<p\)。给定总和的 \(p\) 个整数，平方和在各数相差至多一时最小，故分子至少为 \(r(p-r)\ge p-1\)。\(p=7,17\) 的原生标签恰取最后一个下界。因此该点态估计的 \(p^{-5}\) 尺度确实出现在原生数据里。所有导子能量非负，所以
\[
 \mathcal E(q)\ge\sum_{\substack{p\nmid q\\p\ne2,3,5}}e_p .
\]
这同样限制任意以 \(q\) 为周期的平方损失预测器，因为 \(H_q\) 是 \(L^2\) 最优投影。对固定 \(q\)，真实整数均方的极限也等于这份遗漏能量，按 \(\pi^2\) 归一化。[#208 精确能量式](https://github.com/Samsen879/a303656/pull/208/files)

无需调用素数分布定理即可累加。对 \(D\ge2^{16}\)，中央二项式系数给出
\[
 \vartheta(D)\ge (D-2)\log2-\log(D+1)-\sqrt D\log D\ge D/2 .
\]
这里二项式系数的每个素数赋值至多其最高素幂级数，故对数至多 \(\psi(D)\)。从 \(\psi(D)\) 去掉高素幂至多损失 \(\sqrt D\log D\)。若 \(\mathcal E(q)\le\varepsilon\)，则未纳入的 \(p\le D,\ p\ne2,3,5\) 至多有 \(\varepsilon D^5\) 个。因此
\[
 \varepsilon D^4\log D\le\tfrac18
 \quad\Longrightarrow\quad
 \log q\ge D/4 .
\]
证明只用不同导子的正交性，不假设任何指数读值独立。

对现有证书，把最坏格的**全部**余量
\[
 g=\frac{3034132321}{10^{18}}
\]
都让给立方根损失。即使把分裂损失因子降到 \(1\)、暂不收取真实窗误差，沿用现有统一系数 \(B=217((11/10)216)^2\) 计算，仍须有 \(\mathcal E(q)\le g^3/(27B)\)。取 \(D=2^{26}\)，用 \(\log D<26\cdot7/10\) 即已通过上述有理门。故 \(q>10^{6\,710\,886}\)，远高于强制 1913 行本身给出的 7771 位模数。这个下限属于**全局均方、单模、统一立方根证书**。它不限制逐事件的真实误差，也不排除用不同证明获得更小的有效窗。[#1529 冻结逐格分数](https://github.com/Samsen879/a303656/commit/dde725a74d7c85258f0a086ea28888298dd135af) · [#380 立方根转移](https://github.com/Samsen879/a303656/tree/f8485e63239610e94efaef24d263f73537dad0f9)

## 可替换共同模数的稀疏均方公式

取任意关于取负对称的有限频率集 \(\mathcal F\)，每个约分分母至多 \(D\)，包含零频。设
\[
 F(n)=\sum_{\alpha\in\mathcal F}\widehat H(\alpha)e(\alpha n),
 \qquad \mathcal E_{\mathcal F}=L/\pi^2-\sum_{\alpha\in\mathcal F}|\widehat H(\alpha)|^2 .
\]
每个系数按其**整模分母**计算，使用两个真实最终指数周期。对 \(X\ge e^9\)，令 \(C=\log X\)，沿用已审核的原始二阶矩误差 \(\eta_{\rm raw}\)。则
\[
\begin{aligned}
 \frac1X\sum_{X<n\le2X}|V_X(n)/\pi-F(n)|^2
 \le{}&\mathcal E_{\mathcal F}+\eta_{\rm raw}(X)
 +\frac{552D}{C}+\frac{240D^2}{\sqrt X}+\frac{64D^3}{X}\\
 &+\frac{1+D^2(1+2\log D)}{X}
      \sum_{\alpha\in\mathcal F}|\widehat H(\alpha)|^2 .
\end{aligned}
\]
这个估计不取这些分母的最小公倍数。两项有限窗证明如下。

- **真实混合项。** 对分母 \(d\) 的单个 Fourier 系数，分别铺格计算每个实际标签的两个圆盘端点。被乘字符模长为一。在全部 \(d^2\) 个格点陪集上相加后，误差至多 \(60d/\sqrt X+16d^2/X\)。长度仍为 \((2X-s)_+-(X-s)_+\)，端点为零时保留原点。把带长度的指数分布换到最终周期，\(\ell^1\) 预算为 \(69d/C\)。乘 Gaussian Fourier 系数 \(2/d\) 后只付 \(138/C\)。再乘 \(|\widehat H(\alpha)|\le2/d\)，按每个分母至多 \(d\) 个频率求和，最后在均方展开中乘二。
- **真实频差项。** 每对不同频率的环距至少 \(1/D^2\)，实际窗指数和至多 \(1/(2\|\alpha-\beta\|)\)。对每个频率左右分别按距离排序，绝对行和至多 \(D^2(1+2\log D)\)。用 \(2|c_\alpha c_\beta|\le |c_\alpha|^2+|c_\beta|^2\) 结算。对角线另付 \(|\lfloor2X\rfloor-\lfloor X\rfloor-X|<1\)。这一步保留了真实窗的频差项。[#1534 的双端点格点界](https://github.com/Samsen879/a303656/pull/1534/files)

**剩余的低尾接口可以精确写出。** 在切片 \(r\)，若能构造稀疏三角多项式 \(P\ge\mathbf 1_{\{F\le\tau\}}\)，则它在真实窗口上的平均至多为其切片 Haar 平均，加上
\[
 \frac1{N_r}
 \sum_{\alpha:\,216\alpha\notin\mathbb Z}
 \frac{|\widehat P(\alpha)|}{2\|216\alpha\|}.
\]
对 \(216\alpha\in\mathbb Z\) 的项应保留切片常数 \(e(\alpha r)\)。证明直接在实际连续商窗 \(n=r+216j\) 上求几何和。这个接口允许绕开全模 TV。还需证明这样的事件上包络同时有足够小的 Haar 平均和频差预算。稀疏均方本身没有给出这项上包络，也没有降低目前的例外上界或证明密度零。

### 精确复验

在 \(128<n\le256\) 上用 \(F=H_7+H_{11}-1\) 检查两个真实非零导子。22 个原标签的未归一化 Gaussian 二阶和为 `522741`。该代理的真实窗平方均值与 Haar 均值之差为 `215009803/307359360000`，严格非零。以下代码同时复验硬下限与真实窗控制。

See `verify.py`.



Root independently checked both exact native energies, the real cross term and the hard arithmetic inequality. The lower bound for q is specific to the stated fixed coefficient, single global L² budget and cube-root estimate, not all representations or transfer proofs.
