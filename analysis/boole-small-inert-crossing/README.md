# Exact small inert block cancellation and thin crossing band

**小惰性因子块有奇赋值时，可以逐行消去所有未跨截断的除数组。** 对真正跨截断的组，再用原素数窗计数，可将整个指定扇区按绝对值删去。这个扇区允许分裂部分处在固定宏观高度，也允许若干宏观惰性素因子同时出现。

沿用 [#1372](https://github.com/Samsen879/a303656/pull/1372) 后的实际窗口、模 \(216/7\) 单元、完整原生标签、真商 \(b(A)=1\) 和原权 \(2\log q/\log X\)。记 \(L=\log X\)、\(K=\sqrt X L^B/9\)，其中 \(B>0\) 固定。在异标签配对上写
\[
m=Aqp+(s-t)/9=SI,
\qquad
R_K(m)=\sum_{\substack{d\mid I\\Sd<K}}(-1)^{\Omega(d)},
\]
其中 \(S,I\) 分别是完整分裂部分和惰性部分。

### 唯一分组与绝对界

固定 \(0<\epsilon<1/2\)。令 \(D\) 为 \(I\) 中所有小于 \(X^\epsilon\) 的素数的**完整幂积**，写 \(I=DJ\)。假设 \(D\le Y\)，且 \(D\) 中至少一个素数的赋值为奇数。对 \(1\le Y\le\exp(\sqrt L)\)，这些行的原归一化绝对贡献满足
\[
\boxed{\displaystyle
\frac1{\sqrt2\,L N_X}
 \sum_{\rm 原配对}\frac{2\log q}{L}\,
 |R_K(m)|\,\mathbf1_{\{D\le Y,\ D\text{ 有奇赋值}\}}
 \ll_{\epsilon,B}
 \frac{(\log L)^C(\log(2Y))^2}{L}+o(1).}
\]
误差对这个 \(Y\) 范围一致。因此，取 \(Y=\exp(L^\delta)\)，任意固定 \(\delta<1/2\)，该扇区可整体删去。无需把原真范数商 \(A\) 的惰性部分冻结在固定有限范围。

设 \(\lambda(d)=(-1)^{\Omega(d)}\)。每个原除子唯一写成 \(aJ/k\)，其中 \(a\mid D,\ k\mid J\)。对固定 \(k\)，若所有 \(a\) 都通过门，则组和为零，因为 \(\sum_{a\mid D}\lambda(a)=0\)。若没有 \(a\) 通过门，该组也为零。精确留下
\[
\boxed{\displaystyle
R_K(m)=
\sum_{\substack{k\mid J\\m/(DK)<k\le m/K}}
\lambda(J/k)\!
\sum_{\substack{a\mid D\\a<DKk/m}}\lambda(a).
}
\]
两个端点的严格性来自原条件 \(Sd<K\)。分组由实际余量唯一确定，且在对 \(n\) 或标签取平均之前已完成。

### 为什么跨门组可付

带内的 \(k\) 由 \(\ge X^\epsilon\) 的惰性素数生成，素因子重数至多 \(O_\epsilon(1)\)。用 \(m\asymp X\) 放宽两端后，固定其余素因子，只对最后一个素因子在指定比值区间内求倒数和。Chebyshev 界给
\[
\sum_{\substack{cX/(DK)<k<C_1X/K\\
                  P^-(k)\ge X^\epsilon}}\frac1k
 \ll_\epsilon\frac{1+\log D}{L}.
\]
这里的 \(k\) 仍限于惰性支撑。这个 \(1/L\) 是跨门窄带的节省。

固定真实 \(A,q,D,k\) 后，强制 \(Dk\mid m\)。若 \(k\) 与 \(Aq\) 共有素因子，该宏观素数必须整除实际非零标签差 \(h=(s-t)/9\)。每个 \(h\) 只有 \(O_\epsilon(1)\) 个这种素因子，直接数倍数并用 \(\tau(m)\) 上界，归一化后为低阶。余下强制模为 \(Dk/(A,D)\)，原素数窗换成进程指标后仍有长度尺度至少 \(X^{.001-o(1)}\)。

在该实际进程上，筛 \(p\) 的素性零根，再筛 \(m\) 在 \(\ell<X^\epsilon,\ \ell\nmid D\) 的惰性零根。后一个条件来自 \(D\) 是**完整**小惰性部分。删去整除 \(AqDkh\) 的例外素数后，两根互异。维数 \(3/2\) 的 Selberg 上界给每条窗
\[
\ll
\frac{X(A,D)(\log L)^C}{AqDk\,L^{3/2}}
+O(X^{1/5000}+1).
\]
真实两端点保留在进程计数中。因 \(Aq\ll X^{.499}\)、\(k\ll\sqrt X/L^B\)，且 \(D\le\exp(\sqrt L)\)，逐项加筛余误差仍为幂次低阶。[Nowak，Selberg 上界筛](https://arxiv.org/abs/math/0410010)

最后，用真范数商支付 \((A,D)\)。若 \(j^\#\) 是把 \(j\) 的惰性奇赋值补成偶数的整数，则 \(\sum_{j\mid A} b(A)/A\ll\sqrt L/j^\#\)，这里求和变量为原大小范围内的 \(A\)。展开共因子后，\(D\) 的额外乘法权在 \(\ell^a\) 上为
\[
W(\ell^a)=\sum_{j=0}^a\frac{\varphi(\ell^j)}{(\ell^j)^\#}.
\]
它的首个增量为 \(O(1/\ell)\)，后续增量至多 \(1\)。再乘内层绝对界 \(\tau(D)\)，惰性支撑的欧拉积仍只给
\(\sum_{D\le Y}\tau(D)W(D)/D\ll\log(2Y)\)。把这一预算与粗除子窄带相乘，再按实际目标点数及全部标签重数归一化，即得定理。

### 实际跨门控制

在同一个原生素数进程中，以下行满足 \(\max P(I)\le m/K\)，分裂部分为 \(20\,894\,525\)。小块 \(D=23\) 有奇赋值，且恰有一个粗除数组跨门，给 \(R_K=1\)。因此本轮支付的确实包含非零项。




输出为 `480711999821699 20894525 23 [111143] 1`。

剩余的障碍是：小惰性块没有奇赋值，或其高度超过本定理能支付的范围。此次删去的是一个明确子扇区，完整余项的符号和真布尔协方差仍未决定。全程只读。
The two end points retain the strict original cut. Previous scopes #1372 and #1378 remain in force.
