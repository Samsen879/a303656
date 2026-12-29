# 同阶方向相合到多大的约数

## 1. 一个连续的重数条件（P-GRH-109 续，PROVED）

本篇从原 schedule C 及同一份新旧完整历史出发，保留原 (12)。§§1–4 不用 GRH。这里的**上界**适用于任何一次给定的实际目标。反向只对指定的放大后正价格作，不涉及真底数或实际历史的下界。

[PRIMEMEAN (1117)](PRIMEMEAN.md) 以单个大素因子上的方向重合限制同阶人数。本篇改查一对方向在**整个低位**相合到多大的约数。即使某些大素因子上完全重合，许多素因子的重合也未必出现在同一对上。这个区别会影响临界常数。下文先给出全区间的插值。

### 1.1 只在相同共同阶内读方向

记号依 [BARE (1608)](BARE.md)。$p\equiv3\bmod4$ 为素数，$p>10^7$，$D=[h,g]>300001$，$h,g$ 为 9、25 的真阶。$D=q^a r,\ q=P^+(D),\ q\nmid r,\ k=D/(h,g)$。用原来的 $\Gamma_p,I,\kappa_q$，以及 $J=\mu*(u/I(u))$。以下 $\log$ 为自然对数。固定一个 parity 和有限候选表。对每颗指定上限份额 $0\le v_p\le1$，允许只取其中一些，或减小份额。只估这些实际见证在原并集比例中的份额。其他素数和历史保留不动。按目标分为下面两种适用范围，每张表取一种。

* Z 表只取可解零目标。令 $a_p=v_p,\ L_{pt}=1$。
* A 表允许任意目标。令 $a_p=v_p\Gamma_p$，
  $L_{pt}=(\sqrt{k_pk_t}/(\Gamma_p\Gamma_t))^{1/\delta}$，$\delta=249/1000$。由 (1608) 有 $1\le\Gamma_p\le\sqrt{k_p}$。

对相同 $D$ 的有序对，含自配对，置
$$
 \begin{gathered}
   b_{pt}=|\theta_p(r)\cap\theta_t(r)|,\qquad
   E_{pt}=\min(r,b_{pt}L_{pt}^2),\\
   C_D(\beta)=
           \sum_{\substack{p,t:\ D_p=D_t=D\\E_{pt}\ge D^\beta}}
                                             a_p a_t,\qquad 0\le\beta\le1 .
 \end{gathered}                                                     \tag{2412}
$$
这里 $\theta_p(r)$ 是 [PAIRORBIT (2399)](PAIRORBIT.md) 的齐次方向，A 表无须实际零型有解。同阶时 $b_{pt}$ 也可由 [DIRECTIONCOUNT (1104)](DIRECTIONCOUNT.md) 的两底数所生成群的大小得到。$b_{pp}=r$。$C_D(0)=(\sum_{D_p=D} a_p)^2$，$C_D(1)=0$。当各自有 $h=g$ 时，Z、A 两张表用同一组数。这里 $C_D$ 是有序对的加权和，不是单颗指标 $M/D$。

### 1.2 临界曲线

取
$$
 \begin{gathered}
   l=1-\beta,\qquad \rho=\rho_\beta=(1+l)/2,\qquad
     P=l/(1+l),\qquad R=1/(1+l),\\
   m=m_\beta=2P^{-P}R^{-R},\qquad
   c_\beta=-2-\log(m_\beta^2/\rho_\beta),\qquad 0^0=1,\\
   n_c(t)=\log t+\log\log t+c,\qquad
   B_{\rho,c}(D)=\exp\sqrt{\rho\,t\,n_c(t)_+},\qquad t=\log D .
 \end{gathered}                                                     \tag{2413}
$$
$2\le m\le4$，由加权几何平均，或直接求导。$l$ 为实数，与下文的奇素数 $\ell$ 区分。

**定理。** 给定 $X\ge4\exp(2^{30})$。只取 $D>\exp(X^4)$ 的行。对每个 $D$，在 $q\le e^X$ 只查 $\beta=0$，在 $q>e^X$ 取 $N_q=\lceil\log q\rceil$，查 $\beta=i/N_q,\ 0\le i<N_q$。若所查各处满足
$$
       \boxed{\qquad C_D(\beta)\le B_{\rho_\beta,c_\beta}(D)^2,\qquad} \tag{2414}
$$
则在原 (12) 的同一历史中，这张表的**平方**价格不超过 $X^{-8}$。允许每张表在同一 $D$ 的不同颗上有不同的份额。不需要检验不同 $D$ 的配对。对 $N_q$ 极大的情形不要求真的枚举所有网点，也可按 (2412) 的跳点分段作比较。

