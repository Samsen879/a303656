# 以阶的根基给不同 top 和阶比统一分配额度

## 1. 同一份 (336) 的三种增补（P-GRH-141 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本篇用 [TOPPOWER §2 (529)](TOPPOWER.md) 和 [KERNELPRICE (466)–(468)](KERNELPRICE.md)，只在那里用第一族 $(1,1,1)$ 的 $\zeta_{\mathbb Q}$ 的 RH。其余各笔保留各自的假设。全篇仍是 [BLEND (336)](BLEND.md) 的 D-CRIT (12)，原 schedule C、同一新旧历史、固定 parity、对每颗一次预定一个目标。只在首次超支的反证中付检验内积，不能将它直接从 T 的 W5 中减去。

对惰性素数 $p>2^{39}$，置
$$
 \begin{gathered}
 h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,\quad
 D=[h,g],\quad n=(h,g),\quad k=D/n,\quad f\in\{h,g\},\\
 C=(p-1)/(2D),\quad j=\lfloor\lg p\rfloor,\qquad
 q=P^+(D),\quad Q=q^a\Vert D,\quad r=D/Q,\\
 B=\lfloor\lg D\rfloor,\quad Y=2^B,\qquad
 \operatorname{rad}(d)=\prod_{\ell\mid d,\ \ell\ \rm prime}\ell .
 \end{gathered}
$$
$\lg$ 的底为 2。限 $D>300001$，**允许 $a=1$**。$\widehat Q,\sigma$ 用 (527)，$t,\alpha_t,\Lambda_t$ 用 KERNELPRICE §1，$E_t=\lg(\Lambda_t/\alpha_t)$，也可用上界。以下三种付款可逐颗逐类型同时选，重合只付一次。

### 1.1 只看指定的一轴

每颗每种类型可任选一轴的阶 $f$。令 $m=\lfloor\lg f\rfloor,\ \psi_m=3\lceil\sqrt{m+1}\rceil$。用 $\mu_p=1$ 支付零型，非零型可用
$$
 \mu_p=\min\{f/n,\ R_p/n,\ (21/10)(D/n^2)^{1/3}+2/C\}
$$
中的任一上界，$R_p$ 是 [POWERSTRIP (679)](POWERSTRIP.md) 的非零表示数最大值。允许删除满足下式的项：
$$
 \boxed{\quad
   2^{44+\psi_m}(1+m)^2\,\kappa_q I(r)\mu_p\, f\,\operatorname{rad}(f)
                     \le jD .\quad}                              \tag{690}
$$
此项不用 GRH。对比 (464)，在 $\mu_p=f/n$ 时分子核心改为 $f^2\operatorname{rad}(f)/n$，在零型时是 $f\operatorname{rad}(f)$。原 (464) 仍可使用。

### 1.2 同阶的费用

从此要求 $B\ge512$。每个选入本条的标签指定一行 $t$ 及与 [RATIOPRICE §1](RATIOPRICE.md) 相同的辅助阶
$$
 h\mid\widetilde h,\quad g\mid\widetilde g,\quad
 [\widetilde h,\widetilde g]=D,\quad
 (\widetilde h,\widetilde g)=w,\quad
 \xi=\widetilde h/w,\quad\zeta=\widetilde g/w,\quad
 K=\xi\zeta=D/w,\qquad L=\max(\xi,\zeta).
$$
允许两个选择 $i=1,2$。$A_1$ 仅含 $K$ 的最大素因子，$A_2$ 含其全部素因子，$K=1$ 时都为空。令
$$
 \begin{gathered}
  R_i(d)=\prod_{\ell\mid d,\ \ell\notin A_i}\ell,\qquad
  H_i(w)=\prod_{\ell^e\Vert w,\ \ell\in A_i}\ell^e
           \prod_{\ell^e\Vert w,\ \ell\notin A_i}\ell^{(e-2)_+},\\
  \Phi_1=6\lceil\sqrt{B+1}\rceil+\lceil\lg(B+1)\rceil,\qquad
  \Phi_2=4\lceil(B+1)^{1/3}\rceil^2 .
 \end{gathered}                                                    \tag{691}
