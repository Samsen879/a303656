# 有限高度零点和里的高次幂

## 1. 原两族中的一个充分条件（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

固定 [SPLITVARIANCE §1](SPLITVARIANCE.md) 的整数 $j\ge256$，$X=2^j,\ V=\log X$。仍取所有有序正奇数 $u,v$ 满足 $P=uv,\ 2P^3>X,\ m=[u,v]<X$，记 $b=P\varphi(m)$。只用本行三元组 $(m,u,v)$ 的上述两个域，依次称 $K,L$。它们的次数为 $b,2b$，$m>1$。设
$$
 \delta=1/40,\quad a=4j,\quad T=2048j,\qquad
 \nu(dt)=\frac a\delta\mathbf1_{[-\delta/(2a),\delta/(2a)]}(t)\,dt.
$$
用对数坐标卷积，作权及其 Mellin 变换
$$
 \begin{split}
 w(e^t)&=(\mathbf1_{[-\delta/2,\log2+\delta/2]}*\nu^{*a})(t),\\
 W(s)&=\frac{e^{(\log2+\delta/2)s}-e^{-\delta s/2}}{s}
       \left(\frac{\sinh(\delta s/(2a))}{\delta s/(2a)}\right)^a .
 \end{split}                                                       \tag{1929}
$$
$0\le w\le1$，在 $[1,2]$ 等于 1，在 $(e^{-\delta},2e^\delta)$ 外为零。记 $\rho=1/2+i\gamma$ 并按重数取非平凡零点，以下实数只读两种有限和，
$$
 \begin{split}
 Z&=\frac1{2b}\sum_{\rho\text{ of }L,\ |\gamma|\le T}X^{i\gamma}W(\rho)
       -\frac1b\sum_{\rho\text{ of }K,\ |\gamma|\le T}X^{i\gamma}W(\rho),\\
 H&=\frac1{\sqrt X}\sum_{l\ {\rm prime},\ r\ge2}
   w(l^r/X)\left(\frac{c_K(l^r)}b-\frac{c_L(l^r)}{2b}\right),\qquad
 \alpha=\frac{XW(1)+W(0)}{2b\sqrt X}.                              \tag{1930}
 \end{split}
$$
$c_E$ 为 $-\zeta_E'/\zeta_E$ 的 Dirichlet 系数。**$H$ 包括分歧项**。§2 说明只需 $l<(3X)^{1/3}$，没有读 $X$ 附近的一次素数。$Z,H,\alpha$ 隐含 $j,u,v$ 下标。

**定理。** 在开头假设下，有限段 [AXISCOUPON (1875)](AXISCOUPON.md) 满足 $\mathfrak G_{\rm ax}\le .0081$，再加上对每个 $j\ge256$
$$
         \boxed{\quad \sum P(Z-H)_+^2\le .99 V^2 X^{1/4}\quad}     \tag{1931}
$$
就推出原 (12)、(N)、LP，加 A2、V 得 [REPORT §3.1](REPORT.md) 的密度结论。若只想比较两个总数，(1931) 可换为较强的
$$
    \sum P Z_+^2\ \le\ .99 V^2 X^{1/4}
                 +\sum P(H-\alpha-X^{-7})_+^2 .                  \tag{1932}
$$
(1931)、(1932) 都未证。若把 (1932) 右侧第二项删掉，即使完全接受开头的 GRH，剩余不等式在**每个** $j\ge256$ 都错，见 §4。只扣未分歧奇素数幂的版本也错。

本篇新的 GRH 使用在 (1930) 及下文 (1934)–(1936) 的实际两族 $(m,u,v)$ 和 §4 的两族 $(1,1,1)$。(1914) 以前的付款照 SPLITVARIANCE §1 的域清单，包括 EXACTSIEVE 的两族 $(m_a,Ca,Ca)$ 或第一族 $([60,m_a],Ca,Ca)$，PLAINPOWER (1526) 的两族 $(C,C,C),(Ca,C,C)$ 或第一族 $([60,Ca],C,C)$，及单独第一族 $(1,1,1)$。所用显式公式、二次子扩张消去、(492) 都是本分支内的证明。

## 2. $H$ 的精确输入

