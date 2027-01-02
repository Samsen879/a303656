# 只用原两族、原高度，逐项去掉高次幂

## 1. 结论（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

保留 [SPLITVARIANCE (1911)–(1914)](SPLITVARIANCE.md) 的设定，整数 $j\ge256,\ X=2^j,\ V=\log X$。每一行只用原两族的**未再细分**的 Dedekind zeta 非平凡零点表（含重数），高度至 $2048j$。以下构造不需要局部 Euler 因子表，不需要 [POWERCLEAN (2029)](POWERCLEAN.md) 的子域标记。代价是部分行需在较大模数上读同样的两族，且会用到有符号的放大因子。

只取有序正奇整数对
$$
 \mathcal D_j=\{(u,v):P=uv,\ m=[u,v]<X,\ 2P^3>X,\ \max(u,v)<X/3\}.
                                                                    \tag{2035}
$$
末一条不损失任何 (1911) 中计到的素数。因为 $p>X$ 时 $h=\operatorname{ord}_p 9,g=\operatorname{ord}_p25$ 皆不为 1，且均为 $(p-1)/2$ 的奇约数，所以 $u,v$ 分别至多 $(p-1)/(2h),(p-1)/(2g)$。

记 (2026) 中的一次素数和及中心为 $A^*_{uv},\alpha_{uv}$。结论是 §2 的实数 $J^\circ_{uv}$ 满足
$$
      |J^\circ_{uv}-A^*_{uv}|<X^{-5}\quad((u,v)\in\mathcal D_j).      \tag{2036}
$$
因而下列两个**未证**的不等式在上述 GRH 下足以给出原 (12)、(N)、LP，加上 A2、V 给出 [REPORT §3.1](REPORT.md) 的密度结论。
$$
 \boxed{\quad\mathfrak G_{\rm ax}\le .0081,\qquad
          \sum_{\mathcal D_j}P(J^\circ_{uv}-\alpha_{uv})_+^2
                 \le .99 V^2 X^{1/4}\quad(j\ge256).\quad}            \tag{2037}
$$
这里 $\mathfrak G_{\rm ax}$ 仍取 [AXISCOUPON (1875)](AXISCOUPON.md) 的 $2^{41}<p\le2^{256}$。保留原 schedule C、固定 parity、每颗一次指定目标、同一份历史。第二项仍要求真实的联合偏差控制。**若只删除高次幂而在放大模数时不处理分歧，下面的恒等式不成立。**

## 2. 读哪些表，用哪些权

取 [POWERCORR (1929)–(1930)](POWERCORR.md) 的 $w,W$。对每个实际请求的奇模数 $d$，均有 $m\mid d$、$1<d\le18X^2$。设
$$
 \begin{split}
 b_d&=\varphi(d)P,\qquad K_d=\mathbb Q(\zeta_d,9^{1/u},25^{1/v}),
           \qquad L_d=K_d(i),\\
 S_d&=\frac{X W(1)+W(0)}{2b_d\sqrt X}
       +\frac1{2b_d}\sum_{\rho\text{ of }L_d}X^{i\gamma} W(\rho)
       -\frac1{b_d}\sum_{\rho\text{ of }K_d}X^{i\gamma} W(\rho),\qquad
 \rho=1/2+i\gamma,\quad |\gamma|\le2048j .                          \tag{2038}
 \end{split}
$$
两和均按重数，未要求分辨公共零点。只对本式三元组 $(d,u,v)$ 的**两族**用开头 GRH。

设 $I=(9X/10,21X/10)$，严格包住 $w(\cdot/X)$ 的支撑。第一级用下列模数 $D$。

* 先用 $D=m$。
* 枚举整数 $a\ge7,\ (a,30)=1,\ a\equiv3\bmod4$ 及奇数 $3\le r\le j+1$。只保留 $n=a^r\in I$ 且 $m\mid (n-1)/2$。按 **$n$ 本身去重**，记所得集合为 $\mathcal T_m$。对每个 $n\in\mathcal T_m$ 取 $D=(n-1)/2$。不问 $a$ 是不是素数。