$$
此处和以下局部乘积总是只过素数，$e>0$。定义
$$
 \boxed{\quad
 P=\min_{i=1,2}2^{\Phi_i}\min\left\{
 \frac{D^{1/3}}{K^{4/3}H_i(w)^{1/3}},\
 \frac{R_i(w)^{1/2}}K,\
 \frac{\sqrt D}{KL\sqrt{H_i(w)}},\
 \frac{R_i(w)}{L^2}
 \right\}.\quad}                                                 \tag{692}
$$
这四项分别使用低位公因子、可取值数、以及它们和单个阶对的整除界的组合。对同一个 $(D,t)$ 上同一个 $(\xi,\zeta)$，取
$$
 V_{\xi,\zeta}=\max_{p,\text{类型}}\frac{B^2g_p^2}{j^2},
 \qquad g_p=\sqrt{G_p},                                           \tag{693}
$$
其中 $G_p$ 可取 (285) 的零型或非零型局部上界。空集取 0。若 $Q\ge r$，非零型还可将 $g_p$ 换成 $6(k^2/D)^{1/3}$，这项的补差仅对 $C\le D^{1/3}$ 另收一次，详见 §3。$k$ 始终用**实际**阶。

允许删除的第二条判据是同组一次检验
$$
 \boxed{\quad
 2^{90+E_t}\,D r^t
      \sum_{\xi,\zeta} \operatorname{rad}(K)\,P\,V_{\xi,\zeta}
      \le\widehat Q .\quad}                                      \tag{694}
$$
第三种用法是 (694) 的单颗充分条件。取实际阶，在 $Q\ge r$ 的非零型，若有某行 $t$ 满足
$$
 \boxed{\quad
  2^{96+E_t}\,D^{1/3}r^t\,\tau(D^2)\,
             \operatorname{rad}(k)\,k^{4/3}P\le\widehat Q,\quad}  \tag{695}
$$
则可逐颗选择该行及此付法。这里 $\tau$ 为约数个数。实际上每个 $D$ 上的有序互素阶比至多 $\tau(D^2)$ 种，$B\le j$，$36<2^6$。若同一 $(D,t)$ 还加入其它标签，仍须重核 (694) 的并组。以 $G_p$ 取 (285) 或用刚才的替换时，有限截断只需检查 $l\le 2j_{\max}$ 的无穷组行，因为 $P\ge D^{-2},\ g_p\ge1/D$（RATIOPRICE §1.1），(694) 迫使 $2^{10l}\le 2D^4j_{\max}^2$。

合计另付检验内积小于 $2^{-34}$，加上 [POWERSTRIP §3.2](POWERSTRIP.md) 的另一个 $2^{-34}$ 仍在 TOPPOWER 的 $.0000011$ 以内。原 (336) 和 (550a) 的门槛不动。

## 2. 根基的三个加权计数

每个下面的和只过正奇数。首先
$$
 \sum_{\ell>2,\ \ell\ \rm prime}\frac1{\ell\ln\ell}<\frac32 .
$$
在 $1<s<2$，$\sum_{\ell>2}\ell^{-s}\le\ln\sum_{d\ \mathrm{odd}}d^{-s}\le\ln(1+1/(2s-2))$。第一步只需将有限个 Euler 因子展开后再取上确界，第二步按长 2 的间隔积分。在 $1,2$ 间的积分是 $1.5\ln(1.5)+.5\ln 2<1$，从 2 到无穷用 $\sum_{d\ge3,\ \mathrm{odd}}1/(d^2\ln d)\le1/(2\ln3)<1/2$。可先作有限素数和后积分，所得估计与素数上限无关。

取 $X=2^{b+1},\ b\ge0$ 为整数。在(696) 用 $v=3/(2\lceil\sqrt{b+1}\rceil)$，以 $(X/d)^v$ 放大各项，得
$$
  \sum_{d\le X}\frac{1}{\operatorname{rad}(d)}
  \le X^v\prod_{\ell>2}
       \left(1+\frac{1}{\ell(\ell^v-1)}\right)
  \le X^v\exp(1.5/v)\le2^{\psi_b}.                               \tag{696}
