在 #553 的同一高、低标签块上，**去掉同余和高度剖面后的真实布尔协方差，其大值尾可以一致截掉**。界对随 \(X\) 增长的物理区间划分成立，也允许事后根据两轴的实际值选择异常点。剩下的是有界部分的有符号相关。

### 真实短区间高矩

令 \(L=\log X\)，\(S_H,S_L\) 为原两块的布尔硬权标签和，均乘 \(\sqrt L/M_X\)。保留原目标切片、两端、模 \(16\) 活跃支撑以及固定掩码。取任一实际单元
\[
C=\{n\in I:n\equiv a\bmod R\},\qquad I\subseteq(X,2X],\quad 432\mid R,
\]
其中 \(a\equiv4\bmod216\)，记 \(N=|C|\ge1\)。对每个固定整数 \(r\ge3\)，有
\[
\boxed{\displaystyle
 \mathbb E_C |S_A|^r
 \ll_r
 \prod_{\substack{p\mid R,\ p>2r\\p\equiv3(4)}}(1+c_r/p)
 \left(\frac{L}{\log(2N)}\right)^{r/2},
 \qquad A=H,L .}
\tag{1}
\]
常数与 \(X,R,I,a\) 无关。特别地，固定 \(R\) 时，只要每个非空单元有至少 \(X^\theta\) 个点，任意固定 \(\theta>0\) 都给出一致有界的条件 \(r\) 阶矩。这里没有用随模数增长的首项渐近。 [#553 的布尔计数与共享阶数估计](https://github.com/Samsen879/a303656/pull/553/files)

**证明。** 展开 \(r\) 次方，按标签的**数值**重合分组。若一组有 \(k\) 个不同数值 \(t_1,\ldots,t_k\)，原硬权和掩码只缩小 \(k\) 个真布尔指示的积。沿实际 \(R\) 进程，余量是斜率 \(R/4\) 的仿射函数。对惯性 \(p>2r\)，若 \(p\nmid R\prod_{i<j}(t_i-t_j)\)，模 \(p\) 的 \(k\) 个根互异。只筛恰一阶赋值，模 \(p^2\) 恰排除 \(k(p-1)\) 类。

Nowak 的素数幂 Selberg 上界给出该组在 \(C\) 内的命中数至多
\[
\ll_r \frac{N}{(\log(2N))^{k/2}}\,
 \prod_{\substack{p\mid R,\ p>2r\\p\equiv3(4)}}(1+c_r/p)
 \prod_{i<j}\ \prod_{\substack{p\mid t_i-t_j,\ p>2r\\p\equiv3(4)}}(1+c_r/p).
\]
具体地，筛分母的局部系数为 \(k/p+O_r(p^{-2})\)。取筛参数 \(N^{1/3}\)，先用充分小的固定幂以下的素数形成正 Euler 乘积。按该乘积归一化后，平方自由模数平方的平均对数小于截断对数的一半。Markov 不等式保留至少一半质量，Mertens 乘积给出分母下界 \(\gg_r(\log(2N))^{k/2}\)。删除坏素数时，正系数展开逐个支付 \(1+c_r/p\)。整个筛在实际进程的 \(N\) 个点上进行。 [Nowak，Lemma 1](https://arxiv.org/pdf/math/0410010)

标签差乘积的平均有界。对任意固定 \(c\)，把 \(\prod_{p\mid h}(1+c/p)\) 展成平方自由除子和，固定四个指数中的三个，第四个给出 \(O(L/\operatorname{ord}_d9+1)\) 次命中。#553 的阶数分组和 Rankin 尾对 \(c^{\omega(d)}/d\) 同样适用。对至多 \(\binom r2\) 个差使用 Hölder，即得整个乘积的平均界，无需拆开共享指数。

最后，每个数值标签至多有 \(O(L)\) 个指数表示，因为固定 \(c\) 后至多有一个 \(d\)。在选好 \(k\) 个代表后，重复位置至多给 \(O_r(L^{r-k})\) 种选择，并保留其原重数。乘原归一化后，这一部分至多为
\[
O_r\!\left(
 L^{-(r-k)/2}\left(\frac{L}{\log(2N)}\right)^{k/2}
\right)
\]
乘 (1) 中的模数因子。对 \(k\le r\) 求和即得结论。

### 截尾如何进入有符号协方差

令 \(P\) 为任意上述实际单元划分的条件期望，\(Z_A=(1-P)S_A\)。在固定 \(R,\theta\) 的范围内，由 Jensen 和 (1)，对任意目标集合 \(E\subset C\)，
\[
\big|\mathbb E_C[Z_HZ_L\mathbf1_E]\big|
 \ll_{r,R,\theta}\Pr_C(E)^{1-2/r}.
\tag{2}
\]
\(E\) 可以由两条真实轴共同决定。按实际单元大小加权并用凹性，同一界以全窗口的 \(\Pr(E)\) 成立，单元数不进入常数。

更具体地，把 \(|Z_A|>T\) 的值置零，再按实际单元重新中心化，记结果为 \(Z_A^{[T]}\)。则对 \(T\ge1\)，
\[
\boxed{\displaystyle
\left|\langle Z_H,Z_L\rangle-
      \langle Z_H^{[T]},Z_L^{[T]}\rangle\right|
 \ll_{r,R,\theta}T^{2-r}.}
\]
未重新中心化时，沿两轴大值事件的并集使用 (2) 和 Markov 即得该界。重新中心化每轴只产生 \(O(T^{1-r})\) 的条件均值，混合积再付 \(O(T^{2-2r})\)。

因此取 \(T=(\log X)^\eta\)，对任意固定 \(\eta,B>0\)，选择足够大的固定 \(r\) 即能把截尾误差压到 \(O((\log X)^{-B})\)。上一轮的对数幂物理划分满足 (1)。在那里若用显式高度剖面代替精确单元均值，二者相差的是 \(O(L^{-2})\) 的单元可测函数；与精确余项正交，故**未截尾的**混合积只改变 \(O(L^{-4})\)。

这排除了越来越少的目标或越来越大的单轴尖峰承担主阶缺额的可能。尚缺的是截尾后、同一实际目标上的中心化乘积的单边估计。以上预算保留固定相容掩码，原商互素恢复仍须另付尾项；没有得到短线主阶补偿或新的 \(\pi/2\) 上界。

Run `python -I -S check_controls.py` for exact valuation-one gate and recentering checks. These finite checks supplement the analytic proof and do not decide the bounded-part sign.