每个这样的 $D$ 都是奇数，$D<2X$，其素因子均 $<.7X$。确实，$m$ 的素因子均 $<X/3$；而 $(a^r-1)/2$ 由 $(a-1)/2$ 和 $1+\cdots+a^{r-1}$ 两个不小于 3 的整数相乘而得。

对每个 $D$，枚举 $l\mid3D$ 且 $l\equiv3\bmod4$ 的素数。记 $c=v_l(D),\ D_0=D/l^c$。至少有一个奇整数 $3\le k\le j+1$ 满足 $l^k\in I,\ D_0\mid l^k-1$ 时才把 $l$ 选入 $\mathcal L_D$。对每个选入的 $l$，令 $s$ 为 $l^s>3X$ 的最小正整数，设
$$
      D_l=D_0 l^s,\qquad R_l=\varphi(l^s)/\varphi(l^c).
$$
若 $c=0$ 则 $l=3$，$R_l\le9X$。若 $c>0$，则 $s>c$ 且 $R_l=l^{s-c}\le3X$。因此 $D_l\le18X^2$。这就是第二级的全部模数。最后置
$$
 \begin{split}
 U_D &= S_D-\frac{\log2}{2\sqrt X}
         \left(\mathbf1_{D\mid X-1}+\mathbf1_{D\mid 2X-1}\right)
            -\sum_{l\in\mathcal L_D}R_l S_{D_l},\\
 J^\circ_{uv}&= U_m-\sum_{n\in\mathcal T_m} U_{(n-1)/2}.
 \end{split}                                                         \tag{2039}
$$
这里 $S_d$ 一律保持原分母 $u,v$，不是将分母一同放大。式中关于 2 的修正由两次整数整除及已知 $\log2$ 给出。除筛出 $3D$ 的素因子，整个制表仅需枚举整数幂、比较及整除；没有对支撑中的整数作素性判定。

## 3. 在分歧处为什么恰好乘 $R_l$