$$
最后两步用 $\ell^v-1\ge v\ln\ell$ 和 $\ln2>.69$。只须算到 $X$ 的素数。

另取 $X=2Y,\ B\ge512$。对每个互素有序对 $(\xi,\zeta)$，仍用 $K=\xi\zeta$，记 $N_i(K)=\sum_{d\le X/K}1/R_i(d)$。下式覆盖 $K\le X$ 的**全部**比值：
$$
       \sum_{\xi,\zeta}\frac{N_i(K)}{\operatorname{rad}(K)}
                       \le 2^{\Phi_i},\qquad i=1,2.               \tag{697}
$$
若 $i=1$，先从 $d$ 去掉 $A_1$ 中的素因子。原指数有至多 $B+1$ 种，因底数至少为 3。其余部分为 $d'$。用 $(X/(Kd'))^v$ 放大后，写 $y=1/(\ell^v-1)$。忽略 $d'$ 的额外互素限制，局部因子至多
$(1+2y/\ell)(1+y/\ell)$，因为 $\xi,\zeta$ 互素，正指数只能放在一边。故左侧至多 $(B+1)X^v\exp(4.5/v)$。取 $v=2/\lceil\sqrt{B+1}\rceil$ 即得。

若 $i=2$，分母直接等于 $\operatorname{rad}(Kd)$。使用 $(X/(Kd))^v$，局部因子为 $1+(3y+2y^2)/\ell$。因 $\ln\ell>1$，左侧至多
$X^v\exp(4.5/v+3/v^2)$。取 $s=\lceil(B+1)^{1/3}\rceil,\ v=2/s$，以 2 为底的对数至多 $2s^2+(2.25s+.75s^2)/.69<4s^2$，这里 $s\ge9$。这也说明为什么 $A_2$ 可把 $K$ 与 $w$ 的相交素因子全部免计，但常数大于只免一颗的情形。

### 2.1 (690) 的总价

按 [POWER §1.1](POWER.md) 及完整周期计数，$\mu_p$ 界住 $D$ 乘全周期 Haar 概率。$f/n$ 这一支是因为给定所选轴的值后，另一轴的值至多一种，另一轴周期为 $Dn/f$。按 KERNELPRICE §3.3，每颗的检验内积至多 $5\kappa_q I(r)\mu_p/D$，检验函数非负且不超过 5。在任一固定 $f$，不管 $q$、$D$ 如何变化，所有素数整除 $(9^f-1)(25^f-1)$，所以 $\sum j<8f$。按此合并，再用 (696)，总价严格小于
$$
 \frac{40}{2^{44}}\sum_{m\ge0}
        \frac{2^{-\psi_m}}{(1+m)^2}
          \sum_{2^m\le f<2^{m+1}}\frac1{\operatorname{rad}(f)}
 \le\frac{80}{2^{44}}<2^{-37}.
$$

## 3. 同一阶对上四个矩估计的合计

考虑本次实际分配的一个有限面板，固定 $B,\xi,\zeta$。令 $a(w)$ 为这一对上 $D=Kw\in[Y,2Y)$ 的全部已选素数的 $\sum\ln p/D$，不分行 $t$。每颗只计一次。(693) 中的辅助数可以大于实际阶，理由见 RATIOPRICE §2，仍有
$Da(w)\le\ln\gcd(9^{\xi w}-1,25^{\zeta w}-1)$。基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 [P-NTAIL-360 (M2)](../n-tail-20261213/NATIVE_CLIP.md) 给
$$
 \max_w a(w)\le4/L,\qquad
 \sum_w a(w)^4\le \frac{44^4}{K^2}(1+\ln(2Y))\le\frac{44^4 B}{K^2}.
$$
第二式将 $a(w)$ 降序排列，第 $j'$ 个的四次方至多 $44^4/(K^2j')$，共至多 $2Y$ 个。

