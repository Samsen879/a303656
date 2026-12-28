# 两类都只保留高次数的正分裂和

## 1. 条件定理（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用原 [D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md)，schedule C、固定 parity、每颗一次给定目标、新旧同一完整历史。$\mathfrak G$ 为 [BARE (1609)](BARE.md) 的有限段。每个整数 $j\ge256$ 置 $X=2^j,\ V=\log X,\ L=\lceil\log_2 j\rceil$。本篇把 [DUALDIV](DUALDIV.md) 的第一类改成一次和，也给第二类增加辅助约数。两种算术输入可以分别使用，不主张两者有包含关系。

### 1.1 待证命题

只取 $X<p\le2X,\ p\equiv3\bmod4$ 的素数。令 $M=(p-1)/2,\ h=\operatorname{ord}_p9,\ g=\operatorname{ord}_p25$。分母 $u,v,a,m$ 取正奇数。对 $u,v\mid m$ 记 [HIGHDEGREE (1698)](HIGHDEGREE.md) 的加权分裂差除以 $X$ 为
$$
  S_j(m;u,v)=
     \sum_{\substack{p:\ m\mid M\\ u\mid M/h,\ v\mid M/g}}1/p,
       \qquad b=uv\varphi(m).
$$
两族次数分别为 $b,2b$，从 (1698) 直接读出。本篇不用第二族产生独立抵消，仅用此差识别惰性条件。置
$$
 \begin{split}
   Z_j&=\frac{X^{3/4}}{2^{29}j^2},\qquad
   T_j=\frac{X^{3/2}}{2^{600}j^{18}},\qquad K(c)=(\sqrt X c)^{1/3},\\
   g_j(u)&=u+2^{-195}j^{-6}K(u),\qquad
   \rho_j(u)=1+\mathbf1_{u^3\le Z_j},\\
   I(t)&=\begin{cases}4/3&t\le31\\2&t>31\end{cases}
      \quad(t\text{ 奇素数}),\qquad
   I(d)=\prod_{t\mid d}I(t),\qquad w(a)=\prod_{t\mid a}(I(t)-1).
 \end{split}                                                         \tag{1767}
$$
乘积只过不同素数。**第一类**取
$$
 \mathcal U_j=
  \sum_{u>X^{1/6}}g_j(u)\rho_j(u)
    \sum_{\substack{a\ {\rm squarefree}\\ ua\le X,\ u^3a>Z_j}}
            w(a) S_j(ua;u,u).                                        \tag{1768}
$$

**第二类**沿用 [JUMP (1739)](JUMP.md) 的 $Y_j^\dagger$ 中的分母对，取该式的整域版，即只看 $j,u,v$。精确地，令 $P=uv,\ c=(u,v),\ m=[u,v],\ z=mP$。要求
$$
 \begin{gathered}
 m\le X,\quad 20000P^2>X,\quad
 4000000\sqrt V(\log V)\,z>X,\quad
 (c^6\le X\ \text{或}\ 32P^2>Xc^3),\\
 j\ge1024\quad\Longrightarrow\quad
 z>\frac{X}{2 L_j^3}\max\{\sqrt X,W_j(u,v)^3/c\}.
 \end{gathered}
$$
这里 $L_j=8192 j^5 H_j$、$H_j,W_j$ 逐字取 (1738)，$L_j$ 区别于 $L$。定义
$$
 \begin{split}
  v_j(c,P)&=\min\{1.664\sqrt P,\
              1536(X/c)^{1/8}(2P^2/X)^{1/3}\},\\
  \mathcal D_j(u,v)&=
   \begin{cases}
      \{1\},&z>T_j,\\
      \varnothing,&z\le T_j,\ c^6>X,\\
      \{a:\ T_j/z<a\le(T_j/z)X^{1/L},\
                    P^+(a)\le X^{1/L},\ ma\le X\},
                    & z\le T_j,\ c^6\le X ,
   \end{cases}\\
  \mathcal V_j&=\sum_{u,v} v_j(c,P)
                 \sum_{a\in\mathcal D_j(u,v)} S_j(ma;u,v).
 \end{split}                                                         \tag{1769}
$$
第二类的 $a$ **允许重幂**。各对有序。所有条件均可在按该域数素数以前确定。

