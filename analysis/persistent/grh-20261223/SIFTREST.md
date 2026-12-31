# 组 2 中 top 下降的共同指标与实际一次费用

对 [SHAREDCUT (5659)](SHAREDCUT.md)，用 $s=P^+(M)$ 及 $C$ 两套 GRH 表直接支付一部分剩余内积。取 [SIFTLOW (5925)](SIFTLOW.md) 的 D3 行为例，B224 新付 $.008736403700135606$ 后还有 $.009746751532$。在 $P^+(M)>q$，B224 全付 $j\ge224,\ C^6\le2^j$ 的零格和其中 $\Gamma_p=1$ 的非零格，也全付 $j\ge96,\ L\le\sqrt M$ 的非零格。另有跨整个组 2、不要求 top 下降的付款。**还未支付全部余表。**

## 1. 量词和一次价（P-GRH-93、98 续，CONDITIONAL）

基线 746e4ff051208df29c8ecaf2069cc1875ced14c8，原 schedule C。唯一额外假设为

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本篇新增调用只有 §3 的两族 $(dva,d,d)$，$d$ 为奇数，$v,a$ 为下面的约数见证，允许 $d$ 和 $va$ 有共同因子。其余调用仍按 [SHAREDNORM §4](SHAREDNORM.md) 和 SHAREDCUT §§1–4 的原假设与用域。这里不借用旧的 (1149)。

固定任一 parity、整数 $J\ge257$、(5641) 的允许删格集及 (5656) 的一个可行点 $P$（包括越线轮选择）。目标仍逐颗指定一次，保留新旧全体生成的同一份历史。沿用 [SIFTDIR (4900)](SIFTDIR.md)，以下素数 $2^{41}<p\le2^{256}$ 且 $p\equiv3\bmod4$，$\lg$ 为以 2 为底的对数，
$$
\begin{gathered}
 j=\lfloor\lg p\rfloor,\quad X=2^j,\quad M=(p-1)/2,\quad
 h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,\quad h_0=(h,g),\\
 D=[h,g],\quad C=M/D,\quad k=D/h_0,\quad L=C^2k=M^2/(hg),\\
 q=P^+(D),\quad r=D/q^{v_q(D)},\quad s=P^+(M),\qquad
 \mathcal J=\{p:241<q<2^{24}\},\quad
 \mathcal O=\{p\in\mathcal J:s>q\},\\
 I(a)=\prod_{\ell\mid a}i_\ell,\qquad
 i_\ell=4/3\ \ (\ell\le31),\qquad i_\ell=2\ \ (\ell>31).
\end{gathered}                                                       \tag{6300}
$$
乘积只过奇素数。$\mathcal O=\mathcal J\setminus\mathcal R$，与 (5906) 的 $O_\ell$ 无关。在 $\mathcal O$ 有 $s\mid C,\ s\ge257,\ L\ge66049$。组 2 的 $\kappa_q=1$。以 $t_p=\min(\Gamma_p,E^+/h_0)$ 记 [BRIDGEGRAM (4401)](BRIDGEGRAM.md) 的非零格因子。$E^+$ 严格用该式整数下取整，$\Gamma_p$ 按 SHAREDNORM §1.1。由 (5604)、(5608)，两格的内积和边缘满足
$$
 \begin{split}
 0\le b_{p0}&\le5 I(r)\pi_{p0}/D,\qquad
 0\le b_{p1}\le5 I(r)t_p\pi_{p1}/D,\qquad \pi_{p0}+\pi_{p1}=1,\\
 z_{p0}&=C,\qquad z_{p1}=Ct_p,\qquad
 \boxed{\qquad\sum_{i=0}^1 b_{pi}/z_{pi}\le 5I(r)/M.\qquad}
 \end{split}                                                         \tag{6301}
$$
若 $z_{p1}=0$ 则该格内积为零，和式略去它并视为全付。正项算术表可以包括整组，内积只读 $\mathcal A$ 中的实际格。

对非零格有以下方便的无根号充分条件。置 $a_1=2M/h,\ a_2=2M/g,\ l=2M/D$。在 (4401) 的根式分子中，把 $p-2+(a_1+a_2+l-3)+(a_1a_2-a_1-a_2-l+2)\sqrt p$ 换成更大的 $p-1+a_1a_2\sqrt p$。由 $a_1a_2=4L,\ C/h_0=L/M$ 得
$$
 z_{p1}\le \tfrac12+ L\sqrt p/M
      \le \tfrac12+1.415\, L/\sqrt M .                                \tag{6302}
$$
末步用 $M\ge2^{40}$。不对 $\Gamma_p$ 或 $t_p$ 作平均假设。后文的 $n$ 是带号，不是 (4401) 用的 $h_0$。

## 2. 三张表的精确接口（P-GRH-98 续，CONDITIONAL）