若只看 $d\mid w$，将 (M2) 的 $X$ 取为 $Y/d$、距离集合的点同乘 $d$，给
$\sum_{d\mid w}a(w)\le1000\sqrt{Y/d}/K$。这里的和固定 $d$ 对 $w$ 作。具体缩放见 POWERSTRIP §4.2 的 I 行，公因子无须是素数幂。$Y/d<1$ 的非空情形有 $K=1,\ Y/d>1/2$，单项上界足够。现在
$$
 H_i(w)^{1/2}=\max_{d\mid w}\frac{\sqrt d}{R_i(d)} .
$$
逐素数取最大值即得。将最大值放大到和，代入前式得
$$
       \sum_w a(w)\sqrt{H_i(w)}
                 \le 1000\sqrt Y\,N_i(K)/K.                     \tag{698}
$$
特别地，同时保留 $K$ 中指定的素因子和 $w$ 中的其它大幂是合法的。

用 $P_{i,s}$ 表示 (692) 中去掉 $2^{\Phi_i}$ 的第 $s$ 项。下表各行估计 $\sum_w a(w)^2/P_{i,s}$。简记 $N=N_i(K)\ge1$。

|$s$|所用运算|上界|
|---|---|---:|
|1|对 $(a\sqrt{H_i})^{2/3}(a^4)^{1/3}$ 作 Hölder|$100\cdot44^{4/3} B^{1/3}N^{2/3}$|
|2|对 $a^2/\sqrt{R_i}$ 作 Cauchy|$44^2\sqrt{BN}$|
|3|一次单项界、一次 (698)|$4000 N$|
|4|两次单项界|$16 N$|

前两行里的 $Y/D\le1$ 或无此项。各行和不超过 $2^{15}\sqrt B\,N$。把 $1/P$ 的各个最大值用和界住，对 $i$ 分别用 (697)，得到
$$
 \boxed{\qquad
  \sum_{\xi,\zeta,w}\frac{a(w)^2}{\operatorname{rad}(K)P}
                       \le2^{16}\sqrt B .\qquad}                 \tag{699}
$$
这也是逐个阶对择优而不多占一笔额度的依据。

### 3.1 先处理截出的 $1/C$

若 (693) 对某非零型使用 $6(k^2/D)^{1/3}$，按 (685)（其代数证明只用 $Q\ge r$，与 $a\ge2$ 无关），$\sqrt G\le g_p+e_p$，其中 $e_p=(3/C)\mathbf1_{C\le D^{1/3}}$。其余 $e_p=0$。按 $g_p:e_p$ 分配该颗的实际函数，两份可分别使用局部系数 $g_p$ 和 $e_p$。在固定 $D$ 上，$C$ 互异，$\sum e_p\le3B$。该份单独用 (529) 的固定行 $t=1/4$，无需再除以 $\alpha_t$。用 $\Lambda_t<2^7,\ \sigma<3,\ r^{1/4}/\widehat Q\le256B^2D^{-3/8}$，平方范数至多
$$
   2^{20}\sum_{B\ge512}B^4\,2^{-3B/8}<2^{-133}.
$$
每窗 $\sum 1/D\le1$，级数相邻项比小于 $4/5$。

### 3.2 所有行和所有同轮交叉

在固定 $(D,t)$ 仅取分到这一行的素数，写 $a_t(w)$ 表示 $a(w)$ 中相应部分，$A_{D,t}=\sum_p g_p$。用 $\ln p\ge j/2$ 及 Cauchy，
$$
 A_{D,t}^2\le \frac{4D^2}{B^2}
  \left(\sum_{\xi,\zeta}\operatorname{rad}(K)P V_{\xi,\zeta}\right)
  \left(\sum_{\xi,\zeta}\frac{a_t(w)^2}{\operatorname{rad}(K)P}\right).
