**去掉了格线方向的 \(Y/X\) 损失。** 在原大间距标签子域的一个固定正比例上，每对标签在实际短窗内有 \(\gg Y\) 份真正通过的有序表示。用上轮的表示权矩去重后，对任意固定 \(\epsilon>0\)，至少有
\[
\gg_{A,\theta,\epsilon}\frac{Y}{(\log X)^{2\log 2+\epsilon}}
\]
个**不同的真实双 \(\kappa\) 目标**。表示数与不同目标数是两笔账。后者仍未达到 \(Y/\log X\)。

## 在 \(\sqrt X\) 方向上处理真实端点

令 \(R=\sqrt X\)、\(L=\log X\)。沿用 \(I\subset[X/2,X]\)、\(Y=|I|\ge X/L^A\) 和上一轮相容的 \(f=g=1\) 标签对子域。写 \(h=t-s\)、\(H=h/4\)，其中 \(0<h\le X^\theta\)、\(\theta<1\)、\(864\mid h\)。

进一步保留
\[
\sum_{p\mid h}1/p\le C_0
\tag{1}
\]
的标签对，其中 \(C_0\) 是足够大的固定常数。这仍留有固定正比例的原生配对。对 \(5\le p\le L\)，固定另外三个真实指数，最后一个 \(3\) 轴指数至多落在一个乘法阶同余类。即使该指数预先固定模 \(8\)，相应底数 \(3^8\) 的阶仍 \(\gg\log p\)。所以 \(p\mid h\) 的比例为 \(O(1/\log p+1/L)\)。乘 \(1/p\) 求和有界。大于 \(L\) 的素数由 \(|h|\le X\) 直接支付，再用 Markov 不等式即可。这个筛选也适用于此前 \(v_3(h)=3\) 的正比例子域。

现取方向 \(a,b\in[R/16,R/8]\)，而非 \(Y/R\) 尺度。仍要求
\[
ax+by=H,\qquad n=s+(x+a)^2+(y+b)^2
                 =t+(x-a)^2+(y-b)^2.
\]
先读入固定惯性素数 \(7\le p\le z\)，记 \(M=216\prod_{7\le p\le z,\ p\equiv3(4)}p\)。取 \(a\equiv1\bmod216\)、\((a,MH)=1\)。对每个这样的 \(a\)，在 \(b,y\) 上保留原基模相位 \(b\equiv0,\ y\equiv y_r\bmod216\)。在新增的每个 \(p\) 上，\(x=(H-by)/a\) 已由 \(b,y\) 决定。每个符号至多禁两个 \((b,y)\) 类，因为双坐标被 \(p\) 整除要求 \(y\equiv\mp b\) 及 \(H\pm(a^2+b^2)\equiv0\bmod p\)。故小惯性筛保留的相位比例至少为 \(\prod_{p\ge7}(1-4/p^2)>0\)。

实际窗的端点可以直接写成 \(y\) 的上下界。设 \(S=a^2+b^2\)，则
\[
n-s=S+2H+\frac{H^2}{S}+\frac S{a^2}(y-Hb/S)^2.
\]
在正支上，两个端点给出长度 \(\asymp Y/R\) 的 \(y\) 区间，其端点对 \(b\) 的导数一致有界。把 \(b\) 区间分成 \(O(X/Y)\) 段，每段宽度取足够小的常数倍 \(Y/R\)，即可在真实窗口内取到不重叠的内接矩形，总面积 \(\gg Y\)。

