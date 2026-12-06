# Aggregated actual two-prime correction and the fixed arithmetic model

在一个正体积的原生因子区间上，得到了**保留 \(b(m)b(a)\) 和 \(g=1\) 的聚合上界**。求和后，双素数筛的局部因子恰好归到此前的共享标签相位常数。留下的显式损失来自实际商进程的长度，因而可以量化这一路线与同时素数主项之间的距离。

### 聚合比较

沿用 #553 的目标切片、定向标签块、空掩码和归一化。取 \(Y=X^{9/20-\varepsilon}\)，其中 \(0<\varepsilon\le1/30\)。只考虑精确校正 \(k=a\ell r\) 中，四个指数
\[
\alpha=\frac{\log p}{\log X},\quad
\beta=\frac{\log q}{\log X},\quad
\lambda=\frac{\log\ell}{\log X},\quad
\zeta=\frac{\log a}{\log X}
\]
落在一个固定矩形 \(\mathcal R\) 的项。令
\(\mu=1-\alpha,\ \rho=1-\beta-\lambda-\zeta\)。要求矩形在原 \(p,q\) 带内，且 \(\zeta>0,\ \lambda>9/20-\varepsilon,\ \rho>\lambda,\ \rho-\mu>0\) 都有固定裕量。例如取 \(\varepsilon=1/40\)，四个区间分别取 \((.68,.69),(.101,.105),(.427,.430),(.010,.015)\)。