$$
这里 $w=D/K$ 随阶比而定。在整个历史中先对行用 $\sum_t\alpha_t=1$ 的带权 Cauchy，再按 (529)、(694)，主份的平方范数至多
$$
 \sum_t\sum_D\frac{\sigma 2^{E_t}r^t A_{D,t}^2}{\widehat Q D}
 \le \frac{4\sigma}{2^{90}}\sum_{B\ge512}\frac1{B^2}
       \sum_{\xi,\zeta,w}\frac{\sum_t a_t(w)^2}
                                   {\operatorname{rad}(K)P}
 \le 12\cdot 2^{-74}\sum_{B\ge512} B^{-3/2}<2^{-72}.
$$
这里对 (699) 只用一次，因为同一颗已指定**一个** $t$，所以 $\sum_t a_t(w)^2\le a(w)^2$。不同 $B$ 也只在 (529) 已界住全部交叉之后才相加。再用 $\sum_{B\ge512}B^{-3/2}\le2/\sqrt{511}$。主份范数、$1/C$ 那一份和 (690) 合付不足 $2^{-34}$。最终有 $.000001096261885+2\cdot2^{-34}<.0000011$。

## 4. 从因子分解读出范围

令
$$
 \begin{gathered}
 U=q^b=(Q,k),\quad \rho=Q/U,\quad k=Uk_0,\quad
 d=r/k_0,\quad n=\rho d,\quad J(d)=\prod_{\ell^e\Vert d}\ell^{(e-2)_+},\\
 \operatorname{rad}(r)\le r^\omega,\quad
 \operatorname{rad}(k_0)\le r^\theta,\quad k_0\le r^\gamma,\quad
 J(d)\ge r^\chi,\qquad
 0\le\omega,\theta,\gamma,\chi\le1 .
 \end{gathered}                                                   \tag{700}
$$
可以总取 $\theta=\omega,\ \gamma=1,\ \chi=0$。以下所有指数均用 $Q\ge D^z$。写 $\eta=1/j'$，$e_\eta$ 用 [POWERSTRIP §3.1](POWERSTRIP.md) 的显式表或公式，故 $\tau(D^2)\le2^{e_\eta}D^\eta$。下端 $B\ge L_0\ge512$；$L_0$ 是整数。

### 4.1 完全缺少 $q$ 的轴

若 $b=a$，取 $f$ 为缺少 $q$ 的轴的阶，则 $f\mid r$，因而 $f\le r,\ \operatorname{rad}(f)\le\operatorname{rad}(r)$。当 $Q<r$，这不一定是较短轴。例如在小表 $p=271$ 时 $h=15,g=27,D=135,q=5,r=27$，应取 27，取 15 则根基大于 $\operatorname{rad}(r)$。取
$$
 u=0\ \text{（零型）},\qquad
 u=\max(0,(1-2\delta)/3)\ \text{（非零型且 }n\ge D^\delta,\ 0\le\delta\le1\text{）}.
$$
由 $\mu_p\le 5D^u,\ \kappa_q\le4/3,\ I(r)\le\tau(D^2),\ m\le B$，(690) 的一个充分条件为
$$
 z\ge \frac{\omega+u+\eta+(52+e_\eta+2\lg L_0)/L_0+3/\sqrt{L_0}}{1+\omega}.
                                                                    \tag{701}
$$
这里用了 $\lceil\sqrt{B+1}\rceil\le\sqrt B+1$、$B+1\le2B$ 及 $j\ge1$。取 $\delta=0$ 不限制 $n$。若只知道 $\operatorname{rad}(f)\le r^\omega$ 这条更弱的条件，(701) 仍成立。它不要求 $Q\ge r$。

### 4.2 四种非零型范围

写 $c=\mathbf1_{b>0}$。这里 $c$ 仅是指示数，和 parity 无关。置
$$
 \sigma_0=\begin{cases}(1-2/a)_+,&b=0,\\1-b/a,&b>0.\end{cases}
$$
在 (695) 中，忽略 $2^{\Phi_i}$ 以前的四项按下表定义 $\lambda,\mu,\nu$。行号是 (692) 内层的次序，$i$ 是外层选择。

