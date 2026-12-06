# Sharpen the full omitted Gaussian energy by a dyadic and Euler-product decomposition

**冻结参考模数的全部遗漏 Gaussian 能量上界从 \(117180/w\) 降至 \(1441/w\)，约缩小 81 倍。** 把它代入已有的有符号软阈值证书，有限转移余量从 \(1.51\cdot10^{-9}\) 降至 \(3.50\cdot10^{-10}\)。对每个实数 \(X\ge2^{2^{1209}}\)，得到以下实际半开窗上界：

| 范围 | 上一轮包络 | 新包络 |
|---|---:|---:|
| 每个偶数模 \(216\) 切片 | 225.003356400802 ppm | **225.002196400802 ppm** |
| 每个奇数模 \(216\) 切片 | 226.888475867680 ppm | **226.887315867680 ppm** |
| 全窗 | 224.203537299180 ppm | **224.202377299180 ppm** |

71 和 179 两格的向上舍入值均为新的奇格上界。计算使用同一冻结分数、参考模数和实际窗口误差。增益来自**全部遗漏导子的上界**，没有把已进入参考模数的能量再扣一遍。 [冻结参考模数与能量接口](https://raw.githubusercontent.com/Samsen879/a303656/376fa9986285fa1a6bc3cbc0725478ebe3096f89/analysis/effective-real-window-all-216-class-bounds/README.md) · [冻结逐格表](https://raw.githubusercontent.com/Samsen879/a303656/27496280c675f3af9ed72a1aeb078505c6a8a8a2/analysis/multiplicative-order-double-exponential-threshold/slice-totals.json)

### 全部遗漏导子的分解

写 \(w=3\cdot2^{364}\)，沿用
\[
q=\operatorname{lcm}(1,\ldots,40000,\,3^w,\,3^1-1,\ldots,3^w-1).
\]
令 \(P_d\) 为实际 \(3^c+5^d\) 标签的整模最终周期律，\(E_d\) 为其本原加法字符平方和。归一化到 \(V_X=(\pi M_X)^{-1}\sum_s r_2(n-s)\) 后，精确遗漏能量是
\[
\mathcal E(q)=
\sum_{d\nmid q}\frac{\omega_2(d) E_d}{d^2},\qquad
\omega_2(d)=
\begin{cases}
1&d\text{ 为奇数},\\
0&d\equiv2\pmod4,\\
4&4\mid d.
\end{cases}
\]
对 \(d=2^a3^e m\)、\((m,6)=1\)，有
\[
 E_d\le d\sum_x P_d(x)^2\le
 \frac{d}{\operatorname{ord}_{2^a m}(3)} .
\]
第二步先投影掉 \(3^e\)，再固定第二轴。第一轴均匀走过整个模 \(2^a m\) 的乘法轨道，因此最大标签原子至多是轨道长度的倒数。没有把标签的不同素数坐标独立化。 [原生 Fourier 公式与归一化](https://raw.githubusercontent.com/Samsen879/a303656/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile/README.md)

设 \(k(m)=\operatorname{ord}_m3\)，约定 \(k(1)=1\)。关键的奇部累计和满足，对 \(u\ge w\)，
\[
F(u)=\sum_{\substack{(m,6)=1\\k(m)\le u}}\frac1m
\ \le\ \frac58\log(4u^2).
\]
因为这些 \(m\) 都整除 \(D_u=\prod_{j\le u}(3^j-1)\)，且 \(\log D_u\le4u^2\)。令 \(y=4u^2\)。在 \(p\le y\) 的 Euler 乘积中去掉 \(2,3\)，精确得到因子 \(1/3\)。\(p>y\) 的因子合计至多 \(\exp(2/\log y)\)。Rosser–Schoenfeld 的显式 Mertens 上界给出
\[
F(u)\le\frac{e^\gamma}{3}\log y
  \left(1+\frac1{2\log^2 y}\right)e^{2/\log y}
<\frac58\log y.
\]
最后一步只用 \(e^\gamma<9/5\)、\(\log y>100\) 和 \(e^{1/50}\le50/49\)。[Rosser–Schoenfeld 原论文，Theorem 8 的推论](https://doi.org/10.1215/ijm/1255631807)

对 \(F(u)\) 积分，得到
\[
\sum_{(m,6)=1}\frac1{m\max(w,k(m))}
\le \frac{5}{8w}\bigl(2+\log4+2\log w\bigr)
<\frac{5\cdot512}{8w}.
\]
再把遗漏导子互斥地分成三类：

| 遗漏类 | 支付方式 |
|---|---|
| \(e>w\) | 用 \(3\) 幂几何尾和 #376 的低阶累计界：对全部与 3 互素部分积分得 35(3+log 4)，用 ω₂≤4 及 3 幂几何尾 (1/2)·3^(−w)，合计 \(<400\,3^{-w}\)。 |
| \(e\le w,\ a>367\) | \(\operatorname{ord}_{2^a}(3)=2^{a-2}>w\)，用上面的 \(\max(w,k(m))\) 积分。 |
| \(e\le w,\ a\le367\) | \(2^{367}\mid q\)，所以遗漏迫使 \(m\nmid q\)，从而 \(k(m)>w\)。用同一个积分。 |

这里完整的二进权重和是 \(1+4\sum_{a\ge2}2^{-a}=3\)，而高二进层的权重和是 \(4\sum_{a\ge368}2^{-a}=2^{-365}\)。配上 \(3\) 幂权重和 \(3/2\)，得到
\[
\boxed{\;
\mathcal E(q)<
\frac{(3+2^{-365})(15/16)\cdot512}{w}
+400\,3^{-w}
<\frac{1441}{w}.
\;}
\]
这一步覆盖所有遗漏层，也容许整模阶超过 \(w\) 的导子早已整除 \(q\)。后者从未被认作真实遗漏。 [#376 低阶累计界](https://github.com/Samsen879/a303656/pull/376/files)

### 从谱上界到实际有限窗

谱上界本身是 Haar 量。进入实际整数证书时，仍使用 #1592 的真实原始二阶矩、双端点混合项，以及总误差 \(\eta_X<2^{-400}\)。因此新逐格平方预算为
\[
\bar D=217\left(\frac{1441}{w}+2^{-400}\right).
\]
沿用上一轮已核算的实际有符号内积误差 \(<2^{-234}\)。取 \(t=7/2^{160}\)，冻结斜率的有理上界为 \(A=2(11/10)216\cdot12(6/5)2^{114}\)。于是实际软阈值额外付款满足
\[
\frac{At}{3}+\frac{\bar D}{t^2}
+\frac{2\,2^{-234}}{t}<\frac{35}{10^{11}}.
\]
另按原规则支付逐格 TV 与全窗权重误差。这给出表中的数值。整个推进无需估计局部截断付款，也未计入单个缺失巨素数的退款。 [#1592 真实窗原始矩与首矩输入](https://github.com/Samsen879/a303656/pull/1592/files)

### 精确复验

脚本核算常数、输出上界，并在原生 \(120\to2520\) 上分别用本原导子分层和直接格点核卷积核对增量。测试中的 \(v_2(d)=1\) 层精确为零。

Run `python3 -I -B verify.py`.

```text
225002196400802 226887315867680 226887315867680 224202377299180
['629/1786050', '0', '3293/3572100', '5777/7144200']
```
