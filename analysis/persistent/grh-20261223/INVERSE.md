# 只对两个小阶区求逆幂和

## 1. 不看方向、top 和二进窗口的输入（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [D-CRIT §10](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 的原 (12)、schedule C、任意一种 parity、逐颗一次给定目标及新旧全体同一份历史。桥段用 [AXISCOUPON (1874)–(1875)](AXISCOUPON.md) 的 $\mathfrak G_{\rm ax}$，含 $2^{41}<p\le2^{256}$ 上全部同 top 有序对。以下和只取 $p>2^{256},\ p\equiv3\bmod4$ 的素数。置
$$
 M=(p-1)/2,\qquad h=\operatorname{ord}_p(9),\quad
 g=\operatorname{ord}_p(25),\qquad D=[h,g],\qquad W=hg .
$$
只用整数比较定义两个集合和两个非负和
$$
 \begin{split}
  \mathcal D&=\{p:D^6<M^5\},\qquad
  \mathcal W=\{p:W^2<10^4M^3\},\\
  S&=\sum_{\mathcal D\cup\mathcal W} W^{-7/16},\\
  S_*&=\sum_p\max\left(\mathbf1_{\mathcal D}D^{-7/8},
                 \frac{\mathbf1_{\mathcal W}}{11\sqrt W}\right).
 \end{split}                                                        \tag{2161}
$$
**定理。** 在开头 GRH 下，
$$
 \boxed{\quad\sqrt{\mathfrak G_{\rm ax}}+190S_*\le .0943
       \quad\Longrightarrow\quad\text{原 (12)}\ \Longrightarrow\ (N)
       \ \Longrightarrow\ {\rm LP}.\quad}                            \tag{2162}
$$
另加 A2 和 V 得 [REPORT §3.1](REPORT.md) 的密度结论。下面**任何一行**都是充分输入。
$$
 \boxed{\quad
  \begin{array}{ll}
     \mathfrak G_{\rm ax}\le1/120,& S\le 2^{-16},\\
     \mathfrak G_{\rm ax}\le .0086,& S_*\le 2^{-17}.
  \end{array}\quad}                                                 \tag{2163}
$$
两行在真实底数上都未证。两种价格均允许有限个很小的 $h$ 或 $g$，也可有某些窗口承担几乎全部未付费用。与 [TWINCAP (2147)](TWINCAP.md) 不同，(2161) 的主项在 $h=g$ 时仅按 $D^{-7/8}$ 收取，单项没有增大的 $p$ 次幂。

## 2. 证明及剩下的算术困难

仍在 [BARE §2.3](BARE.md) 的首次超标面板上，使用同一个非负单位函数，逐点上界为 5。到 (1612) 为止的 GRH 使用清单不动。EXACTSIEVE、SHORTEDGE 及其前置引理中的 $a,m_a$ 按 EXACTSIEVE 定义，真指标用两族 $(m_a,Ca,Ca)$ 和第一族 $([60,m_a],Ca,Ca)$。PLAINPOWER 的 $a$ 按 (1526) 定义，用两族 $(C,C,C),(Ca,C,C)$ 和第一族 $([60,Ca],C,C)$。高幂、虚质量及补偿用第一族 $(1,1,1)$。下文不再用 GRH。桥段按 AXISCOUPON §2 在同一面板支付 $\sqrt{\mathfrak G_{\rm ax}}$。

设 $X=2^{\lfloor\lg p\rfloor}, C=M/D, P=M^2/W$。由 [FIRSTCAP §2.1](FIRSTCAP.md)，还须付的零型和 $10000P^2\le M$ 的非零型有 $C^6>X>M$，故在 $\mathcal D$ 中。各自内积至多 $5 L_D/D$，其中 $L_D=\kappa_q I(r)$。用 [TWINCAP (2151) 第二式](TWINCAP.md) 得
$$
     5 L_D/D\le190 D^{-7/8}.
$$
其余非零型属于 $\mathcal W$，由 FIRSTCAP §2.2，单价至多 $16.65/\sqrt W\le190/(11\sqrt W)$。每颗在实际目标下只须付其中之一，即使两集合有交叠也只取最大。任意有限截断相加、再用 (1612) 的严格余量，即得 (2162)。由 $1\le W\le D^2$ 有 $S_*\le S$，两行左端合计分别至多 $.094186262839403$ 和 $.094185769915895$，得 (2163)。

**方法的边界。** [ORDTRIM §6 (2008)](ORDTRIM.md) 中同一张形式表的 $E_1$ 满足 $C>X^{.455}$，均落在 $\mathcal D$。取该处 $s=z=0,\ \Gamma_p=1$，用 [TWINCAP (2159)](TWINCAP.md) 的左侧即得
$$
        190 S\ge190 S_*\ge 5\sum_{E_1}L_D/D>\exp(V_0^{4900}).        \tag{2164}