**定理。** 在开头 GRH 下，只要另有
$$
 \boxed{\quad
   \sqrt{\mathfrak G}+
     10\sum_{j\ge256}\frac{X}{X-1}
                       (\mathcal U_j+\mathcal V_j)\le .094 ,
          \quad}                                                      \tag{1770}
$$
每个有限面板的原 (12) 就成立。因此有 (N)、LP，再加 A2 和 V 得 [REPORT §3.1](REPORT.md) 的零密度结论。**(1770) 未证明。** 这个版本不用把各个辅助约数代进 $\mathcal L$，也不需要先给出逐域或逐窗的上限。保留的正项次数有统一下界
$$
 \begin{array}{c|c|c}
  & b\text{ 严格大于}&
    b>X^{\alpha-\epsilon}\text{ 的充分起点，另须 }j\ge256\\\hline
 \mathcal U_j&X^{3/4}/(1.65\cdot2^{29} j^2\log V)
             &\alpha=3/4,\quad j\ge(50+4\lg(1/\epsilon))/\epsilon\\
 \mathcal V_j&X^{3/2}/(1.65\cdot2^{600} j^{18}\log V)
             &\alpha=3/2,\quad j\ge(800+20\lg(1/\epsilon))/\epsilon .
 \end{array}                                                         \tag{1771}
$$
取 $0<\epsilon\le1$，$\lg=\log_2$。第二类还保留 (1720)，在 $j\ge1024$ 仍有 (1741) 的第一式。第二类新增模数不会增加它的总费用，具体有
$$
             \mathcal V_j\le 1.664 Y_j^\dagger.                       \tag{1772}
$$
对 $j\ge1024$ 且 $c^6\le X$ 的项，右端的 1.664 可换成 $2^{-24}$。证明见 §5。

### 1.2 GRH 范围

* 沿用 [BARE §2.3](BARE.md) 的 (1612) 和 $a_{256}$。真指标用两族 $(m_d,Cd,Cd)$、第一族 $([60,m_d],Cd,Cd)$，其中 $d,m_d$ 按 EXACTSIEVE。$a_{256}$ 用两族 $(C,C,C),(Cd,C,C)$、第一族 $([60,Cd],C,C)$，此时 $d$ 按 PLAINPOWER (1526)。虚质量、补偿及高幂用第一族 $(1,1,1)$。
* [NEARDEGREE §§2–5](NEARDEGREE.md) 的 (1723) 用两族 $(Cd,C,C)$。JUMP 的 (1744)–(1748) 和本篇 §4 对 $W_j$ 的总价只用两族 $([s,t],s,t)$ 的 [LOGSPLIT (1144)](LOGSPLIT.md) 第一式。
* §2 使用两族 $(u,u,u)$ 的 (1144) 第二式。没有用 GRH 给 (1768) 或 (1769) 的剩余高次数项一个假设外的平均误差。

## 2. 用互补的约数付第一类

沿用 [BARE §2](BARE.md) 的首次越线论证，在 (1612) **未向下缩到 .0943** 的 .094337679105 内付款。以下每个实际素数用
$$
 A=M/h,\quad B=M/g,\quad C=(A,B),\quad P=AB,\quad
 D=[h,g]=M/C,\quad n=(h,g)=M/[A,B],\quad k=D/n=P/C^2.
$$
在 (1769) 取真实对时即为 $u=A,v=B,c=C,m=[A,B]$。$q=P^+(D), Q=q^{v_q(D)}, r=D/Q$。对给定目标记 $P_p$ 为早轮取真实历史、本轮取 Haar 的平均命中率，$\mu_p$ 为完整 Haar 的单颗均值。由 D-CRIT (4)，
$$
       \kappa_q P_p\le\kappa_q I(r)\mu_p\le I(D)\mu_p,                \tag{1773}
$$
因 $\kappa_q\le I(q)$。一次项乘以同一检验函数的上界 5。由 $1/M=2/(p-1)\le 2X/((X-1)p)$，费用形式为 (1770)。投影平方另开方。

按 [ORDSCALE §2.1](ORDSCALE.md)，$C^6\le X$ 的零目标及其中 $10000P^2\le M$ 的非零目标已付。现对 $C^6>X$ 的下列目标用 (1768)：

