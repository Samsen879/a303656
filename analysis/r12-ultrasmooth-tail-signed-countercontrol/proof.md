**可以从全体平方自由高 lcm 余项中删去一个可量化的极光滑尾部。** 证明同时控制真实命中和原 Selberg 权下的均匀项，适用于同一个实际窗口。固定的 \(X^\epsilon\) 光滑截止则有反控：存在原权重同号的原生纯根族，其加权倒数质量为 \(\asymp1/\log X\)，但真实带符号余项为 \(-\Theta(X/\log X)\)。因此，倒数质量趋零不足以给出所需的删除误差。

### 1. 极光滑尾部的加权删除引理

沿用 #634 的原权重、不同数值标签 \(s,t\le2X\)、固定 \(J\) 及 \(B-s\equiv B-t\equiv4\bmod16\) 的实际单元。取任意 \(I=(l,r]\subseteq(X,2X]\)，记单元内整数数目为 \(N_B\)。令 \(m\) 遍历原权重支持的平方自由模数，\((m,J)=1\)，因此 \(m\le Z^2\le X^2\)。根分配记为 \(\sigma\)，共同根只计一次。定义
\[
R(\mathcal A)=\sum_{(m,\sigma)\in\mathcal A}
 W_h(m)\left(C_{m,\sigma}-\frac{N_B}{m}\right),
\qquad
S_Y(m)=\prod_{\substack{p\mid m\\p\le Y}}p.
\]
这里 \(C_{m,\sigma}\) 是同一真实窗口内按指定根分配的命中数。 [#634 的原权重和实际单元](https://github.com/Samsen879/a303656/pull/634/files)

固定 \(0<\eta<1\)，若 \(2\le Y\le X^{1-\eta/2}\)，则对**任意**只包含 \(S_Y(m)>X^\eta\) 的路由子集，
\[
\boxed{\displaystyle
 |R(\mathcal A)|\ll
 X(1+\log(2X))^{128}
 \exp\!\left(-\frac{\eta\log X}{4\log Y}\right).}
\]
此界对标签、窗口端点及筛截断一致。它甚至分别控制绝对加权命中项和绝对加权均匀项。特别地，给定 \(A>0\)，取
\[
Y\le \exp\!\left(\frac{\log X}{K_0\log\log X}\right),
\qquad K_0>\frac{4(A+128)}{\eta},
\]
即可删去该尾部，误差为 \(O(X/(\log X)^A)\)。若 \(Y\le(\log X)^B\) 且 \(B>0\) 固定，还可取幂次节省 \(X^{1-\alpha\eta/4+o(1)}\)，其中 \(\alpha=\min(1/2,1/(2B))\)。

**真实命中。** 原最优系数满足 \(|\lambda_d|\le1\)，故 \(|W_h(m)|\le3^{\omega(m)}\)。前一界直接来自正除子分解
\(\prod_{p\mid d}(1+g(p))V_{h,d}(Z/d)\le V_h(Z)\)。对一个实际命中，把 \(S_Y(m)\) 按两根分开，至少一侧乘积超过 \(X^{\eta/2}\)。逐个乘入该侧素数，首次越界就得到见证
\[
X^{\eta/2}<d\le X^{\eta/2}Y\le X,\qquad d\mid n-s\ \text{或}\ d\mid n-t.
\]
每个 \(d\) 在真实窗口内支付至多 \(2X/d\) 个整数。对平方自由、\(Y\)-光滑的 \(d\) 使用 Rankin 界，取 \(u=1/\log Y\)，得到见证目标数
\[
\ll X(1+\log Y)\exp\!\left(-\frac{\eta\log X}{2\log Y}\right).
\]
所需 Euler 乘积界为
\[
\prod_{p\le Y}(1+k p^{-1+u})\le e^{4ek}(1+\log Y)^k.
\]
由 \(\log(\lfloor Y\rfloor!)\) 得 \(\sum_{p\le Y}\log p/p\le2\log Y\)，再以 \(\log\zeta(1+u)\le\log(1+\log Y)\) 比较 \(p^{-1+u}\) 与 \(p^{-1-u}\) 即得。

在一个目标 \(n\) 上，每个模数至多有一个命中的根分配。绝对权重之和至多
\[
4^{\omega(|n-s|)}\,4^{\omega(|n-t|)}.
\]
两个余量在该单元内都非零。对上式的平方用 Hölder，再用 \(256^{\omega(v)}\le\tau_{256}(v)\)，得到全窗平方和 \(O(X(1+\log(2X))^{255})\)。对见证目标集使用 Cauchy–Schwarz，即得命中项的界。

**均匀项。** 每个模数的绝对路由权重至多 \(6^{\omega(m)}\)。用一个 \(d\mid S_Y(m)\)、\(d>X^\eta\) 的见证，写 \(m=dk\)，然后使用 \(\sum_{k\le X^2}6^{\omega(k)}/k\ll(1+\log X)^6\)。同一个 Rankin 乘积给出
\[
\ll X(1+\log X)^6(1+\log Y)^6
\exp\!\left(-\frac{\eta\log X}{\log Y}\right).
\]
当 \(Y\le(\log X)^B\) 时，改取上述固定 \(\alpha\)，Euler 乘积的对数为 \(O(Y^\alpha)=o(\log X)\)，即得幂次版本。整个删除引理只用正的绝对量，因此可与已证明带符号节省的选择块直接相加。

### 2. 分类后仍有什么，以及一个同号反控

对 \(m\asymp X\)，超过 \(X^\epsilon\) 的素数个数至多 \((1+o(1))/\epsilon\)。这个计数只限制核心大小。它无法保证 \(S_{X^\epsilon}(m)\le X^\eta\)。硬截断另给出精确的支撑门：至少存在 \(d\mid m\) 满足 \(m/Z\le d\le Z\)，才可能有非零权重。若只有一个大素数、辅因子至多 \(X^\eta\)，且 \(\theta+\eta<1\)，则 \(m\le ZX^\eta=o(X)\)，该类在 \(m\asymp X\) 带为空。

在光滑尾上，先以阈值 \(X^{\eta/2}\) 应用删除引理。仍满足 \(S_{X^\epsilon}(m)>X^\eta\) 的模数，必有 **超过 \(X^{\eta/2}\) 的乘积来自 \(Y<p\le X^\epsilon\)**。这部分需要新的估计。另有纯根分配、核心素数剩余类不符、以及所选乘积带之外的模数，均由各自的算术条件决定。

下面的反控达到每标签对的 \(X/\log X\) 尺度。固定 \(\epsilon>0\)，选偶数 \(K\ge4\) 且 \(1/K<\epsilon\)，令 \(\theta=1/2+1/(2K)\)。用固定标签 \(s=152=3^3+5^3,\ t=78152=3^3+5^7\)，取 \(J=432,\ B=220,\ I=(X,2X]\)。选 \(K\) 个不同的好素数 \(7\bmod12\)，指数均在 \(1/K\) 的充分小邻域，且 \(X<m\le2X\)。于是：

- 所有素数都小于 \(X^\epsilon\)。所有 \(K/2\) 元子积均低于 \(Z\) 一个固定幂次，所有 \(K/2+1\) 元子积均超过 \(Z\)。所以 \([d,e]=m\) 的支持恰由互补的两个 \(K/2\) 元子集构成。
- 每项 \(\lambda_d\lambda_e\) 都为正，且 \(W_h(m)\asymp_K1\)。所需的 \(V_{h,d}(y)\asymp\log y\) 可由固定模 \(4\) 的 Mertens 乘积得到。下界只使用 \(p\le y^{1/8}\) 的正 Euler 乘积。在按乘积归一化的子集分布中，\(\mathbb E\log d'\le 2\sum_{p\le y^{1/8}}\log p/p\le\frac12\log y\)，故至少一半质量落在 \(d'\le y\)。去掉固定禁用素数和至多 \(K\) 个额外素数只改变常数。这里 \(y=Z/d\) 有固定幂次下界。 [Languasco–Zaccagnini，固定模 Mertens 公式](https://doi.org/10.1016/j.jnt.2006.12.015)
- 选 \(K\) 个互不相交的窄指数区间，中心和为一。先选前 \(K-1\) 个素数，令积为 \(v\)，再在 \((X/v,2X/v]\) 选最后一个。前 \(K-1\) 个区间足够窄即可让最后一段落在其指定区间内。固定模 \(12\) 的素数定理给出 \(\asymp X/\log X\) 个模数：内层有 \(\asymp X/(v\log X)\) 个素数，各外层区间的倒数和有正常数上下界。 [固定模素数计数输入，式 (8)](https://www.sciencedirect.com/science/article/pii/S0022314X07000443)

把每个模数的素数全分给 \(n-s\)。由于 \(4\mid n-s\) 且 \(m\) 为奇数，命中需要 \(4m\mid n-s\)，而 \(0<n-s<2X<4m\)。所以这族的真实余项恰为
\[
-N_B\sum_m\frac{W_h(m)}m=-\Theta(X/\log X).
\]
该族的加权倒数质量趋零，但不能在 \(X/\log X\) 尺度上丢弃。这个下界只针对指定纯根族；完整余项可能在其他分配中发生抵消。

### 3. 同窗、同权的精确复验

下例在同一模数上验证空纯根与一个真实混合命中。两者具有相同的均匀项和同一个原 \(W_h(m)>0\)，但余项异号，绝对值相差 \(275634/607\) 倍。计算使用精确有理数。

Run `python replay.py`.
