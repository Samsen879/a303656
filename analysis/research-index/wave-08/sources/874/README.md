对原短线的实际左右端点，得到了**高轴素数平均下的有符号取整抵消**。慢相位 \(X/(pdq)\) 保留在双线性和内，无需对整段高素数带作全变差估计。该结论可处理完整的 \(g=1\) 门和固定同余布尔门。剩余困难是两条真正的两平方指示在商点上的联合波动。

### 端点抵消

写 \(h=(t-s)/4\)，固定原低带素数 \(q\)，并令 \(d\le X^{1/8}\)、\((d,q)=1\)。对一条分支 \(k\equiv a\bmod d\)，商地址满足 \(kq\equiv h\bmod p\)。这里 \(a\) 可依赖 \(q,d\)，对移动的 \(p\) 只允许在固定低模的各个类上分别选择。令 \(Y\) 为实际左或右端点，\(C_Y=(Y-t)/4\)。逆元互反把端点相位精确写成
\[
\theta_Y(p)\equiv
\frac{(aq-h)\bar p}{dq}-\frac{C_Y}{pdq}\pmod1.
\tag{1}
\]

设 \(p\) 取原高带与任一子区间 \(J\subseteq(P,2P]\) 的交，并可限制在一个固定低模的单位类。若 \(q\nmid h\)，则对 \(1\le |j|\le X^{1/160}\)，有
\[
\sum_p (\log p)e(j\theta_Y(p))
\ll P X^{-1/200}.
\tag{2}
\]
常数对 \(q,d,a,h,Y,J\) 一致，可依赖固定低模。对每条分支，令 \(R_{p,q,d,a}\) 为**实际左右端点的取整差减去进程长度主项**。由加权 Erdős–Turán 不等式，两端的分数部均值都可换成 \(1/2\)，故
\[
\boxed{\displaystyle
\left|\sum_p\frac{\log p}{\log X}\,R_{p,q,d,a}\right|
\ll \frac{P}{\log X}X^{-1/250}.}
\tag{3}
\]
这条界保留了边界正好落在商点上的情况。 [Erdős–Turán 的均匀分布不等式](https://www.renyi.hu/~p_erdos/Erdos.html)

### 慢相位怎样进入证明

对 (2) 用 Vaughan 恒等式，两截断均取 \(X^{1/20}\)。把固定低模并入周期 \(M\asymp dq\)。\(q\nmid jh\) 保证逆元字符在 \(q\) 分量上非平凡。

- **第一型。** 小因子至多 \(X^{1/10}\)。完整周期的均值为 \(O(1/q)\)，因为 \(q\) 分量的完整逆元和是 \(-1\)。先扣去这个均值，再对慢相位分部求和。每个小因子的误差为 \(O(M+|j|X/P)\)，另有周期均值项。求和后，这些项在原指数范围均为幂次小量。
- **第二型。** 在双变量块 \(U V\asymp P\) 上交换两轴，使 \(V\ge U\)，于是 \(U\gg X^{1/20}\)、\(V\gg\sqrt P\)。把 \(v\) 轴切成长度 \(B=\lfloor M X^{-1/40}\rfloor\) 的短块。在每块内冻结慢相位，逐项误差
  \[
  O\!\left(\frac{|j| X B}{P d q V}\right)
  \ll X^{-3/160},
  \]
  因为原高带满足 \(PV\gg X\)。同时冻结由 \(uv\in J\) 确定的 \(u\) 区间，边缘项相对至多 \(O(B/V+1/U)\)。接着对每块用 Cauchy–Schwarz，仅在平方和中补齐整个模 \(M\) 周期。逆元换元后，完整正交关系要求匹配的 \(u\) 至少模 \(q\) 相同，因此相对上界为
  \[
  O\!\left(\left[\frac MB\left(\frac1U+\frac1q\right)\right]^{1/2}\right)
  \]
  乘对数因子。这一项节省 \(X^{-1/80}\)。原带上 \(B/V\ll X^{-1/30}\)，所以边缘也可支付。去掉高次素数幂后得到 (2)。

关键是只在短块内冻结 \(C_Y/(pdq)\)，只在平方和中补齐周期。端点本身不需要移动。用前一轮的原生样本 \(X=1728000,\ t=19808,\ s=32,\ p=21433,\ d=7\) 核对 (1)，两端相位与直接 CRT 完全一致。\(q=17,a=5\) 的左右分子分别为 \(194509,2313036\)，共同分母为 \(2550527\)。

### \(g=1\) 已可付，真布尔权仍须另估

当 \(p\nmid h\) 时，商同余保证 \(p\nmid k\)，所以有精确等式
\[
\gcd\!\left(k,\frac{kq-h}{p}\right)=\gcd(k,h).
\]
故完整的 \(g=1\) 门可对 \(h\) 的除子作 Möbius 展开，各分支独立于移动 \(p\)。小除子并入 (3)。大除子 \(d\mid h\) 直接用实际进程上界 \(O(X/(pqd)+1)\)，再用 \(\tau(h)=X^{o(1)}\)。原归一化下，截在 \(X^{1/8}\) 的大除子损失为 \(O(X^{-1/8+o(1)}+X^{-1/10+o(1)})\)。\(p\mid h\) 或 \(q\mid h\) 的原余量共根例外仍按先前的倍数预算支付。

更一般地，(3) 可线性汇总固定同余门和成长的除子分支。若每个低轴素数的分支系数绝对和至多 \(X^{1/10+1/500}\)，原归一化中的端点误差仍为 \(o(1)\)。这比单独对每条分支支付 \(O(1)\) 的预算略宽。

未付的是在同一个实际商点 \(k\) 上的
\[
b(k)\,b\!\left(\frac{kq-h}{p}\right)
\]
与其有限同余描述之差。这个乘积在一条商进程内变化，不能提出求和后乘 (3) 的取整误差。此次证明的是几何端点项的有符号抵消，并恢复了完整商互素门，尚未证明真实布尔中心化余项的符号或改进全局常数。

Run `python -I -S check.py` for the original exact phases and gcd identity. The analytic bound averages geometric floors with congruence indicators; it is not a theorem about the full product of the true two-square Booleans, whose fluctuations must be estimated separately.