* 全部零目标以及 $16k^2\le D$ 的非零目标。由零目标直线及 [UNIFORM (173)](UNIFORM.md) 有 $M\mu_p\le C$。其中包括 $10000P^2\le M$ 的非零目标。
* 其余非零目标中 $[A,B]P\le T_j$ 的部分。这时 $10000P^2>M$，用 [JUMP §3](JUMP.md) 的 $M\mu_p\le12Z$，其中 $Z=(P^2/M)^{1/3}$。因 $Z^3\le2CT_j/X$，有 $12Z\le2^{-195}j^{-6}K(C)$。

所以 $M\mu_p\le g_j(C)$。每颗只须在 $u=C$ 收费。在 $D$ 上有
$$
 I(D)=\sum_{a\mid D,\ a\ {\rm squarefree}} w(a).
$$
若 $u^3>Z_j$，全部都进入高次数价。若 $y=Z_j/u^3\ge1$，则
$$
 I(D)\le25 y^{1/3}
             +2\!\!\sum_{\substack{a\mid D,\ a>y\\a\ {\rm squarefree}}}
                        w(a).                                       \tag{1774}
$$
取 $R=\prod_{t\mid D,\ t>31}t$。若 $R>y^2$，在这些素因子上所有子集等权，把互补的两个子集配对，其中至少一个乘积 $>y$。再乘上小素因子的所有选择即得第二项。若 $R\le y^2$，用
$$
 I(D)\le (4/3)^{10}\prod_{31<t<64}\max(1,2t^{-1/6})\,R^{1/6}
         <25y^{1/3},
$$
对所示七个奇素数的系数取六次方核验。

余下只付 (1774) 的第一项。对 $X^{1/6}<u\le Z_j^{1/3}<X^{1/4}$，用两族 $(u,u,u)$ 的 (1144) 第二式，照 [DUALDIV (1762)](DUALDIV.md) 有 $\sum_{p:u\mid C}1/p\le2.11/\sqrt X$。奇数 $u$ 至多 $.501 Z_j^{1/3}$ 个，有非空区间时上端至少 $2^{42}$。又 $\sum_{u\le z}u^{-2/3}\le3 z^{1/3}$。所以未乘 $10X/(X-1)$ 的价格至多
$$
  \frac{25\cdot2.11}{\sqrt X}
     \left(.501 Z_j^{2/3}
           +3\cdot 2^{-195}j^{-6} X^{1/6} Z_j^{4/9}\right).
$$
从 256 求和，$j^{-4/3},j^{-6}$ 分别用 $3/255^{1/3}$ 和 $1/(5\cdot255^5)$，得含外系数的总价至多 **.000189272768629**。

## 3. 第二类的约数区间，含 $I(k)$

第一类以外按 [NEARDEGREE §2](NEARDEGREE.md) 和 [JUMP §§2–5](JUMP.md) 先付 (1723) 与 (1739) 删除的非零目标。这里只用它们分别给出的 .000124385348127 和 .000015535243533 两笔费用。第二类余下的真实对在 (1769) 所用分母对内，且 $10000P^2>M$。$z=mP>T_j$ 的用 $a=1$，价格见 §5。以下须另看 $z\le T_j$，因此 $C^6\le X$。必有 $j\ge1024$。事实上 $z\ge P^{3/2}>X^{3/4}/20000^{3/4}$，而 $.75j+11\le 600+18\lg j$ 对 $256\le j\le1024$ 成立，由导数和右端点即得。

### 3.1 一个带权的跳跃结论

将 $K=K(C)$，$W=W_j(A,B)=\sum_{s\mid A,t\mid B}\min(st,\sqrt X/[s,t])$。放
$$
     B_*=\max(1,I(k)/2^{152})\le X^{3/40}.
$$
这里及后面用
$$
       I(d)\le 2^{152}d^{3/40},\qquad I(d)\le128d^{1/8}
                  \qquad(d\text{ 正奇数}).                          \tag{1775}
$$
分别把局部比的 40 次与 8 次幂同 1 取大，超过 16384 的素数不再需要，见 §6。

若 $W<K B_*$，则有
$$
 \begin{gathered}
   C<X^{1/10}B_*^{-6/5},\qquad KB_*<X^{49/200},\\
   k=k_0 k_1,\qquad C^2 k_0<K B_*,\qquad
    1\le\Omega(k_1)\le3,\qquad
    t\mid k_1\ \Longrightarrow\ t>\sqrt X/(K B_*)>X^{51/200}
       \quad(t\text{ 素}),\\
                q>X^{51/200},\quad QW\ge\sqrt X,\quad v_q(D)\le3.
 \end{gathered}                                                       \tag{1776}
