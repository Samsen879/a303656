切片 \(4\bmod216\) 的同模 16 支撑族，实际布尔原始对和满足
\[
\boxed{\qquad
\frac{\mathcal H}{16}
\ \le\ \liminf_X B_X^+
\ \le\ \limsup_X B_X^+
\ \le\ \frac{\pi\mathcal H}{32}.
\qquad} \tag{1}
\]
\(\mathcal H\) 是下文定义的同一个**共享指数相位**常数。左端是全部固定惯性坐标所捕获的投影能量。右端来自在实际活跃进程内施行的 Selberg 上界筛。若要在补完这些局部投影后证明中心化抵消，需要把右端降到左端。目前这一步留下的乘法缺口为 \(\pi/2\)。

## 实际进程与相位常数

令 \(L=\log X\)、\(M_X=L^2/(\log3\log5)\)。\(B_X^+\) 是
\[
\frac{L}{M_X^2}\sum_{(s,t)}
 \mathbb E_{\substack{X<n\le2X\\ n\equiv4\bmod216}}
 \mathsf b(n-s)\mathsf b(n-t),
\]
其中和取有序标签对。两个标签均不超过 \(2X\)，四个指数均为奇数，两个 \(3\) 幂指数至少为 3，两个坐标分别不同、标签数值不同，且 \(s\equiv t\bmod16\)。

给定一对，令 \(t_+=\max(s,t)\)、\(h=|s-t|/4>0\)。实际活跃目标满足 \(n\equiv t_++4\bmod16\)，在切片内恰为一个模 432 进程。除以 4 后，两项是 \(\mathsf b(u),\mathsf b(u+h)\)，其中
\[
\frac{X-t_+}{4}<u\le\frac{2X-t_+}{4},
\]
且 \(u\) 在一个模 108 余类内。\(u,u+h\) 都是模 3 单位和模 4 的 \(1\) 类。活跃进程有 \(X/432+O(1)\) 个样本，切片共有 \(X/216+O(1)\) 个样本。

设 \(\mathcal I=\{p\ge7:p\equiv3\bmod4\}\)，并令
\[
\Gamma(h)=\prod_{p\in\mathcal I}\sum_{j=0}^{v_p(h)}p^{-j},
\qquad
\mathcal H=\sum_{\substack{e\ge1\\p\mid e\Rightarrow p\in\mathcal I}}
                  \frac{\rho(e)}e.
\]
\(\rho(e)\) 是两条独立标签 \(3\cdot9^u+5\cdot25^v\bmod e\) 数值相等的概率。每条标签的 \(u,v\) 各在其**整个模 \(e\) 周期**上取值，各素数行共用相应指数。

对固定的 \(e\)，\(\operatorname{ord}_e(9)\) 和 \(\operatorname{ord}_e(25)\) 都为奇数，所以记录模 16 支撑的 \(u+v\bmod2\) 与完整模 \(e\) 相位精确分离。四个奇指数和相同支撑合计占有序对的 \(1/32\)。端点与共有指数的删减为 \(O(L^3)\)，相同数值的删减为 \(O(L^2)\)，因而
\[
\frac1{M_X^2}\#\{(s,t):e\mid h\}\longrightarrow \frac{\rho(e)}{32}. \tag{2}
\]

### 权重尾的统一控制

下面的同一个估计同时支付奇异级数余项、筛中大素数共根项和截断损失。令 \(w(e)=3^{\omega(e)}/e\)，只对 \(\mathcal I\) 支撑的 \(e\) 求和。则
\[
\limsup_X\frac1{M_X^2}\sum_{(s,t)}
       \sum_{\substack{e\mid h\\e>D}} w(e)
\ll \sum_{e>D}\frac{w(e)}{\operatorname{ord}_e(9)}
\ \xrightarrow[D\to\infty]{}\ 0. \tag{3}
\]
固定三个指数，第四个指数给出至多 \(O(L/\operatorname{ord}_e(9)+1)\) 次命中。收敛性按阶数分组得到。阶数至多 \(T\) 的 \(e\) 只含 \(\prod_{j\le T}(9^j-1)\) 的素因子，其对数为 \(O(T^2)\)。在 \(T^2\) 两侧分别用 Mertens 乘积上界和此对数界，得到该组的 \(w(e)\) 总和 \(O((\log(2T))^3)\)。