设 $\mathfrak p$ 遍历 $K$ 上方的素理想，$N\mathfrak p=l^{f_{\mathfrak p}}$。由 [SPLIT (5)](SPLIT.md) 逐项有
$$
 \frac{c_K(l^r)}b-\frac{c_L(l^r)}{2b}
  =\frac{\log l}{b}\sum_{\mathfrak p\mid l,\ f_{\mathfrak p}\mid r}
        f_{\mathfrak p}
   \begin{cases}
    1/2& l=2,\\
    1& l\equiv3\bmod4,\ r\ {\rm odd},\\
    0&\text{其它}.
   \end{cases}                                                     \tag{1933}
$$
特别是所有项非负，奇素数平方没有贡献，$l=2$ 只读 $r=j,j+1$。$l\mid30m$ 也可直接按此式算。对 $l\nmid30m$、$l\equiv3\bmod4$、奇数 $r$，系数是 $\log l$ 乘以下三个条件的指示量
$$
        m\mid l^r-1,\qquad
        9^{(l^r-1)/u}=25^{(l^r-1)/v}=1\bmod l .
$$
事实上 $K$ 的积幂基在这里判别式可逆，在 $\mathbb F_{l^r}$ 中有一套根则有全部 $b$ 套，没有则一套也没有。模 $l$ 的代数到此域的映射个数恰为 (1933) 中的剩余次数和。对 $l=2$ 亦适用这项根的检验，$9,25$ 都等于 1，系数是 $\tfrac12\log2$ 乘 $m\mid2^r-1$ 的指示量。

即使在分歧处，若写 $m=l^e m_0,\ l\nmid m_0$，非零项仍必须有 $m_0\mid l^r-1$。因为 $T^{m_0}-1$ 模 $l$ 可分，$m_0$ 次本原根的阶在剩余域中不变。在同一 $l^r$ 上，$u,v$ 各有至多 $j\tau(l^r-1)$ 种，$m$ 随之确定。由 [PRIMEINDEX (514)](PRIMEINDEX.md) 用 $j+2$，在 $j\ge 2^{1000000}$ 时所有支撑上的 $(l,r,u,v)$ 共至多
$$
   (3X)^{1/3}(j+1)j^2(4X)^{2/100000}<X^{.334}.
$$
这个稀疏界只说明校正项所需的行数。对任意 $j\ge256$，(1933) 的有限求和不需要它。

## 3. 截断与充分性

(1929) 的变换由卷积直接给出，$W(0)=\log2+\delta<1$，$W(1)\le2e^\delta-e^{-\delta}<1.077$。把最先一次均匀卷积和指示函数写成两段线性肩，此后都是平移的平均。于是 [SPLIT §§3.2–3.3](SPLIT.md) 的反演有效。具体地，先对一段肩用该节的 $s^{-2}$ 矩形闭合，其他平移总量至多 $\delta/2$，平移后在 $\Re s=2$ 的变换仍由 $10^4 a/(1+|\Im s|^2)$ 控制，可用同一节的逐对积分上界取平均。因 $m>1$ 且 $m$ 奇，两域都全虚，归一化 Gamma 导数抵消。写 $A$ 为 (1930) 中 $H$ 的求和式只取 $r=1$ 所得。由 (7)，再对本行两族 $(m,u,v)$ 使用 GRH，
$$
 A+H=\alpha+Z+\epsilon,\qquad |\epsilon|<X^{-7}.                    \tag{1934}
$$

为证误差界，按 SPLIT §2.3，$K$ 的零点为 $L$ 的零点子多重集，在对称截断外每个 $L$ 零点的系数模为 $1/(2b)$。代入 (8) 的 $\beta=1,\ s_0=3/2$，用 $b<X^3,\ c_{\rm SPLIT}\le15$ 得
$$
    \frac1{2b}\sum_{\rho\ {\rm of}\ L}\frac1{1+\gamma^2}\le 2V.
$$
对 $|\gamma|\ge T$，指示函数变换模至多其在 $1/2$ 的值 $<2$，均匀卷积的每个因子用分子的两指数模估计，得到
$$
 |W(1/2+i\gamma)|\le 2\left(\frac{3a}{\delta|\gamma|}\right)^a
                 \le 2 X^{-8}\frac{T^2}{\gamma^2}.
$$
因为 $3a/(\delta T)=480/2048<1/4$。误差至多 $8VT^2 X^{-8}<X^{-7}$，后式在 $j=256$ 成立，此后 $j^3 2^{-j}$ 递减。