$$
$\Omega$ 计重数。下面证明此结论。

由 $A/C,B/C$ 互素，每个 $d\mid k$ 都能取到一项
$$
    \min(C^2 d,\sqrt X/(Cd))
$$
（按两轴分配 $d$ 再补 $C$），也能单取 $\min(d,\sqrt X/d)$。前者达到 $K B_*$ 的区间为
$$
   \left[\frac{KB_*}{C^2},\frac{\sqrt X}{CKB_*}\right],
   \quad\text{上端与下端之比 }K/B_*^2\ge X^{1/60}.
$$
上端大于 1，因为 $C\le X^{1/6}, K\le X^{2/9}, B_*\le X^{3/40}$。取 $k$ 中所有 $\le X^{1/100}$ 的素因子含重数之积 $f$。其余不同素因子不超过 100 个，故 $B_*\le I(f)$，且 $I(f)^3\le f$（逐素数）。若 $C^2\ge K/B_*^2$，则区间下端 $\le B_*^3\le f$。从 1 乘上 $f$ 的因子，任何一步都小于区间比，必有约数在区间内，矛盾。得到 $C^2<K/B_*^2$，即第一条的 $C$ 界，进而
$$
          K B_*<X^{1/5} B_*^{3/5}\le X^{49/200}.
$$

对 $k$ 的任一素因子 $t>K/B_*^2$，若 $t\le\sqrt X/(KB_*)$，看第二个区间 $[KB_*,\sqrt X/(KB_*)]$。其端点比大于 $X^{1/100}$，$t f\ge t B_*^3>KB_*$，且 $t>X^{1/100}$ 保证 $tf\mid k$。从 $t$ 开始乘上 $f$ 的因子，必有 $d\mid k$ 在第二区间内，也矛盾。于是这些 $t$ 全部大于 $\sqrt X/(KB_*)$，积记为 $k_1$（含重数）。其余素因子的积 $k_0$ 必小于 $KB_*/C^2$，否则从 1 开始逐个乘入，因每个因子至多为第一区间比，必进入第一区间。若 $k_1=1$ 就有 $P=C^2 k_0<K B_*<X^{49/200}$，与 $P^2>X/20000$ 冲突。又 $k\mid D<X$，故 $k_1$ 至多三个因子。取其中任一 $t$，有 $q\ge t$ 且 $W\ge\sqrt X/t$，即得 (1776)。所需的是两个不同区间。只看 $C^2d$ 的一项不足以推出 $QW\ge\sqrt X$。

### 3.2 只用 $n$ 的约数增大模数

写 $Y=T_j/z\ge1$。由 $P^2=zc$（真实对 $c=C$），
$$
        Z\le 2^{-199}j^{-6} K Y^{-1/3}.                              \tag{1777}
$$
将 $n=M/m$ 中所有 $t\le X^{1/L}$ 的完整素幂相乘为 $n_0$，余积 $n_1$ 的素因子含重数不超过 $L$。若 $n_0>Y$，从 1 开始逐个乘入其素因子直到首次超过 $Y$。得到 $a\mid n$，$Y<a\le Y X^{1/L}$，故 $a\in\mathcal D_j(A,B)$，而且 $ma\mid M$。这一颗由 (1769) 支付。不能把 $a\mid k$ 当成 $ma\mid M$ 的证明。

余下 $n_0\le Y$，只要对这些素数做 §4。由 [EARLYSQUARE (1689)](EARLYSQUARE.md)，
$$
 I(n)\le 1.071 Y^{1/5}2^L\le2.142 j Y^{1/5}.                         \tag{1778}
$$
对 $d$ 用上包络 $H^*(d)=\prod_{t^i\Vert d}(I(t)^2+iI(t))$，空积为 1。由 [JUMP (1747)](JUMP.md) 的局部乘积证明，
$$
 I(d)^2 T_I(d)\le H^*(d)\le 2^{17}d^{1/3},\qquad
 T_I(d)=\sum_{v\mid d}J(v)/v ,
