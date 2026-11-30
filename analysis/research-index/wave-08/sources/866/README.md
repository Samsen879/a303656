# Moving-prime short-line sieve and two method boundaries

留高轴素数 \(p\) 作为筛变量，得到一个不同的核。它在原矩形的右上子带 \((0.69,0.70]\times(0.19,0.20]\) 上，把固定 \(p,q\) 的上界严格压低至少 \(5\%\)。这是同一短线正计数的上界改进，仍未判定中心化余项的符号。

### 移动高轴素数的上界

保留 #553 的目标切片、原高低标签块、空掩码和对数硬权。设 \(C_{\rm sh}\) 是同一块对完整固定投影首项除以 \(J_HJ_L\)，它包含原归一化和共享标签相位。对原素数指数矩形内任意固定子矩形 \(\mathcal U\)，其真实正计数 \(E_X(\mathcal U)\) 满足
\[
\boxed{\displaystyle
\limsup_X E_X(\mathcal U)
\le \frac{C_{\rm sh}}4
\iint_{\mathcal U}\min\{K_{\rm fix},K_{\rm mov}\}\,d\alpha\,d\beta ,
}
\]
其中
\[
K_{\rm fix}=\frac{\pi}{2(1-\alpha-\beta)},\qquad
K_{\rm mov}=\frac{3\pi\sqrt2}{4}
 \frac{\alpha}{\sqrt{1-\alpha}(\alpha-\beta)^{3/2}}.
\]
这里 \(\alpha=\log p/\log X,\ \beta=\log q/\log X\)。两核可按固定子矩形分别选用，再令分割网格加细，因而取最小值是合法的。 [#553 的原切片、归一化与 Selberg 筛](https://github.com/Samsen879/a303656/pull/553/files)

### 重排、实际端点及常数

令 \(h=(t-s)/4\)。写高轴余量为 \(mp\)，固定高轴商 \(m\) 和低轴素数 \(q\)。先用分裂素数的精确恒等式 \(b(mp)=b(m)\)。在高轴子带 \((X^a,X^b]\) 内，\(p\) 的**实际**区间正是
\[
\mathcal J_m=(X^a,X^b]\cap
  \left(\frac{X-t}{4m},\,\frac{2X-t}{4m}\right],
\qquad mp+h\equiv0\bmod q .
\tag{2}
\]
若 \(q\nmid m\)，最后一式固定一个 \(p\bmod q\) 类。若 \(q\mid m\)，实际命中要求 \(q\mid h\)，也就是两条原余量都含一个 \(>X^{1/10}\) 的共同素因子。由原标签差的因子个数和实际窗口倍数计数，该批在归一化下为 \(O(\log X\,X^{-1/10})\)。这一删除无需假定原商互素。

先把两余量的规范惯性平方部分截在固定 \(H_0\)，再固定 \(W\ge H_0\) 和低素数精度。对移动的 \(p\)，在 \(\ell>W\) 同时筛素性和低轴余量。分裂 \(\ell\) 有一个禁根；惯性 \(\ell\nmid h\) 有两个禁根。这里截断保证惯性 \(\ell>W\) 不整除 \(m\)。惯性坏行和固定分裂素数 \(q\) 从筛中删去，分别支付 \(\prod_{\ell>W,\ell\mid h}(1-2/\ell)^{-1}\) 和 \(1+o(1)\)。坏行尾以及最后恢复 \(H_0\) 的费用沿用 #553 在实际标签上的平均界。恢复时两轴带内总权重都至多 \(1\)。

令 \(\delta_W=\prod_{\ell\le W}(1-1/\ell)\)。维数 \(3/2\) 的筛分母为 \(A_W(\log z)^{3/2}/\Gamma(5/2)\)，其中 Euler 首项常数为
\[
A_W=\frac{2K}{\sqrt\pi}\,\delta_W
 \prod_{\substack{\ell\le W\\\ell\equiv3(4)}}(1-1/\ell)
 \prod_{\substack{\ell>W\\\ell\equiv3(4)}}
 \frac{(1-1/\ell)^2}{1-2/\ell}.
\]
可取 \(z=(X^a/q)^{1/2}/(\log X)^B\)，在同一子带内统一使用 Selberg 的长度加 \(z^2\) 上界。即使 (2) 在边缘很短也适用。\(m\ll X^{1-a}\)，所以把 \(z^2\) 误差对 \(m\) 求和后，只付 \(O(X/(q(\log X)^{2B}))\) 的分子误差。先令 \(X\to\infty\)，再加细高轴子带，便得到分母中的 \((\alpha-\beta)^{3/2}\)。 [非负 Tauberian 输入，Nowak Lemma 2](https://arxiv.org/pdf/math/0410010)

主长度项对 \(m\) 的求和可**精确**交换：
\[
\sum_{m\equiv r\bmod D} b(m)|\mathcal J_m|
=\int_{X^a}^{X^b}
\sum_{\substack{(X-t)/(4P)<m\le(2X-t)/(4P)\\m\equiv r\bmod D}}
 b(m)\,dP .
\]
\(D\) 是固定低模。内和的布尔首项保留两个端点，给出 \((1-\alpha)^{-1/2}\)。把移动素数的原权 \(\log P/\log X\) 计入后，分子给 \(\alpha\)。低模上，对每个单位类 \(p\bmod D\)、\(p\equiv1\bmod4\)，换元 \(m\mapsto mp\) 保持布尔首项因子。用完这些单位类并按原分裂素数带密度归一化后，筛常数相对同一共享相位系数为
\[
\lim_{W\to\infty}
\frac{2^{3/2}\Gamma(5/2)}{K A_W}
\frac{\delta_W}{2}
\prod_{\substack{\ell\le W\\\ell\equiv3(4)}}(1+1/\ell)^{-1}
=\frac{3\pi\sqrt2}{4}.
\]
这里 \(1/2\) 来自已强制的第二余量模 \(4\) 布尔首项。移动 \(p\) 的分裂类和原高带的 \(1/2\) 素数密度已相互抵消。低轴 \(q\) 仍作原带分部求和。这样得到所报 \(K_{\rm mov}\)，且没有拆开共享标签相位。 [Balog–Wooley 固定模布尔首项](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

### 严格增益与原生核对

在 \((0.69,0.70]\times(0.19,0.20]\) 内，
\[
\left(\frac{K_{\rm mov}}{K_{\rm fix}}\right)^2
\le \frac{(9/2)(0.70)^2(0.12)^2}{0.30(0.49)^3}
=\frac{2160}{2401}<0.95^2 .
\]
所以至少在这块正面积子带上，新核严格更小。其余子带可继续使用旧核。

同一子带有实际原生命中。取 \(X=1\,728\,000,\ n=2\,506\,036\)，标签 \(t=3^9+5^3=19808,\ s=3^3+5=32\)。两余量为
\[
(n-t)/4=29\cdot21433,\qquad
(n-s)/4=36853\cdot17 .
\]
其中 \(21433,17\) 是带内分裂素数，\(29=2^2+5^2\)，\(36853=58^2+183^2\)，且 \(\gcd(29,36853)=1\)。重排后的 \(p=21433\) 在 (2) 的真实端点内，并满足 \(29p+4944\equiv0\bmod17\)。

上界同时适用于加入 \(g=1\) 的正计数，因为该条件只减项。减去固定同余和高度投影时，比较对象仍是可分离的空掩码积。此次没有证明原商互素余项的符号、短线净补偿或全局常数的改进。

## Endpoint audit and method boundaries

核对了移动高轴的零余类与实际窗口误差。另得到两条方法边界：**直接反向移动低轴，每个商纤维至多剩一个候选；在高轴上把分裂行与惯性行分成两个矩形筛尺度，标准绝对余项预算下的最佳主项仍比联合筛大 \(\sqrt3\) 倍。** 两条结论均适用于原指数矩形内任意固定子带。

### 零余类与窗口误差

令 \(u=(n-t)/4=mp,\ v=u+h\)，其中 \(h=(t-s)/4>0\)。固定低轴素数 \(q\) 后：

- 若 \(q\nmid m\) 且 \(q\mid h\)，则 \(p\equiv0\bmod q\)，而原带满足 \(p>q\)，所以这一纤维恰为空。
- 若 \(q\mid m\) 而 \(q\nmid h\)，同样无解。若 \(q\mid m,h\)，模 \(q\) 条件对 \(p\) 恒真。此时 \(q\) 同时整除两条原余量，但原商互素条件仍可能成立。

后一种情形在原归一化下贡献 \(O(\log X\,X^{-1/10})\)。固定非零 \(h=O(X)\) 只有有界个 \(>X^{1/10}\) 的素因子。每个在真实窗口中给出 \(O(X/q+1)\) 个目标，随后用两轴总带权各至多 \(1\) 即可。这个估计在施加空掩码前就成立。

对高轴子带 \((X^a,X^b]\)，实际素数区间保持为
\[
\mathcal J_m=(X^a,X^b]\cap
 \left(\frac{X-t}{4m},\frac{2X-t}{4m}\right].
\]
在固定低模 \(D\) 和模 \(q\) 类上，把进程重编号后，Selberg 上界的分子为实际点数加 \(z^2\)。实际点数与 \(|\mathcal J_m|/(Dq)\) 相差 \(O(1)\)。因此取
\[
z=(X^a/q)^{1/2}/(\log X)^B
\]
时，哪怕某个边缘交集很短，误差仍然一致。把 \(O(1+z^2)\) 对 \(m\ll X^{1-a}\) 求和，再对 \(q\) 用原权，归一化误差为
\[
O_D\!\left((\log X)X^{-a+\beta_+}+(\log X)^{1-2B}\right),
\]
其中 \(\beta_+\) 是低轴子带的上端。这里甚至只用了筛分母至少为 \(1\)。取 \(B>1\) 即为 \(o(1)\)。 [Nowak 的实际进程筛不等式](https://arxiv.org/pdf/math/0410010) [#553 的归一化与坏行预算](https://github.com/Samsen879/a303656/pull/553/files)

### 双尺度矩形筛的精确边界

在同一个移动 \(p\) 进程上，令分裂素数行的除子支持为 \(d_s\le R_s\)，惯性素数行的支持为 \(d_i\le R_i\)。允许系数 \(\lambda_{d_sd_i}\) 任意耦合，且 \(\lambda_1=1\)。固定低行和坏行仍按上一轮处理。好行分别有一个和两个禁根，筛维数为 \(1/2\) 和 \(1\)。

设 \(\nu(\ell)\) 为局部禁根比例，\(w(\ell)=\nu(\ell)/(1-\nu(\ell))\)，按平方自由除子乘法延伸。由于矩形支持对取因子封闭，Selberg 主项的精确最小值是
\[
\min_\lambda\sum_{d,e}\lambda_d\lambda_e\nu([d,e])
=\frac1{V_s(R_s)V_i(R_i)},\qquad
V_j(R)=\sum_{d\le R,\ d\text{ 属于轴 }j}w(d).
\tag{1}
\]
事实上，取 \(y_f=\sum_{f\mid d}\lambda_d\nu(d)\)，二次型化为 \(\sum_f y_f^2/w(f)\)，约束化为 \(\sum_f\mu(f)y_f=1\)。Cauchy–Schwarz 取等即得 (1)。因此，允许矩形内系数耦合也不能改善主项。

设 \(N\) 是该商进程的名义尺度 \(X^a/q\)。若逐除子对以禁用余类数绝对支付窗口误差，则该预算的幂次是 \((R_sR_i)^2\)。上界来自最优系数 \(|\lambda_d|\le1\) 和惯性行的 \(2^{\omega(d_i)}\) 权重。反向核对也成立：取两轴各自上半段内的好素数，在这些除子上，最优系数的绝对值至少为 \(1/(V_sV_i)\)。当两轴为正幂尺度时，仅这些项就使**所支付的绝对预算**至少为 \((R_sR_i)^2/(\log X)^{O(1)}\)。因此这个证法要求
\[
\log R_s+\log R_i\le\tfrac12\log N+o(\log N).
\]
这条限制针对证法支付的预算，实际有符号余项仍可能更小。

同一 Euler 常数下，矩形筛分母的尺度部分为
\[
\frac{(\log R_s)^{1/2}\log R_i}{\Gamma(3/2)\Gamma(2)} .
\]
最优把可用对数预算按 \(1:2\) 分配，即 \(R_s=N^{1/6+o(1)}\)、\(R_i=N^{1/3+o(1)}\)。联合筛则使用 \(d_sd_i\le\sqrt N\)，尺度部分为 \((\tfrac12\log N)^{3/2}/\Gamma(5/2)\)。比较两者，矩形筛的最佳上界常数恰为联合筛的
\[
\frac{\Gamma(3/2)\Gamma(2)}{\Gamma(5/2)}\frac{3\sqrt3}{2}
=\sqrt3
\]
倍。故这类双尺度改造在任何原子带上都打不过上一轮的 \(K_{\rm mov}\)。

### 反向移动低轴

若固定高轴素数 \(p\) 和低轴商 \(k=v/q\)，则 \(kq\equiv h\bmod p\)。当 \(p\nmid k\) 时，这只留一个模 \(p\) 类。因为整个低轴带都在 \(p\) 以下，无论实际窗口怎样裁剪，至多剩一个 \(q\)。当 \(p\mid k\) 时，只有 \(p\mid h\) 才有解；这一例外的原归一化贡献为 \(O(\log X\,X^{-2/3})\)，由同样的共同原余量倍数计数得到。因此反向换序后的首个必要步骤是**先对多个低轴商聚合这些单地址**，逐商筛没有可增长的进程长度。

这些结论针对原布尔正计数及其上界证明。加上 \(g=1\) 可以减少正计数，中心化乘积则仍需单独估计。此次没有得到更小的短线核或新的全局常数。

Run `python -I -S check.py` for the exact native control and rational strict-gain comparison. The shorter bound applies to the raw positive short-line mass only, not a sign of its centered residual.
