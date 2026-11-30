# Removing three families of major-arc packets from the native signed Boolean covariance

Scope: the exact directional short-line correlation used with [#553](https://github.com/Samsen879/a303656/blob/d0fe6d7d58254808cf6b1e792a6a8f70dfb93614/analysis/native-boolean-pair-sieve-pi-gap/README.md). In all families retain the union of all shifts by b/16, and use padding divisible by 16 and every frequency-center denominator. There are two label supports; apply the estimates to each separately. Fixed numbers of blocks and masks only. No sign claim for the spectral complement.

## Mixed 3 and 5 powers

得到了一个对**实际定向布尔协方差**的频谱删项。令 \(L=\log X\)，取任意固定 \(0<\varepsilon<1,\ 0<\delta<1\)。在 #553 的原切片上，对上端不超过 \(Y\) 的高轴标签块，其中 \(X^\delta\le Y\le2X\)，可以同时删去以下频率在该轴上对协方差的贡献：
\[
\boxed{\quad
\left|\xi-\frac a{3^k5^j}\right|_{\mathbb R/\mathbb Z}\le Y^{-1},
\quad (a,15)=1,\quad k,j\ge2,\quad 3^k5^j\le L^{4-\varepsilon}.
\quad}
\]
每个固定定向块对和相容掩码对的误差为
\[
O_{\delta,\varepsilon}\!\left(
L^{-\varepsilon/2}(\log L)^2+\frac{\log L}{L}\right).
\]
另一轴仍用完整的真实布尔硬权。这里先在填充空间分频，再回到实际窗口做条件中心化，所以估计也支付了窗口截断后的交叉频率项。 [#553 的实际切片和粗两点界](https://github.com/Samsen879/a303656/pull/553/files)

### 标签乘数

对任一数值区间块 \(\mathcal T\subseteq[1,Y]\)，按原指数标签重数求和。对上述任一频率，
\[
\left|\sum_{t\in\mathcal T}e(\xi t)\right|
\ll \sqrt{3^k5^j}\,(\log L)^2+L\log L. \tag{1}
\]
标签阈值 \(3^c+5^d\le U\) 可用盒子 \(\max(3^c,5^d)\le U\) 求和，再付 \(O(L)\) 个边界标签。因为差集至少有一个幂落在 \((U/2,U]\)，每轴至多一个这样的幂。区间块由两个阈值相减。再剥去 \(c<k\) 或 \(d<j\) 的标签，花 \(O(L(k+j))\)。

对剩余矩形，CRT 使 \(3^c\) 的相位只读模 \(5^j\)，\(5^d\) 的相位只读模 \(3^k\)。原奇指数步长分别给底数 \(9\) 和 \(25\)。模 \(5^j\) 时 \(9\) 生成指数为二的子群，模 \(3^k\) 时 \(25\) 也是如此。两个子群都含最高位单位核，因此本原加法字符在每个完整周期上和为零。对余下的不完整周期做指数频率完备化：子群字符延拓到单位群，扭曲周期和是两个高斯和的平均，绝对值至多模数的平方根。区间的完备化代价为一个对数。所以两个不完整和的积至多 \(\sqrt{3^k5^j}(\log L)^2\)。

写 \(\xi=a/(3^k5^j)+\beta\)。由于幂序列单调且不超过 \(Y\)，每轴扰动 \(e(\beta\,3^c)\) 或 \(e(\beta\,5^d)\) 的总变差为 \(O(|\beta|Y)=O(1)\)。分部求和给出同一个界，因而 (1) 同时覆盖整包频率。

### 真实布尔权在这些频率包上的范数

取 \(P=3^K5^J\)，使所有选定导子整除 \(P\)。可以取 \(P\le L^8\)。取 \(P\mid N\)、\(N\asymp X\)、\(N\ge4X\) 的循环填充，令 \(T=N/P\)。把某一轴、某一掩码的原残差函数记作 \(B(z)\)：它包含实际活跃进程、正余量、真实 \(b(z/4)\)、原素数带对数权和掩码，在 \(1\le z\le2X\) 之外延零。于是原标签和是循环卷积在实际窗口上的限制，没有负余量绕回。

令 \(\mathfrak M\) 是框内频率在 \(N\) 点网格上的并集。它包含在 \(aT+j\) 型的格点中，其中 \(a\bmod P\)、\(|j|\le N/Y\)。用概率归一化的 Fourier 变换，CRT 地址上的 Parseval 恒等式为
\[
\sum_{a\bmod P}|\widehat B(aT+j)|^2
=\frac1P\sum_{r\bmod P}
\left|\frac1T\sum_{m\bmod T} B(r+Pm)e(-jm/T)\right|^2 .
\]
在 \(m\) 轴上用长度 \(H\asymp T/(1+N/Y)\) 的区间平均，常数取足够小。它在所有所需 \(j\) 上的乘数绝对值都有正下界。故右侧对所需 \(j\) 的总和，受这些实际短区间平均的平方均值控制。

这些短区间平均一致为 \(O_\delta(L^{-1/2})\)。具体地，沿 \(r+Pm\) 先取 \(4\mid z\) 的子进程，余量 \(z/4\) 的步长就是 \(P\)。对每个 \(\ell\ge7,\ \ell\equiv3\bmod4\)，筛去 \(v_\ell(z/4)=1\) 的类。因为 \((P,\ell)=1\)，任意区间起点和剩余类都给相同的 \(\ell^2\) 禁用比例 \((\ell-1)/\ell^2\)。Nowak 的素数幂 Selberg 不等式以 \(H^{1/3}\) 作截断，分母为 \(\gg\sqrt{\log H}\)：其平方自由局部系数为 \(1/\ell+O(\ell^{-2})\)，对应的实际除子截断是 \(d^2<H^{1/3}\)。由 \(H\gg X^\delta/L^8\) 得到所需上界。循环段遇到端点时拆成两个实际区间即可。于是
\[
\|\Pi_{\mathfrak M}B\|_{2,N}\ll_\delta L^{-1/2}. \tag{2}
\]
这一步只使用必要的惯性赋值门来**上界**谱能量，卷积里的权重仍是真实布尔函数。 [Nowak，Lemma 1–2](https://arxiv.org/pdf/math/0410010)

### 回到原定向协方差

记 \(S_H,S_L\) 为乘上 \(\sqrt L/M_X\) 的两轴卷积和，\(R_Q\) 为先限制到真实目标窗口、再按实际模 \(Q\) 纤维中心化的算子。由 (1)、(2) 和 \(M_X\asymp L^2\)，
\[
\|\Pi_{\mathfrak M}S_H\|_{2,N}
\ll_{\delta,\varepsilon}
L^{-\varepsilon/2}(\log L)^2+L^{-1}\log L.
\]
限制到切片只花有界因子，实际条件中心化是收缩。另一轴由 #553 粗两点界和共享阶数平均有 \(\|R_Q S_L\|_{2,\Omega}=O(1)\)。所以 Cauchy–Schwarz 直接控制
\[
\big|\langle R_Q(\Pi_{\mathfrak M}S_H), R_Q S_L\rangle_\Omega\big|
\]
到所报误差，无需把窗口上的两部分视作正交。对固定数量的块和掩码可直接求和。上一轮从掩码相容恢复 \(g=1\) 的尾预算仍须另付。

当 \(Y=X^\delta\) 且 \(0<\delta<1\) 时，一个接近最大尺度的混合导子已经给出 \(\asymp X^{1-\delta}\varphi(3^k5^j)\) 个不同网格频率，因而这不是只删去几个固定字符。全高度块可取 \(Y=2X\)，仍覆盖所报的全部精确导子。**频点数没有决定其余谱的布尔加权质量**。此次只控制了上述混合导子频率包，未证明补集的有符号抵消、短线净补偿或 \(\pi/2\) 上界改进。

## Pure powers, a split-prime extension, and exact mod-16 support

纯 \(3\) 幂和纯 \(5\) 幂的频率包可以从原定向布尔协方差中删去，并且**分频后两条模 \(16\) 支撑仍精确分开**。同一方法还覆盖含 \(13\) 幂的导子。以下界控制的是真实硬权卷积的谱能量及其协方差贡献。

### 定量范围

令 \(L=\log X\)，固定 \(0<\varepsilon,\delta<1\)。在 #553 的原切片上，取上端不超过 \(Y\) 的高轴标签块，\(X^\delta\le Y\le2X\)。记 \(\mathfrak M\) 为循环填充网格上满足
\[
\left|\xi-\frac aq-\frac b{16}\right|_{\mathbb R/\mathbb Z}\le Y^{-1},
\qquad (a,q)=1,\quad b\bmod16
\]
的频率并集。以下两类可以同时纳入：

| 导子 | 范围 | 从一个固定定向块对、相容掩码对中删去的协方差 |
|---|---|---|
| \(q=3^k\) 或 \(5^j\)，指数至少 \(2\) | \(q\le L^{2-\varepsilon}\) | \(O_{\delta,\varepsilon}(L^{-\varepsilon/2}\log L+L^{-1}\log L)\) |
| \(q=3^k5^j13^m\)，\(k,j\) 为 \(0\) 或至少 \(2\)，\(m\ge2\) | \(3^k5^j13^{2m}\le L^{4-\varepsilon}\) | \(O_{\delta,\varepsilon}(L^{-\varepsilon/2}(\log L)^2+L^{-1}\log L)\) |

第一行也可取 \(q\le L^2/(\log L)^{2+\eta}\)，对每个固定 \(\eta>0\) 得 \(O_\delta((\log L)^{-\eta/2}+L^{-1}\log L)\)。另一轴保留完整布尔硬权，目标窗口两端及实际条件投影照旧。 [#553 的目标切片与两点粗上界](https://github.com/Samsen879/a303656/pull/553/files)

### 模 \(16\) 支撑与标签乘数

把 \(c,d\) 分别按 \(1,3\bmod4\) 拆开。同类给 \(3^c+5^d\equiv8\bmod16\)，异类给 \(0\bmod16\)。固定一种标签支撑 \(t\equiv r\bmod16\) 后，中心频移 \(b/16\) 只乘常数 \(e(br/16)\)。更关键的是，\(\mathfrak M\) 对加 \(1/16\) 封闭，所以分频算子与乘 \(1_{n\equiv r+4\bmod16}\) 交换。原因是后者的 Fourier 展开只含这些频移。原残差函数支撑在 \(n-t\equiv4\bmod16\)，因此分频后仍在原来的那一半目标上。实际条件模数 \(Q\) 是 \(16\) 的倍数，限制到真实窗口并按实际纤维中心化也保留这项支撑。

对纯 \(3^k\)，先剥去 \(c<k\) 的 \(O(kL)\) 个标签。剩余 \(3^c\) 在中心字符上为常相位，\(5^d\) 的步长底数是 \(625\)。因为 \(v_3(625-1)=1\)，其模 \(3^k\) 阶恰为 \(3^{k-1}\)。纯 \(5^j\) 对称地剥去 \(d<j\)，步长底数 \(81\) 的模 \(5^j\) 阶恰为 \(5^{j-1}\)。两者的子群都含最高位单位核，完整周期的本原加法和为零。对子群字符作完备化，延拓到整个单位群，扭曲和受平方根高斯界控制。不完整区间再花一个对数。故纯导子的整块标签乘数至多
\[
O\!\left(L\sqrt q\,\log L+L\log L\right).
\]

\(13\) 幂扩展中，模 \(13^m\) 的两个步长底数 \(81,625\) 的阶分别为 \(3\cdot13^{m-1},13^{m-1}\)。这是因为 \(\operatorname{ord}_{13}(81)=3,\ \operatorname{ord}_{13}(625)=1\)，且 \(v_{13}(81^3-1)=v_{13}(625-1)=1\)。所以在 \(c\) 轴上，模 \(5^j\) 和 \(13^m\) 的两个阶互素；在 \(d\) 轴上，模 \(3^k\) 和 \(13^m\) 的两个阶也互素。各自的指数周期恰好遍历相应子群的直积，扭曲高斯和逐因子相乘。这给出标签乘数
\[
O\!\left(13^m\sqrt{3^k5^j}\,(\log L)^2+L\log L\right).
\]
以上两式都保留实际标签数值块。阈值 \(3^c+5^d\le U\) 和盒子 \(\max(3^c,5^d)\le U\) 只差 \(O(L)\) 个标签。包内扰动 \(|\beta|\le1/Y\) 在每条单调幂序列上的相位总变差为 \(O(1)\)，可分部求和。

### 真布尔谱能量与窗口误差

取 \(P=16\cdot3^K5^J13^M\) 吸收所有中心分母，\(P\ll L^{10}\)。取 \(P\mid N\)、\(N\ge4X\)、\(N\asymp X\) 的循环填充。对一轴一掩码的原硬权残差函数 \(B\)，设 \(T=N/P\)。频率包包含在 \(aT+j\) 中，\(|j|\le N/Y\)。逐 \(j\) 对 \(a\bmod P\) 使用 Parseval，再用长度 \(\asymp Y/P\) 的物理区间平均控制这一段 \(j\)，得到
\[
\|\Pi_{\mathfrak M} B\|_{2,N}\ll_\delta L^{-1/2}.
\]
所需的区间平均对每条实际进程一致成立。换到余量变量后，进程步长的素因子只有 \(2,3,5,13\)。对其余惯性素数排除恰一阶赋值，禁类密度为 \((\ell-1)/\ell^2\)，完全不随起点改变。素数幂 Selberg 分母为 \(\gg\sqrt{\log(Y/P)}\)，而 \(Y/P\gg X^\delta/L^{10}\)。跨循环端点时拆成两个实际区间。此处筛门只用于上界，\(B\) 本身始终用真两平方指示。 [Nowak，Lemma 1–2](https://arxiv.org/pdf/math/0410010)

将标签乘数乘以上式和原归一化 \(\sqrt L/M_X\)，就得到表中各轴 \(L^2\) 范数界，其平方同时给出该包的实际硬权谱能量界。最后限制到真实目标，按实际模 \(Q\) 纤维中心化，再与完整低轴做 Cauchy–Schwarz。低轴的 \(L^2\) 范数由 #553 的粗两点界有界。这一步支付了窗口产生的交叉频率项，无需声称不同包在真实窗口中正交。

小核对中，两个奇指数类的 \(5^d\bmod9\) 完整轨道均为 \(\{2,5,8\}\)。\(3^c\bmod25\) 的两类轨道分别为 \(\{3,8,13,18,23\}\) 和 \(\{2,7,12,17,22\}\)。它们在本原字符下都精确求和为零；降到模 \(3\) 或模 \(5\) 后，每个固定指数类的轨道变成单点，完整周期消失结论随即失效。另复验了混合轴的阶 \(\operatorname{ord}_{25\cdot169}(81)=195\) 和 \(\operatorname{ord}_{9\cdot169}(625)=39\)。

该删项适用于固定数量的块和掩码求和。商互素恢复仍沿用先前的尾预算。频谱补集的有符号和、短线净补偿和 \(\pi/2\) 上界均未改变。

The mod-16 support argument in the second part applies equally to the mixed 3/5 case of the first part: split the odd exponents into their four residue rectangles mod 4, and use the shift-closed packets. Powers 81 and 625 generate the required highest-digit kernels also in the mixed case. The characters extend from each subgroup to the full finite unit group, then the primitive additive Gauss bound applies; these are exact complete-sum cancellations, not random phase assumptions.

Run `python -I -S check.py` for exact small-orbit and support controls. The analytic bound is supplied by the proof; the controls do not estimate the sign of any uncomputed packet complement.