$$
其中 $J$ 同 (1755)。$H^*$ 整除单调、次乘，逐素数由 $I(t)\ge1$ 即得。又 $H^*(d)\le6^{\Omega(d)}$。这些事实也适用于 $k$ 与 $n$ 有共同素因子的情况。

## 4. 剩余非零目标的两种付款

### 4.1 $W\ge K B_*$

由 (1773)、$M\mu_p\le12Z$、(1777) 及 (1778)，
$$
     \kappa_q M P_p
       \le12\cdot2^{-199}j^{-6}K Y^{-1/3}
                         \cdot2^{152} B_*\cdot2.142j Y^{1/5}
       \le12\cdot2^{-47}\cdot2.142 j^{-5} W .
$$
两族 $([s,t],s,t)$ 的 GRH 按 (1744) 给 $\sum W\le Xj^3$。用 $M\ge X/2$，含 5 的总价至多
$$
         120\cdot2^{-47}\cdot2.142/1023<2\cdot10^{-15}.              \tag{1779}
$$

### 4.2 $W<K B_*$

用 (1776)。按 [JUMP §4](JUMP.md) 同一历史的投影平方，固定 $a_q=v_q(D)$ 后按 $J$ 展开，行和至多 $XT_I(r)/Q$，再对 $a_q$ 用 $\sum a_q^{-2}<2$。这里只需要 $q>31,\ a_q\le3,\ QW\ge\sqrt X$，故 (1746) 给
$$
   B_j^{\rm pair}\le\frac{36}{X}
         \sum_{p\ {\rm 本组}} W
             \frac{I(r)^2 T_I(r)(C\Gamma)^2}{\sqrt X}.              \tag{1780}
$$
$\Gamma$ 同 (1608)。若 $\Gamma=1$，用 $r\le\sqrt X KB_*/C$，有
$$
 \frac{I(r)^2 T_I(r) C^2}{\sqrt X}
   \le2^{17}X^{-5/18} C^{16/9} B_*^{1/3}
   \le2^{17}X^{-1/10}.
$$
若 $\Gamma>1$，则 $C\Gamma\le3Z$，见 JUMP §4.2。此时把 $r\mid k_0 k_1 n_0 n_1$ 用足，
$$
 \begin{split}
 I(r)^2 T_I(r)&\le2^{34} k_0^{1/3}Y^{1/3}6^{3+L},\\
 \frac{I(r)^2 T_I(r)(C\Gamma)^2}{\sqrt X}
   &\le 2^{-350}j^{-9}
              X^{-1/9} C^{1/9}B_*^{1/3}
    \le 2^{-350} j^{-9} X^{-17/200}.
 \end{split}
$$
第一步对 $k_0,n_0$ 分开用 $2^{17}d^{1/3}$，其余两者按因子数。第二行用 (1777)、$k_0<KB_*/C^2,\ Y\ge1,\ 6^L\le6j^3,\ 9\cdot6^4<2^{14}$。末步由 $C<X^{1/10}B_*^{-6/5}$ 剩 $X^{-1/10}B_*^{1/5}$，再用 (1775)。

将 (1744) 用于 (1780)，平方根之和不超过
$$
 \sum_{j\ge1024}
   \left(3072 j^{3/2}2^{-j/20}+6\cdot2^{-175}j^{-3}\right)
       \le .000001216145088.                                        \tag{1781}
$$
首项从 1024 起公比上限 .968，次项用递减积分。这是整批的范数价格，未对检验函数二次乘 5。

## 5. 核查第二类正权和总价

对每个待付的实际对 $u=A,v=B$，有 $10000P^2>M$。按 [EARLYSQUARE (1692)](EARLYSQUARE.md) 和 (1773)、(1775)，
$$
 \kappa_q M P_p\le
   \min\{1.664\sqrt P,\ 12 I(D) Z\}\le v_j(C,P).
