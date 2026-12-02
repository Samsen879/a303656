# Compute a genuine moving complementary divisor slice in the actual prime windows

**已无条件算出互补长余项中 \(e\ge X^{3/4}/9\) 的实际带符号主项。** 它恰好抵消上一轮 \(X^{6/25}\) 硬短和相对 \(\alpha E\) 的超额。因此，原混合矩是否趋于 \(\alpha E\)，现在等价于剩下的 \(e<X^{3/4}/9\) 部分是否为低阶。这个剩余部分的符号仍未确定。

### 固定互补除子区间

保留原来的实际目标窗、模 \(216/7\) 单元、完整两组标签与内部正区 \(P_X\)。在一条异标签配对上写
\[
n=s+9Aqp,\qquad m=m_t=Aqp+(s-t)/9,\qquad D_0=X^{6/25}.
\]
\(\mathcal D\) 仍是由 \(11\) 以上惰性素数生成的整数集。先固定 \(H\)，保留 \(I(A)\le H^2\)。令 \(\mathcal L^{\ge}_{X,H}(\theta)\) 为以下表达式在原标签、商和素数窗上按原权 \(2\log q/\log X\) 求和，再除以 \(\sqrt2(\log X)N_X\)：
\[
\sum_{\substack{e\mid m,\ X^{1-\theta}/9\le e<m/D_0\\m/e\in\mathcal D}}\chi_4(e).
\]
对每个固定的 \(6/25<\theta<.2505\)，有
\[
\boxed{\displaystyle
\lim_{H\to\infty}\limsup_{X\to\infty}
\left|\mathcal L^{\ge}_{X,H}(\theta)-
  \left(\frac1{2\sqrt\theta}-\frac5{2\sqrt6}\right)\alpha E\right|=0.}
\]
这里 \(\alpha E>0\) 是已证的校准除数模型混合主项。取 \(\theta=1/4\) 得到上述精确抵消。该区间的上端本来就小于 \((2/9)X^{19/25}\)。

### 为什么移动硬端点仍可计算

令 \(C=Aq\)、\(h=(s-t)/9\)。由于 \(m\equiv1\bmod4\)，换回原除子 \(d=m/e\) 后，\(\chi_4(e)=(-1)^{\Omega(d)}\)。上述区间正好变成
\[
D_0<d\le \frac{9(Cp+h)}{X^{1-\theta}},\qquad d\mid Cp+h,\quad d\in\mathcal D.
\]
关键是，对每个固定 \(d\)，移动硬端点只是给**原素数窗**增加下界
\[
p\ge \frac{dX^{1-\theta}/9-h}{C}.
\]
因此可以先逐 \(d\) 对这个实际交集计数，再交换 \(\operatorname{li}\) 积分和除数和，端点无需取绝对值丢弃。

全部新增模数至多 \(336X^\theta\)，而每条素数窗的尺度 \(P\asymp X/(Aq)\gg X^{.501}\)。固定 \(\theta<.2505\) 给出严格水平裕量，最大端点版 Bombieri–Vinogradov 适用。固定 \(H\) 后，每个除数最多有 \(H^2\) 个约化地址；原来 \(q\mid h\) 的少数配对照旧由直接数倍数和 \(\tau(m)\ll_\varepsilon X^\varepsilon\) 支付。这个模数预算没有使用指数标签的独立性。[Bombieri，On the large sieve](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-large-sieve/4AE92826645F6F3393D30AF0D2767346)

交换积分后，短和的上端为 \(D_y=9(Cy+h)/X^{1-\theta}\)，其中 \(y\) 在原实际素数窗内。因为 \(Cy+h\asymp X\)，有 \(\log D_y=\theta\log X+O(1)\)。上一轮的逐窗短和估计可在整个这个范围一致应用，实际局部因子 \(C_*\Xi(C,h)\) 保持相同。于是移动上端的首项是 \(C_*\Xi(C,h)/\sqrt{\theta\log X}\)，减去原端 \(D_0\) 即得所报差值。与原斜坡首项的比值给出 \(1/(2\sqrt\theta)\) 的归一化系数。恢复 \(H\) 时沿用真商惯性平方尾的实际上界，保持先 \(X\to\infty\)、后 \(H\to\infty\) 的顺序。

特别地，令 \(\mathcal L^{<}_{X,H}\) 为同一真实长和中 \(e<X^{3/4}/9\) 的部分，则
\[
\lim_{H\to\infty}\limsup_{X\to\infty}
\left|
\mathbb E(V_XP_X)-\alpha E-\mathcal L^{<}_{X,H}
\right|=0.
\]
还可以越过平衡点，例如取 \(\theta=.25025\)。此时已算区间的补偿严格更负。**若**布尔混合矩趋于 \(\alpha E\)，其余区间就必须补回正量 \((1-\sqrt{1000/1001})\alpha E\)。这是条件比较，尚无对其余区间实际符号的结论。

### 同一原生进程的异号控制

在同一个 \(X=2^{48}\)、\(A=557,\ q=1087,\ s=3206,\ t=62174\) 进程上，上述 \(\theta=1/4\) 区间既有 \(-1\) 也有 \(+1\)。因此证明的是有符号平均，逐点无法按负项处理。

The two exact opposite-sign controls replay with `python3 -I -S -B verify.py`.

输出为 `[(3571, 14954630279, -1)]` 和 `[(3173, 16840665769, 1)]`。全程只读。

This is only the complementary slice that lies inside the stated strict level of distribution. The low-complement signed remainder remains open; no conclusion about true covariance is asserted.
