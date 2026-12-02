# Keep actual entering-height weights in the Gaussian projection and signed test

**得到一个把真实原始二阶矩和有符号首矩合并的有限窗投影。** 它保留每个标签的实际进入高度，因而参考模数内的二阶主项和一次测试都无需付有限指数到最终周期的误差。它也明确隔离了两道增长障碍：冻结的移位估计常数，以及只凭 Haar 低尾转移时的全模数窗口成本。本轮没有降低 #1629 提出的 \(2^{2^{328}}\) 门槛。

### 用实际高度构造参考轮廓

令 \(I=(X,2X]\)，\(A_X f=X^{-1}\sum_{n\in I}f(n)\)，仍用 \(V_X=(\pi M_X)^{-1}\sum_s r_2(n-s)\)。以下每个和都保留指数标签重数。设 \(K_q\) 为模 \(q\) 的归一化平方格点核。对实数 \(u\in I\)，定义
\[
H_u(a)=\frac1{M_X}\sum_{s\le u}K_q(a-s),\qquad
J(a)=\frac1X\int_X^{2X}H_u(a)\,du.
\]
记 \(\ell_s=(2X-s)_+-(X-s)_+\)。因此 \(J\) 就是以 \(\ell_s/(XM_X)\) 加权的**有限实际标签**卷积。

