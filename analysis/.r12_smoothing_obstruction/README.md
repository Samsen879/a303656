# Single-disk information cannot control a signed endpoint remainder

**只凭单圆盘格点估计、非负性和对角二阶矩界，正平滑无法补上 #197 的单侧相关误差。** 我构造了一个精确反控：它满足 #208 所用的逐坐标余类圆盘估计，保留真实 $3^c+5^d$ 标签及其重数，却能使窗口二阶矩较目标常数 $L$ 多出至少 $\pi^2/1296-o(1)$。这个障碍限于上述输入。使用两份格点的联合几何仍可能给出所需的相关估计。 [#197 冻结证明](https://github.com/Samsen879/a303656/blob/9fdecea0dffc32192dba31318407beedea1d32eb/analysis/r9_actual_gaussian_correlation/README.md) · [#208 冻结证明](https://github.com/Samsen879/a303656/blob/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile/README.md)

### 单圆盘输入的反控

取整数 $X\to\infty$，令 $Q=\operatorname{lcm}(1,\ldots,\lfloor(\log X)^{1/8}\rfloor)$，取 $Q$ 的整数倍 $H\sim X^{1/3}$，置 $Y_0=\lfloor X/4\rfloor$。对余量 $n\le Y_0$ 保留真实格点计数。对 $n>Y_0$，把每个模 $Q$ 坐标类 $(a,b)$ 的质量设为
$
\frac{\pi}{Q}\mathbf1_{n\equiv a^2+b^2\bmod Q}.
$
将 $Y_0$ 之后的整数分成长度 $H$ 的块。每对相邻块分别乘以 $1+\xi/2$ 和 $1-\xi/2$，每对使用一个独立对称符号 $\xi$。

对每个 $d\mid Q$ 和每个坐标余类模 $d$，任意完整 $Q$ 周期的未调制质量都是 $\pi Q/d^2$。完整块对的调制质量精确抵消，未完成块对的误差至多 $\pi H/(2d^2)$。因此，当 $Y\ge Y_0$ 时，单圆盘余类计数误差至多
$
\sqrt2\pi\frac{\sqrt{Y_0}}d+\frac{\pi}{2}
+\frac{\pi(Q+1+H/2)}{d^2}.
$
因 $Q=X^{o(1)}$、$H\sim X^{1/3}$，对充分大的 $X$，它统一不超过 $(\sqrt2\pi+1)\sqrt Y/d+\pi/2$。较小 $Y$ 使用真实圆盘计数。对角量级也保留了：周期范数核的平方均值由 #208 的高斯能量公式控制在 $4\prod_{p\le(\log X)^{1/8}}(1-1/p)^{-1}$ 以下，故修改部分的单标签平方和是 $O(X\log\log X)$，原样保留部分满足原对角界。这个构造是按 $X$ 定义的非负加权计数族，用于检验从有限窗口数据推出统一上界的逻辑。

现在仍用真实标签定义归一化求和。令 $J_X$ 计数满足 $3^c,5^d\le H/8$ 的短标签，则 $J_X/M\to1/9$。对每个完整块对，取第一块末尾、长度为 $Q\lfloor H/(2Q)\rfloor$ 的子窗。短标签的所有余量仍在第一块；任何正标签的余量都不会进入同一块对的第二块。因此该块对的符号在归一化和中的系数至少为 $(2M)^{-1}$ 乘以短标签的周期质量和。子窗长度是 $Q$ 的倍数，该质量和的平均恰为 $\pi J_X$。对子窗用 Jensen，再对独立符号取平方期望，得到
$
\liminf_{X\to\infty}\mathbb E_\xi\mathbb E_X U_\xi^2
\ge \frac14\left(\frac{\pi}{18}\right)^2
=\frac{\pi^2}{1296},
$
其中 $U_\xi$ 是调制产生的增量，$1/4$ 是这些子窗占实际窗口的极限比例。

未调制计数的二阶矩下极限至少为 $L$。对任意固定模数，前述一阶估计给出与 #208 相同的极限条件均值；条件期望收缩后取尽所有固定模数，得到 $L$。最后，正负符号配置的二阶矩平均恰为未调制二阶矩加上 $\mathbb E_XU_\xi^2$。所以存在确定的符号配置，使二阶矩超过 $L+\pi^2/1296-o(1)$。这说明单圆盘界即使在 #208 的整个小模范围内成立，也不足以控制平滑丢掉的平方质量。

### 实际 $V_X$ 所需的单侧输入

对真实高斯计数 $r$，令 $\lambda_s$ 为数值标签 $s$ 的重数，$N_X=\#\{n:X<n\le2X\}$。写
$
E_+(Y,h)=\sum_{1\le j\le Y}r(j)r(j+h)-c(h)Y,
$
其中 $c(h)$ 是 #197 的奇异系数。对 $s<t$，两个端点为 $Y_2=2X-t$ 和 $Y_1=(X-t)_+$。需控制的有符号量是
$
\boxed{\quad
\mathcal R_X=
\frac{2}{N_XM^2}\sum_{s<t}\lambda_s\lambda_t
\big[E_+(Y_2,t-s)-E_+(Y_1,t-s)\big].
\quad}
$

重标签对角、奇异主项和 $n=t$ 的原点贡献均可单独处理。用 #197 的初等阶数尾与标签归一化，这些项的归一化和趋于 $L$。因此，**对 #197 的该端点分解，定性所需恰为 $\limsup_X\mathcal R_X\le0$**。有限有效版本只需一个对 $\mathcal R_X$ 的显式单侧上界，允许跨位移和两端点抵消。沿用上一轮的增长模数 $T=\lfloor\sqrt{\log\log X}\rfloor$ 与分裂逆矩转移，一个足够的量级是 $\mathcal R_X\le\varepsilon(X)$，其中 $\varepsilon(X)=o((\log(2T))^{-1/2})$ 且余项显式可控。Chamizo 的逐位移绝对误差可以提供这种输入，但其数值乘数本轮仍保留为符号。 [Chamizo 定理 1.1](https://link.springer.com/article/10.1007/s00009-021-01959-3) · [#212 固定切片转移](https://github.com/Samsen879/a303656/blob/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60/analysis/r10_actual_sun_exception_density/README.md)


Run `python -B replay.py` for the separate actual finite-window controls. The weighted countermodel is not a counterexample for the arithmetic function itself. See also [#380](https://github.com/Samsen879/a303656/pull/380) for a better finite transfer once the actual mean-square error is bounded.
