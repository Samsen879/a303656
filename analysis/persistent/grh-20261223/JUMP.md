# 第二类的次数可推至 $X^{3/2-o(1)}$ 一侧

## 1. 条件定理（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [NEARDEGREE §§1–2](NEARDEGREE.md) 的量词，原 [D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md)，schedule C，固定 parity、固定每颗的目标、新旧同一全体历史。取 $j\ge256$ 为整数，$X=2^j,\ V=\log X$，所有素数按 $X<p\le 2X,\ p\equiv3\bmod4$。用 $M=(p-1)/2,\ h=\operatorname{ord}_p9,\ g=\operatorname{ord}_p25,\ A=M/h,\ B=M/g,\ C=(A,B),\ P=AB,\ D=M/C,\ k=P/C^2,\ q=P^+(D),\ Q=q^a\Vert D,\ r=D/Q$。$I$、$\kappa_q$ 如 [BARE (1608)](BARE.md)。用 $q$ 时总假定 $D>1$，真实的两阶满足 $D>300001$，见 [ORDSCALE §1](ORDSCALE.md)。

令 $u,v$ 为正奇数，$c=(u,v),\ m=[u,v]$。定义
$$
 \begin{split}
 W_j(u,v)&=\sum_{s\mid u,\ t\mid v}
                      \min\left(st,\frac{\sqrt X}{[s,t]}\right),\\
 K_j(c)&=(\sqrt X c)^{1/3},\\
 H_j&=\max_{1<d<X,\ d\ {\rm odd}}
       \kappa_\ell I(d/\ell^{v_\ell(d)}),\qquad \ell=P^+(d),\\
 L_j&=8192 j^5 H_j .
 \end{split}                                                       \tag{1738}
$$
把 (1719) 的第二类 $Y_j^\star$ 在 $j\ge1024$ 时仅保留满足下式的分母对，称所得为 $Y_j^\dagger$，前面各窗不变。
$$
  \boxed{\qquad
      muv>\frac{X}{2 L_j^3}
                 \max\big(\sqrt X,\ W_j(u,v)^3/c\big) .
       \qquad}                                                       \tag{1739}
$$
**逐颗版本。** 还允许在 (1698) 的正项内取 $d=M/c$，略去 $d\le300001$，将 (1739) 的 $X/2$ 换成 $M$，$L_j$ 换成 $8192j^5\kappa_\ell I(d/\ell^{v_\ell(d)})$。这只在 $j\ge1024$ 额外收缩。它依赖于 $p$，而原版只按 $(j,u,v)$ 过滤完整的分裂差。证明对两种都成立。

**定理。** 在所列 GRH 和下述算术条件之下，原 (12) 对每个有限面板成立，故得 (N)、LP，再加 A2、V 得 [REPORT §3.1](REPORT.md) 的零密度结论。条件为
$$
      \boxed{\quad
      \sqrt{\mathfrak G}+10\sum_{j\ge256}\frac{X}{X-1}
                \big(\mathcal B(F_j^>)+1.664Y_j^\dagger\big)
                          \le .09205 .
             \quad}                                                  \tag{1740}
$$
其中 $\mathfrak G$ 仍为 [BARE (1609)](BARE.md) 的 $2^{41}$ 到 $2^{256}$ 有限段，$F_j^>,\mathcal B$ 为 [HIGHDEGREE (1699)–(1702)](HIGHDEGREE.md)。可换成 (1704) 的三条条件，把 $Y_j$ 改成 $Y_j^\dagger$。**(1740) 尚未证明。**

第二类分裂域的次数 $b=uv\varphi(m)$ 除 (1720) 外，在 $j\ge1024$ 还满足
$$
      b>\frac{X^{3/2}}{3.3 L_j^3\log V}.
      \quad\text{特别地}\quad
      b>X^{3/2-\epsilon}\quad
          (0<\epsilon\le1,\ j\ge 2^{16/\epsilon}).                   \tag{1741}
$$
这不涉及第一类，其次数分界仍为 (1705)。

**GRH 使用清单。** 新调用仅在 (1744)，用第一、第二族 $([s,t],s,t)$ 的 [LOGSPLIT (1144)](LOGSPLIT.md)。保留 NEARDEGREE §1 的两族 $(Cd,C,C)$、$(ua,u,u)$，真指标的两族 $(m_a,Ca,Ca)$ 和第一族 $([60,m_a],Ca,Ca)$（按 EXACTSIEVE 定义），两族 $(C,C,C),(Ca,C,C)$ 与第一族 $([60,Ca],C,C)$（按 PLAINPOWER (1526) 定义），高幂、虚质量及补偿的第一族 $(1,1,1)$，用途和范围见该文与 BARE §2.3。下面没有给未付的高次数项使用逐域抵消假设。