记 \(c_d(h)\) 为 Ramanujan 和，\(\omega_2(d)=1,0,4\) 分别对应 \(d\) 为奇数、\(d\equiv2\bmod4\)、\(4\mid d\)，并置
\[
T_q(h)=\sum_{d\mid q}\frac{\omega_2(d)c_d(h)}{d^2}.
\]
CRT 与 Parseval 给出精确恒等式
\[
\frac1X\int_X^{2X}\|H_u\|_{2,q}^2\,du
=\frac1{XM_X^2}\sum_{s,t}\ell_{\max(s,t)} T_q(s-t)
=\|J\|_{2,q}^2+\frac1X\int_X^{2X}\|H_u-J\|_{2,q}^2\,du.
\]
关键是**左侧使用 \(\ell_{\max(s,t)}\)**，与真实移位计数的两个端点完全匹配。直接使用 \(\|J\|^2\) 会把它换成 \(\ell_s\ell_t/X\)，漏掉最后的非负高度方差。若 \(B_X=\#\{s>X\}\)，这笔高度方差至多
\[
4\Bigl(\sum_{d\mid q}d^{-1}\Bigr)(B_X/M_X)^2,
\]
因为只在 \(X\) 之后进入的标签能改变 \(H_u-J\)，且 \(\|K_q\|_2^2\le4\sum_{d\mid q}d^{-1}\)。 [真实移位端点](https://raw.githubusercontent.com/Samsen879/a303656/9fdecea0dffc32192dba31318407beedea1d32eb/analysis/r9_actual_gaussian_correlation/README.md) · [本原 Gauss 权重](https://raw.githubusercontent.com/Samsen879/a303656/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile/README.md)

### 给遗漏层和有符号项分别计价

取 \(q_0\) 为原阶截点模数，令 \(q=q_0^2\)。这条证明允许 \(q\) 是 \(q_0^2\) 的任意倍数。定义
\[
R_{\rm miss}(q_0)=\sum_{b\nmid q_0}\frac1{b\,\operatorname{ord}_{b/3^{v_3(b)}}3},
\qquad S_C=\prod_{p\le C^2}(1-1/p)^{-1},\quad C=\log X.
\]
对 \(C\ge9\)，真实异值标签对的遗漏绝对主项，按 \(\ell_{\max(s,t)}/(XM_X^2)\) 加权后，至多为
\[
\boxed{\quad
128R_{\rm miss}(q_0)+\frac{512S_C}{C}
+\frac{15360}{w}+\frac{256S_C}{wC}.
\quad}
\]
推导如下。对每个非零偶差 \(h\)，真实移位主系数除以 \(\pi^2\) 等于 \(\sum_{d\ge1}\omega_2(d)c_d(h)/d^2\)。由 \(c_d(h)=\sum_{b\mid(d,h)}b\mu(d/b)\)，遗漏绝对值至多
\[
4\sum_{b\mid h}\frac1b\sum_{j:\,bj\nmid q}j^{-2}.
\]
若 \(b,j\mid q_0\)，则 \(bj\mid q\)。因此只需支付 \(b\nmid q_0\) 或 \(j\nmid q_0\) 两类。第一类用原生实际同余计数 \(16(1/\operatorname{ord}_{b/3^{v_3(b)}}3+2/C)\)。对含 \(p>C^2\) 的 \(b\)，逐个真实非零 \(h\) 的倒数和至多 \(2S_C/C\)，用 \(\sum_{p\mid h,p>C^2}1/(p-1)\le1/C\) 即得。第二类用 \(j>w\) 及 \(\sum_{j>w}j^{-2}\le1/w\)。所有 \(b\) 的无截点阶加权和由原累计界积分得 \(<240\)。加总即得框中式子。这个界的有限盒项为 \(O(S_C/C)\)，没有 \(U/C\) 和 \(1/U\) 的平衡步骤。 [原生同余计数与阶累计输入](https://raw.githubusercontent.com/Samsen879/a303656/27496280c675f3af9ed72a1aeb078505c6a8a8a2/analysis/multiplicative-order-double-exponential-threshold/README.md)

对任意绝对值至多 \(1\) 的 \(q\)-周期测试 \(\phi\)，实际格点的两个圆盘端点直接给出
\[
\bigl|A_X[\phi(V_X-J)]\bigr|
\le256(qX^{-1/2}+q^2/X).
\]
面积项恰好是 \(J\)，余下只有铺格和实际周期计数误差。取 \(\phi=\mathbf1_{n\equiv r(216)}(1-J/t)_+\) 就支付有符号软阈值测试，实际切片再乘 \(X/N_r\)。取测试 \(J/\|J\|_\infty\) 并展开平方，则 \(A_X(V_X-J)^2\) 可由**移位误差、等值标签账、上述遗漏层、高度方差及 \(2048(q^2/\sqrt X+q^3/X)\)** 上界。等值标签保留其实际原始和，并可扣除有限谱中已包含的 \(T_q(0)\) 项。这里所有面积项与一次测试读同一份有限标签测度。

### 为什么该分解还不能去掉一层指数

1. **冻结原始估计仍须更换。** 即使首矩、谱尾和铺格成本全部免费，仅保留现有正误差包络 \(10^{30}2^{10\cdot2^{257}}X^{-1/32}\)，要把这一项压到 \(1\) 以下，就已要求 \(\log_2 X>320\cdot2^{257}\)。这是对使用该正误差包络的证明门槛，不是对实际例外现象的下界。 [冻结原始误差项](https://raw.githubusercontent.com/Samsen879/a303656/27496280c675f3af9ed72a1aeb078505c6a8a8a2/analysis/multiplicative-order-double-exponential-threshold/README.md)
2. **低值质量仍须有结构。** 如果只知道低值事件的 Haar 比例 \(\le B\)，且切片的 \(N_r\) 个目标在 \(m=q/216\) 中都是不同地址，则其可能的实际比例恰可达到 \(\min(1,\lfloor Bm\rfloor/N_r)\)。要保证固定的 \(B+\epsilon<1\)，这类信息需要 \(N_r\) 达到模数尺度。阶截点模数包含 \(\operatorname{lcm}(1,\ldots,w)\ge2^{w-1}/w\)，下界来自最大的 \(\binom{w-1}{j}\) 整除该最小公倍数。上面的 \(J\) 分解消掉了有符号首矩的最终周期误差，但尚未给出 \(J\) 的实际低值事件在稀疏地址上的分布。 [原切片 TV 障碍](https://raw.githubusercontent.com/Samsen879/a303656/376fa9986285fa1a6bc3cbc0725478ebe3096f89/analysis/effective-real-window-all-216-class-bounds/README.md)

### 原生精确控制

取 \(X=65/2,\ q=144\)，保留 12 个标签，包括两次出现的 \(28\)。以下省略共同 \(M_X^{-2}\) 因子，用逐高度格点核与逐对 Ramanujan 和两条路径核对恒等式。高度方差严格为 \(5432/7605\)。

Run `python3 -I -B verify.py`.

```text
12 2 485941/3510 7595/234 186008/1755 6284641/45630 5432/7605
```

这次可交接的是一个无需最终周期对账的真实主矩分解，以及两条有明确量词的增长障碍。要跨过双指数，剩下的目标是更小的**实际移位误差**和能在稀疏物理窗上读取低值集合的结构估计。
