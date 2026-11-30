**固定幂截断的双惯性修正有显式主常数。** 对任意固定 \(\alpha\in(1/3,1/2)\) 和固定条件模数 \(Q\)，在两条原生切片上，修正与真两平方计数有同一个条件首矩轮廓，比例为
\[
\boxed{\displaystyle
\kappa_\alpha=\frac14\int_0^{1-2\alpha}
 \frac{\log((1-t-\alpha)/\alpha)}{(1-t)\sqrt t}\,dt.}
\]
例如 \(\kappa_{2/5}\approx0.06573376547\)。这个常数来自实际的真两平方商、两个素数约束和硬窗端点。 [原生窗口与核心](https://github.com/Samsen879/a303656/pull/1071)

### 固定模条件首矩

记 \(L=\log X\)、\(z=X^\alpha\)，\(K\) 为 Landau–Ramanujan 常数。令 \(C_z(m)\) 计数
\[
m=apq,\qquad z<p<q,\quad p,q\equiv3\bmod4,\quad b(a)=1.
\]
对充分大的 \(X\)，\(z^3>2X\)，所以对 \(0<m\le2X\) 这个分解至多一个。固定 \(48\mid Q\)，令 \(\beta_Q(s)\) 是真两平方数在模 \(Q\) 的归一化密度。对所有 \(0\le h\le X/2\) 和 \(s\bmod Q\)，一致有
\[
\sum_{\substack{X-h\le m\le2X-h\\m\equiv s\ (Q)}} C_z(m)
=\frac{KX}{Q\sqrt L}\,\kappa_\alpha\beta_Q(s)
 +o_{\alpha,Q}(X/\sqrt L).
\tag{1}
\]
\(Q\) 可以保留固定的素数幂及分裂素数坐标。 [两平方数的固定级数计数](https://doi.org/10.4153/CJM-2000-029-6)

**实际素数窗。** 固定 \(a,p\)，则 \(q\) 在
\[
\left[\frac{X-h}{ap},\frac{2X-h}{ap}\right]\cap(p,\infty)
\]
内。对固定的单位类 \(q\bmod Q\)，令 \(t=\log a/L\)、\(u=\log p/L\)。在区域 \(t>0,\ u>\alpha,\ 2u+t<1\) 的任意紧子集上，固定模素数定理给出 \(q\) 的计数
\[
(1+o(1))\frac{X}{\varphi(Q)\,apL(1-t-u)}.
\]
误差对 \(h\le X/2\) 一致，因为两个实际端点同阶，差为 \(X/(ap)\)。全区的上界是 \(O_\alpha(X/(apL))\)：只要窗口非空，上端至少为 \(X^\alpha\)。边 \(2u+t=1\) 附近可能发生 \(q>p\) 的截窗，先用该上界支付固定宽度的边带，再令宽度趋零。\(t\) 接近零的部分由 \(\sum_{a\le X^\delta}b(a)/a\ll 1+\sqrt{\delta L}\) 支付。 [固定模素数定理](https://arxiv.org/abs/1802.00085)

**保留两个素数余类。** 固定商余类 \(a_0\bmod Q\) 及素数余类 \(v,w\in(\mathbb Z/Q)^\times\)，其中 \(v,w\equiv3\bmod4\)。只在 \(a_0vw\equiv s\bmod Q\) 时计入。分部求和给出商的归一化对数测度 \(K\beta_Q(a_0)\,dt/(Q\sqrt t)\)，以及 \(p\) 在指定余类中的倒数测度 \(du/(\varphi(Q)u)\)。连同 \(q\) 的计数，得到内层积分
\[
\int_\alpha^{(1-t)/2}\frac{du}{u(1-t-u)}
=\frac{\log((1-t-\alpha)/\alpha)}{1-t}.
\]
最后，\(vw\equiv1\bmod4\)，而 \(\beta_Q\) 在乘以这样的模 \(Q\) 单位时不变。这可逐素数幂核对，包括非单位余类。每对 \(v,w\) 唯一确定 \(a_0=s(vw)^{-1}\)，可用的 \(v,w\) 各有 \(\varphi(Q)/2\) 个，所以余类求和恰给
\[
\frac1{\varphi(Q)^2}
\sum_{v,w\equiv3\ (4)}\beta_Q\bigl(s(vw)^{-1}\bigr)
=\frac14\beta_Q(s).
\]
这一步是在真实 prime 计数之后求和，保留了全部目标同余约束。它给出 (1) 及常数中的 \(1/4\)。

作为平方根边界的检查，令 \(\varepsilon=1-2\alpha\downarrow0\)，直接展开积分得
\[
\kappa_\alpha\sim \frac23\varepsilon^{3/2}.
\]

### 对中心化余项的含义

在原窗口上令 \(E_z=\sum_h C_z(n-h)\)、\(R=\sum_h b(n-h)\)。可取完整核心或此前的双支撑块，保留两条轴与标签重数。由逐标签一致的 (1) 和真两平方首项，
\[
\|P_QE_z-\kappa_\alpha P_QR\|_\infty=o_{\alpha,Q}(L^{3/2}).
\tag{2}
\]
所以对所有固定 \(Q\)，\(E_z-\kappa_\alpha R\) 的条件首矩都低于主阶。下一步若要分离这两个真实计数，必须估计它们的正交剩余或混合相关。

修正自身则有严格的固定模中心化下界。取 \(Q=48\) 和双支撑块，并写 \(\Lambda=K/(\log3\log5)\)。新增模 \(7\) 的真实首矩能量，由 (2) 等于真布尔块相应能量的 \(\kappa_\alpha^2\) 倍。因此
\[
\liminf_{X\to\infty}
  \frac{\|(I-P_{48})E_z\|_2^2}{\Lambda^2L^3}
\ge \kappa_\alpha^2
\begin{cases}
67/23814,&r=10,\\
1/294,&r=14.
\end{cases}
\]
这是实际整数修正计数的下界，来源是遗漏的固定模 \(7\) 坐标。它未证明扣除增长模数后仍有正的算术剩余。

### 内联复验

取 \(X=4096,\alpha=2/5\)。代码分别从真平方坐标后枚举 \(a,p,q\)，以及从余量反查大惯性素因子。随后在原生双支撑块上计算真实模 \(336\) 直方图，并检验非单位余类也满足主项所用的乘法不变性。


Run `python3 -I -S -B replay.py` to verify exact two-prime/cofactor controls and the numerical integral.