$$
所以 §3 中 $z>T_j$ 或有辅助约数的项都可由 (1769) 支付。若 $a=1$，此价格定义已给出 (1772)。为核在 $z\le T_j$ 时的重数，对任一分裂项的 $(p,u,v)$（不要求 $u=A,v=B$）写 $n'=M/m$，则可用的 $a$ 至多 $\tau(n')\le2^{14}(n')^{1/8}$ 个，由 (1747)。因此
$$
 \frac{v_j(c,P)\tau(n')}{\sqrt P}
 \le 2^{76/3} X^{-1/12}P^{1/24}
 \le 2^{76/3}X^{-7/144}<2^{-24}.                                    \tag{1782}
$$
第一步用 $(X/c)n'\le X^2/P$，第二步用 $c^6\le X,\ P^2=zc\le X^{3/2} c$。末步用 $j\ge1024$。若 $z>T_j,\ c^6\le X,\ j\ge1024$，只取 $a=1$，因 $P\le X c$，相应比值至多 $2^{34/3}(c/X)^{1/24}\le2^{34/3}X^{-5/144}<2^{-24}$。这就核实了 (1772) 的两项结论。

第一类有 $u^3a>Z_j$，第二类有 $z a>T_j$。在 [NEARDEGREE §2](NEARDEGREE.md) 的奇数上界 $d/\varphi(d)<1.65\log V$ 取 $d=ua$ 或 $ma$ 得 (1771) 左边。用 $1.65\log V<j$，分母的二进对数分别小于 $29+3\lg j,\ 600+19\lg j$。令 $v=\lg(1/\epsilon)$，两起点的二进对数分别至多 $6+(1+6/50)v$ 和 $10+(1+30/800)v$。代回，并用两对数上界除以 $j$ 递减即得 (1771)。例如 $\epsilon=1/100$ 时可用 $7658,93288$，因为 $6.6438<\lg 100<6.64386$。

将 (1770) 与 §2、(1723) 的付款、JUMP §5、(1779)、(1781) 合并，名义上各项单独上整后为
$$
 \begin{split}
   &.094+.000189272768629+.000124385348127
        +.000015535243533+.000000000000002+.000001216145088\\
   &=.094330409505379<.094337679105.                                 \tag{1783}
 \end{split}
$$
由 (1612) 的首次越线证明即得定理。各步都可先在有限面板执行，只在正项合计时用无穷和。

## 6. 数值复核、边界及局限

~~~sh
python3 -I -B -S code/twodegrees.py | cmp - code/receipts/twodegrees.txt
python3 -I -B -S code/twosample.py | cmp - code/receipts/twosample.txt
~~~

(1775) 在 16384 内的 1899 个奇素数处，40 次幂乘积的上整整数有 6061 bits，8 次幂的有 50 bits，分别小于 $2^{6080},2^{56}$。(1774) 的小乘积六次幂向上取整为 235816617，小于 $25^6$。twodegrees.txt 同时记录各项先精确加再上整的结果。下表用 $1.65\log V<1.65 L$，把分母上整到严格较大的二次幂，给出 (1771) 的 $\log_X b$ 下界，未同 (1720)、(1741) 取大。

|$j$|1024|1536|2048|4096|8192|16384|32768|65536|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|第一类|.697265|.714192|.722656|.735839|.742675|.746215|.748046|.748992|
|第二类|.733398|.982421|1.107910|1.299560|1.397583|1.444702|1.470886|1.484741|

twosample 对 756 个合成分解检查 (1776)，含 $B_*>1$ 的 636 个和实际跳过区间的 60 个。合成大因子 $193\cdot2^{540}+1$ 用底数 3 的半次幂为 $-1$ 核验。任一素因子上 3 的阶被 $2^{540}$ 整除，故该素因子超过此整数的平方根。另在 $10^7<p\le10500000$ 的 15546 颗惰性素数上用 fibrekit。按 $j=23$ 的缩小检验，20 颗 $C^6>X$ 各核六个 $y$，66 个用小根基，54 个用互补。1215 颗 $20000P^2>X$ 各核五个 $Y$，有辅助约数 1667 次，其中 489 次可用非平方自由约数。其余 4408 次核 (1778) 及 $H^*(n)$。这里没把辅助约数限制成互异素因子，也没据此断言 (1770) 成立。

**现有数值约束不够。** 取 [PAIRPROJECTION (1501)–(1503)](PAIRPROJECTION.md) 的改动两窗，面板仅含改动项，目标全零。只需 §2 的第一类和改动后保留的两族 $(u,u,u)$ 分裂估计。若这些约束能给 (1770) 的远端价格上界（取 $\mathfrak G=0$），则首次越线检验内积至多 $.094+.000189272768629<1/5$，与该面板相矛盾。该检验只说明缺少固定底数的信息，没有推出真实 GRH 和 (1770) 逻辑独立。