对每个矩形和每个允许的 \((b_0,y_0)\bmod M\)，实际整数条件为
\[
(b,a)=1,\qquad by\equiv H\bmod a.
\]
模 \(a\) 作 Fourier 完备化，零频给 \(\varphi(a)/a^2\) 乘两个整数进程的长度。非零频由 Weil–Estermann 界给 \(O_\epsilon(a^{1/2+\epsilon})\)。这里 \((a,MH)=1\)：乘 \(M\) 保留进程频率的公因子，而 Kloosterman 的 \((u,vH,a)^{1/2}\) 可由任一非零频率的公因子控制。对间隔频率作调和求和，额外因子只有除数和对数幂。全部方向、矩形及固定相位的端点误差为 \(O_{M,\epsilon}(R^{3/2+\epsilon}L^A)=o(Y)\)。[Estermann，合数模 Kloosterman 界](https://doi.org/10.1112/S0025579300002187)

最后，
\[
\sum_{\substack{a\in[R/16,R/8]\\a\equiv1(216),\ (a,MH)=1}}\frac{\varphi(a)}a
\gg_{C_0}\frac R{\log z}.
\]
可将 \(\varphi(a)/a=\sum_{d\mid a}\mu(d)/d\) 展开验证。主项含 \(\prod_{p\mid MH,\ p\nmid216}(1-1/p)\)，由 (1) 和 Mertens 界控制。截在 \(d\le R^{1/4}\) 后，CRT 误差为 \(O(2^{\omega(MH)}\log R)=o(R)\)，绝对尾也为 \(o(R)\)。结合矩形主项，小惯性门后至少有 \(\gg_{C_0}Y/\log z\) 份有序表示。

## 大惯性公因子与真实去重

如果 \(p>z\) 同时整除第一份表示的两个坐标，写 \(n-s=p^2u\)。由于 \(p\) 惯性，第一份表示数精确等于 \(r_2(u)\)。对 \(p\le X^{1/10}\)，用勘误后的 Henriot 权矩上界估计
\[
\sum_u r_2(u)r_2(p^2u-h).
\]
这里 \(u\) 在**两个原端点各自平移并除以 \(p^2\)** 后的区间内。若 \(p\nmid h\)，两线性式原始，额外坏素数只有 \(p\)，其局部贡献有界。若 \(v_p(h)=1\)，第二份表示数为零。若 \(p^2\mid h\)，两边同时除以 \(p^2\)，再用两条首一线性式。缩放后起点 \(\asymp X/p^2\)，长度 \(Y/p^2\)，仍满足固定幂的短窗条件。\(r_2/4\) 在分裂素数上的一阶权为 2，故 Euler 权的两个对数幂与筛乘积抵消。条件 (1) 统一控制剩余碰撞因子，所得上界为 \(O_{C_0}(Y/p^2)\)。[Henriot 原文](https://arxiv.org/pdf/1102.1643)，[勘误后的判别式与相容条件](https://doi.org/10.1017/S0305004114000280)

对 \(p>X^{1/10}\)，直接数原窗中的平方整除，再乘逐点除数界。这部分总计 \(o(Y)\)。两侧合计的大素数尾因而至多为 \(O_{C_0}(Y/z)+o(Y)\)。先固定足够大的 \(z\)，它小于小门后的下界。于是**真实通过的有序表示数** \(\sum M_n\gg Y\)，去掉了原来的 \(Y/X\) 因子。

再用上轮已核对的真实支撑权矩。对固定 \(\lambda>1\)，在 (1) 下有
\[
\sum M_n^\lambda\ll_{\lambda,C_0}Y L^{2^\lambda-2}.
\]
Hölder 给不同目标数 \(\gg Y/L^{(2^\lambda-2)/(\lambda-1)}\)。取 \(\lambda>1\) 足够接近 \(1\)，即得首段结论。

还有一个精确的降重界限：只使用“总表示数 \(\gg Y\)”和上述各阶矩指数，无法推出 \(Y/L\) 个不同目标。抽象地，把权 \(L^{2\log2}\) 集中在 \(Y/L^{2\log2}\) 个点上，就满足这些矩指数，因为 \(2^\lambda-2\ge2\log2(\lambda-1)\)。要再跨过这段差距，需要识别真实表示质量落在哪些低重数目标上。


## Reproduce

Run `python3 -I -B verify.py`. Exact row residues, inverse enumeration and direct true signed coordinate controls are verified. Reviewed Estermann's cited source and the earlier corrected short-window upper bound; the new integrated asymptotic is due an independent audit. No pair coefficient, natural-order claim or actual rate. Dependencies: #1800, #1803, #1807.