$\beta=0$ 时允许的总量为 $B_{1,-2-\log16}$。$\beta=1/2$ 时 $\rho=3/4,\ m=3\cdot2^{1/3},\ c_\beta=-2-\log(12\cdot2^{2/3})$。当 $\beta$ 趋近 1 时给 $B_{1/2,-2-\log8}$。两个端点常数与 [PRIMEMEAN](PRIMEMEAN.md) 的两种主项吻合。允许同阶所有标签**在一个大素数上同向**，只要这些对没有在许多层上同时重合到过大的乘积。例如若 $E_{pt}<D^{1/N_q}$ 对所有同阶异对成立，则在正网点只查 $\sum a_p^2$。结论不表示已证明真实无穷表满足条件。

## 2. 保留一对方向可以支持的所有约数

### 2.1 在一个共同阶内先求平方

给 $u\mid r$ 定义
$$
       B_D(u)^2=\sum_{p,t:\ D_p=D_t=D}
           a_p a_t\min\left(1,\left(L_{pt}\frac{(u,b_{pt})}{u}
                                                  \right)^\delta\right).
                                                                    \tag{2415}
$$
Z 表可统一用这里的 $\delta$，也可单独用 1。对 $u\mid e\mid r$ 有 $B_D(e)\le B_D(u)$。在同一个 Haar 空间中，令 $f_{p,e}$ 如 (2399)，即给定两轴模 $e$ 后的条件命中率乘 $D$。有
$$
     \left\|\sum_{p:\ D_p=D} v_p f_{p,e}\right\|_2^2\le e B_D(e)^2 .
$$
实际取的份额更小时仍成立。两条本原线在模 $e$ 的交大小恰为 $(e,b_{pt})$，见 (1105)。Z 表由 (114) 直接得证；A 表先用 [AXISCOUPON §2](AXISCOUPON.md) 的 $W_{pt}(e)\le e\Gamma_p\Gamma_t$，再同 [PAIRORBIT (2405)](PAIRORBIT.md) 取小。只需要**同阶**上的该式，不在两颗不同的阶上读取方向。