$$
这张表还保留双阶 $>X^{.544}$ 和 $\sum_{E_1}1/D<V_0^{-800}$。核查其可容许性时仅对**真实**域采用 ORDTRIM §6.2、ORDERBINS §1、EMPIRICAL 指定区间和域的零点假设。这个例子排除了只用该构造保留的分裂计数等条件来证明 (2163)，没有构造满足 GRH 而 (2163) 失败的真实底数。

## 3. 直接积分到无穷的模型检验（P-GRH-70 续，CONDITIONAL）

在 [BRIDGEMODEL §1.1](BRIDGEMODEL.md) 独立行模型中，用 $N=2M+1$ 替换 $p$，$M$ 取所有大于 $U=2^{255}$ 的奇数，保留行后在阶 $M$ 的循环群均匀独立取两元素。这里不删除 $D\le300001$ 的行。在**此模型**内有
$$
  E S<.00001476,\qquad E S_*<.00000569,\qquad
  \Pr\{S>2^{-16}\ {\rm 或}\ S_*>2^{-17}\}<2^{-145}.                \tag{2165}
$$
这三个估计不以 GRH 为前提。另取同一模型中 (1817) 前使用的有限段 $\sqrt{\mathfrak G_*}\le.09$，则由 (1876) 的逐项比较，两行桥段都足够。有限段和 (2165) 合用时还要对第一族 $(1,1,1)$ 的 Riemann zeta 用 RH，任一输入失败的概率小于 $.000252329+2^{-145}$。这里有限段对 $D\le300001$ 仍按模型定义用零向量。模型不能为固定底数给出概率保证。

### 3.1 求和工具

按 [ORDERFOURTH §5.1](ORDERFOURTH.md)，留行概率小于 $.1$。条件于留行，$c\mid C$ 的概率至多 $1/c^2$ 且要求 $c\mid M$。若 $M/h=ca,M/g=cb$，$c=C,\ (a,b)=1$，则 $l=cab\mid M$，概率至多 $1/(c^2ab)$。均先取正奇数，使用后才可去掉互素条件。记
$$
       Z(t)=1+\frac{2^{-t}}{2t}\quad(t>0).
$$
这是全体正奇数的 $-1-t$ 次幂和的上界。对从 3 开始的项，在每个中心半径为 1 的区间积分，取平均，用凸性。对任意正奇数 $l$，$M$ 只取 $l$ 的奇倍数。用步长 $2l$ 的递减函数积分，允许另加**第一个**实际项，得到
$$
 \begin{split}
 \sum_{U<M<T}M^{-7/8}
 &\le \frac4l(T^{1/8}-U^{1/8})+U^{-1/8}l^{-3/4}\quad(T>U),\\
 \sum_{M>U}M^{-1-t}
 &\le (1+1/(2t))U^{-t}/l\quad(t>0).
 \end{split}                                                        \tag{2166}
$$
这里两个首项上界分别由 $M>\!U$ 和 $M\ge l$ 同时得出。

### 3.2 共同阶小的部分

在 $\mathcal D$ 上有 $U<M<c^6$。写 $Y=U^{1/6}$，用 (2166) 第一行。对 $S$ 而言，行内还要乘 $P^{7/16}=(c^2ab)^{7/16}$，故考虑
$$
   \sum_{c>Y}(c^{-11/8}-Y^{3/4}c^{-17/8})
             \le (8/9+Y^{-1})Y^{-3/8}<.889Y^{-3/8}.           \tag{2167}
$$
其中 $8/9$ 来自半积分。非负被加函数先增后减，按步长 2 的积分加一个峰值至多 $Y^{-11/8}$。可按每个水平集是一个区间证明该比较。于是 $S$ 这一部分期望至多
$$
  .1\left(4\cdot.889 U^{-1/16}Z(9/16)^2+
            U^{-1/8}Z(7/8)Z(5/16)^2\right).
$$
在 $S_*$ 对应的第一支，仅需 $M$ 是 $c$ 的奇倍数，取 $l=c$ 即可，所以可去掉两处带平方的 $Z$ 因子。两式分别向上到 $.000014540104240$ 和 $.000005666289360$。

### 3.3 其余一支及方差

以 $(100P/\sqrt M)^{17/32}$ 放大 $\mathcal W$ 指示量，允许和第一支相加。$S$ 的第二支期望用 (2166) 的 $t=9/64$ 得
$$
  .1\cdot100^{17/32}(1+32/9)U^{-9/64} Z(1/16)Z(1/32)^2
        <.000000219499836 .
$$
这里 $7/16+17/32=31/32$，而 $M$ 的指数为 $-73/64$。在 $S_*$ 中可再除以 11。对两和的单行二次矩直接删去集合限制，以 $W^{-7/8}$ 计。用 $t=3/4$，和小于
$$
       .1\cdot(5/3)U^{-3/4} Z(1/4) Z(1/8)^2 < 2.61\cdot10^{-57}.
$$
先限于有限行，各行独立，故方差不超过该值。Chebyshev 的两项相加即得 (2165)，无限行用超出门槛事件的递增极限。全部不等式按有理上端复核，严格大于处的反向比较同样用整数幂。

~~~sh
python3 -I -B -S code/inverse.py | cmp - code/receipts/inverse.txt
~~~