在本节固定第一级 $D$ 和 $l\in\mathcal L_D$。写 $K=K_D,\ K'=K_{D_l}$。对每个 $k\ge1$ 有
$$
          c_{K'}(l^k)=c_K(l^k),\qquad
          [K':K]=R_l .                                                \tag{2040}
$$
这里用的是**未除以次数**的对数导数系数。以下给出证明，特别包含 $l=3$，或 $l$ 同时整除两个根式分母的情形。

### 3.1 整数环的约化映射

记 $A$ 为一个数域，$\mathcal R_l(A)$ 为由其整数环至 $\overline{\mathbb F}_l$ 的含幺环映射。每个 $l$ 上方的素理想给出剩余次数那么多个映射，故 $c_A(l^k)/\log l$ 等于像包含在 $\mathbb F_{l^k}$ 内的映射数。沿用 [P205 §1.1](../n-tail-20261213/SPLITTING.md) 的整数环、理想分解和范数。

若 $A/B$ 是有限 Galois 扩张，限制映射满射，每个纤维上 $\operatorname{Gal}(A/B)$ 传递。证明如下。$\mathcal O_B$ 的极大理想 $\mathfrak p$ 扩至 $\mathcal O_A$ 后仍真，因若等于全环，乘以 $\mathfrak p^{-1}$ 即得 $\mathfrak p^{-1}\subseteq\mathcal O_A\cap B=\mathcal O_B$，矛盾。取一个上方极大理想并延拓有限域嵌入即可。若两个约化映射在 $\mathcal O_B$ 上相同，取 $\mathcal O_A$ 的整基 $x_i$ 和不定元 $t_i$。多项式
$$
 \prod_{\sigma\in\operatorname{Gal}(A/B)}
       \left(Z-\sum_i t_i\sigma(x_i)\right)
$$
系数在 $\mathcal O_B$。用两个约化映射逐个系数约化的乘积相同。在 $\overline{\mathbb F}_l(t_1,\ldots,t_{[A:\mathbb Q]})$ 中比较一次因子，就有一个 $\sigma$ 同时将第一映射在所有 $x_i$ 上的值变成第二映射的值。

$C=\mathbb Q(\zeta_{l^s})$ 只有一个这样的映射。因为 $\Phi_{l^s}(1)=l$，$1-\zeta_{l^s}$ 的范数为 $l$，而其各共轭与它相差单位（商为代数整数，范数为 1）。故 $l$ 是这个素理想的 $\varphi(l^s)$ 次幂，剩余域为 $\mathbb F_l$。给定 $\lambda\in\mathcal R_l(K')$，令 $I_\lambda$ 为绝对基域 $\mathbb Q$ 上 Galois 群中固定 $\lambda$ 的子群。它向 $\operatorname{Gal}(C/\mathbb Q)$ 满射。事实上，任取一个自同构的延拓，与 $\lambda$ 复合后在 $C$ 上仍是同一个约化，应用上段对 $K'/C$ 的传递性即可。另一方面它逐点固定 $\zeta_{D_0}$，因 $l\nmid D_0$，所有 $D_0$ 次单位根模 $l$ 仍互异（分解 $x^{D_0}-1$ 后约化）。

### 3.2 消去平移，不求局部 Kummer 次数

由 [P98 (Z2)](../n-tail-20261213/ZEROSETS.md) 或 [SPLIT §2.1](SPLIT.md)，对两个模数次数分别为 $P\varphi(D),P\varphi(D_l)$，即得 (2040) 后式。取本原单位根的相容选择，绝对基域 $\mathbb Q$ 上的自同构写为
$$
       (t,z),\quad t\in N=\mathbb Z/u\oplus\mathbb Z/v,\quad
       z\in(\mathbb Z/D_l)^\times,\qquad
       (t,z)(t',z')=(t+zt',zz').
$$
这里 $t$ 给出两个根式所乘的单位根，$z$ 是圆分作用，因次数相等，所有组合都存在。

任取 $z\equiv1\bmod D$，由 §3.1 取 $(t,z)\in I_\lambda$（指定模 $l^s$ 作用，其余部分已固定）。$z$ 在 $N$ 上作用平凡。又可取 $(t',z')\in I_\lambda$，其中 $z'\equiv-1\bmod l^s$，$z'\equiv1\bmod D_0$。作交换子
$$
     (t',z')(t,z)(t',z')^{-1}(t,z)^{-1}
                   =((z'-1)t,1)=(-2t_{(l)},1)
$$
其中 $t_{(l)}$ 为 $t$ 在 $N$ 的 $l$ 主分量。因 $l$ 奇，故 $(t_{(l)},1)\in I_\lambda$。从原平移减去它，剩余平移的阶是 $D_0$ 的约数。若 $c>0$，则 $z$ 的阶整除 $l^{s-c}$，与 $D_0$ 互素。若 $c=0$，则 $l=3$ 且 $D_0=D$ 为与 3 互素的奇数，故 $\varphi(3^s)$ 也与 $D_0$ 互素。两种情形都能取一个幂次，模 $D_0$ 为 0，模 $z$ 的阶为 1，得到 $(0,z)\in I_\lambda$。

这些 $(0,z)$ 恰好遍历 $\operatorname{Gal}(K'/K)$。故 §3.1 的每个纤维都是单点，限制映射一一且交换剩余域上的 Frobenius。对每个 $k$ 数固定点即得 (2040) 前式。这一论证无需将 $l$ 在 $K$ 的分歧指数误认作 $\varphi(l^c)$。

## 4. 两级扣除的精确含义

先在 (2038) 中用未截断的和。由 [SPLIT (5)–(7)](SPLIT.md) 及 [POWERCORR (1933)–(1934)](POWERCORR.md)，此时
$$
   S_d^{\infty}=\frac1{\sqrt X}\sum_{p,\ k\ge1}
          w(p^k/X)\frac{c_{K_d}(p^k)}{b_d}
          \begin{cases}
           1/2 &p=2,\\
           1 &p\equiv3\bmod4,\ k\text{ 奇},\\
           0 &\text{其余}.
          \end{cases}                                                \tag{2041}
$$
$p$ 遍历素数。这里 $d$ 可以是 $m$ 的任意所列倍数，两个分母仍整除 $d$，且 $d>1$，故全虚域的显式公式和单位根检验均逐字适用。每次 GRH 只对 (2038) 所指的两个域。

若 $p\ne l$，$l^s>3X$，则 $K_{D_l}$ 的 (2041) 不可能有来自 $p$ 的非零项。否则某个剩余域映入 $\mathbb F_{p^k}$，其中有本原 $l^s$ 次根，需要 $l^s\mid p^k-1$，与 $p^k\in I$ 矛盾。用 (2040) 即见 $R_l S_{D_l}^{\infty}$ **恰好等于** $S_D^\infty$ 中来自这颗 $l$ 的全部项。反之若 $l\mid30D,\ l$ 奇，且有非零项，必有 $l\equiv3\bmod4$，$k$ 奇，$D_0\mid l^k-1$ 且 $k\le j+1$。又 $l<.7X$，排除了 $k=1$，故 $l\in\mathcal L_D$。$p=2$ 时由 (1933) 后的模 2 判据，只有 $2^j,2^{j+1}$ 在 $I$，权均为 1，给出 (2039) 中的两个整除项。这证明 $U_D^\infty$ 正是 (2041) 只保留 $p\nmid30D$ 后的量。

普通素数幂的系数由 [P98 (Z1)](../n-tail-20261213/ZEROSETS.md) 的模素数计算给出。对 $p\nmid30D,\ p\equiv3\bmod4,\ k$ 奇，写 $y=p^k$。去掉 $w$、$\sqrt X$ 后它等于 $\log p$ 乘
$$
       \mathbf1_{\{D\mid y-1,\ 9^{(y-1)/u}=25^{(y-1)/v}=1\bmod p\}} .
                                                                    \tag{2042}
$$
对 $D=(n-1)/2$ 的这一项，若非零，必有 $(n-1)\mid y-1$，因 $D$ 奇、$y$ 奇。又 $n,y$ 都为 $3\bmod4$，所以 $(y-1)/(n-1)$ 为正奇整数，至多 $(21X-10)/(9X-10)<3$。即 $y=n$。此时 $p\nmid D$，且 (2042) 与用 $m$ 作模数的根式条件完全一样。另一方面，若 $U_m^\infty$ 中 $k>1$，则 $n=p^k$ 属于 $\mathcal T_m$，并在相应的 $U_{(n-1)/2}^\infty$ 中恰好出现一次。$k=1$ 的项绝不在减项中。由此得到
$$
              U_m^\infty-\sum_{n\in\mathcal T_m}U_{(n-1)/2}^\infty
                    =A^*_{uv}.                                       \tag{2043}
$$
即使 $m=(n-1)/2$ 也如此，此时该行连一次素数也没有。

## 5. 截断成本及实际所需的额外行

对 (2038) 的每对域应用其各自的 GRH。因为 $b_d\le18 X^4$，用 [SPLIT (8)](SPLIT.md) 的 $\beta=1,\ s_0=3/2,\ c_{\rm SPLIT}\le15$，有
$$
 \frac1{2b_d}\sum_{\rho\text{ of }L_d}\frac1{1+\gamma^2}
       \le\frac12(\log(540X^4)+8/3)\le3V .
$$
按 [POWERCORR §3](POWERCORR.md) 的包含重数及卷积估计，$T=2048j$，每个 $S_d$ 有
$$
       |S_d-S_d^\infty|\le12V T^2 X^{-8}<X^{-7}.
$$
$|\mathcal L_D|\le j+3$，因为 $3D<6X$。$|\mathcal T_m|\le (j+1)(3X)^{1/3}$。合并后
$$
     |J^\circ-A^*|
       \le(1+(j+1)(3X)^{1/3})(1+9X(j+3))X^{-7}
       <30(j+3)^2 X^{-17/3}<X^{-5}.                                  \tag{2044}
$$
两处指数比较用 $V<.7j$，在 $j=256$ 检查，此后分别因 $(257/256)^3<2$ 和 $(257/256)^2<2^{2/3}$ 保持。即得 (2036)。由 (2035) 外的 $N_{uv}=0$，其余行按 [POWERCLEAN §4](POWERCLEAN.md) 最后两式用 (2036) 替 (2027) 即得 (1914) 第一行。到原 (12) 只继承 SPLITVARIANCE §1 中 EXACTSIEVE 的两族 $(m_a,Ca,Ca)$ 或第一族 $([60,m_a],Ca,Ca)$，PLAINPOWER 的两族 $(C,C,C),(Ca,C,C)$ 或第一族 $([60,Ca],C,C)$，以及第一族 $(1,1,1)$。不为子域或任何别的根式加 GRH。

有一个总数上界说明 (2039) 没有为每个可能的一次素数另取一个模数。令
$$
       B_j=\max_{1\le n\le 3X}\tau(n).
$$
相对于本行的原两域，**跨全部行**，所增三元组 $(d,u,v)$ 总数（重复调用也可计）不超过
$$
       2(j+4)^3(3X)^{1/3} B_j^2,
       \qquad\text{在 }j\ge2^{1000000}\text{ 时小于 }X^{.334}.        \tag{2045}
$$
确实，枚举 $\mathcal T_m$ 时先不管 $m$，至多 $(j+1)(3X)^{1/3}$ 种整数幂。每个 $n$ 的 $u,v$ 各整除 $(n-1)/2$，配法至多 $B_j^2$；每配法第一级和第二级合计至多 $j+4$ 种。对原 $D=m$ 的第二级，先枚举 $l^k$，同一个人数上界适用。每个 $u,v$ 都是某个 $l$ 幂与 $l^k-1$ 的约数相乘，故配法至多 $(j+1)^2 B_j^2$ 种。相加即得第一式。对 [PRIMEINDEX (514)](PRIMEINDEX.md) 用 $j+2$ 得 $B_j\le(4X)^{.00001},\ (j+2)^{100}\le(4X)^{.00001}$，代入即得所列指数。该数不含主表上的 $S_m$，更不是计算其零点的时间估计。

## 6. 分歧、反演和截断的可重放检验

~~~sh
python3 -I -B -S code/liftpower.py | cmp - code/receipts/liftpower.txt
python3 -I -B -S code/localorder.py | cmp - code/receipts/localorder.txt
~~~

[第一个程序](code/liftpower.py) 以有理数核验 (2044) 的端点，另检验 2701 个平移和 35155 次交换子，包括 $3\nmid D$ 以及素数整除同一个分母多次。取 $j=7,\ldots,15$ 的放大测试区间 $I$，对其中 9012 行逐素数幂测试，含 596 个候选奇分歧位置，558 个在 2 处的候选位置，375 个辅助模数。由 (2040) 对分歧系数作符号消除，其余按有限域实际运算，保留全部 625 个一次命中，扣掉 104 个高次命中，其中 6 次命中 $u=v=p^2+p+1$ 的三次幂行。另检验 $7^9=343^3$ 必须去重。[收据](code/receipts/liftpower.txt) 不声称计算过 zeta 零点，也不把小 $j$ 视为定理范围。

[第二个程序](code/localorder.py) 单独核 (2040)，不假设其结论，也不通过交换子。它从圆分幂基与两个根式幂基的积开始，每次用有理整数求局部极大整环。在 [13 对模数](code/receipts/localorder.txt) 中，次数最大 72。$l=3,\ D=3,\ D_l=9,\ u=v=3$ 的两边，初始格在整数环中指数的 3 赋值分别是 10 和 52。分歧指数从 18 变到 54，剩余次数和上方素理想数均保持为 1。$l=3,\ D=5,\ D_l=15,\ u=1,v=5$ 则是分歧指数从 1 变成 2，剩余次数均为 4，各有 5 个素理想。为核对引理，测试只要求 $s>c$，不要求 $l^s>3X$，后一个不等式只用于 §4。

### 6.1 第二个程序的局部整环算法

本地检索含 P98、P205、SPLIT 及库内理想分解、局部环和整闭包相关文件。下面给出实际计算所用的证明，不依赖外部计算包或未核的局部域结论。

令 $A$ 为当前的满秩整阶，$R$ 是 $A/lA$ 中幂零根的原像。它包含 $lA$。在 $n$ 维有限代数中，幂零元的幂零指数至多 $n$（乘法矩阵即可），所以 $R/lA$ 是 $l^a\ge n$ 时的 $a$ 次 Frobenius 核。并且该理想的某个幂为零，因为每个基向量都幂零，乘积中只要有一个向量出现 $n$ 次即可。置
$$
              A'=\{x\in K:xR\subseteq R\}.
$$
它是包含 $A$ 的整阶，因为作用在满格 $R$ 上给出整系数首一方程。$l\in R$，故只需试 $x=w/l,\ w\in R$。条件 $wR\subseteq lR$ 只看 $w\bmod lA$，且只需对 $R/lA$ 的基代表测试，因 $w(lA)\subseteq lR$。程序先取这些代表的主元行，其余标准基向量乘 $l$ 即给出 $R$ 的整基。以该基计算乘积的坐标并模 $l$，一次线性消元得全部 $w$。加入 $w/l$ 得新基，程序逐项核乘法闭合和准确整除。

若 $l\mid[\mathcal O_K:A]$，取 $\mathcal O_K/A$ 中被 $l$ 杀掉的非零子空间。$R$ 的足够高次幂将此空间映为零，故有一个非零类 $x+A$ 满足 $xR\subseteq A$。实际上 $xR\subseteq R$。例如 $r\in R,\ r^n\in lA$，故 $(xr)^n\in l\mathcal O_K$。每个 $A$ 中包含 $l$ 的极大理想都有 $\mathcal O_K$ 中的上方理想。这里可直接证，若 $\mathfrak p\mathcal O_K=\mathcal O_K$，取一组有限 $A$ 模生成元，写成系数在 $\mathfrak p$ 中的同组线性组合，减去后取行列式，得一个模 $\mathfrak p$ 与 1 同余的数杀掉 1，矛盾。因此 $xr$ 在 $A/lA$ 的各极大理想中，必幂零，因为在有限交换环中非幂零元的正幂集合可取与之不交的极大理想（先在所有与其不交的理想中取极大者，若两个更大的理想各含一个幂，则乘积也含一个幂，故它是素理想，有限整域是域）。这给出 $A'\supsetneq A$。所以迭代必停，停时整数环格指数与 $l$ 互素，模 $l$ 后与整数环相同。

最后取稳定 Frobenius 像，维数是所有剩余次数之和，因为幂零根消失后由 CRT 得有限域的积。所有剩余次数相同（§3.1 对 $\mathbb Q$ 上的传递性），故稳定像上 Frobenius 的阶就是该次数。程序用此法读出素理想数、剩余次数和分歧指数。即使不同格在第一次约化时给出相同的点数，也没有用该现象推断整数环上的结果。
