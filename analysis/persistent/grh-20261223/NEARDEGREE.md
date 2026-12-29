# 第二类只保留次数接近或超过窗下端的分裂

**(1612) 用域补记。** 涉及该笔预算时，继承的基本付款和圆分域等调用按 [USEFIELDS](USEFIELDS.md) 的完整清单；下文简表中个别分支的“只用”限该分支自身。逐字 GRH 不变。

## 1. 缩短 (1701)（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

固定 [D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 的原 schedule C，任一 parity，目标一次指定，新旧同一份全体历史。记号和输入取 [HIGHDEGREE §1](HIGHDEGREE.md)，特别是 [BARE (1608)–(1609)](BARE.md) 的有限段 $\mathfrak G$，(1698)–(1700) 两族分裂差 $\mathcal H_j$、第一类余项 $F_j^>$，以及 (1702) 的 $\mathcal B$。写 $j\ge256$ 为整数，$X=2^j,\ V=\log X$，$\log$ 为自然对数。定义
$$
 \begin{gathered}
 T=200\sqrt V\log V,\qquad m=[u,v],\quad c=(u,v),\\
 Y_j^\star=\frac1X
 \sum_{\substack{u,v\ {\rm odd},\ u,v\ge1,\ m\le X\\
    20000(uv)^2>X,\quad 20000T\,muv>X\\
    c^6\le X\ \text{或}\ 32(uv)^2>Xc^3}}
                   \sqrt{uv}\,\mathcal H_j(m;u,v).
 \end{gathered}                                                       \tag{1719}
$$
它只删去 (1701) 的部分非负项。计数取 $X<p\le2X,\ p\equiv3\bmod4$ 的素数，$M=(p-1)/2$，对 $m\mid M,\ 9^{M/u}\equiv25^{M/v}\equiv1\bmod p$ 者各计 $X/p$。有序分母对可重复计同一颗素数。取第一族的次数 $b=uv\varphi(m)$，则 (1719) **每一项**满足
$$
       \boxed{\qquad b>\frac X{6600000\sqrt V\,(\log V)^2}.\qquad}     \tag{1720}
$$

**条件定理。** 在所列 GRH 及下式下，原 (12) 对所有有限面板成立，从而有 (N) 和 LP，另加 A2、V 得 [REPORT §3.1](REPORT.md) 的密度结论。
$$
 \boxed{\quad
     \sqrt{\mathfrak G}
       +10\sum_{j\ge256}\frac X{X-1}
          \left(\mathcal B(F_j^>)+1.664 Y_j^\star\right)
                                  \le .09205 .
       \quad}                                                         \tag{1721}
$$
尤其可沿用 (1704) 的逐项额度，只将 $Y_j$ 改为 $Y_j^\star$。新增的确定费用至多 .000124385348127。这里 (1721) 仍是未解决的算术不等式。次数提高仅适用于第二类。第一类的 (1705) 和有限段 $\mathfrak G$ 都不变。

**GRH 使用清单。** 保留 [HIGHDEGREE §1.2](HIGHDEGREE.md) 的每个原用点。低次数第一类用两族 $(ua,u,u)$，有限端和旧付款用两族 $(m_a,Ca,Ca)$、第一族 $([60,m_a],Ca,Ca)$（$a,m_a$ 按 EXACTSIEVE），两族 $(C,C,C),(Ca,C,C)$、第一族 $([60,Ca],C,C)$（此时 $a$ 按 PLAINPOWER (1526)），补偿和虚质量用第一族 $(1,1,1)$，依 BARE §2.3 的登记。这里只在 §3 新用两族 $(Cd,C,C)$ 的 (1144)，$d$ 为奇平方自由数，含 1。不对任何未付项假定 GRH 以外的零点性质。

## 2. 按两阶的最大公因数选出可以另外支付的部分

令 $h=\operatorname{ord}_p9,\ g=\operatorname{ord}_p25,\ D=[h,g],\ n=(h,g),\ k=D/n,\ A=M/h,\ B=M/g,\ P=AB,\ C=(A,B)=M/D$。有
$$
             n=MC/P,\qquad P/n=P^2/(MC),\qquad
             [A,B]P=M P/n.                                          \tag{1722}
$$
已按 [ORDSCALE §2.1](ORDSCALE.md) 支付 $C^6\le X$ 的零目标以及其中 $10000P^2\le M$ 的非零目标。

1. 对 $C^6>X$，将零目标和 **全部 $16k^2\le D$ 的非零目标** 交给第一类。后者在 [UNIFORM (173)](UNIFORM.md) 有 $\Gamma=1$。因此 [HIGHDEGREE §2](HIGHDEGREE.md) 中 $D\mathbf1_{\{\text{命中}\}}$ 仍满足 (1037)。对本集合合并执行 (1706) 的第一类付款，仍只用 $u=C$，没有另算一遍第一类。
2. 当 $C^6\le X$ 时，本文另付非零目标中
$$
                 10000P^2>M,\qquad 10000T P\le n .                    \tag{1723}
$$
   由 (1722) 必有 $T<C\le X^{1/6}$。
3. 剩下的都可在 (1719) 取 $u=A,\ v=B$。对 $C^6\le X$ 的余项由 (1722) 和 (1723) 的失败立得。对 $C^6>X$，有 $16P^2>MC^3$，推出 $10000P^2>M,\ P/n>C^2/16>1/(10000T)$ 及 $32P^2>XC^3$。逐颗均有 $10000P^2>M$，可用 (1692) 和 (1706) 的第二类一项，保留同一上界为 5 的检验函数。全过程按实际目标收费。

对 (1720)，记 $J_1(t)=t/\varphi(t)$。当 $m\le X$ 为奇数，[EARLY (66) 后](EARLY.md) 的奇素数 Mertens 积界在 $V>\mathrm e^5$ 给出 $\prod_{3\le t\le V,\ t\ {\rm prime}}(1-1/t)^{-1}\le\exp(.30)\log V$。$m$ 中另有至多 $V/\log V$ 个不同素因子 $t>V$。各自的对数贡献不超过 $1/(t-1)\le1/(V-1)$。所以
$$
 J_1(m)\le\exp\left(.30+\frac{V}{(V-1)\log V}\right)\log V
           <1.65\log V
$$
（用 $V>177,\ \log V>5.17$）。由 $muv>X/(20000T)$ 即得 (1720)。

## 3. 对 (1723) 每个共同指标的估计

以下 $q=P^+(D)$，$r=D/q^{v_q(D)}$，$\kappa_q,I$ 如 (1608)。由 [CENTER (104)](CENTER.md) 的完整陪集均值界，非零目标的命中比例 $\mu_p$ 满足
$$
       C D\mu_p\le \tfrac12+C\sqrt p/n
               \le \tfrac12+.015\sqrt{C/T}=:f(C).                    \tag{1724}
$$
这里 $p/M<2.25$，$P^2\le MC/(10000T)$。给定奇数 $C$，定义
$$
 N(C)=\sum_{p:\,M/D=C}\frac{\kappa_q I(r)}{p-1}.
$$
包括全部本窗惰性素数，不再按目标或 $P$ 限制。由 D-CRIT (4)，(1723) 本窗费用至多
$$
            10\sum_{T<C\le X^{1/6}} f(C)N(C).                         \tag{1725}
$$

### 3.1 较大共同指标

对 $X^{1/8}<C\le X^{1/6}$，用 [FIRSTCAP §2](FIRSTCAP.md) 的 $J_0(D)\le147D^{.12}$ 和 $D\le X/C$。按 [LOGSPLIT (1144)](LOGSPLIT.md) 第二式只用两族 $(C,C,C)$ 的 GRH，次数不超过 $\sqrt X$，以 $p/(p-1)\le X/(X-1)$，有
$$
 N(C)\le147 (X/C)^{.12}
   \left(\frac{.351J_1(C)}{C^3 V}+\frac{1.21}{\sqrt X}\right)
    \le197 X^{.12} C^{-3.12}J_1(C).                                 \tag{1726}
$$
主项包含 $1/(2b)$，误差因 $2.221(1/2+7/177)X/(X-1)<1.21$。

### 3.2 较小共同指标

当 $T<C\le X^{1/8}$，取 $Y=\sqrt X/(16 C^3)\ge 2^{28}$。若有
$$
 \kappa_q I(r)\le K\sum_{\substack{d\le Y,\ d\mid D\\d\ {\rm squarefree}}}1 ,
                                                                        \tag{1727}
$$
则可用
$$
                N(C)\le .154 K C^{-3}J_1(C).                         \tag{1728}
$$
对每个 $d$，$Cd\mid M$，两个分母同为 $C$。用两族 $(Cd,C,C)$ 的 (1144) 第二行，因 $C^2\varphi(Cd)\le\sqrt X/16$，误差系数可取 $1.17>2.221(1/2+4.1/177)X/(X-1)$。用 $\varphi(Cd)\ge\varphi(C)\varphi(d)$ 和 (1708) 证明中的 $\sum_{d\le Y,\ d\ {\rm odd}}1/\varphi(d)\le1.296(1+\tfrac12\log Y)$。奇数不超过 $.501Y$ 个。两项的合并系数至多
$$
        .351\cdot1.296(1/177+1/4)+1.17\cdot.501/16<.154.
$$

### 3.3 在共同指标上求和的取整

对 $1\le L<G,\ s>1$ 有
$$
   \sum_{L<C\le G,\ C\ {\rm odd}}\frac{J_1(C)}{C^s}
       \le 1.296\left(
           \frac{L^{1-s}-G^{1-s}}{2(s-1)}
             + (1+\tfrac12\log G)L^{-s}\right).                     \tag{1729}
$$
将 $J_1(C)=\sum_{d\mid C}\mu_{\rm ar}^2(d)/\varphi(d)$ 展开。每个 $d$ 在此区间用一个左端加间距 $2d$ 的递减函数积分，再用 (1708) 证明中的两个正项和即得。取无穷尾时改为先用 $C\in(L,t]$ 的计数上界 $1.296((t-L)/2+1+\tfrac12\log t)$，乘 $s t^{-s-1}$ 积分。于是 $G=\infty$ 时 (1729) 仍可用，只须将 $\log G$ 换成 $\log L+1/s$。特别地
$$
 \sum_{C>L,\ C\ {\rm odd}}J_1(C) C^{-s}
       \le .65 L^{1-s}/(s-1)
      \qquad(L\ge13000,\ 1<s\le3.12).                                \tag{1730}
$$
最后将 $(1.5+\tfrac12\log L)/L$ 用其左端值放大。$j\ge256$ 时 $T>117^2>13000$。

## 4. 需要多少短约数

把 $\operatorname{rad}D$ 的每个素因子以概率 $1/2$ 独立选入 $d$，令 $\pi_Y=\Pr(d\le Y)$。因为 $I(D)\le2^{\omega(D)}$，若 $q>31$，有 $\kappa_q I(r)=I(D)/2$，(1727) 可以取 $1/(2\pi_Y)$。若 $q\le31$，$\operatorname{rad}D\le\prod_{3\le t\le31,\ t\ {\rm prime}}t<2^{37}<Y^2$，且 $\kappa_q I(r)=I(D)$，由互补约数可取 2。故在两种情形可统一用
$$
                      K=\max(2,1/(2\pi_Y)).                           \tag{1731}
$$
这处只是在一个已给整数的有限子集上取平均。参照 [JOINTCUT §1.1](JOINTCUT.md) 和基线 [P228](../n-tail-20261213/FIFTH.md) 的互补步骤。查到的同库公式没有下面带具体窗端点的下界。为避免引用未核实的文献，以下给出所需的初等推导。

### 4.1 前 3840 个窗

令 $k_0\ge\omega(D)$ 为整数，$\alpha\le\log Y/\log D$，$0<\alpha\le1/2$。用零将 $\log t$ 的列表补到 $k_0$ 项，再等概率选子集，得到的 $d$ 分布相同。条件于选中 $i$ 项，$\log d$ 的均值等于 $i\log(\operatorname{rad}D)/k_0$。对非负变量直接取均值上界得
$$
  \pi_Y\ \ge\ B(k_0,\alpha):=
       2^{-k_0}\sum_{i=0}^{\lfloor k_0\alpha\rfloor}\binom{k_0}i
                  \left(1-\frac{i}{k_0\alpha}\right).               \tag{1732}
$$
保留最大素因子所省的 2，只在 $q>31$ 时用。

取 $l=8,9,10,11,\ w=2^{l-4}$，将 $[2^l,2^{l+1})$ 分成 16 个 $[i,i+w)$。对 $i\le j<i+w$，按 (1729) 用
$$
   L=2^{u/4}<C\le 2^{(u+1)/4}=G,\qquad
   \alpha=\frac{2i-3(u+1)-16}{4i-(u+1)}.
$$
这里 $u$ 仅为整数格号。确实 $\log Y/\log D$ 不小于
$(j/2-3\lg C-4)/(j-\lg C)$，后式随 $j$ 增、随 $\lg C$ 减。$k_0$ 取最前 $k_0$ 个奇素数乘积的四次方不超过 $2^{4(i+w-1)-u}$ 的最大个数。因 $D<X/C$ 故足够。

设 $T_i$ 为 $200\sqrt{.693i}\log(.693i)$ 的有理下界（见 §6）。格号从 $\lfloor4\lg T_i\rfloor$ 到 $(i+w)/2-1$，覆盖 $C\le X^{1/8}$。每格把 (1731) 中的 $\pi_Y$ 换成 (1732) 后，以 $S_s(L,G)$ 记 (1729) 右侧，累计
$$
  1.54 w K
         \big(.5 S_3(L,G)+.015 S_{5/2}(L,G)/\sqrt{T_i}\big).         \tag{1733}
$$
不需互斥地截去首末格多算的整数。四段合计至多 .000097790760139，区间细节见 §6。

### 4.2 $j\ge4096,\ C\le V^2$ 的统一常数

此时 $V>2835$。若 $\operatorname{rad}D\le Y^2$，已有 $\pi_Y\ge1/2$。否则记
$$
 S=\sum_{t\mid D,\ t\ {\rm prime}}\epsilon_t\log t,\qquad
 \sigma^2=\sum_{t\mid D,\ t\ {\rm prime}}\log^2 t
$$
为独立等概率正负号和及其方差。于是 $2\log d=\log(\operatorname{rad}D)+S$。用 [P-NTAIL 的 EXCESS §3](../n-tail-20261213/EXCESS.md) 的 $\theta(x)\le1.6x$，仅保留 $t>256$ 即有
$$
 \begin{split}
 \sigma^2&\ge 5.54\,(V-12\log V-5.55-410),\\
 \log(\operatorname{rad}D)-2\log Y
      &\le 5\log C+8\log2\le 10\log V+5.55=:z,\qquad
             z^2<.566\sigma^2.                                     \tag{1734}
 \end{split}
$$
上式用了 $\log(\operatorname{rad}D)>2\log Y=V-6\log C-8\log2$。比较 $z^2$ 时两侧先除以 $V$，左侧递减，第一行右侧除以 $V$ 后递增，故用 $V=2835,\ \log V<7.96$ 即可。展开四次方有 $\mathbf E S^4=3\sigma^4-2\sum\log^4t\le3\sigma^4$。于是
$$
  \sigma^2\le z^2+\sqrt{\mathbf E S^4\,\Pr(|S|>z)},\qquad
  \pi_Y\ge\Pr(S<-z)\ge .434^2/6>1/32.
$$
故 (1727) 统一可取 $K=16$。

### 4.3 $j\ge4096,\ V^2<C\le X^{1/8}$

当 $\operatorname{rad}D>Y^2$ 时按降序剥去素因子，直至所余积不超过 $Y^2$，记剥去 $s$ 个。最后剥去的素因子大于 $V/6.5$。否则它在内的剩余积的对数至多 $1.6 V/6.5<V/4-5.55\le 2\log Y$。最后一次剥去以前，已剥的乘积小于 $D/Y^2\le256 C^5$，故
$$
   s<1+\frac{5\log C+5.55}{\log(V/6.5)} .
$$
在余下素因子中至少一半的子集乘积不超过 $Y$，所以 $\pi_Y\ge 2^{-s-1}$。由 $\log(V/6.5)>6.07$，可统一取 $K=4C^{.575}$。未剥时该上界也够。

## 5. 求和与预算

以下用 (1730)，每一项都是 (1725) 在相应子集的上界，已包括检验函数的常数 5。记 $Q(a)=2^{-256a}/(1-2^{-a})$。全 $j\ge256$ 的 (1726) 所付为
$$
 1970\cdot.65\left(\frac{.5}{2.12}Q(.145)
           +\frac{.015}{117\cdot1.62}Q(.0825)\right)
           \le .000000821155926 .                                    \tag{1735}
$$
指数为 $2.12/8-.12$ 和 $1.62/8-.12$。用 (1728) 付款的前 3840 窗已有 (1733)。以下两个子集只取 $j\ge4096$，积分从 $.693\cdot4095>2835$ 的下界 2835 开始。§4.2 中 $f(C)\le.515\sqrt{C/T}$，于是总价至多
$$
     1.54\cdot16\cdot.515\cdot
       \frac{.65}{1.5\cdot200^2\cdot.693\cdot7.94}
            \le.000024983673851,                                    \tag{1736}
$$
因 $T^{-2}=1/(200^2 V\log^2 V)$，$\log2835>7.94$。再记 $U(a)=2835^{1-a}/(.693(a-1))$。§4.3 用 (1730) 从 $V^2$ 起，$\sqrt T\ge V^{1/4}\sqrt{200\cdot7.94}$，得至多
$$
 1.54\cdot4\cdot.65\left(
       \frac{.5}{1.425}U(2.85)
       +\frac{.015}{.925\sqrt{200\cdot7.94}} U(2.10)\right)
              \le.000000789758212 .                                 \tag{1737}
$$

合并 (1733)、(1735)–(1737)，只在最后上整到 $10^{-15}$，得 (1723) 总费用至多 **.000124385348127**。低次数第一类的 (1717) 再用 .002143575000001。故 (1721) 使同一内积的待付部分不超过
$$
       .09205+.002143575000001+.000124385348127
           =.094317960348128<.094337679105,
$$
最后一数是 (1612) 的未缩小额度。由同一首次越线论证得 §1 的结论。若按 (1704) 的三条上界，把最后一条改成 $Y_j^\star\le .006/V^2$，则用 (1718) 得 (1721) 左侧至多 $.09+.002006168440001<.09205$。

缩短第二类不克服 [HIGHDEGREE §6](HIGHDEGREE.md) 的障碍。该文用到的 [PAIRPROJECTION §1](PAIRPROJECTION.md) 两窗面板只取零目标。(1706) 仅从第一类给出它所需的上界。如果改表满足 (1721)，对这个面板照旧可以推出矛盾，因为 $.09205+.002143575000001<1/5$。这里 GRH 只用于该文所列的真域和对保留数值估计的调用。没有将改表解释为真实素数的反例。

## 6. 核验与重放

~~~sh
set -euo pipefail
python3 -I -B -S code/neardegree.py | cmp - code/receipts/neardegree.txt
~~~

程序只用标准库及同库模块。(1733) 用二项系数的前两种前缀和，以 $2^{-100}$ 给 $2^{u/8}$ 下、上端，取 $T_i$ 时用 [moments.py](code/moments.py) 的 32 项有余项对数级数的下端、平方根的 $2^{-96}$ 下端及 $10^{-10}$ 向下截尾。每格按 (1733) 上整至 $10^{-24}$。$\log G$ 用 $.694(u+1)/4$ 作上界。(1735)–(1737) 的有理幂用整数幂和 $2^{-96}$ 间隔的根区间。下表展示行各自上整，合计另算。

|$j$|格数|费用上界|
|---:|---:|---:|
|256–511|2240|.000063280977031|
|512–1023|5334|.000018177691587|
|1024–2047|11564|.000009365221186|
|2048–4095|24068|.000006966870337|

以 fibrekit 重算 $10^7<p\le10500000$ 的 15546 颗惰性素数，按真实 $D$ 穷尽 42207 个 (1732) 检验，取 $\alpha=1/4,3/8,1/2$。对 $10000P^2>M$ 的 1119 颗，20 颗在 $C^6>X$ 且 $16k^2\le D$，210 颗在所余中满足 $10000P\le n$（只是以 $T=1$ 检查分流）。(1701) 的全部 2421 项逐项核同余条件，若仅作测试把新门槛收紧至 $40muv>X$，其余限制暂不加，留下 134 项。未将这些小窗当成 $j\ge256$ 的经验比例。