为支付计数中的 \(+1\)，取 \(E=\exp((\log(2L))^2)\)。\(e\le E\) 时，这部分贡献为 \(O((\log E)^3/L)=o(1)\)。\(e>E\) 时，令 \(\eta=1/\log(2L)\)，对 \(0<h\le2X\) 一致地
\[
\sum_{\substack{e\mid h\\e>E}}w(e)
\le E^{-\eta}\prod_{p\mid h}
       \left(1+\frac3{p^{1-\eta}-1}\right)
\ll \frac{(\log(2L))^C}{2L}=o(1).
\]
因此 (3) 成立。特别地，\(\mathcal H\) 收敛，且由 (2) 得
\[
\lim_X\frac1{M_X^2}\sum_{(s,t)}\Gamma(h)=\mathcal H/32. \tag{4}
\]

## 条件筛上界

**恢复惯性平方部分。** 对正的两平方数 \(u\)，令 \(m(u)=\prod_{p\equiv3(4)}p^{v_p(u)/2}\)，以 \(\mathsf b_H\) 只保留 \(m(u)\le H\) 的布尔值。对 \(h\ne0\)，有统一的粗筛界
\[
\sum_{v\le Z}\mathsf b(v)\mathsf b(m^2v\pm h)
\ll \frac{Z}{\log(2Z)}\prod_{\substack{p\mid mh\\p\equiv3(4)}}(1+3/p).
\]
证明可只筛赋值恰为 1 的模 \(p^2\) 余类。在 \(p\nmid mh\) 时，两根不同，禁用 \(2(p-1)\) 类。基准分母 \(\asymp\log z\)，由局部系数 \(2/p+O(p^{-2})\) 和非负 Tauberian 引理得到。删除 \(p\mid mh\) 的行，分母损失至多每行 \(1+3/p\)。这个比较使用非负系数，故对移动 \(m,h\) 一致。[Nowak，素数幂 Selberg 筛与非负 Tauberian 引理](https://arxiv.org/pdf/math/0410010)

若一个余量的 \(H<m\le X^{1/8}\)，写成 \(m^2v\) 并应用此界，在 \(Z\ll X/m^2\) 上求和。若 \(m>X^{1/8}\)，直接数 \(m^2\) 的倍数。结合 (3)，两边合计的截断损失在 \(B_X^+\) 归一化下至多
\[
O\!\left(
 \sum_{m>H}\frac{\prod_{p\mid m}(1+3/p)}{m^2}
 +LX^{-1/8}\right).
\]
因此最后可以恢复真实布尔指示。

**固定低素数，普通筛处理其余行。** 固定 \(W\ge\max(H,7)\) 和精度 \(2k\)。在每个 \(p\le W\) 的惯性行，取模 \(p^{2k}\) 下两余量均通过偶赋值检验的全部纤维。记其比例为 \(D_{p,k}(h)\)。\(k\to\infty\) 时一致于 \(h\)，
\[
D_{p,k}(h)\longrightarrow
D_p(h)=\frac{p-1}{p+1}\sum_{j=0}^{v_p(h)}p^{-j},
\qquad |D_{p,k}(h)-D_p(h)|\le2p^{-2k}.
\]
若 \(p\nmid h\)，两个奇赋值坏集分离，各占 \(1/(p+1)\)。若 \(p\mid h\)，先计两个余量均为单位的部分。其余可行部分必须同时被 \(p^2\) 整除，除以 \(p^2\) 后递推。模 3 已由实际进程固定，不再筛。

因为 \(W\ge H\)，原始截断对的两个余量都不会被 \(p>W\) 的惯性素数整除。在每条固定低素数纤维上，对 \(p>W,\ p\nmid h\) 筛两个模 \(p\) 根，对 \(p\mid h\) 删行。基准普通筛分母满足
\[
V_*(z)\sim A_W\log z,\quad
A_W=\frac2\pi
 \prod_{\substack{p\le W\\p\equiv3(4)}}\frac{p-1}{p+1}
 \prod_{\substack{p>W\\p\equiv3(4)}}
       \frac{p(p-1)}{(p-2)(p+1)} .
\]
确实，Euler 因子为 \(1+[2/(p-2)]p^{-w}\)，与 \(\zeta(1+w)/L(1+w,\chi_4)\) 比较即得上述留数，随后用非负 Tauberian 引理。删行的损失至多
\[
B_W(h)=\prod_{\substack{p>W,\ p\equiv3(4)\\p\mid h}}(1-2/p)^{-1}.
\]
每条纤维按实际端点计数。即使左端缩放后为负，保留整个原区间来筛仍是合法上界。对长度 \(N\) 的子进程取 \(z=\sqrt N/\log N\)，筛系数为 \((2+o(1))/(A_W L)\)。合并子纤维并除以切片大小，活跃进程比例 \(1/2+O(X^{-1})\) 给出逐对上界
\[
\frac{1+o_{W,k}(1)}{A_W L}
 B_W(h)\!\prod_{\substack{p\le W\\p\in\mathcal I}}D_{p,k}(h).
\]

先令 \(X\to\infty\)，再令 \(k\to\infty\)。\(A_W\) 中的模 3 因子是 \(1/2\)，其他低素数因子与 \(D_p(h)\) 的常数部分相消。因此剩余系数至多为 \(\pi\Gamma_{\le W}(h)B_W(h)\)。展开 \(B_W-1\) 后，每项都含一个 \(>W\) 的素因子，而且 \(2/(p-2)\le3/p\)；乘上 \(\Gamma_{\le W}\) 后仍受 (3) 的尾控制。于是令 \(W\to\infty\)，再恢复 \(H\to\infty\)，由 (4) 得
\[
\limsup B_X^+\le\pi\mathcal H/32.
\]

## 完整局部投影目标

将标签按 \(s\bmod16\) 分为两族，\(Y_j\) 为各族归一化后的布尔和，归一化因子是 \(\sqrt L/M_X\)。同轴对和同值对的删减为 \(o(1)\)。同轴证明用上述粗筛，只需对差指数 \(k\ge1\) 数 \(\operatorname{ord}_e(a)\mid k\)；每个轴的加权差对为 \(O(L^2)\)，再乘 \(O(L)\) 个共享指数选择。于是 \(B_X^+=\sum_j\|Y_j\|^2+o(1)\)。

对固定
\[
R_{W,k}=432\prod_{\substack{p\le W\\p\in\mathcal I}}p^{2k},
\]
真实一阶计数给出各族的投影。每族占 \(M_X/8+O(L)\) 条标签，且其活跃纤维占切片的 \(1/2+O(X^{-1})\)。活跃纤维的二进与模 3 首项因子分别是 \(2,4/3\)，故投影振幅为 \(K/3\) 乘上共享相位的奇素数因子。[Balog–Wooley，式 (1.2) 与引理 2.1](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

当 \(k\to\infty\)，每个奇素数的首项自相关趋于
\((1+1/p)^2D_p(h)=(1-p^{-2})\sum_{j\le v_p(h)}p^{-j}\)。因此
\[
\lim_{W\to\infty}\lim_{k\to\infty}\lim_{X\to\infty}
 \sum_j\|P_{R_{W,k}}Y_j\|^2
=\frac{K^2}{9}\prod_{p\in\mathcal I}(1-p^{-2})\,\mathcal H
=\frac{\mathcal H}{16}.
\]
最后一步用了 \(K^2=\tfrac12\prod_{p\equiv3(4)}(1-p^{-2})^{-1}\)，并保留了已固定的模 3 因子。这既证明 (1) 左端，也明确了同支撑族的完整局部投影目标。

对这里使用的 Selberg 不等式，单纯优化筛参数无法消去 \(\pi/2\)。若 \(V(z)\sim A\log z\)，则 \((N+z^2)/V(z)\) 的最佳首项为 \(2N/(A\log N)\)。\(z>N^{1/2+\epsilon}\) 时误差项主导，较小 \(z\) 的分母至多为 \((1/2+\epsilon+o(1))A\log N\)，而 \(z=\sqrt N/\log N\) 取到这个系数。这个限制针对所用上界不等式。要关闭剩下的 \((\pi/2-1)\mathcal H/16\) 缺口，仍需进一步的实际计数估计。

## 独立复验

\(\mathcal H\) 的级数可逐项复算。一个粗但显式的尾界是，对 \(D\ge8\)、\(T=\log(D+1)/\log9\)，
\[
0\le \mathcal H-\sum_{e\le D}\rho(e)/e
\le \mathrm e^6(12+4\log T)/T,
\]
其中和只取 \(\mathcal I\) 支撑。因为 \(\rho(e)\le1/\operatorname{ord}_e9\)，且 \(e>D\) 强制阶数大于 \(T\)。阶数至多 \(U\) 的 \(e\) 的倒数和至多 \(\mathrm e^6(3+2\log U)\)：在 \(4U^2\) 以下用
\(\prod_{p\le z}(1-1/p)^{-1}\le\mathrm e^4(1+\log z)\)，以上用乘积对数界。前一个不等式可由 \(\sum_{p\le z}\log p/p\le2\log z\) 比较到 \(\zeta(1+1/\log z)\) 得到，素数和上界直接来自 \(\lfloor z\rfloor!\)。对阶数二进求和即得尾界。

运行 `python pair_sieve_gap.py` 检查真实进程和共享相位的可复算项。严格的筛上界仍与完整局部投影相差因子 π/2。
