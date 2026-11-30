# True false positives of native inert-parity truncation

在原短线窗口里，**筛到任意 \(Y=X^{o(1)}\) 的完整惯性奇偶门，仍会留下远多于真布尔计数的假阳性**。即使保留两条原素数带、实际端点、空掩码和完整 \(g=1\)，假阳性的归一化质量仍渐近为一个明确的正数乘 \(\log X/\log Y\)。

### 有限门和真布尔的差

沿用 #553 切片 \(X<n\le2X,\ n\equiv4\bmod216\)，高标签块 \(X^{1/2}<t\le X^{3/4}\) 和低标签块 \(s\le X^{1/4}\)。令 \(E_X\) 为两条真实布尔指示的混合积，保留原对数权及 \(g=1\)，归一化为 \(\log X/(|\Omega_{X,4}|M_X^2)\)。令 \(E_X(Y)\) 只把两条布尔指示改成
\[
b_{\le Y}(u)=\mathbf1_{\{v_\ell(u)\text{ 为偶数，对每个 }\ell\le Y,\ \ell\equiv3\bmod4\}} .
\]
这里读到每个所选素数的**完整赋值**。对每个 \(Y(X)\to\infty\) 且 \(\log Y=o(\log X)\)，有
\[
\boxed{\displaystyle
E_X(Y)-E_X\sim
\frac{\log X}{\log Y}\,
\frac{m_Hm_L\pi e^{-\gamma}}{48}\,
\frac{|\mathcal B|}{4}\,\mathcal C .}
\]
其中 \(m_H=5/16,\ m_L=1/16,\ |\mathcal B|=1/300\)，并且
\[
\mathcal C=\mathbb E_{\rm sh}\!\left[
\delta_5(h)\delta_7(h)
\prod_{\substack{\ell\ge13,\ \ell\equiv1(4)\\\ell\mid h}}(1-1/\ell)
\prod_{\substack{\ell\ge11,\ \ell\equiv3(4)\\\ell\mid h}}(1+1/\ell)
\right]>0,\qquad
\delta_\ell(h)=1-\frac2\ell+\frac{\mathbf1_{\ell\mid h}}\ell .
\]
这里 \(h=(t-s)/4\)，期望用同支撑的共享指数相位。因子 \(m_Hm_L/32\) 来自两个高度块、奇指数和同支撑，活跃目标纤维的一半比例另计。此式对一个定向块积计一次。 [#553 的原窗口、相位和粗两点界](https://github.com/Samsen879/a303656/pull/553/files)

### 实际窗口中的夹逼

先固定 \(W\ge11\) 和低位精度。在 \(W\) 以下保留相容的赋值门与共同因子门，零类在下界中剔除、在上界中暂留，最后提高精度。对 \(W<\ell\le Y\) 的惯性素数，分别使用：

- 下界门要求两余量都与 \(\ell\) 互素。
- 上界门只排除任一余量恰有一阶赋值。

下界门的局部比例为 \(1-(2-\mathbf1_{\ell\mid h})/\ell\)。上界门与它只差 \(O(\ell^{-2})\)，因为放回的任何余量必有 \(\ell^2\) 因子。因此两种局部乘积的比为 \(1+O(\sum_{\ell>W}\ell^{-2})\)，一致于原标签差。

固定两条带内分裂素数 \(p,q\) 后，筛在实际商进程上进行。两种门的禁用比例都至多 \(2/\ell\)，惯性 Mertens 乘积给出线性筛的维数条件。用基本引理的上下权，支持取 \(D=X^{101/2000}\)。由于 \(\log D/\log Y\to\infty\)，两种主项都是其局部乘积乘 \(1+o(1)\)。恰一阶赋值门读模 \(\ell^2\)，所以展开后最大物理模数为 \(D^2\) 乘固定低模，分支绝对总量为 \(D^{2+o(1)}\)。这些分支在低轴商上独立于移动的 \(p\)。上一轮的有符号端点界因此可直接汇总。它允许这里使用 \(D^2=X^{0.101}\) 的物理支持，即使最短商进程只有 \(X^{0.1+o(1)}\) 点。 [Iwaniec，Rosser’s sieve](https://doi.org/10.4064/aa-36-2-171-202)

恢复完整互素门时，先用原窗口倍数预算去掉 \(p\mid h\) 或 \(q\mid h\) 的原余量共根例外。对下界门中尚未排除的共同素因子 \(W<\ell\le X^{1/100}\)，加上共同整除进程再筛。该进程仍有固定幂长度，普通互素门的筛给出归一化损失
\[
\ll \frac{\log X}{\log Y}\,
\mathbb E_{\rm labels}\!\left[
D(h)\sum_{\substack{\ell>W\\\ell\mid h}}\ell^{-1}\right]+o(1),
\qquad
D(h)=\prod_{\substack{\ell\mid h\\\ell\equiv3(4)}}(1+3/\ell).
\]
括号为 \(O(W^{-1/4})+o(1)\)。由共享阶数论证，\(D(h)^2\) 的平均有界，而 \(\ell\mid h\) 的频率至多 \(O(1/\operatorname{ord}_\ell9+1/\log X)\)。对 \(\ell\asymp V\) 按阶数分组至 \(\sqrt V\) 后用 Cauchy–Schwarz，即得该尾界。对 \(\ell>X^{1/100}\) 直接数真实窗口倍数，归一化为 \(o(1)\)。因此下界也恢复了完整 \(g=1\)。

最后核对常数。在活跃进程上，惯性素数 \(\ell\ge11\) 的完整小素数相容比例是
\((\ell-1)/(\ell+1)\cdot(1+\mathbf1_{\ell\mid h}/\ell)\)。高素数互素门的基准乘积用
\[
\prod_{\ell\le Y,\ \ell\equiv3(4)}(1-1/\ell)^2
\sim\frac{\pi e^{-\gamma}}{4K^2\log Y}.
\]
与固定小素数比例相消后，活跃进程的常数为 \(4\pi e^{-\gamma}/3\)，再乘活跃比例 \(1/2\)。两条分裂素数带的原对数权给 \(|\mathcal B|/4\)。先令 \(X\to\infty\)，再提高固定精度和 \(W\)，得到所报系数。\(\mathcal C>0\) 来自共享阶数尾的可积性及两个空掩码因子的严格正下界。

真布尔积 \(E_X=O(1)\)，直接由 #553 的真两点粗筛及共享差值平均得到。由于 \(b_{\le Y}\ge b\)，上式测量的就是实际假阳性质量。**端点抵消可以准确计数这一批候选，却无法使亚多项式奇偶截断成为真布尔的主阶近似。** 此结论没有给出多项式截断的充分范围、实际中心化余项的符号或新的全局常数。

## Polynomial threshold and conditioned audit

亚多项式假阳性定理的两处关键预算通过核对。还能把障碍推进到一个固定多项式截断：**即使检查所有 \(\ell\le X^{7/200}\) 的完整惯性赋值，原短线窗口内的假阳性质量仍有严格正的归一化下限。** 这保留原硬权、实际两端、空掩码和完整 \(g=1\)。

### 审计结果

**先条件化一个额外共同素因子。** 排除 \(p\mid h\) 或 \(q\mid h\) 的原余量共根例外后，商互素等价于原余量互素。对 \(W<\ell\le X^{1/100}\) 且 \(\ell\mid h\)，在下界门上强制 \(\ell\mid u,v\)。若 \(\ell\le Y\) 是惯性素数，该分支为空。其余情况下，\(\ell\) 与固定低模及 \(pq\) 互素，条件化只使实际进程缩短 \(1/\ell\)，其余筛行的禁根数不变。最短进程仍有 \(\gg_W X^{9/100}\) 个点。

普通互素门可在这条进程上直接用 Selberg 上筛。亚多项式 \(Y\) 和下文的 \(Y=X^{7/200}\) 都允许取筛尺度 \(Y\)，因为 \(Y^2\le X^{7/100}\)。小惯性行被拿出主筛所付的因子，与已保留的相容密度逐项相消到 \(1+O(\ell^{-2})\)。因此在取完固定低位极限后，损失的常数可独立于 \(W\)，上界为
\[
\ll\frac{\log X}{\log Y}\,
 \mathbb E_{\rm labels}\!\left[
 D(h)\sum_{\substack{\ell>W\\\ell\mid h}}\ell^{-1}\right]+o(1).
\]
共享阶数加 Cauchy–Schwarz 给括号 \(O(W^{-1/4})+o(1)\)。更大的共同素因子直接用实际窗口的倍数计数。 [#553 的坏行与共享阶数预算](https://github.com/Samsen879/a303656/pull/553/files)

**绝对分支预算。** 恰一阶赋值门在模 \(\ell^2\) 上至多有 \(2\ell\) 个禁类。对平方自由筛指标 \(e\le D\)，CRT 因而至多产生 \(e\,2^{\omega(e)}\) 条分支。筛权绝对值至多 \(1\)，所以总量至多
\[
\sum_{e\le D}e\,2^{\omega(e)}\le D^2(1+\log D).
\]
原证明的 \(D=X^{101/2000}\) 给 \(X^{0.101+o(1)}\) 条分支和至多 \(X^{0.101}\) 的物理模数，均在上一轮已证端点界内。分支直接读 \(qk\) 与 \(qk-h\)，与移动 \(p\) 无关。这核对了基本引理的几何余项，真布尔计数仍由 #553 的两点上界给 \(O(1)\)。

### 一个多项式截断的严格反控

令 \(\mathcal C\) 为上一轮保留完整小素数相容门所得的正共享相位常数，置 \(C_{\rm sh}=m_Hm_L\mathcal C/12\)。对同一归一化下的定向块积，记真布尔计数为 \(E_X\)，有限奇偶计数为 \(E_X(Y)\)。取
\[
Y=X^{7/200},\qquad D=X^{203/2000},\qquad s=\frac{\log D}{\log Y}=\frac{29}{10}.
\]
在下界中，对 \(W<\ell\le Y\) 只接受两余量均为单位。此处筛分支读模 \(e\)，绝对总量降为 \(D(1+\log D)=X^{0.1015+o(1)}\)。上一轮的有符号端点界仍能支付它，包括最短的 \(X^{0.1+o(1)}\) 商进程。

Rosser 下筛给出 \(f(s)=2e^\gamma\log(s-1)/s\)。惯性 Mertens 常数、低位相容门以及恢复 \(g=1\) 的费用沿用上述核对，得到
\[
\liminf E_X(Y)\ \ge\
\frac{\pi C_{\rm sh}|\mathcal B|}{8}
\frac{\log(19/10)}{203/2000}.
\]
真布尔一侧用固定 \(p,q\) 的商进程上筛，同时在 \(W\) 以下保留相容互素门。提高精度并令 \(W\to\infty\)，其局部常数也是同一个 \(C_{\rm sh}\)，故
\[
\limsup E_X\ \le\
\frac{\pi C_{\rm sh}|\mathcal B|}{8}\,
\underbrace{\frac1{|\mathcal B|}\iint_{\mathcal B}
       \frac{d\alpha\,d\beta}{1-\alpha-\beta}}_{\mu}.
\]
两式之差严格为正。精确算术给出
\[
\frac{\log(19/10)}{203/2000}-\mu>\frac1{20}.
\]
所以
\[
\boxed{\displaystyle
\liminf_X\bigl(E_X(X^{7/200})-E_X\bigr)
>\frac{\pi C_{\rm sh}|\mathcal B|}{160}>0 .}
\]
同一结论也覆盖更小的截断，因为有限门随 \(Y\) 单调收缩。这给出一个可认证的失败阈值，尚未确定最优阈值。 [Heath-Brown，线性筛及 Corollary 5.1](https://arxiv.org/pdf/math/0209360) [Iwaniec，Rosser’s sieve](https://doi.org/10.4064/aa-36-2-171-202)

### 最短精确复验

两个原生差分别取 \(h=(19808-32)/4=4944\) 和 \(h=(5312-32)/4=1320\)。以下复验核对模 \(11^2\) 的两种门、强制共同 \(11\) 因子后模 \(19\) 的独立密度，以及多项式阈值的正缺额。

The standalone exact check is `check.py`.

实跑局部数据为 `4944 99 101` 和 `1320 110 110`。强制共同 \(11\) 因子后，模 \(19\) 的相容比例仍为 \(17/19\)。

这个结果证明了实际假阳性的正质量。它没有估计真实中心化协方差的符号，也没有改动全局上界。

Run `python -I -S check.py`. The exact rational strict gap is for the given exponent bands, with original endpoints and the complete g=1 test retained. This is not the optimum polynomial threshold or a theorem about the sign of the true centered term.