现在同一轮的 $D,D'$ 可以不同，$e=(r,r')$。两个实非负函数的 Haar 内积可先在两轴模 $e$ 条件化，因为两端剩余 digits 在 Haar 下独立。若 $D=D'$，就是 $e=r$ 处的平方。先按原 (4) 放大各项，再在共同的模 $e$ 空间使用 Cauchy。按 $I([r,r'])=I(r)I(r')/I(e)$、$e/I(e)=\sum_{u\mid e}J(u)$ 和 (2415) 的单调性，原历史的平方价至多
$$
 \mathcal A=\sum_q\kappa_q\sum_{P^+(u)<q}J(u)
       \left(\sum_{\substack{D=q^a r\\u\mid r}}\frac{I(r)}D B_D(u)\right)^2 .
                                                                    \tag{2416}
$$
这里及下文 $P^+(1)=1$，低位整数均为奇数。按见证求和确实上界按实际并集分配的相同份额，因为每个命中指示可以上界由它作见证的指示。没有在实际历史中作正交分解。

### 2.2 先对一对的约数取矩

对 $0<s\le\delta/2$，定义
$$
        K(r,s)=\prod_{\ell^j\parallel r}
                 \left(1+2\sum_{i=1}^j\ell^{-i s}\right).
$$
每一对分别有
$$
 \boxed{\quad \sum_{u\mid r}u^s\min\left(1,
              (L_{pt}(u,b_{pt})/u)^\delta\right)
               \le E_{pt}^s K(r,s).\quad}                           \tag{2417}
$$
若 $E_{pt}=r$，直接对 $r/u$ 求和。否则把取小项放大为 $(L_{pt}(u,b_{pt})/u)^{2s}$。对 $\ell^j\parallel r$ 记 $h=v_\ell(b_{pt})$，则 $u$ 的指数 $i$ 对应的幂是 $\ell^{s(h-|i-h|)}$。求和后即得 (2417)。关键在于 $h$ 在求和前已确定。如果仅知每个 $u$ 分别有多少对能合到 $u$，却把这些上界全部独立取满，就无法推出此处的局部因子。

### 2.3 一边出现两次的共同因子只收一次

对 (2415) 的和可先取任意一类有序对，所得平方根记作 $B_D^{\circ}(u)$，(2416) 对应的价格为 $\mathcal A^{\circ}$。把所有对不交分成多类，再按类分别求和，**不能**只加平方价格。具体地，$\sum_D z_D\|(B_D^{\circ}(u))\|_2$ 一般大于 $\|(\sum_D z_D B_D^{\circ}(u))\|_2$。下文先用 (2415) 中各类平方根的和上界合并的平方根，再对 $u$ 用三角不等式，只得到
$$
        \sqrt{\mathcal A}\le \sum_\circ \sqrt{\mathcal A^\circ}.    \tag{2418}
$$
按 $q$ 单独应用，类数随 $q$ 变。

取一个 $q$，$s>0$，$s<1$，置
$$
           Z_q(s)=\sum_{P^+(n)<q} I(n)n^{-1+s}.
$$
对每个 $u$ 把 $D=q^a u n$，先对 $(a,n)$ 用 Cauchy，辅助权 $q^{-a} I(n)n^{-1+s}$，所得
$$
 \begin{split}
  \mathcal A^\circ_q
   &\le \frac{\kappa_q Z_q(s)}{q-1}
     \sum_{a\ge1,r} q^{-a} I(r)r^{-1-s}
               \sum_{u\mid r} u^s B_D^\circ(u)^2 .                  \tag{2419}
 \end{split}
$$
确实 $J(u)I(r)/I(n)\le J(u)I(u)\le u$，再用 $n=r/u$。没有假定 $u$ 与 $n$ 互素。如果
$$
 \sum_{(p,t)\in\circ,\ D_p=D_t=D} a_pa_t E_{pt}^s\le e^L D^{s+w},
        \quad 0<s\le\delta/2,\quad s+w<1,\quad w<1 ,
$$
则由 (2417) 得到不需再检查约数的上界
$$
 \boxed{\quad
  \mathcal A^\circ_q\le
 \frac{\kappa_q e^L Z_q(s) Z'_q(w,s)}
                   {(q-1)(q^{1-s-w}-1)},\quad
       Z'_q(w,s)=\sum_{P^+(r)<q} I(r)K(r,s) r^{-1+w} .
       \quad}                                                       \tag{2420}
$$
这也是对不满足 (2414) 的有限区间可用的一条不等式，各 Euler 因子可由两个等比级数直接算出。

## 3. (2414) 的证明

### 3.1 临界点上的两条斜率

$q\le e^X$ 时用 (2415) 的 $B_D(u)^2\le C_D(0)$。按 [PRIMEMEAN §2.3](PRIMEMEAN.md)，以 $B_{1,-2-\log4}$ 放大，保留所有约数，所得 (2416) 的这一段小于 $e^{-X^3/8}$。以下固定 $q>e^X$，用 $x=\log q,\ N=\lceil x\rceil$。将 (2412) 的有序对按 $D^\beta\le E_{pt}<D^{\beta+1/N}$ 分组，$\beta=i/N$。此节把字母 $a$ 改作实参数，$D$ 的 top 指数用别的字母。
$$
 \begin{gathered}
 a=\log(x/m)\ge2^{30},\quad P_*=\max(P,a^{-4}),\\
 A=sx=\log(xP_*/2)+2a/x,\qquad B=wx=\log(xR/2)+2a/x,\\
 \tau=\rho a/x,\qquad L=x(1-1/a-4/a^2).
 \end{gathered}                                                    \tag{2421}
$$
两端均满足 $a-4\log a\le A,B\le a+2$，因 $m\ge2,\ R\ge1/2$。故 $0<s,w<1/8$ 且 $s<\delta/2$。由 $P\log P+R\log R=\log(2/m)$，
$$
         P A+R B\ge a+2a/x,\qquad
         w+(l-1/N)s\ge 2\tau .                                     \tag{2422}
$$
第二式用 $A/N\le(a+2)/x$，平移 $2a/x$ 的作用仅是支付网格宽度。

对所有 $t>1$ 有
$$
          2\sqrt{\rho\,t\,n_{c_\beta}(t)_+}-2\tau t\le L .         \tag{2423}
$$
确实取 $t_0=x^2/(2\rho a)$，则
$$
       n_{c_\beta}(t_0)=2a-2+
        \log\left(1-\frac{\log a-\log(m^2/(2\rho))}{2a}\right)
                  \in[a,\,2a-2-8/a].
$$
用了 $m^2/(2\rho)\le16,\ \log a\ge30\log2$。$t\le t_0$ 时用 $n(t_0)$ 放大再配平方，至多 $x n(t_0)/(2a)$。$t\ge t_0$ 时同 [PRIMEMEAN (1122)](PRIMEMEAN.md)，$g=t n,\ b=1+1/\log t,\ g'=n+b,\ tg''\le b$，故 $2gg''<(g')^2$，根式凹。在 $t_0$ 有 $n/2+b+b^2/(2n)<a$，故根式项含前面的 2 的导数小于 $2\tau$。这证明 (2423)。

在这一个组，由 (2414)、(2422) 和 (2423)，
$$
        \sum_{(p,t)\in\circ,\ D_p=D_t=D}a_pa_t E_{pt}^s
          \le D^{(\beta+1/N)s}e^L D^{2\tau}
          \le e^L D^{s+w}.
$$
所以 (2420) 适用。

### 3.2 两个 Euler 乘积

沿用原始的 $I$，包括小素数的 $4/3$。有
$$
 \boxed{\quad
       \log(Z_q(s)Z'_q(w,s))\le x/a+3x/a^2 .
       \quad}                                                       \tag{2424}
$$
取所有 $3\le\ell<q$ 的素数。把每个局部因子的对数用减 1 上界，得到
$$
  2\sum\ell^{-1+s}+2\sum\ell^{-1+w}
                      +4\sum\ell^{-1+w-s}+100 .                     \tag{2425}
$$
因为 $z=\ell^{-1+\max(s,w)}<.4$，两因子所有二次及以上的项总共至多
$2\sum_{i\ge2}(2+2i)z^i\le26z^2$，$\sum_{n\ge2}n^{-3/2}\le2$。三次出现的素数和中，最后一项含系数不超过 $4a^4(\log x+12)$。这里 $e^{B-A}=R/P_*\le a^4$。

按 [GROWTH §2](../n-tail-20261213/GROWTH.md) 中 $|\sum_{\ell\le e^y}\log(\ell)/\ell-y|\le6$ 的分部求和，前两项各至多
$$
        80+2e^{b/2}\log x+\frac{2e^b}b(1+2/b),\qquad b=A,B .
$$
所需端点 $e^{b/x}\le2,\ e^b/x\le1$，权 $e^{by/x}/y$ 先减后增或单调，故单项误差在乘 2 前不超过 40。计算最后两项时有一阶消去。写 $d_b=b-a,\ (p_A,p_B)=(P_*,R)$，按两项计，即使 $A=B$ 也计两次。则
$$
 \begin{split}
 \sum p_b&\le1+a^{-4},\qquad
 \sum p_b d_b\ge-4a^{-4}\log a,\\
 \frac1b&\le\frac1a-\frac{d_b}{a^2}+\frac{2d_b^2}{a^3},\qquad
      2e^b=x p_b e^{2a/x}.
 \end{split}
$$
第一行第二式由 (2422) 加上 $P_*-P$ 的改动。用 $|d_b|\le4\log a,\ 32(\log a)^2/a<.001,\ 4(\log a)/a<10^{-6}$ 和 $e^{2a/x}\le1+4a/x$，得到
$$
             \sum_b 2e^b/b\le x(1/a+.01/a^2),\qquad
             \sum_b 4e^b/b^2\le 2.01x/a^2 .
$$
其余 $260+4e^{a/2+1}\log x+4a^4(\log x+12)\le .5 x/a^2$，可用 $2e^a\le x\le4e^a,\ e^{a/2}\ge(a/2)^{12}/12!\ge a^8$。故有 (2424)。

### 3.3 总和及另一个有限形式

现在每组在 (2420) 至多
$$
     4q^{-1}\exp(2a+4-x/a^2)\le1/(q x^{40}),
$$
因 $x/a^2>100a,\ \log x\le a+2$。用 (2418) 合并 $N\le x+1$ 组，按所有整数 $q>e^X$ 以首项加积分求和，至多 $X^{-10}$。加上小 top 段得 $X^{-8}$。没有按各组分别重启历史。

在有效范围外，例如 $x<4\exp(2^{30})$ 时，(2420) 仍可逐轮使用。还有一个不丢掉同阶对的加权和的选择。记
$$
   H_D(s)=\sum_{p,t:\ D_p=D_t=D}a_p a_t E_{pt}^s .
$$
允许对每个 $q$ 另取 $0\le s\le\delta/2$，(2419) 与 (2417) 得
$$
  \boxed{\quad
    \mathcal A_q\le
        \frac{\kappa_q Z_q(s)}{q-1}
        \sum_{D:\,q_D=q}
                 \frac{I(r)K(r,s)H_D(s)}{D r^s}.
       \quad}                                                       \tag{2426}
$$
在 $s=0$ 可去掉 $K(r,0)$，改用 $H(r)$ 作为乘子，其中 $H$ 依 [DIRECTIONCOUNT (1110)–(1111)](DIRECTIONCOUNT.md)，理由为直接对 (2416) 用 $B_D(u)\le\sqrt{C_D(0)}$，即其不分方向的行和。这里 $H_D(s)$ 与该文的 $H(r)$ 不同。也可在 (2419) 保留同一组中实际出现的 $a,n$ 限制，将这一上界与 (2416) 取小。

**保留局部系数。** 在 (2426) 的每一对上，把 $K(r,s)E_{pt}^s$ 换成
$$
 \begin{split}
 &\sum_{u\mid r} h_s(u)u^s\min\big\{1,(L_{pt}(u,b_{pt})/u)^\delta\big\},\\
 &h_s(u)=\frac{J(u)I(u)}u
       \prod_{\ell\mid u}(1+(I(\ell)-1)\ell^{-1+s})^{-1}.
 \end{split}                                                       \tag{2427}
$$
$I(r)$ 仍在 (2426) 的分子上。直接对 (2416) 用 Cauchy，改取辅助权 $I(r)n^s/D$。其总和为
$$
    \frac{I(u)Z_q(s)}{u(q-1)}
          \prod_{\ell\mid u}(1+(I(\ell)-1)\ell^{-1+s})^{-1}
$$
因为在 $\ell\mid u$ 不再给 $n$ 重收 $I(\ell)$。其余各项是 $I(r)B_D^\circ(u)^2/(D n^s)$，乘 $J(u)$ 恰得 (2427)。对 Z 表改用 (1106) 与各同阶段方向列间的 Cauchy，可把取小项直接换成 $\mathbf1_{u\mid b_{pt}}$。在 $s=0$，$\sum_{u\mid b}h_0(u)=H(b)$，当场还原 (1111) 的第一行。

## 4. 数值复核（P-GRH-84 续，FINITE COMPUTATION）

### 4.1 真表

按 [UNIONCAP §4.1](UNIONCAP.md) 生成 .work/selplus_4096_3_13.rows.csv，读取 $10^7<p\le2^{43},\ q\le31$ 共 89386 颗真标签。SHA-256 与旧收据一致。有 85861 个共同阶只出现一次，1743 个出现两次，13 个出现三次。$D\le300001$ 的三颗均为单现，只用于这项统计，最小 $D=107415$。对全部 1782 个**无序**同阶异对，按 $r$ 的素数幂从低到高取第一端本原线的一个代表。在第二系数可逆时用 $(1,y)$，否则用 $(x,1)$，在相应小模数上逐个验证等式。若同一代表不在另一条线上就不再提升。同线层累乘即为 $b$。素数和平方层再与 linechoice.py 的两端独立编码比较。全表共 16780 次单端编码。A 表的比较用
$$
          E^{249}=\min\{r^{249},b^{249}
                   (k_pk_t/(\Gamma_p\Gamma_t)^2)^{1000}\}
$$
按有理数幂清分母，因 $r<2^{42}$，括号若至少 $2^{12}$ 可直接取 $r^{249}$。

各列表示 $D^{i/8}\le b<D^{(i+1)/8}$ 或把 $b$ 换成 $E$。早段截至 $2^{41}$，晚段为后两个二进窗。只列人数，**没有**把这些等权异对代替 (2412) 的带权有序和。

|范围|量|0|1|2|3|4|5|6|7|
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
|早早|$b$|1147|146|19|1|0|0|0|0|
|早晚|$b$|369|33|5|0|0|0|0|0|
|晚晚|$b$|52|9|1|0|0|0|0|0|
|全部|$b$|1568|188|25|1|0|0|0|0|
|全部|$E$|109|106|127|194|253|334|571|88|

有 800 对 $b>1$，无 $b=r$，128 对两端均 $k=1$。以 $D^{1/4}$ 为界只有 26 对方向合到该尺度，A 表则有 1567 对 $E$ 达此尺度。这是 (2412) 中给非零型统一留余量的实际损失。若单独处理零型，使用第一种量即可。样本的 $D$ 远小于 (2414) 的起点。

### 4.2 常数与两种 Cauchy 权

核 $a=2^{30},2^{44},10^{24}$ 的有理上下端，另用 $\beta=0,.01,\ldots,1$ 的整数幂核 $m$。对不超过 211 的奇素数、$1\le j\le8$，核 2024 个局部因子和 $s=0$ 的 (1110)。为彻底分开舍入与代数，给每个 $\ell^s$ 赋有理值 $9/8$，对两个或多个素因子按乘法扩充，检验 (2417) 中取 $2s$ 后的有限代数。对六个 top、$D<1300$ 的两种表共 230 格、936 个求和项，以每端 $\sqrt{P(u)}$ 表示 $(u,b)^s/u^s$，先按 Cauchy 左边合并再平方。两次各自核辅助权的截断和不超过无限几何级数乘积，并核 (2419)、(2426)、(2427) 的定向比较。此处有理值只供等式检查，(2423)–(2425) 的有效区间用 §3 的证明。

~~~sh
set -euo pipefail
python3 -I -B -S code/overlap.py | cmp - code/receipts/overlap.txt
~~~

## 5. 怎样接回同一份 (12)（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

用 [BLEND (334)–(336)](BLEND.md) 和 [REPORT §3.2](REPORT.md) 的原假设，四个 $t_c$ 仍取 $.1829,.1700,.1608,.1647$。在原三笔付款之后，给 $D>e^{X^4}$ 的未付份额 $\chi_{ip}$ 指定有理数 $s_{ip}$，$0\le s_{ip}\le\chi_{ip}$，其余取 0。只对 $\chi_{ip}-s_{ip}$ 求 (336) 的原式，同时下列两项任选一项。

* Z 与非零型分开。取两张表，第一张用 Z，$v_p=s_{0p}$。第二张用 A，$v_p=s_{1p}$。各自过 (2414)。
* 合表。用 A，$v_p=\max_i s_{ip}$，只过一次 (2414)。

**单一充分条件**为对每个 $n,c$ 的有限表都有上述选择，且剩余 (336) 在原门槛内。该算术条件未证明。表上可不等实际目标选出后再计算。取 $X=4\exp(2^{30})$，由 §1 和份额的单调性，在每个面板取实际目标后，新增范数至多 $2X^{-4}$。这里取两表时是两份范数相加，份额从同一个实际见证中分出。因 (337) 到 .2 的最小严格余量大于 $.00000452$，(336) 的首次越线证明不变，仍得 $B_V<1/25$，继而 (N)、LP，加 A2、V 得 [REPORT §3.1](REPORT.md) 的密度结论。

GRH 仅由 (336) 的基础付款继承。具体使用 [REPORT §4.1](REPORT.md) 的两族 $(Cd,C,C),(m,u,w),(Ad,A,1),(u_1\ell,u_1,\ell),([qd,u,w],u,w),(\ell d,\ell,1),(u,u,1)$ 及交换两根指数、第一族 $(1,1,1)$，其各次参数范围逐行同该节。不额外取可选删除。此法不会给 $D\le\exp(X^4)$ 的桥段自动付款。

## 6. 常数增大一点就可使放大后的零线价格发散（P-GRH-109 续，PROVED）

### 6.1 结论的范围

只用 (1106) 的**抽象方向价格**。每个奇数 $D=q r$，$q=P^+(D)$，只取 $D$ 无平方因子。可放若干标签，取份额 1，$h=g=D$。每个标签在 $D$ 的各素因子上给定一条斜率为单位的原点直线，在 top 上也可以要求同阶标签的斜率互异。升到合数用 CRT。记
$$
 \mathcal Z_{\rm line}
      =\sum_{\substack{p,t\\q_p=q_t}}
        \frac{\kappa_q I(r_p) I(r_t)}{D_pD_t}
                   \sum_{u\mid(r_p,r_t)} J(u)
                   \mathbf1_{\theta_p(u)=\theta_t(u)}.                \tag{2428}
$$
$p,t$ 在本节只是形式标签。也可把内和换成 $c_{pt}(e)/I(e)$，$e=(r_p,r_t)$。这给不大于 (2428) 的另一个价格，即零线在 Haar 下的精确交再按 (4) 乘放大因子。下述发散对二者均成立。

**定理。** 任给 $0<\beta<1,\ \varepsilon>0$ 以及 $0<d_0\le\beta$。只对 $\gamma\in[\beta-d_0,\beta]$ 把 (2414) 的 $c_\gamma$ 增至 $c_\gamma+\varepsilon$，其余不动。则在任意大的共同阶下限以外，有符合全部所改条件（甚至逐个 $0\le\gamma\le1$ 均满足）的表，使 (2428) 的两个版本都发散。可取同阶每对不同标签 $b_{pt}<D^\beta$。所以在这个正价格和以 (2412) 计数的条件族上，开区间内的常数不能在任何一小段统一上移。

不增常数时对 Z 表亦可直接控制 (2428)。在 (1106) 按 $D$ 先合并方向列，再对每个 $u$ 按 $D$ 取三角，得 (2416) 且 (2415) 的取小项改为 $\mathbf1_{u\mid b_{pt}}$。它不大于 §2 用的取小项，故 §§2–3 的上界适用。**没有**对原历史中的实际 (12)、原 (9) 或真实底数给发散结论。

### 6.2 固定一个很大的 top

以后 $\beta$ 固定，$l=1-\beta$，用 (2413) 的 $m,\rho$。设
$$
 \begin{gathered}
  \eta=\min(1,\varepsilon),\qquad
  L_0=10+|\log\beta|+|\log l|,\qquad
  H=-\beta\log\beta-l\log l,\\
  x=\log q,\quad a=\log(x/m),\quad
  a\ge\max(2^{60}e^{4L_0}\eta^{-4},10/d_0),\\
  t_0=x^2/(2\rho a),\qquad k_0=t_0/x,\qquad
  \lambda_0=\beta-10/a^2,\quad \lambda_1=\lambda_2=l+10/a^2 .
 \end{gathered}                                                     \tag{2429}
$$
这里 $k_0$ 只衡量因子个数。必有 $\min(\beta,l,\eta)\ge a^{-1/4},\ L_0<\log a/4,\ \eta a>10^4(\log a)^2$。还可用 $x\ge2e^a,\ e^{a/4}>a^{20}$，后一式取指数级数第 40 项。全节省略素数 2。

取 $y_i>1$ 为
$$
      2x e^{y_i}/y_i=\lambda_i t_0,\qquad
      U_i=\log\big(x\beta_i/(4\rho)\big),\qquad
             (\beta_0,\beta_1,\beta_2)=(\beta,l,l)
$$
的第一式的大根。则
$$
       |y_i-a|\le2L_0,\qquad |y_i-U_i|\le5L_0/a,\qquad
          \beta U_0+2l U_1=2\rho a-H .                             \tag{2430}
$$
确实 $y_i=U_i+\log(\lambda_i/\beta_i)+\log(y_i/a)$，$|U_i-a|<L_0$，在 $a\pm2L_0$ 用单调性可夹住唯一的大根，再把夹住的区间代入上式。最后的恒等式由 $2\rho\log(m/(4\rho))=-l\log l$。这里特意把 $y_0$ 的目标稍向下移，给同一阶上不同方向的交留出空间。

### 6.3 一个素数只入三处中的一处

对 $e^{x/2}<\ell<q$ 的各素数独立选择。每个素数有四种去处，空、0、1、2，权依次为 $1,z_{\ell0},z_{\ell1},z_{\ell2}$，其中
$$
 z_{\ell i}=2\ell^{-1+y_i/x},\qquad
 Z=\prod_\ell(1+z_{\ell0}+z_{\ell1}+z_{\ell2}).
$$
三个非空去处分别组成 $u,v,w$。记 $T_i$ 为对应的对数，$N_i$ 为对应的素因子个数。三个数两两互素。则
$$
 \begin{gathered}
       \log Z\ge x/a-x/a^3,\\
 \Pr\left(\ \text{对所有 }i,\quad
     |T_i-\lambda_i t_0|\le t_0/a^2,\quad
     |N_i-\beta_i k_0|\le10k_0/a\ \right)\ge1/2 .
 \end{gathered}                                                     \tag{2431}
$$

给出误差细节。用 (GROWTH §2) 在 $[x/2,x]$ 的指数权，
$$
 \left|\sum_\ell z_{\ell i}\log\ell
       -\lambda_i t_0(1-e^{-y_i/2})\right|\le24 e^{y_i}.
$$
$e^{y_i}=\lambda_i xy_i/(4\rho a)<x$。从赔率换成概率，每列损失至多 $12x\sum_{n\ge2}n^{-3/2}\le24x$。于是均值 $\mathbf E T_i$ 距 $\lambda_i t_0$ 小于 $t_0/a^5$。$\log Z$ 用 $\log(1+z)\ge z-z^2/2$ 与 $\log\ell\le x$ 得下界 $\sum_i\lambda_i k_0-3k_0/a^5-36\ge x/a-x/a^3$。计数均值下界为 $\mathbf E T_i/x$，上界用 $e^{y_i t/x}/t$ 的分部求和，只取后一半积分，得到
$$
     \mathbf E N_i\le80+\lambda_i k_0(1+2/y_i).
$$
故 $|\mathbf E N_i-\beta_i k_0|<4k_0/a$。$\operatorname{Var} T_i\le2x t_0$，$\operatorname{Var} N_i\le2k_0$。对六个偏差用二阶矩，失败率不超过 $3(8a^4+2a^2)/k_0<1/2$。这证明 (2431)，不需要三列之间独立。

### 6.4 每个低位只选一个公共约数

对满足 (2431) 事件的三元组，考虑
$$
         r=uv,\quad r'=uw,\quad D=qr,\quad D'=qr' .
$$
$|\log D-t_0|,|\log D'-t_0|\le3t_0/a^2$，且
$$
               \log u\le\beta\log D-6t_0/a^2
$$
以及带撇版本。对任意无平方因子的 $r$，称 $f\mid r$ 合格，若 $f$ 满足 (2431) 的第 0 列，$r/f$ 满足第 1 列，所有素因子都在上述区间。可取的 $f$ 总数至多
$$
               J_*=\exp\{(H+10L_0/a)k_0\}.                         \tag{2432}
$$
这是因为给每个 $f$ 权 $\beta^{\omega(f)}l^{\omega(r/f)}$，全部约数的和是 1，合格约数逐个至少 $1/J_*$。

对区间内素数组成的每个无平方因子乘积 $f$，独立以概率 $1/(4J_*)$ 标记。**标记属于整数 $f$，不属于某个 $r$。** 仅在 $r$ 恰好有一个被标记的合格约数时保留 $r$，并用这个约数作为它的公共部分。固定上述任一三元组，$u$ 同时成为 $r,r'$ 公共部分的概率至少
$$
           \frac1{4J_*}(1-2J_*/(4J_*))=\frac1{8J_*}.
$$
这避免了给同一个 $r$ 在不同配对上改换公共部分。$r$ 与 $r'$ 交的素因子恰为 $u$ 的素因子。这里 $v,w>1$，所以 $r\ne r'$。

### 6.5 指派直线并核全部条件

在每个保留的 $D=qr$ 上放
$$
      A_D=\left\lfloor B_{\rho,c_\beta+\eta}(D)\right\rfloor
$$
个标签。对 $|\log D-t_0|\le3t_0/a^2$，
$$
 \begin{split}
    x\left(1-\frac1{2a}+\frac{\eta}{4a}
                        -\frac{10\log a}{a^2}\right)
       &\le\log B_{\rho,c_\beta+\eta}(D)
         \le x(1-1/(8a)).                                         \tag{2433}
 \end{split}
$$
写 $\nu=(\log D)/t_0$。如 (2423) 的 $t_0$ 计算，$n_{c_\beta+\eta}(\log D)$ 与 $2a-2+\eta$ 的差在 $[-3(\log a)/a,6/a^2]$ 内。再用 $\log B=x\sqrt{\nu n/(2a)}$ 及 $1+h/2-h^2\le\sqrt{1+h}\le1+h/2$（$|h|\le1/2$）即得 (2433)。

对每个保留的 $r$，取它的唯一公共部分 $f$。在 $f$ 上各标签斜率都取 1。其余因子上分别取整数 $j$ 的剩余类，每个标签一个不同的 $1\le j\le2A_D$，选与 $r/f$ 互素的。由 $\omega(r/f)\le2 k_0$，排除的比例至多 $2k_0 e^{-x/2}<1/2$。在 $q$ 上可用同一批不同 $j$，因 $2A_D<q$。对于两个不同标签，现在
$$
       b_{pt}= f\,(r/f,|j-j'|)\le2A_D f<D^\beta .
$$
最后用 $6t_0/a^2>2x$。因此 $\gamma>\beta$ 的 (2412) 只可能含自项，至多 $A_D$；而 $B_{\rho_\gamma,c_\gamma}(D)^2\ge\exp(1.3x)$，用 $\rho_\gamma\ge1/2,\ c_\gamma\ge-2-\log32,\ \log D\ge(1-3/a^2)x^2/(2a)$ 即可。

$\gamma\le\beta$ 时，令 $t=\log D$。在 $0\le\gamma\le\beta$ 上，
$$
   \frac{d}{d\gamma}\{\rho_\gamma n_{c_\gamma}(t)\}\le-a/3 .
$$
确实 $|\partial_\gamma c_\gamma|\le2|\log(1-\gamma)|+1\le2L_0+1$，$n_{c_\gamma}(t)\ge 2a-10$。增加同一个 $\eta$ 后导数更小。因此在 $[\beta-d_0,\beta]$ 可用 $A_D^2$，在更左边可用未改常数，因 $d_0 a/3>\rho_\beta\eta$。这证明全部所需的条件。

### 6.6 汇总时抵消的两项

在第 6.4 节的同一三元组上，若 $u$ 被两边同时选作公共部分，则任意跨阶配对的 $c_{pt}(e)=e=u$。两个价格恰好一致，所有 $A_D A_{D'}$ 对共给
$$
            \frac{2^{\omega(u)+\omega(v)+\omega(w)}}{q^2 uvw}
                   A_D A_{D'} .
$$
不同有序三元组对应不同的有序 $(r,r')$，因为 $u=(r,r')$。用 (2431) 的概率表示以上求和，再对公共部分的标记取期望。用 $\lfloor z\rfloor\ge z/2$（$z\ge1$），得到本轮期望至少为
$$
 \frac{Z}{64q^2 J_*}
       \min_{\text{(2431) 事件}}
          \exp\left(\log B_{\rho,c_\beta+\eta}(D)
                   +\log B_{\rho,c_\beta+\eta}(D')
                   -\sum_{i=0}^2 y_i T_i/x\right).
$$
在该事件中，(2430) 给
$$
      \sum_i y_i T_i/x
         \le (2\rho a-H+20L_0/a)k_0
         =x-H k_0+20L_0 k_0/a .
$$
确实 $T_i/t_0$ 距 $\beta_i$ 至多 $11/a^2$，三项误差至多 $33(a+2L_0)/a^2$，再加 $(\beta+2l)5L_0/a$。这里的 $-H k_0$ 与 (2432) 的 $H k_0$ 相消，而 (2433) 两次出现的 $-x/(2a)$ 与 (2431) 的 $x/a$ 相消。因此期望至少为
$$
   \frac1{64q}
       \exp\left(\frac{\eta x}{2a}-
                      \frac{(20\log a+30L_0+1)x}{a^2}\right)
           \ \ge\ \frac1{64q}\exp\left(\frac{\eta x}{4a}\right) .  \tag{2434}
$$
后一式用 (2429)。每轮选一个达到期望的实现。按所有满足下限的 top 素数求和，用 [GROWTH §4](../n-tail-20261213/GROWTH.md) 的有限 Euler 乘积证明的素数倒数和发散即可。也可只取足够多轮以超过任意指定上界。构造没有改变原 (12) 或给任何一条真实素数指定新的阶。

### 6.7 数值核验

~~~sh
python3 -I -B -S code/overlapsharp.py | cmp - code/receipts/overlapsharp.txt
~~~

在三个大 $a$ 上核充分比较、在 99 个有理 $\beta$ 处核 (2430) 的对数消去。将三个 $\ell^{y_i/x}$ 另取三组有理权，枚举 37 至 59 的六个素数在四种去处的分配，核总重、期望、方差，并对三处均非空的 6300 项从概率还原有序价格。最后取 $q=97$、37 至 53 的五个素数，令 $r$ 有 $k$ 个因子，合格约数有 $j$ 个因子，分别取 $(k,j)=(2,1),(3,1),(3,2)$。核 1088 种标记及 150 个有序三元组，概率逐个等于 $p(1-p)^{2J-2}$，其中 $J=\binom kj,\ p=1/(4J)$。另核 24720 对同阶斜率的重合。这些检查针对构造的有限恒等式；没有用这批样本作 (2431) 渐近区间的证明。