## 2. 为什么跳过可用的约数区间会留下大素因子

只考虑 NEARDEGREE §2 第 3 项的真实非零目标，因此 $10000P^2>M$。若没有在 $u=A,v=B$ 上被保留，则
$$
    Z=(P^2/M)^{1/3},\quad \Lambda=8192j^5\kappa_q I(r),\qquad
    \Lambda Z\le\max\{K,W\},\quad
        K=K_j(C),\quad W=W_j(A,B).                                  \tag{1742}
$$
这是因为 $[A,B]P=P^2/C$，逐颗版本的 $d=D$，且 $M\ge X/2$、$\Lambda\le L_j$。只需考虑 $j\ge1024$。

第一组为 $\Lambda Z\le W$。剩下的第二组满足 $W<K,\ \Lambda Z\le K$。这时必有 $C^4\le X$。当 $C^6\le X$ 时显然；否则由该文第 3 项有 $16P^2>MC^3$，因而 $C^3<16Z^3\le16\sqrt X C/\Lambda^3$，又 $\Lambda^3>16$。由此得 $\sqrt X/C\ge K$。在 $W$ 中取 $s=t=C$，知 $C^2<K$，即 $C<X^{1/10}$，特别地 $K<X^{1/5}$。另一方面，$P>\sqrt{X/20000}>K$。

将 $k=(A/C)(B/C)$ 的素因子含重数按任意顺序逐个乘上。从 1 起，设首次使 $C^2 z\ge K$ 的积为 $z$，最后乘入 $\ell$。因 $A/C,B/C$ 互素，$z=z_1z_2$ 可按这两轴分配，$z_1\mid A/C,z_2\mid B/C$，且 $(z_1,z_2)=1$。在 $W$ 中取 $(s,t)=(Cz_1,Cz_2)$。因 $W<K$，有
$$
      C^2 z/\ell<K,\qquad \sqrt X/(Cz)<K,\qquad
                        \ell>\sqrt X C/K^2=K .
$$
再单独取 $\ell$ 为一轴分母，另一轴取 1，得 $\sqrt X/\ell<K$。由于 $\ell\mid k\mid D$，可得
$$
        \boxed{\quad q\ge\ell>\sqrt X/K>X^{3/10},\quad
              QW\ge \sqrt X,\quad a\le3,\quad
              r\le X^{7/10}/C .\quad}                                \tag{1743}
$$
这一步要在 $W$ 内先乘共同的 $C$，再用单轴的 $\ell$，两次用途不同。

## 3. 分裂平均及第一组的一次付款

沿 [TWOINDICES §2](TWOINDICES.md) 的分母和，在这里把 $1/(32j)$ 去掉。对全部惰性素数
$$
                   \sum_p W_j(A,B)\le X j^3.                         \tag{1744}