|行|$i$|$\lambda$|$\mu$|$\nu$|
|---|---:|---:|---:|---:|
|1|1|$2/3$|$\theta-\chi/3$|$c/a-\sigma_0/3$|
|2|2|$1/3$|$(\omega+\theta)/2+\gamma/3$|$(1+c)/(2a)+b/(3a)$|
|3|1|$5/6$|$\theta+\gamma/3-\chi/2$|$c/a-2b/(3a)-\sigma_0/2$|
|4|2|$1/3$|$\omega+4\gamma/3$|$(1-2b/3)/a$|

具体地，$D^{1/3}\operatorname{rad}(k)k^{4/3}P\le2^{\Phi_i}D^\lambda r^\mu Q^\nu$。对实际阶有
$$
 H_1(n)\ge Q^{\sigma_0}J(d),\quad
 L\ge U,\qquad \operatorname{rad}(k)=q^c\operatorname{rad}(k_0),\qquad
 R_2(n)\operatorname{rad}(k)=q\operatorname{rad}(r).
$$
这些关系逐项给出表格，最后一式保留 $n,k$ 中相交素因子只计一次的节省。

取任一行使 $\Delta=1+\mu-\nu\ge1/2$。用 $\Phi_i\le6B^{\beta_i}+7+\lg B$，其中 $\beta_1=1/2,\ \beta_2=2/3$，以及 $\widehat Q\ge Q/(256B^2)$，有以下 (695) 的充分条件：
$$
 \boxed{\quad
 z\ge\max\left\{\frac12,\,
 \frac{\lambda+\mu+\eta+t+
        (112+E_t+e_\eta+3\lg L_0)/L_0+6L_0^{\beta_i-1}}
        {\Delta+t}\right\}.\quad}                                \tag{702}
$$
事实上将 $r=D/Q$ 代入即得。$\mu$ 允许为负，所需单调性只用 $\Delta+t>0$。常数项随 $L_0$ 增大均递减。任何有限面板也可直接核 (690)、(694)、(695)。

### 4.3 任意正余量的统一下端

对 $0<\epsilon\le1$，设
$$
 l=\max(33,\lceil16/\epsilon\rceil),\qquad
 \mathcal L_\epsilon=\left\lceil\max\left\{512,\,
    8(112+2^l+4^l)/\epsilon,\ (72/\epsilon)^3\right\}\right\rceil .
                                                                   \tag{703}
$$
$B\ge\mathcal L_\epsilon$ 时，在 (701)、(702) 里取 $\eta=t=1/l$，则 $e_\eta=4^l,\ E_t\le2^l$，见 POWERSTRIP §3.1。由 $\lg L_0\le\sqrt{L_0}$，两式分子的全部损失均不超过 $\epsilon/8+\epsilon/8+\epsilon/8=3\epsilon/8$。因此下列每个范围都成立：
$$
 \begin{array}{ll}
 z\ge(\omega+u)/(1+\omega)+\epsilon, &\text{在 §4.1，}\\
 z\ge\max\{1/2,(\lambda+\mu)/\Delta\}+\epsilon,
                                    &\text{在 §4.2。}
 \end{array}                                                       \tag{704}
$$
如 $(\lambda+\mu)<0$，直接用 $\Delta+t\ge1/2$。$\epsilon>1$ 时范围为空。表中各颗可选择不同的行及适用参数，同组并用由 (695) 保证。

**一次 top。** $a=1,b=1$ 时，(701) 的零型和所有非零型的主指数分别为 $\omega/(1+\omega),(\omega+1/3)/(1+\omega)$。无根基条件时即 $1/2,2/3$，$\omega=1/2$ 时是 $1/3,5/9$。$a=1,b=0$ 时，第 1 行非零型可取
$$
             \frac{2+3\theta-\chi}{3+3\theta-\chi}.
$$
例如 $\operatorname{rad}(k)\le\sqrt r$ 时取 $7/9$；$k=1$ 且 $J(r)\ge\sqrt r$ 时取 $3/5$。三个式子的数值均另加 $\epsilon$。