每颗 (1911) 的素数在 $A$ 中付至少 $V/\sqrt X$。$N_{uv}$ 还要求 $p<2P^3$，此处在上界中放掉。用 [HIGHDEGREE (1708)](HIGHDEGREE.md) 的 $m/\varphi(m)<j$，(1912) 两支都有
$$
 \alpha\sqrt X<.54X/b<V B_{uv},\qquad
 \frac V{\sqrt X}(N_{uv}-B_{uv})_+\le (Z-H)_++X^{-7}.              \tag{1935}
$$
而 $\sum P\le X^4$，故 (1931) 按平方和三角不等式得
$\frac V{\sqrt X}\sqrt{{\cal E}_j}\le\sqrt{.99}\,V X^{1/8}+X^{-5}<V X^{1/8}$。
这就是 (1914) 第一行。又 $A,H\ge0$，故 $Z_+\ge(H-\alpha-X^{-7})_+$。当 $Z>H$ 时 $Z^2-H^2\ge (Z-H)^2$，另一种情形右边只需 0，故
$$
 (Z-H)_+^2\le Z_+^2-(H-\alpha-X^{-7})_+^2.
$$
这证明 (1932) 的充分性，不要求零点之间或同一域内有概率独立性。

## 4. 不能删去幂项的两个原因

**2 的幂。** 取 $m=u=v=X-1$，本行 $b\ge(X-1)^2$。在 $r=j,\ l=2$ 用 (1933)，$Z\ge(\log2)/(2\sqrt X)-\alpha-X^{-7}>(\log2)/(3\sqrt X)$。仅此一行就有
$$
                P Z_+^2 > X/25 > V^2 X^{1/4}.                     \tag{1936}
$$
甚至把 $Z$ 中所有奇素数高次幂的实际项先减掉，此证明原样成立。

**未分歧的奇素数立方。** 反过来，去掉 $2$ 和所有在 $KL$ 分歧的素数的高次幂，仍保留未分歧奇素数幂，记作 $Z'$。令 $Y=X^{1/3}$。只用两族 $(1,1,1)$ 即 $\mathbb Q,\mathbb Q(i)$ 的 GRH，[SUBFIELD (492)](SUBFIELD.md) 给
$$
  \sum_{\substack{Y<l\le 2^{1/3}Y\\ l\equiv3\bmod4,\ l\ {\rm prime}}}\log l
     \ge(2^{1/3}-1)Y/2-40\sqrt Y(\log Y)^2>Y/10 .
$$
这里 $\log Y\ge256\cdot .69/3>27$，$40(\log Y)^2/\sqrt Y$ 递减且小于 $.02$。对其中每个 $l$ 取 $m=u=v=l^2+l+1$，是互异的合格行，$m<X,\ l\nmid30m$。$u,v$ 的两个幂条件指数恰为 $l-1$，所以 (1933) 在 $r=3$ 贡献 $(\log l)/\sqrt X$ 给 $H$。$b\ge P>X^{4/3}$，减主项和截断误差后仍有 $Z'>(\log l)/(2\sqrt X)$。由此
$$
    \sum P(Z')_+^2>\frac{X^{1/3}}4\sum_l(\log l)^2
            >\frac{V X^{2/3}}{120}> V^2 X^{1/4}.                 \tag{1937}
$$
作为固定底数的例子，任取奇数 $r\ge3$ 使 $j=\lfloor r\lg 7\rfloor\ge256$。$m=u=v=(7^r-1)/6$ 为奇数，$m\ge X/6$，同样从 $l=7$ 得 $P(Z')_+^2>(\log7)^2 X/144$。这些下界描述的是实际零点和中确定性的高次幂，不是素数计数的反例，也不排除 (1931)。

## 5. 重放与范围

~~~sh
python3 -I -B -S code/powercorr.py | cmp - code/receipts/powercorr.txt
~~~

权的积分上界 $2e^\delta-e^{-\delta}$ 上舍入至 $10^{-12}$ 为 $1.075320329021$。用有理数验 $j=256$ 的 (1934)–(1937) 及递减比。另在 $l\le127,\ l\ne3,5,\ r\le12,\ m<100$ 奇且 $l\nmid m$ 的全部有序 $[u,v]=m$ 情形，逐次在 $\mathbb F_l[t]/(t^u-9)$ 等代数上作用 Frobenius，与模幂测试相互核对。104136 次，延域后全部根存在 8136 次，保留 908 项，含 247 个 $l=2$ 项。另核 7 个 $j\ge256$ 的二次幂行、957 个惰性素数立方行和 210 个 7 的奇次幂行。这里用 (1934) 从确定的系数得 $Z$ 的下界，没有数值定位数域零点，也没有抽样证明 (1931)。