$$
确实，固定 $s,t,\ m'=[s,t]\le X$，用两族 $(m',s,t)$ 的 GRH 和 (1144) 第一行。因次数 $st\varphi(m')\le X^3,\ V>700$，人数至多 $.507 X/(V st\varphi(m'))+10\sqrt X$。对主项取权 $st$，误差取 $\sqrt X/m'$。对给定的 $m'$，有 $\tau((m')^2)$ 种轴序，每个素幂指数 $i$ 有 $2i+1\le(i+1)(i+2)/2$ 种。这一数量至多有序三因子分解数，故总价至多
$$
 (10+.507/V) X
         \left(\sum_{t\le X,\ t\ {\rm odd}}1/\varphi(t)\right)^3
    \le (10+.507/700)X\big(1.296(1+V/2)\big)^3<Xj^3.
$$
用奇数 $\varphi$ 的乘积下界和 (1708) 的证明，$1.296(1+V/2)<.452j$。

由 [CENTER (104)](CENTER.md) 的完整非零均值，$M\mu_p\le .5+1.5 Z^{3/2}$。$10000^{-1/3}<Z\le.1$ 时除以 $Z$ 得至多 $.5\cdot10000^{1/3}+1.5\sqrt{.1}<12$，$.1\le Z\le1$ 时也成立。$Z\ge1$ 用 [UNIFORM (165)](UNIFORM.md)，
$$
             M\mu_p\le P/M+\max(2.08Z,4M/p)\le3.08Z,
$$
因 $P\le M^2$。所以第一组按 D-CRIT (4) 的一次价格，乘检验上界 5 后至多
$$
 10\sum_{j\ge1024}\frac1X\sum_p12\kappa_q I(r) Z\mathbf1_{\Lambda Z\le W}
       \le\frac{120}{8192}\sum_{j\ge1024}j^{-2}
       \le\frac{120}{8192\cdot1023}.                               \tag{1745}
$$
这里 $\kappa_q I(r)$ 被 $\Lambda$ 内相同的因子支付，并未假定其均值小。

## 4. 第二组的投影平方价

用 (1743) 和 [TWOINDICES (541)–(543)](TWOINDICES.md) 的首步。该处固定窗、固定 $a$ 后的行和只需 $Qe\mid M'\le X$，故对 $j\ge1024$ 也适用。记 $\Gamma$ 为 (173)，$T_I(r)=\sum_{d\mid r} J(d)/d$，$J$ 如 (1702)。对本组在第 $j$ 窗内的平方价，有
$$
 \begin{split}
 B_j&\le 2 H'_j,\qquad
 H'_j=\sum_{p\ {\rm 本组}}
     a^2\kappa_q I(r)^2 T_I(r)\frac{X\Gamma^2}{Q D^2}\\
   &\le \frac{36}X\sum_{p\ {\rm 本组}} W_j(A,B)
               \frac{I(r)^2 T_I(r)(C\Gamma)^2}{\sqrt X}.           \tag{1746}
 \end{split}
$$
确实 $q>31$，$\kappa_q=1$。对共同低位模 $(r,r')$ 用 (173) 和同一历史的 D-CRIT (4)，每对的核至多为 $(r,r')/I((r,r'))$ 乘两端各自的 $I(r)\Gamma/D$。按 $J$ 展开，固定 $a$ 的行和至多 $XT_I(r)/Q$；再对 $a$ 用 $\sum a^{-2}<2$。末式用了 $D=M/C\ge X/(2C)$ 和 $QW\ge\sqrt X$。因为要在同一检验函数上相加，这一节最后付的是 $\sqrt{B_j}$。

### 4.1 两个局部乘积上界

对所有奇数 $r\ge1$，
$$
             I(r)^2 T_I(r)\le 2^{17}r^{1/3},\qquad
             T_I(r)\le\tau(r)\le 2^{14}r^{1/8}.                      \tag{1747}
$$
由 $J(t^i)\le t^i/I(t)$，在素底 $t$、指数 $i\ge1$ 处，第一项因子至多 $I(t)^2+i I(t)$。把它三次方除以 $t^i$，与 1 取大。第二式取 $(i+1)^8/t^i$ 与 1 的大值。两个最大值从 $i=16$ 后均不能增加，因 $18^8<3\cdot17^8$。超过 256 的 $t$ 从首项已经不需修正，因为 $6^3\le256,\ 2^8=256$，且以后每一步的比值都不超过 $2^8/t$。算至 256 的全部奇素数，两个乘积向上取整为 841536785953935 和 82935533082656269994646522448423，分别小于 $2^{51},2^{112}$。

### 4.2 两种投影系数

若 $\Gamma\le1$，由 (1743) 及 (1747)，
$$
   \frac{I(r)^2 T_I(r)(C\Gamma)^2}{\sqrt X}
      \le 2^{17} X^{7/30-1/2} C^{5/3}\le 2^{17}X^{-1/10}.
$$
若 $\Gamma>1$，则 $16k^2>D$，所以 $Z/C>16^{-1/3}$。由 (173) 的上整，$C\Gamma\le(41 Z+C)/16\le3Z\le3K/\Lambda$。用 $I(r)$ 在 $\Lambda$ 中直接消去，得
$$
  \frac{I(r)^2 T_I(r)(C\Gamma)^2}{\sqrt X}
     \le \frac{9\cdot2^{14}}{8192^2j^{10}}
                X^{-1/6+7/80}C^{2/3-1/8}
     \le \frac9{4096j^{10}} X^{-1/40}.
$$
代入 (1746)，用 (1744) 及平方根的次可加性，得到
$$
 \sqrt{B_j}\le3072 j^{3/2}2^{-j/20}
                     +.4 j^{-7/2}2^{-j/80}.                         \tag{1748}
$$
两项下一窗的比值均不超过 .968、.992 中各自的一个，因为 $(1025/1024)^{30}/2<.968^{20}$、$2(.992)^{80}>1$。

## 5. 总价与剩余域的次数

(1745) 及 (1748) 的两项求和后，上端依次为 .000014319098241、.000001216145088、.000000000000205。合计用未上整的三个数，至多 **.000015535243533**。照 [NEARDEGREE §5](NEARDEGREE.md) 的同一预算，
$$
 \begin{split}
   .09205+.002143575000001+.000124385348127+.000015535243533
   &=.094333495591661\\
   &<.094337679105.
 \end{split}                                                       \tag{1749}
$$
因此即使取逐颗版本，(1740) 也足够。保留 (1704) 各项常数的理由与 (1721) 相同。该限制仍有 [HIGHDEGREE §6](HIGHDEGREE.md) 的方法障碍，因为那一面板只取未付的零目标。这里没有宣称 GRH 对真实域逻辑上不蕴涵 (1740)。

(1741) 第一式由 (1739) 和 [NEARDEGREE §2](NEARDEGREE.md) 的 $m/\varphi(m)<1.65\log V$ 直接得到。按 [ORDSCALE (1594)](ORDSCALE.md)，$H_j\le2^{W(j)}$，其中 $W(j)<4(j+1)/\lg j$，$\lg$ 是以 2 为底的对数。写 $s=\lg j\ge16$，有
$$
    \lg(3.3 L_j^3\log V)
       <39+16s+12(j+1)/s<14j/s\le\epsilon j
             \qquad (s\ge16/\epsilon).
$$
因 $3.3\log V<j,\ 39+16s\le19s,\ 19s^2\le 2^s$ 即够。例值用 $H_j$ 本身计算，列出 $b>X^\beta$ 的 $\beta$ 下界。各行只对应所列 $j$。

|$j$|1024|1280|1536|2048|4096|8192|16384|32768|65536|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|$\beta$|.9475|.9926|1.0246|1.0678|1.1447|1.1960|1.2321|1.2587|1.2793|

第一族与第二族同用时这是第一族的次数，第二族次数两倍。与 (1720) 在每个窗取强者。即使在第二类残余域的次数已经高于窗下端时，(1144) 对这些项仍是逐域平方根误差，不能由此推断没有分裂素数。

## 6. 数值检验

~~~sh
set -euo pipefail
python3 -I -B -S code/jump.py | cmp - code/receipts/jump.txt
~~~

[收据](code/receipts/jump.txt) 前两行按 (1747)、(1749) 的有理上界计算，幂的上端用 $2^{-96}$ 的根区间。对例值，固定 31 以内的因子数 $i$，枚举超过 31 的最大可行个数 $t$，各段均取最小的互异素数。最大权即 $\max (4/3)^i 2^{\max(t-1,0)}$。与 [ORDSCALE §2.2](ORDSCALE.md) 使用同一约数表原理。最后以 $\log j$ 代 $\log V$ 向上，采用 [moments.py](code/moments.py) 的 32 项对数区间，$\beta$ 向下取整至 $10^{-4}$。

缩小验证不使用 GRH 或渐近分界。对 $C^4\le X,\ P^6\ge XC^2$ 的样本，一种方法检查 $C$ 及依次乘入 $k$ 的素因子，另一种直接枚举 $s\mid A,\ t\mid B$，检查 $(st)^6\ge XC^2,\ [s,t]^3 C\le X$ 是否同时成立。未找到时必须确有 $\ell\mid k,\ \ell^3C>X$。在 7 个 $X$ 和 $1\le A\le239,\ A\le B\le409$ 的奇整数样本（$[A,B]\le X$）中有 97722 组，4105 组找不到单个合格分母对，均有大素因子。另以 fibrekit 在 $10^7<p\le10500000$ 的 15546 颗上逐颗检验 (1747) 和 $k\mid D$。上述两项输入条件成立的 1596 颗中，247 颗直接取 $C$，1328 颗由分配两轴的乘积找到，2 颗由单素数找到；19 颗跳过，另查所有分母后，15 颗找不到单个合格分母对。这是对 §2 中单项选法的测试，不排除多项相加也达到 $K$。