**所有高次 top。** 若 $a\ge A\ge2$，固定 $\omega$，则不必再查 $k$ 即可对所有非零型取主指数
$$
 \boxed{\qquad
 z_A(\omega)=\min\left\{
  \frac{5+3\omega}{7+3\omega-1/A},\
  \frac{3+3\omega}{5+3\omega-3/A}\right\}.\qquad}                \tag{705}
$$
确实取 $\theta=\omega,\gamma=1,\chi=0$。若 $b>0$，写 $H=2+3\omega,\ S=2-3/a,\ x=b/a$。第 2、4 行主比分别为
$H/(H+S-x),\ (H+3)/(H+3+S+2x)$。第一项递增，第二项递减，在 $x=S/(H+1)$ 相等；只在该交点及其左侧才需要选第 2 行，此时 $\Delta\ge1/2$。第 4 行还可直接用 $x\ge1/a$。若 $b=0$，第 2 行主比为 $H/(H+2-3/(2a))$，小于上述两界。将 $a$ 换成 $A$ 只增不减，结合 (704) 即得。

例如 $\omega=1/2$ 时，$A=2,6,16$ 分别给出 $13/16,3/4,72/101$，随 $A$ 增大趋于 $9/13$。这个条件包括 $r$ 中每个素因子的次数均至少为 2 的情形。$\omega=5/6$ 时 $A=2$ 给 $5/6$，因而在 $a=2,b=1$、$Q\ge D^{5/6+\epsilon}$ 的 [POWERSTRIP (680)](POWERSTRIP.md) 中，还可要求 $\operatorname{rad}(r)>r^{5/6}$。$\omega=1$ 时 (705) 退回原 (678)，不改变那一结论的下端。

## 5. 整数核验与局限

~~~sh
python3 -I -B -S code/radical.py | cmp - code/receipts/radical.txt
~~~

[收据](code/receipts/radical.txt) 取 $D<16384$ 的全部奇数，每个 $i$ 核 140202 个有序 $(\xi,\zeta,w)$，直接枚举 $s\mid w$ 求 $\max s/R_i(s)^2$。另用 fibrekit 取 $7\le p\le2^{21}$ 的 77830 颗惰性素数，令 $.7(j+1)$ 代替 $\ln p$ 再向上取整检验矩估计，(698) 只在右边保留实际取最大值所用的那些 $s$。合计 1654 个窗与阶比组、77488 个不同阶对、5583 次缩放。对 $B<3$ 的小例在四次矩上用 $\max(B,3)$。未用这些样本代替解析证明。

其中 $q\nmid n$ 有 383 颗，取较短轴会违反根基上界的有 5 颗。一次 top 且 $q\mid n,\ \operatorname{rad}(k)^2\le r< k^2$ 的有 988 颗，$A_2$ 给 $H_2>H_1$ 的有 864 颗。第四节四行逐项清六次幂，另核 $2\le A\le80$、$\omega=i/12$、$1\le b\le A$ 的 42107 个比较。

(701) 和 (702) 的 $z$ 向上取六位。下表前两列取 $\omega=1$，分别为缺少 $q$ 的零型、非零型。后三列依次是 $a=1,b=0,\theta=1/2,\chi=0$ 的第 1 行，$a=2,b=0,\omega=\theta=1/2,\gamma=1$ 的第 2 行，$a=2,b=1,\omega=1/2,\gamma=1$ 的第 4 行。完整参数编号在收据，$j'$ 为 (700) 下的倒数编号，$t$ 编号同 KERNELPRICE。

|$\lg L_0$|零型|非零型|一次|二次齐全|二次少一幂|
|---:|---:|---:|---:|---:|---:|
|16|.563962|.730629|.879540|.933946|.929669|
|24|.542210|.708877|.842746|.813702|.856871|
|64|.519007|.685674|.805334|.763391|.827861|
|128|.508743|.675410|.790573|.749175|.819610|

本条仍不能支付 $h=g=D$ 的一般零型。此时 (690) 分子中有 $D\operatorname{rad}(D)$，(694) 只能取 $K=1$，(692) 的内层四项均至少为 1。特别在 $j\le 2B$ 时两条均不通过。真实的剩余标签还必须考虑方向及多重性。