令 \(C_{\rm sh}=m_Hm_L\mathcal C/12\)，其中 \(\mathcal C\) 是此前包含完整互素局部因子的共享相位常数。记这一区间的实际扣除量为 \(\Delta_X(\mathcal R)\)。所得比较为
\[
\boxed{\displaystyle
0\le\limsup_X\Delta_X(\mathcal R)
\le \frac{C_{\rm sh}}{16}
 \int_{\mathcal R}
 \frac{8\alpha\rho}{(\rho-\mu)^2}\,
 \frac{d\alpha\,d\beta\,d\lambda\,d\zeta}
      {\lambda\rho\sqrt{\mu\zeta}} .}
\tag{1}
\]
去掉 \(8\alpha\rho/(\rho-\mu)^2\) 后的积分，是同一参数化下的**局部密度参考项**。它严格为正。这里没有把它当作实际素数对的渐近式。 [#553 的归一化与共享相位常数](https://github.com/Samsen879/a303656/pull/553/files)

### 两个真商如何进入平均

写 \(Z=qa\ell\)，原关系为 \(mp+h=Zr\)。去掉 \(q\mid h\) 的原余量共根例外后，完整 \(g=1\) 给 \((m,a)=1\)，且 \((m,Z)=1\)。所以
\[
r=r_0+mj,\qquad p=p_0+Zj,\qquad mp_0-Zr_0=-h.
\]
\(j\) 的区间由实际 \(X<n\le2X\) 与原高素数带的交集确定。名义长度是 \(X/(Zm)\)，其对数为 \((\rho-\mu)L+O(1)\)，其中 \(L=\log X\)。

固定一个低素数界 \(W\) 及其精度。对允许的低模类，在 \(j\) 上筛 \(p,r\) 同时为素数。好素数有两个不同禁根。普通 Selberg 分母为
\[
\frac{A_W}{2}(\log z)^2,\qquad
A_W=\delta_W^2
 \prod_{\nu>W}\frac{(1-1/\nu)^2}{1-2/\nu},
\qquad \delta_W=\prod_{\nu\le W}(1-1/\nu).
\]
取 \(z=\sqrt{X/(Zm)}/L^B\)。使用名义长度来选筛尺度，仍用实际区间长度计主项，所以边缘短纤维也保留。筛系数是 \(8/[A_W(\rho-\mu)^2L^2]\)。 [Nowak 的实际进程筛及非负 Tauberian 输入](https://arxiv.org/pdf/math/0410010)

低模平均可以精确合并。给定 \(m,a\) 的允许地址，\(j\bmod D\) 参数化线性方程模 \(D\) 的全部解。再对素数单位地址 \(p\equiv1\bmod4,\ r\equiv3\bmod4\) 求和，换元
\[
(m,a)\longmapsto (mp,qa\ell r)
\]
保持两条固定模布尔首项，因为 \(p\equiv q\ell r\equiv1\bmod4\)，且乘数在低模上为单位。两条原余量的相容门保留，所得恰是此前的相容布尔局部平均乘 \(\delta_W^2/4\)。这一步对每个实际 \(h\) 成立，无需令不同素数上的标签相位独立。

主长度项换回真实目标坐标，再对 \(b(m)/m\)、\(b(a)/a\) 使用固定模首项，分别给 \(K\sqrt L\,d\alpha/\sqrt\mu\) 和 \(K\sqrt L\,d\zeta/\sqrt\zeta\)。外层 \(q,\ell\) 的倒数和给 \(d\beta/2\) 和 \(d\lambda/(2\lambda)\)，高轴硬权给 \(\alpha\)。与筛系数合并并取 \(W\to\infty\)，得到 (1)。 [Balog–Wooley 的固定模布尔首项](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

删掉的坏行也可在求和后支付。对 \(m,a\) 的多项式尺度，以真布尔作权，整除给定素数 \(\nu\) 的平均比例为 \(O(1/\nu)\)；惯性行可用 \(\nu^2\mid m\) 或 \(\nu^2\mid a\) 加强。对 \(\nu\) 超过相应尺度四次方根的尾，直接用大素因子个数。对 \(h\) 则用 #553 的共享阶数估计。结合 Cauchy–Schwarz，这些尾是 \(O(W^{-c})+o(1)\)，足以吸收 \(A_W^{-1}\ll(\log W)^2\)。因此 (1) 使用的是聚合后的完整共享相位系数。 [#553 的阶数与坏行尾](https://github.com/Samsen879/a303656/pull/553/files)

余下的有符号门是：在这些**同一实际 \(j\) 窗口**内，对保留 \(b(m)b(a)\)、硬权和互素条件的素数对，估计其计数减去相应局部密度乘长度。上筛能控制该和的一侧，但付出了 \(8\alpha\rho/(\rho-\mu)^2\)。本轮没有得到这个差的符号，也没有据此把多项式深度的有限门换成真布尔主项。

## Exact normalization and signed model equivalence

**核对确认了 \(1/16\) 的参考归一化。** 上一轮的推导文字有一处需要修正：惯性素数轴的倒数和给 \(d\lambda/(2\lambda)\)，少乘或多除一个 \(\log X\) 都会改变主阶。上一轮显示的积分系数使用的是正确尺度。

另有一个有符号结论：把两个大惯性素数与两个同带分裂素数作对照，**任何固定模的单位密度模型都给出相同的主项**。在真实窗口上，即使保留 \(b(m)b(a)\)、完整 \(g=1\)、实际素数 \(q,\ell\) 和原硬权，该模型的有符号差仍趋于零。两条同时素性约束留下的真实差仍须估计。

### 有限模因子与归一化

令 \(D\) 是包含所需低位精度的固定模数，\(4\mid D\)，记 \(\delta_D=\varphi(D)/D\)。在 \(mp+h=qa\ell r\) 上保留小素数相容门，并令 \(p,r\) 取规定模 \(4\) 类型的单位地址。对固定 \(m,a\)，若局部互素门通过，线性方程在模 \(D\) 有 \(D\) 个未加单位限制的解，恰由 \(j\bmod D\) 参数化。

反过来，固定单位地址 \(p,r\) 后，
\[
(m,a)\longmapsto(u,v)=(mp,qa\ell r)
\]
是模 \(D\) 的双射，并保持两条布尔首项权，因为 \(p\equiv q\ell r\equiv1\bmod4\)。这里局部布尔权是固定模计数的首项系数。于是对每个实际 \(h\)，按 \(D^3\) 归一化的加权解数恰为
\[
\frac{\delta_D^2}{4}\cdot
\frac1D\sum_{u\bmod D}\beta_D(u)\beta_D(u+h)G(u,u+h),
\]
其中 \(G\) 是原活跃支撑、空掩码和低位互素门。该等式也包含碰根：若 \(\nu\mid h\) 且两条斜率都是单位，\(p=0\) 和 \(r=0\) 的禁根合成一个。 [Balog–Wooley 的固定模布尔首项](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

实际窗口归一化可逐项核对：

- 两高度块、两个奇指数限制和同模 \(16\) 支撑给标签对比例 \(m_Hm_L/32\)。同支撑对只在原切片的一半目标上活跃。
- 在活跃目标上，\(2,3,7\) 的布尔首项因子为 \(2,4/3,8/7\)。结合活跃比例和其余惯性因子，有
  \[
  \frac{K^2}{2}\left(2\cdot\frac43\cdot\frac87\right)^2
  \prod_{\substack{\nu\ge11\\\nu\equiv3(4)}}(1-\nu^{-2})
  =\frac83.
  \]
  所以共享相位系数是 \(C_{\rm sh}=m_Hm_L\mathcal C/12\)。
- 四条规定的素数模 \(4\) 类型各给 \(1/2\)。对 \(p,q\)，原对数权消去素数密度的对应对数；\(\ell,r\) 留下 \(1/\lambda\rho\)。按一个定向块积计一次，参考项确为
  \[
  \frac{C_{\rm sh}}{16}\int_{\mathcal R}
  \frac{d\alpha\,d\beta\,d\lambda\,d\zeta}
       {\lambda\rho\sqrt{\mu\zeta}} .
  \]
  \(r>\ell\) 已由盒子的固定裕量保证，无额外的 \(1/2\)。 [#553 的标签比例、活跃进程与局部系数](https://github.com/Samsen879/a303656/pull/553/files)

以下整数复验直接数模 \(121\) 的带权格点。把布尔首项权乘 \(11\)，单位权为 \(12\)，恰一阶赋值权为 \(0\)，零类权为 \(11\)。

The exact standalone counts are in `check.py`.

实跑输出为 `4944 [0, 6] 14520 175692000` 和 `1320 [0] 15840 191664000`。第二行核对了 \(m=a=1\) 纤维上的碰根，同时总数仍使用全部允许的 \(b(m)b(a)\) 首项地址。

### 有符号对照的边界

在同一个正体积因子盒中，记 \(T_-\) 为 \(\ell,r\equiv3\bmod4\) 的真校正计数，\(T_+\) 为 \(\ell,r\equiv1\bmod4\) 的真实分裂素数伴随计数。两者都保留 \(b(m)b(a)\)、原硬权和完整 \(g=1\)。第一类的低商被真布尔拒绝，第二类的低商被真布尔接受。

对每个固定 \(D\)，在有限单位地址上，
\[
(\ell,r)\longmapsto(-\ell,-r)\pmod D
\]
交换两个类型，并固定 \(\ell r\)、\(mp\)、\(qa\ell r\) 及全部目标和公因子门。它逐标签、逐 \(m,a,p,q\) 保持权重。因此，两类在**任意固定低模的乘积型筛主项**中精确等重。

这个等重也可转移到一个保留真实窗口的比较量。只把 \(p,r\) 的素性替换为固定模单位密度 \(1_{(v,D)=1}/(\delta_D\log v)\)，仍在实际整数商进程上求和，保留真实 \(q,\ell\) 素性。则两个符号的比较量之差为 \(o(1)\)。理由是 \(\rho-\mu\) 有固定正裕量，每条实际进程换长度的端点总误差为 \(o(1)\)；交换到真实目标坐标后，\(\ell\) 的两个相反单位类用固定模素数定理作分部求和。完整 \(\gcd(m,a)=1\) 在这一换序中保持。该结论按先固定 \(D\)、再令 \(X\to\infty\) 的顺序成立。

两种真实类型都有原生命中。取 \(X=10^9,\ t=1594448,\ s=32,\ q=13,\ a=1\)，保持同一个窗口和掩码：

| 类型 | \(n\) | \(p\) | \(m\) | \(\ell,r\) |
|---|---:|---:|---:|---:|
| 惯性校正 | 1910093620 | 1697953 | \(281=5^2+16^2\) | \(5659,6491\) |
| 分裂伴随 | 1894767556 | 1637693 | \(289=17^2\) | \(5861,6217\) |

两项都满足原硬带与 \(g=1\)。它们是有限控制，位于 \(a=1\) 层，不能用作正体积盒的下界。

因此，固定局部模型能核对归一化，却消去了这项真正需要的符号。尚未支付的是**同一实际窗口内，\(p,r\) 的同时素性相对于该模型的有符号误差**。本轮没有判定 \(T_+-T_-\) 的符号，也没有改变真布尔全局上界。

Run `python -I -S check.py`. Exact finite controls do not prove the asymptotic signed prime-pair error. The subband upper bound accounts for true prime-pair conditions while the signed model identity deliberately replaces only p,r by local unit density.