表内每颗使用一个正奇数 $d\mid C$，取 $n=\lceil\lg d\rceil$。表 S 用 $d=s$ 只限 $\mathcal O$，表 D 和表 A 都用 $d=C$ 限整组 $\mathcal J$。表名 D 不表示阶的带号。带宽、权值 $w_d$ 和额外限制如下，已有的 $41\le j\le255$ 也要同时满足。
$$
\begin{array}{c|c|c|c}
 \text{表}&n&w_d&\text{额外限制}\\\hline
 \mathrm S&9\le n\le\lceil5j/16\rceil&1&-\\
 \mathrm D&7\le n\le\lceil5j/16\rceil&1&-\\
 \mathrm A&19\le n\le\lceil j/6\rceil&d/2^n&j\ge184,\ d^6\le X
\end{array}                                                         \tag{6303}
$$
写 $\lambda_d=w_d$，在 A 表改写为 $\lambda_d=2^nw_d=C$。令 $F_{jn}$ 与 $H_{jn}$ 为对应收据的两个上界，表名作上标。各格有
$$
 5\sum_{p\text{ 在格内}}\frac{\lambda_d I(r)}M\le F_{jn},
 \qquad
 5\sum_{p\text{ 在格内}}\frac{\lambda_d}M\le H_{jn}.                        \tag{6304}
$$
格内 $p$ 仍须满足对应集合的所有条件。证明在 §§3–6。S 用 [siftrest](code/receipts/siftrest.txt) 的 cell 行，D、A 分别用 [siftrest_full](code/receipts/siftrest_full.txt) 的 cell、anchor 行。行内六个整数为 $j,n$ 及乘 $10^{30}$ 后向上取整的 $F$、§5 第二法、§5 第一法、$H$。后文只用 $H^{\rm S}$，一并列出其余两张表以便复核。

