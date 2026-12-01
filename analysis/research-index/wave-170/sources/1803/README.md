**把表示重数这笔损失从 \(Y/(\log X)^{3A+35}\) 改到了**
\[
\boxed{\displaystyle
\gg \frac{Y}{(\log X)^{(4A+54)/3}\,\mathcal D_4(t-s)^{1/3}}}.
\]
这里 \(\mathcal D_4(h)\ll(\log\log X)^{O(1)}\) 是下文给出的碰撞因子。仍使用上轮同一批格线、同一真实短窗和同一正比例大间距标签子域。唯一改动是用**真实双 \(\kappa\) 支撑上的移位权矩**去除表示重数。

## 实际短窗的表示权矩

令 \(I\subset[X/2,X]\) 长 \(Y\ge X/(\log X)^A\)，\(L=\log X\)。取上轮相容的 \(f=g=1\) 标签对 \(s<t\)，\(h=t-s\le X^\theta\)，其中 \(\theta<1\) 固定。记 \(M_n\) 为上轮格线筛保留的有序表示数。则
\[
\sum_{n\in I_r}M_n\gg YL^{-(A+10)}.
\tag{1}
\]
在真正保留的点，两侧剩余都为奇数且无惯性素因子。给定两份有序平方和表示，可恢复格线方向和点，故
\[
M_n\le r_2(n-s)r_2(n-t)\,
\mathbf1_{\kappa(n-s)\kappa(n-t)=1}.
\]
这里仍允许坐标共享分裂素因子。这个上界没有把上轮表示误当成通常意义下的全互素表示。

对固定 \(\lambda>1\)，定义乘法权
\[
f_\lambda(v)=\mathbf1_{2\nmid v}\,\kappa(v)\,(r_2(v)/4)^\lambda.
\]
在分裂素数幂上，\(f_\lambda(p^a)=(a+1)^\lambda\)。在 \(2\) 和惯性素数的正次幂上为零。关键估计是
\[
\sum_{n\in I_r}M_n^\lambda
\ll_{A,\theta,\lambda}Y L^{2^\lambda-2}\mathcal D_\lambda(h).
\tag{2}
\]

**统一性核对。** 对目标索引 \(u\) 直接应用勘误后的 Henriot 推论 2，取两线性式 \(216u+r-s,216u+r-t\)，权为 \(f_\lambda(v_1)f_\lambda(v_2)\)。两式在指定支路均为原始线性式，彼此不同。乘积系数范数为 \(O(X^2)\)，次数为 \(2\)，而真实索引起点 \(\asymp X\)、区间长度 \(\asymp Y\)。可取定理参数 \(\alpha=3/4,\delta=1/4\)，权的亚幂增长条件由除数界满足。若区间上端导致长度略大于起点，分成两段即可。勘误要求使用 \(a^*D^*\)，这里恰为 \(216^4h^2\)。因此移动差值全部进入显式碰撞因子，隐常数不依赖标签对。 [Henriot 原文，推论 2](https://arxiv.org/pdf/1102.1643)，[2014 年勘误，修正的相容条件与判别式](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/nairtenenbaum-uniform-with-respect-to-the-discriminanterratum/B0BD208D979495FE06B8192209E710EA)

对 \(p\ge5\)，无碰撞时筛行有两个根，碰撞时只有一个。在 \(p\mid h\) 的修正局部表中，单边读 \(p\) 的状态被排除，因为另一边也被迫被 \(p\) 整除。双边都恰一阶的状态在模 \(p^2\) 上有 \(p-2\) 个类，若 \(p^2\mid h\) 则有 \(p-1\) 个。于是可取
\[
\begin{aligned}
\Delta_{\lambda,p}
&=1+\mathbf1_{p\equiv1(4)}
\frac{4^\lambda}{p^2}
       (p-1-\mathbf1_{v_p(h)=1}),\\
\mathcal D_\lambda(h)
&=\prod_{\substack{p\mid h\\p\ge5}}
\frac{p-1}{p-2}\,
\frac{\Delta_{\lambda,p}}
     {(1+\mathbf1_{p\equiv1(4)}2^\lambda/p)^2}.
\end{aligned}
\]
\(2,3\) 在实际切片上均无根。无碰撞的筛乘积贡献 \(L^{-2}\)，分裂素数两轴的权乘积贡献 \(O_\lambda(L^{2^\lambda})\)。这证明 (2)。另外，把 \(p\mid h\) 分成 \(p\le L\) 和 \(p>L\)，得 \(\mathcal D_\lambda(h)\ll_\lambda(\log L)^{O_\lambda(1)}\)。

## 去掉重数

对 (1)–(2) 用 Hölder，得到实际不同目标数
\[
\#\{n:M_n>0\}\gg
\frac{Y}{
L^{[\lambda(A+10)+2^\lambda-2]/(\lambda-1)}
\,\mathcal D_\lambda(h)^{1/(\lambda-1)}}.
\]
例如 \(\lambda=2\) 给指数 \(2A+22\)，\(\lambda=4\) 给页首的 \((4A+54)/3\)。格线筛的方向数、拒绝条件和真实端点全都沿用原证明。新界仍逐对适用于此前那批 \(\Theta(L^4)\) 个大间距对，包括 \(v_3(h)=3\) 的真实差值。

## 完整有限复验

代码用原生标签检查修正碰撞表的 \(p-2\)、\(p-1\) 两种情况，并用坐标枚举独立核对真实短窗的四次权矩。对 \(s=82,t=6562\)，两切片分别有 45、36 个双 \(\kappa\) 命中，归一到 \(r_2/4\) 的权矩分别为 `27013120`、`18049536`。

Run `python3 -I -B verify.py`. The actual finite moments are independently checked using direct coordinate counts.

这是表示重数的上界和真实双 \(\kappa\) 的下界。与 \(Y/\log X\) 的局部参考仍有对数幂差距，真正带符号的二点平均及实际零率仍未闭合。

Dependencies: #1800 and [Henriot's upper bound](https://arxiv.org/pdf/1102.1643) with its [published erratum](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/nairtenenbaum-uniform-with-respect-to-the-discriminanterratum/B0BD208D979495FE06B8192209E710EA). This invokes only the upper bound, not the erroneous uncorrected general lower-bound claim. No signed pair main term.
