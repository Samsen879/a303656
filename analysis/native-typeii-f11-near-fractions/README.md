# A near-neighbor fraction reduction for the native f=11 centered variance

Depends on #936, on its compatible interior D-cell, with a nonnegative envelope used only to bound the square. The result deletes far and same-prime frequency contributions to that bound; the genuinely signed near-neighbor term remains unestimated.

**在 #936 的 \(f=11\) 中心化平方中，可以支付全部同素数频率项，以及相距至少 \(X^{.030}/T\) 的跨素数频率，\(T\asymp H/c\)。** 具体地，在一个逐点覆盖真实 \(D\) 窗的非负傅里叶上界里，这些项合计为 \(O(HJ^2X^{-1/100})\)，其中 \(J=E/c\)。余下的是一个带原符号的近邻分数和。两枚真素数可以在真实窗口内产生非零交叉项，因此不能把这个剩项直接删除。 [#936 的 \(f=11\) 平方](https://github.com/Samsen879/a303656/pull/936/files) [#914 的实际指数盒](https://github.com/Samsen879/a303656/pull/914/files)

### 从实际读素数到频率

在 #914 的一个实际内窗矩形上，固定低模类 \(D=\rho+ct_0 z\)，其中 \(t_0\) 是包含 \(11\) 及原低模门的固定常数。该类中的真实 \(z\) 窗长度为 \(T\asymp H/c\)。门先在该低模类上施加。对每个读素数 \(\ell\)，实际条件 \(\ell\mid De+w\) 给出一个 \(z\bmod\ell\) 的根。由于 \(0<e<\ell\) 且 \(\ell\nmid wct_0\)，不同 \(e\) 给出不同的根。

令 \(g_{\rho,\ell}(z)\) 为该根上的原单侧质量，权为 \(B(e)\chi_4(\ell)/r\)，对真实伴随素数 \(r\) 求和。它是 \(\ell\)-周期函数。扣除其周期常数项后，记非零傅里叶系数为 \(A_\rho(a/\ell)\)。实际每类至多有 \(O(J)\) 个 \(e\)，Parseval 因而给出
\[
\sum_{\ell}\sum_{a=1}^{\ell-1}|A_\rho(a/\ell)|^2
\ll J(\log X)^C.
\]
原 \((D,w)=1\) 门仍乘在实际函数上。对中心化函数的**平方上界**，可先保留这一门再用非负性去掉它。周期常数项在每个低模类上由原 \(\chi_4(\ell)/(\ell r)\) 固定模素数平均支付。下面的估计作用于非零频率，独立于 #936 已支付的块均值。

### 支付远频率

将长度 \(O(T)\) 的整数盒卷积四次，再除以 \(T^3\)，乘固定常数并平移，得到非负权 \(\omega_\rho\)。它在真实 \(z\) 窗上逐点至少为 \(1\)，且
\[
|\widehat\omega_\rho(\xi)|\ll T(1+T\|\xi\|)^{-4}.
\]
这个权只用于平方的上界。窗外取原周期函数的延拓。

不同非零分数 \(a/\ell\) 的间距至少为 \(1/P^2\)，其中 \(P\le X^{.430}\) 是读素数上界。固定一条频率，对距离至少 \(X^\gamma/T\) 的其余频率求绝对核和，由间距与积分比较得到
\[
\ll T X^{-4\gamma}+P^2X^{-3\gamma}.
\]
再用 \(2|ab|\le |a|^2+|b|^2\) 和上述 Parseval 界。对全部 \(O(c)\) 个低模类求和后，远交叉项至多为
\[
\ll J(\log X)^C\bigl(HX^{-4\gamma}+cP^2X^{-3\gamma}\bigr).
\]
频率对角另为 \(O(HJ(\log X)^C)\)。在原盒中 \(HE\asymp X/g\)，因此
\[
\frac{cP^2}{HJ}=\frac{c^2P^2}{HE}\ll X^{.070}.
\]
取 \(\gamma=.030\)，吸收对数即得 \(O(HJ^2X^{-1/100})\)。同一素数上的不同频率相距至少 \(1/P\)，已全部落在远区。

剩余上界只需估计不同素数 \(\ell,\ell'\) 的**带符号**近邻和
\[
\sum_\rho
\sum_{\substack{\theta=a/\ell,\ \theta'=a'/\ell'\\
                 0<\|\theta-\theta'\|<X^{.030}/T}}
 A_\rho(\theta)\overline{A_\rho(\theta')}\,
 \widehat\omega_\rho(\theta'-\theta).
\]
等价的算术筛选是
\[
0<|a\ell'-a'\ell|_{\ell\ell'}<
\ell\ell'X^{.030}/T,
\]
其中 \(|\cdot|_m\) 是到 \(m\mathbb Z\) 的距离。这个核仍含同一低模类内的两枚真素数、逆元根和真实 Vaughan 权。当前没有证明近邻和的节省，也没有用平滑窗的远项估计替代原硬窗交叉项的恒等式。

### 内联原生复验

下面使用 #932 的 \(v=11\) 地址。三个实际 \(D\) 都通过窗口、硬带数值限和低模门。两枚读素数只在中间地址同时命中。除去两侧固定的正权后，硬窗中心化交叉项精确为 \(2444848034/2444946941\)。另外，两枚读素数确实承载行列式为 \(1\) 的异素数频率对。