**用法。** 可在三张表逐格任取非负有理数 $\alpha_{jn},\xi_{jn}$。令 $w_i$ 是 (5659) 或 (5918) 原费表的任一组已付权。新权和一次追加费为
$$
 \begin{split}
 w'_{pi}
 &=\min\left(1,\ w_{pi}+
       \sum_{\text{含 }p\text{ 的格}}
           \frac{\lambda_d}{z_{pi}}\left(\alpha_{jn}+\frac{\xi_{jn}}{I(r)}\right)
                    \right),\\
 B&=\sum_{\text{格}}\big(\alpha_{jn}F_{jn}+\xi_{jn}H_{jn}\big),\qquad
 U(P,w)\le U(P,w')+B .
 \end{split}                                                         \tag{6305}
$$
这是 (6301) 逐格求和。三张表可能重叠，增量相加后截在 1，每份仍只付一次。远段的 $s_i$ 未变。可以改用同一可行点上的真实增量与 $B$ 取小，也可以把每个 (6304) 通过 (6301) 给出的线性条件直接保留。此处给出把部分内积从待估和中拿掉的**显式价格**，不声称对已读入全部真素数的原 SDP 一定有严格改进。

## 3. GRH 分裂计数与带上求和（P-GRH-03、98 续，CONDITIONAL）

以下在固定格内先用 $w_d$。置
$$
 N=M/d,\qquad U=j-n+1,\qquad 2^{U-2}<N<2^U,\qquad D\mid N .
                                                                     \tag{6306}
$$
取 $v$ 为 $\prod_{\ell\le31,\ \ell\ {\rm odd\ prime}}\ell$ 的正约数，$a$ 为素因子全部大于 31 的奇 squarefree 数，允许 $v=a=1$。当 $va\mid N$ 时，$dva\mid M$，$d\mid M/h,M/g$ 同时成立。**调用 §1 两族 $(dva,d,d)$ 的 Dedekind zeta 的 GRH。** 用 [TRIANGLE47 (3641)](TRIANGLE47.md) 的倒数权普通列以及 [TRIANGLE88 §1](TRIANGLE88.md) 对同一权的根判别式替换。这里 $X\ge2$，三个参数均正奇且两根式指数整除模数，次数为 $d^2\varphi(dva)$。对 $X<p\le2X$ 中满足上述整除的全部惰性素数，
$$
 \sum\frac1M\le \frac{1.022}{j\,d^2\varphi(d)\varphi(v)\varphi(a)}
       +\frac{4.49}{j\,2^{j/2}}\lg(12\mathcal D(dva,d,d)).
                                                                     \tag{6307}
$$
确实 $p/(p-1)\le1+2^{-40}$，$2(1+2^{-40})(.353948+2^{-42})<1.022\cdot.693$，$\ln2>.693$，$4.486(1+2^{-40})<4.49$。次数下界用 $\varphi(xy)\ge\varphi(x)\varphi(y)$，不要求 $(d,va)=1$。

若 $u=\lfloor\lg v\rfloor,\ a<2^b$（$a=1$ 另许 $b=0$），则
$$
 \lg(12\mathcal D)\le n+u+b+c,\quad
 c=10\text{（S）或 }17\text{（D、A）}.
                                                                     \tag{6308}
$$
$v=a=1$ 时再减 1。由 [RADICALDISC (3780)](RADICALDISC.md)，在 $15dva$ 之外，S 只须计 $s^{1/(s-1)}<2$。D 和 A 用 $d<2^{80}$，额外乘子至多
$$
  3^{3/2}5^{3/4}\prod_{\ell\mid d,\ \ell\ge7}\ell^{1/(\ell-1)}<256.
                                                                     \tag{6309}
$$
这里 $3^{3/2}5^{3/4}<18$，$\ell^{1/(\ell-1)}$ 单调递减，7 到 71 的 17 个素数之积大于 $2^{80}$，故只需 7 到 67 的前 16 项。每项用千分位有理上端的整数幂检查，见 full 收据 local 行。这些界在 $v,a$ 带入新素因子或增加旧幂次时仍成立。

以 $T=2^{n-1}$，用下列三个数作各带上界
$$
 W\ge\sum_d w_d,\qquad Y\ge\sum_d\frac{w_d}{d^2\varphi(d)},\qquad
 Z\ge\sum_d\frac{w_d}d .
                                                                     \tag{6310}
$$
S 在 $n\le24$ 枚举该带的素数，否则用
$\lfloor(2^n-1)/(n-1)\rfloor$ 作为 $W$，并用 $Y=W/T^3,\ Z=W/T$。每个素数整除 $\binom{2T}T<2^{2T}$，而且 $\lg d>n-1$。D 在 $n\le18$ 枚举所有带内奇数，以奇素数筛计算 $\varphi$。D 的其余带用
$$
                W=T/2,\qquad Y=.246/T^2,\qquad Z=.35 .               \tag{6311}
$$
A 用 $R=\min(2T,\lceil 2^{j/6}\rceil),\ x=\lfloor R/2\rfloor$，求和只取 $T<d<R$ 的奇数。即使 $R^6=X$，端点为偶数，不会漏掉。取
$$
 W=\left\lceil\frac{x^2-(T/2)^2}{2T}\right\rceil,\qquad
 Y=\frac{1.31}{2T}\left(\frac{1+n}{T^2}+
                   \frac12\left(\frac1T-\frac1R\right)\right),\qquad
 Z=\frac{x-T/2}{2T}.
                                                                     \tag{6312}
$$

证明 (6311)–(6312)。对奇数用 $d/\varphi(d)=\sum_{a\mid d}\mu^2(a)/\varphi(a)$。奇 squarefree 数上的
$\sum_a1/(a\varphi(a))$ 至多
$$
 \frac{97}{96}\prod_{3\le\ell\le97}\left(1+\frac1{\ell(\ell-1)}\right)<1.31
                                                                     \tag{6313}
$$
（$\ell$ 素），因为尾部乘积至多 $\exp(1/97)<97/96$，见 full 收据 euler 行。再展开 $a/\varphi(a)$，得奇 $a\le 2T$ 的 $\sum 1/\varphi(a)\le1.31(1+n)$。对 $b_0>0$，奇倍数满足
$$
 \sum_{T<d<R,\ a\mid d,\ d\ {\rm odd}}d^{-b_0}
 \le T^{-b_0}+\frac1{2a}\int_T^R t^{-b_0}\,dt .
                                                                     \tag{6314}
$$
先留第一项，后面的每项用前一段长 $2a$ 的积分。$Y$ 用 $b_0=3$ 或 2 分别得
$1.31((1+n)/T+3/16)/T^2$ 或 (6312)。前者在 $n\ge19$ 符合 (6311)。D 的 $Z$ 用 $a=1,b_0=1$ 得 $1/T+\ln2/2<.35$。A 的 $W,Z$ 直接数奇数及求和。S 的 prime 行及 D 的 index 行依次给 $n,W,2^{224}Y,2^{224}Z$（有理数均用有向上端）。

因此定义
$$
     A_0=\frac{1.022Y}j,\qquad B_0=\frac{4.49W}{j\,2^{j/2}},
     \qquad G_0=A_0+(n+c-1)B_0.                                      \tag{6315}
$$
由 (6307)–(6308) 在 $v=a=1$ 求和，$G_0$ 上界 $\sum_p w_d/M$。下文所有带权分裂计数都只对这些 **$(dva,d,d)$ 的两族** 用 (6307)，不要求多列的符号抵消。

## 4. 整数支撑与素因子数（P-GRH-98 续，PROVED）

### 4.1 计重与不计重

记 $l=\min(n,24)$ 在 S 表，D、A 则始终 $l=24$。称素数 $37\le\ell<2^l$ 为本格的大素数。置 $m(N)$ 为 $N$ 的不同大素因子数，$v_*(N)$ 为 $N$ 上所有 $\le31$ 奇素因子的不计重积。这里大素数的幂次只取一次，$v_*$ 不含 2。由 $D\mid N,\ q<2^l,\ q\ge251$ 得
$$
 m(N)\ge1,\qquad 2 I(r)=I(D)\le (4/3)^{\omega(v_*)}2^{m(N)}
        =\sum_{v\mid v_*}3^{-\omega(v)}2^{m(N)} .                     \tag{6316}
$$
S 的 $n>24$ 允许 $N$ 另有 $\ge2^{24}$ 的素因子，这些素因子不计入 $m$。其余情形一律有 $P^+(N)<2^l$，才允许使用 §4.3。

取 $L_t=\lfloor\lg\prod_{i=1}^t p_i\rfloor$，$p_i$ 是 37 起的连续素数，$L_0=0$。令 $K(R)=\max\{t:L_t<R\}$。若 $v\mid v_*$ 且 $u=\lfloor\lg v\rfloor,\ R=U-u$，则 $m(N)\le K(R)$。若 $R\le L_1$ 整组略去。程序检查 $K(255)=37$。

### 4.2 乘积小于指定长度的 squarefree 约数

令 $\mathcal E_{t,b}$ 由恰含 $t$ 个不同大素数的 squarefree 积 $a<2^b$ 组成。用三个数组 $R_t(b),F_t(b),E_t(b)$ 依次上界
$$
          \sum_{a\in\mathcal E_{t,b}}\frac1a,\qquad
          \sum_{a\in\mathcal E_{t,b}}\frac1{\varphi(a)},\qquad
          \#\mathcal E_{t,b}.
                                                                     \tag{6317}
$$
数组 $F_t$ 与 (6304) 的整格 $F_{jn}$ 分开使用。按 $h=\lfloor4\lg\ell\rfloor$ 把大素数分组，令
$A_h=\sum1/\ell,\ B_h=\sum1/(\ell-1),\ C_h=\sum1,\ p_h=\min\ell$。取这三个和中相应的 $a_h$，上界取
$$
        \sum_{i<4b}[x^i]\frac1{t!}\left(\sum_h a_hx^h\right)^t .
                                                                     \tag{6318}
$$
每个真积出现 $t!$ 次，放宽允许重复，长度向下取整保留全部真积。次数从 1024 起可以丢弃，因为 $b\le256$ 且没有负次数。$t=0$ 的无条件列取 1。

### 4.3 真正光滑时再用下侧长度

构造 $S_t(y)$，上界
$$
   \sum_{\substack{B\ {\rm odd},\ B\ge 2^y\\P^+(B)<2^l,\ m(B)=t}}\frac1B
     \qquad(0\le y\le256),
                                                                     \tag{6319}
$$
允许 $B=1$。把加法长度在 1024 封顶，即在 $x^{1025}=x^{1024}$ 下做非负项乘法。对每个奇素数用长度 $\lceil4\lg\ell\rceil$ 向上，幂次照乘。所用二元表为
$$
 \begin{aligned}
 P_0(x)&=\prod_{\ell\le31}
           \left(1-\frac{x^{\lceil4\lg\ell\rceil}}{\ell}\right)^{-1},\\
 P_t(x)&=\frac1t\sum_h A_h
      \frac{x^{h+1}}{1-x^{h+1}/p_h}P_{t-1}(x),\qquad
 S_t(y)=\sum_{i\ge4y}[x^i]P_t(x).
 \end{aligned}                                                       \tag{6320}
$$
小素数只过奇素数。大素数 $\ell$ 的全部正次之和是
$\ell^{-1}x^{h+1}/(1-x^{h+1}/\ell)$，可把分母的 $\ell$ 换成 $p_h$。展开 $t$ 次再除 $t!$，正好保存每个不同大素数的选择，重复选择只添非负项。因而 (6320) 控制不同素因子数，同时长度中保留幂次。

在程序的 geo 中，取 $A=\sum_i a_i x^i$，对 $x^h A/(1-x^h/p)=\sum_i b_i x^i$，记 $K_*=1024$。$i<h$ 的系数为 0，$h\le i<K_*$ 用 $a_{i-h}+b_{i-h}/p$，最后一项为
$$
        b_{K_*}=\frac{p\sum_{i=K_*-h}^{K_*}a_i+
                          \sum_{i=K_*-h}^{K_*-1} b_i}{p-1}.           \tag{6321}
$$
这由乘回分母后在封顶项移项得到，已计入无限尾部。

### 4.4 两个不依赖 GRH 的支持界

固定 $v\mid v_*$，$u=\lfloor\lg v\rfloor,\ R=U-u$。对 $k\ge1$，把 $N$ 限在 (6306) 且 $m(N)=k$，则
$$
    \sum_N\frac1N\le \frac1v\, T_k(R),\qquad
    T_k(R)=\min\left(\frac43 R_k(R),\ S_k(\max(0,R-3))\right).
                                                                     \tag{6322}
$$
S 的 $n>24$ 删除第二支。第一支取 $a$ 为全部大素因子的不计重积，写 $N=vaf$。奇 $f$ 在比值为 4 的开区间里。若最小值为 1，则只有 1 和可能的 3。若最小值 $f_0\ge3$，用积分得倒数和至多 $1/3+\ln4/2<4/3$。第二支直接用 $B=N/v>2^{R-3}$，整除小素数不影响 $m$。固定 $d,N$ 最多一颗 $p=2dN+1$，故乘 $Z$ 即可从 $N$ 的和转到 $\sum_p w_d/M$。

## 5. 两种合计取小（P-GRH-98 续，CONDITIONAL）

用 §1 的假设，分裂输入仅取 (6307) 的两族 $(dva,d,d)$。证明带内
$$
  \sum_p \frac{w_d}M (4/3)^{\omega(v_*)}2^{m(N)}
                          \le \min(B_{\rm joint},B_{\rm div}).       \tag{6323}
$$
按 (6316)，(6304) 的 $F$ 用右侧乘 $5/2$，$H$ 用 (6315) 的 $5G_0$，A 的两项再乘 $2^n$。

### 5.1 第一法，按两个素因子数同时排序

对每个 $0\le a\le10,\ 1\le k\le K(U)$，用 (6322) 第一支，令
$$
 X_{ak}=\frac43 Z
      \sum_{v:\omega(v)=a,\ u+L_k<U}\frac{R_k(U-u)}v ,
       \qquad u=\lfloor\lg v\rfloor.                                 \tag{6324}
$$
$v$ 只在 §3 的 1024 个约数中取。真点按 $v=v_*$、$m=k$ 分配，$\sum w_d/M$ 在对应格至多 $X_{ak}$，且总和至多 $G_0$。按 $(4/3)^a2^k$ 递减，用每格不超过 $X_{ak}$ 的质量依次填至 $G_0$ 或所有格用完。各格乘其系数的合计为 $B_{\rm joint}$。这给上界，因为贪心对每一段前缀的累积量均为上界，分部求和的系数非负。

### 5.2 第二法，用低位约数控制大素因子数的尾部

按 (6316) 最后一式把 $v$ 展开。对 $u=\lfloor\lg v\rfloor$ 固定的一组，写
$$
 X_u=\sum_v\frac{3^{-\omega(v)}}{\varphi(v)},\qquad
 Y_u=\sum_v3^{-\omega(v)},\qquad
 Z_u=\sum_v\frac{3^{-\omega(v)}}v,\qquad
 V_m=\sum_v 3^{-\omega(v)}
        \sum_{p:v\mid N,\ m(N)\ge m}\frac{w_d}M .
                                                                     \tag{6325}
$$
$v$ 仍是小素数的 squarefree 乘积。$R=U-u$。对 $1\le m\le K(R)$，由 (6307) 的两族 $(dv,d,d)$ 和 (6322)，
$$
 V_m\le\min\left(A_0 X_u+B_0Y_u(n+u+c),\
              ZZ_u\sum_{k=m}^{K(R)}T_k(R)\right).                    \tag{6326}
$$

**约数见证。** 任取 $1\le t\le m,\ b>L_t$ 的整数对。在任意 $m(N)\ge m$ 的标签上，从 $N$ 的大素因子选 $m$ 个不同的，所有 $\binom mt$ 个 $t$ 元子集的乘积都整除 $N/v$。故其中小于 $2^b$ 的至少有
$$
 \Lambda(m,t,b)=
 \begin{cases}
 \binom mt,& b\ge tl\ \text{或 }b\ge R,\\
 1+\left\lfloor\displaystyle\binom mt
       \frac{mb-tR}{m(b-L_t)}\right\rfloor,&
                   b<\min(tl,R),\quad mb\ge tR .
 \end{cases}                                                        \tag{6327}
$$
未列情形不用。第二支取全部乘积的 $\lg$，其平均严格小于 $tR/m$，因为所选 $m$ 个大素数的积小于 $2^R$，每个素数被取 $\binom{m-1}{t-1}$ 次。每个乘积长度至少 $L_t$，不合条件的长度至少 $b$，于是合条件的个数**严格大于**取整括号里的数，等号 $mb=tR$ 时也至少有一个。由 (6307) 的两族 $(dva,d,d)$ 对这些 $a$ 计数，
$$
 V_m\le\frac{A_0 X_u F_t(b)+B_0Y_u(n+u+b+c) E_t(b)}
                       {\Lambda(m,t,b)} .                            \tag{6328}
$$
分母的下界先对每个标签成立，再放大到同一个 $d,v,a$ 的整个分裂列，不需要不同标签选同一批约数。

为复现实际选择，令 $r_0=\lfloor j/2\rfloor-3n-u$，只在 $t\le\lfloor(r_0+8)/5\rfloor$ 尝试
$$
         b=\min(tl,R,r_0+e),\qquad e\in\{-8,-4,0,4,8\}.
                                                                     \tag{6329}
$$
略去 $b\le L_t$ 等不合法的项。对每个 $m$ 将 (6326)、(6328) 取小，并与前一个 $m$ 的上界取小，记为 $V_m^+$。由 $m(N)\ge1$，每组 $u$ 的费用用
$$
          V_1^+ +\sum_{m=1}^{K(R)}2^{m-1}V_m^+ .                     \tag{6330}
$$
$K(R)=0$ 时整组费用为 0。这是 $2^k=1+\sum_{m=1}^k2^{m-1}$ 的尾和展开。对各组求和即 $B_{\rm div}$。

## 6. 取整和表格边界（P-GRH-84 续，FINITE COMPUTATION）

[主程序](code/siftrest.py) 用 $2^{224}$ 作固定分母，(6317) 的计数 $E_t$ 用整数。正项之和、乘法和除以正数都取上界，取小只对同一目标。少数精确变换如下。

* 以 $\ell^4$ 的整数位长减一判定 $h$，$v$ 和最小乘积也用位长。筛到 $2^{24}$ 的数组中共有 1077860 个从 37 起的大素数。$k\ge1$，因此 §5.1 不设 $k=0$ 的格，排序用 $4^a3^{10-a}2^k$。各表用 $K(255)=37$ 作全局上限。
* 对 (6318) 的计数先累整数有序积，前缀和后再除 $t!$ 上整。其余两种按幂次一步除 $t$ 并上整。对 (6320) 的 $P_0$，每个小素数加入旧列加上旧列的 geo 值除该素数。对 (6315) 的奇 $j$，$2^{-j/2}$ 用 $(\lfloor\sqrt{2\cdot 2^{448}}\rfloor+1)2^{-224-\lceil j/2\rceil}$。
* [整指标程序](code/siftrest_full.py) 对 D、A 的 $l$ 固定为 24，$c=17$。A 逐个 $j,n$ 二分整数端点并检查相邻六次幂。(6312) 的 $Y$ 写成 $131(2R(n+1)+T(R-T))/(400T^3R)$。只有 A 在输出以前将两项都乘 $2^n$。
* 三张表分别有 8325、8755、1368 格。[合计程序](code/siftrest_price.py) 确认支撑精确相等，每格首项等于两法中较小者。各输入和中间数都是整数或有理数。这里枚举的是上界数组，未枚举这些窗的全部素数。

## 7. 可直接代入的付款方案（P-GRH-98、126 续，CONDITIONAL）

以下全部在 §1 逐字假设下，GRH 只通过 (6304) 调用 §3 的两族 $(dva,d,d)$。每行用 (6305)。省略的系数全置零。不同表的权放入 (6305) 相加。同一表同一格若有多个 $\alpha$ 提议，取**最大**一个，$\xi$ 另算。令
$$
     \mathcal U(x)=2^{-40}\lceil2^{40+x}\rceil,\qquad
     a(\delta)=1/2+1.415\,\mathcal U(\delta).
                                                                     \tag{6331}
$$
非零格若 $L\le 2^\delta\sqrt M$，则由 (6302) 有 $z_{p1}\le a(\delta)$。其 $s$ 在 $\mathcal O$ 满足 $s\le C$，且 $C^2\le L$，所以 S 和 D 两表在相应的 $n$ 都满足
$$
               2(n-1)<j/2+\delta.                                   \tag{6332}
$$
以下 $\delta\le j/8$，故 (6303) 右端不会漏格。

### 7.1 四个单项和一个共同指标方案

* **N96** 在 S 的 $j\ge96$、$4(n-1)<j$ 取 $\alpha=a(0)=1.915$。全付 $\mathcal O$ 中 $j\ge96,\ L\le\sqrt M$ 的非零格。
* **P** 在 S 取 $\delta=\min((j-96)/2,(j-96)/12)$，满足 (6332) 时取 $\alpha=a(\delta)$。全付 $\mathcal O$ 中 $L\le2^\delta\sqrt M$ 的非零格，包含 N96 的全付范围。
* **U** 在 S 的 $56\le j<64$ 取 $\delta=-4$，$64\le j<96$ 取 $\delta=0$。满足 (6332) 时取 $\xi=4a(\delta)$。这两段分别全付 $\mathcal O$ 中 $I(r)\le4,\ L\le2^\delta\sqrt M$ 的非零格。
* **D** 在 D 表取
$$
 \begin{gathered}
 (j\ge112,\ n\ge11)\quad\text{或}\quad
 (j\ge160,\ n\ge9)\quad\text{或}\quad (j\ge224,\ n\ge7),\\
 \delta=\begin{cases}(j-112)/16& n\ge18,\\0&n<18.\end{cases}
 \end{gathered}                                                       \tag{6333}
$$
满足这些条件和 (6332) 时取 $\alpha=a(\delta)$。相应的非零格在 $L\le2^\delta\sqrt M$ 时全付。特别是 $L\le\sqrt M$ 时，$j\ge112,\ C>1024$，或 $j\ge160,\ C>256$，或 $j\ge224,\ C>64$ 三类均全付，**不要求** $s>q$。

对 $b\in\{190,192,200,208,216,224,232,240,248\}$，令 $K=19$ 若 $b<208$，否则 $K=20$。**H$b$** 取
$$
 \begin{array}{ll}
 \mathrm S:\quad j\ge b,\ n\le K,&\alpha=2^K,\\
 \mathrm A:\quad j\ge b,\ n>K,&\alpha=1 .
 \end{array}                                                         \tag{6334}
$$
在 $\mathcal O$ 中 $j\ge b,\ C^6\le X$ 的零格全付。其中非零格在 $t_p\le1$ 或 $L\le 2^{K-1}\sqrt M$ 时也全付。确实 $C\le2^K$ 时 $s\le C$，故 S 项至少为 $2^K/z_{pi}$。$C>2^K$ 则 A 项为 $C/z_{pi}$。$t_p\le1$ 包含 $\Gamma_p=1$ 的情形，另一种充分条件用 $a(K-1)\le2^K$。同理，A 支在 $C>2^K$ 还覆盖 $\mathcal J$ 中 $s=q$ 的上述各格。S 支不要求 $C^6\le X$ 才给份额，在 $s\le2^K$ 时对任意 $C$ 都给该份额。

### 7.2 组合方案

**E190** 合并 H190 和 N96。**B$b$** 对上列 $b\ge200$ 合并 H$b$、P、U、D，另在 S 的 $j<b$ 提议
$$
 \begin{array}{lll}
 j\ge13n\ \text{或}\ (j\ge216,\ 6(n-1)<j) &:& \alpha=2^n,\\
 9(n+6)<j &:& \alpha=\mathcal U(j/9-7).
 \end{array}                                                         \tag{6335}
$$
在 $\mathcal O$ 内，第一项全付符合条件的素数 $C=s$ 的零格，第二项全付 $C\le 2^{j/9-7}$ 的零格。这些整份也适用于 $t_p\le1$ 的非零格。$j\ge b$ 时上述 $C=s$ 或小 $C$ 的范围已由 H$b$ 覆盖。组合时，D 的 $j\ge b,\ n>K,\ 6n\le j$ 格略去，因整格都在 A，且 $a(\delta)<2^K<C$。A 在任一目标型别上单独已至少给出该 D 格的份额。若只最后一带部分落入 A，则仍保留 D 的全带。

### 7.3 在同一预算中使用

在 10 列采用 D3 的 $w$，由 (5923)–(5925) 和 (6305) 有
$$
      H(P)-d_{10}\le U(P,w')+B-.018483155233 .                         \tag{6336}
$$
$H(P)$、$U$ 是 (5918) 附近的量，仍有全部其它组及远段，不是 (6304) 的 $H_{jn}$。用 (5660) 的 nonzero 原权代替 D3，则四列分别把末项的常数改为
$$
 .034141233798,\quad .039082543792,\quad
 .016525858103,\quad .024773022259\quad(00,01,10,11).                 \tag{6337}
$$
因此对于每个 $J$ 要能找到一份允许删格集，使每个可行点满足 (6336) 或相应列上界非正，才得到对应的 (5600) 条件。也可将 (6336) 加入 (5928) 同一可行点的取小。没有把一行的 $B$ 放进另一行的 $w'$，没有去掉产生历史的事件，也没有对两个平方上界作差。

### 7.4 有理费用（P-GRH-84 续，FINITE COMPUTATION）

[合计收据](code/receipts/siftrest_price.txt) 中 price 行依次为行名、S 的 $\alpha,\xi$ 两笔、D、A、总价、D3 和 (6337) 四个余量。五笔费用列均乘 $10^{18}$，前四列各自向上，合计直接相加。余量均乘 $10^{12}$ 向下。used 行为各笔非零系数的格数。若 $x=a/b$，$\mathcal U(x)$ 的分子用二分后检查 $(m-1)^b<2^{40b+a}\le m^b$，这里 $40b+a\ge0$。部分合计如下。

|方案|$10^{18}B$|$10^{12}$ 乘 D3 余量|$10^{12}$ 乘原 nonzero 10 余量|
|---|---:|---:|---:|
|N96|503750197141246|17979405035|16022107905|
|P|1810279502535047|16672875730|14715578600|
|U|950123947507307|17533031285|15575734155|
|D|2995656356241130|15487498876|13530201746|
|H190|17959737877409835|523417355|−1433879775|
|E190|18463478762876719|19676470|−1937620660|
|H192|16070284039503708|2412871193|455574063|
|H224|2432159308299406|16050995924|14093698794|
|B200|16120410738601300|2362744494|405447364|
|B208|12466085824558250|6017069408|4059772278|
|B216|9951752687398143|8531402545|6574105415|
|B224|8736403700135606|9746751532|7789454402|
|B232|7977602308936127|10505552924|8548255794|
|B240|7499592627626157|10983562605|9026265475|

例如 E190 可把 $C^6\le X$ 的整批 $\mathcal O$ 零格付款起点提前到 $2^{190}$，并保留 N96 的非零格，但 D3 的其它部分只余 $.000019676470$。B224 将该零格起点放在 $2^{224}$，另得上述跨组 2 的整份非零格及部分其它份额。负余量只说明该行无法配合指定旧价使用。

## 8. 小表、真素数与重放（P-GRH-84 续，FINITE COMPUTATION）

[独立核对程序](code/siftrest_audit.py) 和[收据](code/receipts/siftrest_audit.txt) 做了以下检查。

1. 取大素数组 $37,41,43,47,53,59,61,251$。逐 subset 枚举，与 (6318) 作 585 组比较。对每个非空 subset 的积，取其位长及位长加三作 $R$，逐层数 $t$ 元子集，检查 (6327) 的正下界 96882 次。再加全部 10 个小素数，直接递增素数乘积、允许重数，列小于 $2^{20}$ 的 15062 个整数（含 1）。按大素因子数和长度累计，左侧倒数在 $2^{-448}$ 格向上取整，与 (6320) 的无限上端作 189 次比较。
2. $7\le n\le12$ 的 2016 个奇 $d$，用逐个互素计数核对 D 的 $\varphi$ 和三列。再以 $6n-5\le j\le6n$ 比较 (6312) 的同式与直接计数，共 36 个小区间。这些小表只核查程序，不作带外推。
3. 下列真素数给出一个 $s>q$、零格活跃且非零格 $L>4096$ 的实例。
$$
\begin{gathered}
 p=2833780129285096800355695436001430612644038291,\\
 D=251\cdot 3^{46}\cdot24713611\prod_{3\le\ell\le31}\ell,\qquad
 p=2\cdot257D+1,\qquad j=150,\\
 q=251,\quad s=C=257,\quad h=D,\quad g=D/2431,\quad
 k=2431,\qquad L=160565119 .
\end{gathered}                                                       \tag{6338}
$$
乘积只过素数。试除到 257 已分完 $D$。检查 $9^D\equiv1\bmod p$ 且每个 $\ell\mid D$ 有 $(9^{D/\ell}-1,p)=1$，所以 $p$ 的每个素因子模下 9 的阶恰为 $D$，而 $D^2>p$，故 $p$ 为素数。再用 fibrekit 的 order 与 top_prime 作比较，不依赖大整数上的概率素性检验。$(3/p)=-1$，且 $16k^2\le D,\ L^2\le M$。在原 D3 的 $\mathcal O$ 上两权为零，新 B224 的两权均为 1，零格由 (6335) 第一个条件，非零格还由 P 支。两格任一选择在 (6301) 的单端上界乘 $10^{50}$ 后均不超过 12883810421。此点只核验覆盖与定义，不估计总数或取向分布。

在本 GRH 目录重放。单路，Python 标准库和仓库原 fibrekit，无外部数据或浮点库。
~~~sh
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 459000
ulimit -c 0
timeout 7200 python3 -I -B -S code/siftrest.py | cmp - code/receipts/siftrest.txt
timeout 7200 python3 -I -B -S code/siftrest_full.py | cmp - code/receipts/siftrest_full.txt
timeout 7200 python3 -I -B -S code/siftrest_price.py | cmp - code/receipts/siftrest_price.txt
timeout 7200 python3 -I -B -S code/siftrest_audit.py | cmp - code/receipts/siftrest_audit.txt
~~~

## 9. 留下的条件（UNRESOLVED）

本篇不覆盖全部 $s>q$ 的真素数。以 B224 为例，$j<224$ 的较大合数 $C$、$j\ge224$ 的 $C^6>X$、大 $t_p$ 的非零格及其它组仍可有正的剩余份额。即使 $\mathcal J$ 中已付 $L\le\sqrt M$ 的部分，也不能把这个条件外推到所有小 $C$。只用 S 的 $G_0$ 再乘最大的 $I(r)$ 会在小 $s$、大 $j$ 反复支付同一个最坏情形；只用 D 会对小 $C$ 付所有奇指标数。这里通过 (6322)、(6327) 和 (6334) 分别保留整数支撑、共同分裂及 $s>q$ 的限制。下一步可把 (6301)、(6304) 在同一点的实际非零份额与 (5654) 逐轮联合，先查 $C^6>X$ 且 $s>q$ 的零格还有多少不能按 (6334) 支付。
