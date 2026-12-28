# 远端只查两个指数都趋零的约数，并允许在同一模数上集中

## 1. 替换 (1066) 的算术命题（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

取 [AXISDIV §1](AXISDIV.md) 的全部假设和第一项不变，即取 [REPORT §3.2](REPORT.md) 的一个全前缀，采用相应额度，至 $2^J,\ J=2^{62}$ 作一次 (336) 检验，保留原 schedule C、新旧全体同一历史和同一份已付集合。**远端的第二项**可换成下文 (1165)。因此若该有限检验和 (1165) 同时成立，则原 D-CRIT §10 (12) 成立，得到 (N)。两项仍未证。

令 $j\ge J$ 为整数，$X=2^j,\ H=\log X,\ L=\lfloor\log_2 j\rfloor$。本篇的 $B,A_*$ 是参数，与半指标区分开。
$$
 (B,k_0)=
 \begin{cases}
 (28,20)&62\le L<128,\\
 (\lfloor L/4\rfloor,\lfloor L/2\rfloor)&L\ge128,
 \end{cases}\qquad
 A_*=1+\frac{9\log B}{2\log28},\quad g_*=k_0+1,\quad
 U=e^{H/A_*},\quad Z=e^{H/g_*}.
$$
每窗任选 $0<\epsilon\le1$，记 $Q=2^{40}\epsilon^{-2},\ x=\log Q,\ R=H/(4096B^2)$。$R>2^{38}$。对奇素数 $t$，写 $v=\log t$，定义 $b(1)=1,\ b(d)=\prod_{t\mid d}b_t$，每个不同素数只乘一次，
$$
\begin{split}
 b_t&=
 \begin{cases}
 11/10&t\le31,\\
 1&31<t\le Q\ \text{或}\ v>R,\\
 \displaystyle\min\left\{
    \frac{\sqrt{2v-1-2(1+\epsilon)/\log v}-1}{2},
    \frac{\sqrt{R/v}}{1+\tfrac12\log(R/v)}
             \right\}&x<v\le R .
 \end{cases}                                                               \tag{1164}
\end{split}
$$
若 $x>R$，不使用第三支。这些因子都不小于 1。只须证明
$$
 \boxed{\quad
   \max_{\substack{1\le a\le U,\ a\ {\rm odd}\\P^+(a)\le Z}}
   \frac{\varphi(a)}{b(a)}
       \sum_{\substack{X<p\le2X,\ p\ {\rm inert},\ D>300001\\
                   Y_p>X^{1/5},\ a\mid r_p}}
             \frac{Y_p}{M_p}\le\frac1{j^2} .\quad}                            \tag{1165}
$$
$M=(p-1)/2,\ D=[\operatorname{ord}_p9,\operatorname{ord}_p25],\ C=M/D,\ q=P^+(D),\ r=D/q^{v_q(D)}$，$Y=\max(C,\min(A,(A^2B_p^2/M)^{1/3}))$，$A\le B_p$ 是排序后的两个半指标，$P^+(1)=1$。仍可按 AXISDIV §1 在已付范围后按 parity 单独检查。

原 (1066) 蕴涵 (1165)。$a=1$ 的总量条件不变。两截点从 $X^{2/11},X^{1/21}$ 开始，$L\ge128$ 后在每次 $B$ 或 $k_0$ 递增时相应收短，两个指数都趋于零。允许的集中倍数可为很多个因子的乘积。第三支的第一项对于固定的 $t>Q$ 最终可用，其大小随 $t$ 无界。§6 给出该项的一条精确方法分界。

**GRH 的使用。** 第一项只用所选前缀、(336) 和其所选删除对应的域，按 [REPORT §4.1](REPORT.md)、[NEWBANDS §§1–5](NEWBANDS.md) 逐处。$Y\le X^{1/5}$ 使用 [EARLYFIFTH (1053)](EARLYFIFTH.md)，除 AXISDIV §1.1 引用的 (901) 及 ALLOWANCE 第五行外，另有两族 $(mf,u,v),(mt,u,v),(qd,q,1),(q[d,\ell],\ell,1),(a',u,v)$ 及交换根分母的域，变量均按 EARLYFIFTH §§3–5，$a'$ 为 (1059) 的两素数积。§§2–6 的新估计本身不使用 GRH。

## 2. 带权版本的 (1041)（P-GRH-120 续，PROVED）

取 [MARGINAL §1](MARGINAL.md) 同一首次越线检验中的任意有限子表，尤其 $q_p\le q_*,\ \sum_{\ell<q_*}\mathbf E_P\alpha_\ell^2\le1$，且 $F_p$ 满足 (1037)。这里 $P_p$ 是该单颗在真实低位历史、本轮 Haar 下的平均命中率。设 $j,H$ 和参数如 §1，$1\le r_p\le e^H$。对非负权 $w_p$ 假设
$$
 \sum_{p:a\mid r_p}w_p\le \frac{T b(a)}{\varphi(a)}
        \qquad (1\le a\le U,\ a\ {\rm odd},\ P^+(a)\le Z).
$$
则
$$
      3\sum_p w_p(M_p/F_p)P_p\le K_j T,\qquad
      K_j=\begin{cases}2^{27}&L<128,\\23\sqrt j&L\ge128.\end{cases}         \tag{1166}
$$

### 2.1 前缀与遗漏的因子

在 [MARGINAL §§3.1–3.2](MARGINAL.md) 中固定参数 $b=1$（与这里的函数 $b(a)$ 不同），$N_p=r_p,\ B_p=1,\ w=0$。从小到大乘入 $r_p$ 中不大于 $Z$ 的素数，连同重数，至下一次会超过 $U$ 为止，所得 $W_p$ 允许含最后一个素数的部分幂。读取的前缀 $E_p$ 只含完整块，$k$ 是其余不同素数个数。初项取全表，$s=0,\ z=Z,\ \rho=1$。对每个 $m\ge k_0$ 另取子表 $k\ge m+1$。如其非空，由 (1042) 有
$$
     u=\log z=(1-1/A_*)H/m,\quad z< Z,\quad
     P^+(W_p)\le z,\quad W_p>U/z,\qquad
     s=\log B/u,\quad \rho=(z/U)^s=B^{1-m/(A_*-1)} .                         \tag{1167}
$$
确因 $A_*<g_*$，且 $k_0=g_*-1$。有 $H/u\le11m/9,\ u\ge25,\ s\le.15$。若 $m+1\le H^{3/4}$，则 $u\ge(9/11)H^{1/4}$；否则 $(m+1)!\le e^H$，阶乘积分给 $u\ge(9/11)(.75\log H-1)$。在 $H\ge2^{L-1}$ 代入，分 $62\le L<128$ 和 $L\ge128$ 核两端；后一范围的 $\log(L/4)$ 增长斜率至多 $1/128$。

以下乘积、和的字母 $t,\ell$ 都指奇素数。$I_t=I(t),\ J_1(d)=\sum_{a\mid d}\mu(a)(d/a)/I(d/a)$（MARGINAL 的 $J(d)$）。令 $c_t=I_t$ 对 $t<\ell$，其余为 1，置
$$
\begin{split}
 Z_b(s,\ell)&=\prod_{t\le z}\left[1+b_t\left(
           c_t\frac{t^{s-1}}{1-t^{s-1}}-\frac1{t-1}\right)\right],\\
 G_b(s,\ell)&=\prod_{t<\ell}\left[1+b_t^2 I_t^2\sum_{i\ge1}
                      \frac{J_1(t^i)t^{2is}}{\varphi(t^i)^2}\right],\\
 S_b(s,z)&=\sum_{\ell\le z}\frac{b_\ell^2\ell^{2s}}{(\ell-1)^2}
                          Z_b(s,\ell)^2 G_b(s,\ell).
\end{split}                                                                \tag{1168}
$$
$Z_b(s,1)$ 用全体 $c_t=1$。按 (1043)，同一子表上将 $W_p^s$ 或 $(W_p/(\ell d))^s I((W_p/(\ell d))_{<\ell})$ 作非负约数展开，弹出的模数 $a$ 或 $\ell d a$ 都整除 $W_p$。由于 $b(\ell d a)\le b_\ell b(d)b(a)$，(1043) 右侧第二式只需再乘 $b_\ell b(d)$ 并把 $Z$ 换成 $Z_b$，第一式只换 $Z_b$。对一个素数的所有正幂都只收一次 $b_t$。代入该文 §3.2 的正项式，平方后恰用 $G_b$。故 (1166) 左侧只需上界
$$
 T\left[
 2^{k_0}(3+6\sqrt{S_b(0,Z)})+
 \sum_{m\ge k_0}2^m\rho
       \left(3 Z_b(s,1)+6\sqrt{S_b(s,z)}\right)\right] .                     \tag{1169}
$$
求和中可跳过空子表；所有 $\alpha_\ell$ 仍为同一个实际历史的比例。

## 3. 指数为零时的乘积

写 $v_t=\log t$，$v=\log\ell$，并在本节假定 $x\le R$。若 $x>R$，取 $\epsilon=1$ 的上界逐项放大即可。定义
$$
 P_b(\ell)=Z_b(0,\ell)^2G_b(0,\ell)
  =\prod_{t<\ell}\left(1+\frac{b_t(I_t-1)}{t-1}\right)^2
                    \left(1+\frac{b_t^2 I_t(t+1-I_t)}{(t-1)^2}\right).
$$
乘积式在 $z\ge\ell$ 时成立，右边不需 $z$。证明
$$
  \boxed{\quad\sum_\ell\frac{b_\ell^2 P_b(\ell)}{(\ell-1)^2}
                 \exp\big((v-R)_+/2\big)<1.47 .\quad}                       \tag{1170}
$$

到 31 为止，带权和与原和的比值小于 1.409，乘积的相应比值小于 1.468，逐项用分数计算。因此到 $Q$ 为止，直接用 [MARGINAL §1.2](MARGINAL.md) 得小于 $1.47\cdot.995$。乘至 $Q$ 的积至多
$$
                     P_0=1.47\cdot.117(1.19 x)^4 .
$$
对 $t>Q$，局部因子的对数至多 $(2 b_t^2+2b_t)/(t-1)$，其分子至多
$$
      v_t-1-\frac{1+\epsilon}{\log v_t}
                      -\tfrac12 v_t\,\mathbf1_{v_t>R}.
$$
这正是 (1164) 取二次根的原因。分母从 $t-1$ 换为 $t$ 的费用至多 $\sum_{n>Q}\log n/(n(n-1))<.001$，可用 $2(1+\log\lfloor Q\rfloor)/\lfloor Q\rfloor$。

以下三次分部求和都用 [EARLY (65)](EARLY.md) 的
$\mathcal A(y)=\sum_{\log p\le y}(\log p)/p$，$y-2.5\le\mathcal A(y)\le y+.61$。对 $y\ge x$，$1-1/y-(1+\epsilon)/(y\log y)$ 在 $[0,1]$ 内递增。把它对 $d\mathcal A$ 的积分换成对 $dy$ 的积分，代价至多 3.11。$v_t>R$ 的扣款用 $\mathcal A(v^-)-\mathcal A(R)\ge v-R-3.11$（限 $v>R$）。故
$$
 P_b(\ell)e^{(v-R)_+/2}\le
 P_0 e^{4.67+v-x}\frac{x}{v}
          \left(\frac{\log x}{\log v}\right)^{1+\epsilon}.
$$
因 $b_\ell^2\le v/2$，余和至多
$$
   .501 P_0 e^{4.67-x}\left(3.11+
       \int_x^\infty\frac{x}{v}
             \left(\frac{\log x}{\log v}\right)^{1+\epsilon}\,dv\right)
   =.501 P_0 e^{4.67-x}(3.11+x\log x/\epsilon)<.001.                         \tag{1171}
$$
最后一次对递减函数用 (65)。数值比较可将括号放到 $(3.11+x\log x)/\epsilon$，用 $\epsilon^{-1}=\exp((x-40\log2)/2)$，余下函数的对数导数至多 $6/x-1/2<0$，只需代 $x=40\log2$。这证明 (1170)。

## 4. 正斜率与 (1164) 第二个上限

只考虑 (1167) 的非空子表。一个关键估计是
$$
              \sum_{t>31}(b_t^2-1)\frac{v_t}{t}\le R .                       \tag{1172}
$$
在 $x<v\le R$，用递减非负函数
$$
              f(v)=\frac{R/v}{(1+\tfrac12\log(R/v))^2}-1.
$$
由 (65) 上界为 $\int_x^R f(v)\,dv+3.11 f(x)\le\int_0^R f(v)\,dv=R$，最后取 $\log(R/v)$ 作变量。只用第一个上限而无 (1172) 时，正斜率的增量未必受控。

写 $D_\ell$ 为下式左边的对数，
$$
       \frac{\ell^{2s} Z_b(s,\ell)^2 G_b(s,\ell)}
            {Z_b(s,1)^2 P_b(\ell)}.
$$
设 $v=\log\ell$。$t\ge\ell$ 的局部量约去。对 $t<\ell$，把两个乘积的对数增量用因子增量上界，丢掉分母 $Z_b(s,1)$ 这部分的增量。$Z_b$ 中用 $t^s-1\le(t^{2s}-1)/2$；$G_b$ 中用 $J_1(t^i)\le t^i/I_t$ 和几何级数，得
$$
 \begin{split}
 D_\ell&\le2sv+\sum_{t<\ell}D_t^* b_t^2\frac{t^{2s}-1}t,\\
 D_t^*&=\frac{2}{(1-1/t)(1-t^{s-1})}
             +\frac{2}{(1-1/t)^3(1-t^{2s-1})}
       \le\begin{cases}20&t<101,\\5&t\ge101.\end{cases}                       \tag{1173}
 \end{split}
$$
在第一项里 $I_t\le2$ 且 $b_t\le b_t^2$。$t<101$ 部分小于 $20\cdot1.21\cdot3\cdot4<291$，用 $101^{.3}<4$ 和从 2 起的积分。对余项由凸性 $t^{2s}-1\le(B^2-1)v_t/u$，再用 (65)、(1172)。因此
$$
 D_\ell\le2sv+291+5(B^2-1)(v+.61+R)/u
                \le5.6 B^2+.0015m .                                         \tag{1174}
$$
此处 $H/u\le11m/9,\ u\ge25$。同理
$$
 \log Z_b(s,1)
 \le\sum_{t\le z}\frac{b_t(t^s-1)}{t(1-1/t)(1-t^{s-1})}
 \le3\frac{B-1}{u}\left(u+.61+.1(\log31+.61)+R\right)
 \le4B+.0001m .                                                              \tag{1175}
$$

### 4.1 大 $u$ 时的精细上界

令 $u_0=2^{36}(B/28)^2$。$u\ge u_0$ 时，(1173) 中 $t<101$ 部分小于 $400s$，用 $t^{2s}-1\le3s v_t$。于是
$$
 \begin{split}
 D_\ell
 &\le .001+5.05B^2(v+R)/u\\
 &\le .001+.0031m+(v-R)_+/2 .
 \end{split}                                                                \tag{1176}
$$
第二行用 $10.1 B^2 R/u\le10.1\cdot11m/(9\cdot4096)$，$5.05B^2/u<1/2$。这里对 $v>R$ 明确用到 (1170) 留出的指数。

记 $E(y)=\sum_{i\ge1}y^i/(i\,i!)$。仍按 (1175) 第一行：
* 在 $b_t$ 的常数 1 部分，(65) 给 $\sum_{t\le z}(t^s-1)/t\le E(\log B)+3.11(B-1)/u$。即将 $(e^{sy}-1)/y$ 对 $d\mathcal A$ 积分。额外分母倒数至多 $1+5t^{s-1}$，多付至多 $5s\sum_{n\ge2}(\log n)n^{2s-2}<50s$，用 $\log n\le\sqrt n$ 及积分。
* $t\le31$ 的额外 $.1$ 至多付 $2s$。$t>Q$ 时两分母的倒数之积小于 $1.001$，用 (1172) 再多付 $1.001(B-1)R/u\le.0001m$。

合并得
$$
 \log Z_b(s,1)\le E(\log B)+.001+.0001m,\qquad
 S_b(s,z)\le1.47 Z_b(s,1)^2 \exp(.001+.0031m).                              \tag{1177}
$$
第二式由 (1170)、(1176)。所有只需检验的 $B/u$ 和 $(\log B)/u$ 误差在 $B=28,u=2^{36}$ 最大。

### 4.2 合计

由 (1167)，$2^m\rho=B(2\cdot28^{-2/9})^m<B e^{-.047m}$。当 $u<u_0$ 时，$m>(9/11)H/u_0\ge1000 B^2$。只需在 $L=62,128$ 检验，后一段用 $B\le L/4$ 和 $2^L/L^4$ 递增。由 (1170)、(1174)–(1175)，这部分在 (1169) 的括号内至多
$$
         11B\sum_{m\ge1000 B^2}\exp(-.04m)<1 ,
$$
已用 $4B+2.8 B^2+.00085m\le.007m$。其它各项用 (1177)，置 $\xi=2e^{.002}28^{-2/9}<.956$，则括号小于
$$
        11\left(2^{k_0}+e^{E(\log B)} B\frac{\xi^{k_0}}{1-\xi}\right)+1.       \tag{1178}
$$
$L<128$ 时此式上整至多 129642978。$L\ge128$ 时 $E(\log B)\le B$，且 $23(L/4)e^{L/4}\le 2^{L/2}$，由 $L=128$ 代入及对数导数比较。故 (1178) 小于 $23\sqrt j$，证得 (1166)。

## 5. 接回原 (12)

取 $w_p=Y_p/M_p$，$F_p$ 对零型取 $C$、非零型取 $(21/8)Y_p$，按 [SCALAR §4.1](SCALAR.md) 及 AXISDIV §1.1 均满足 (1037)。同一颗只取实际目标。由 $3Y_p/F_p\ge8/7$ 及 $5\kappa_q\le20/3$，在首次越线的整轮上，(1165) 给这一部分总内积至多
$$
   \frac{35}6\sum_{j\ge J}\frac{K_j}{j^2}
    \le\frac{35}6\left(\frac{2^{27}}{2^{62}-1}
                         +\frac{46}{2^{64}-1}\right)<.00000000017 .          \tag{1179}
$$
与 (1067) 用的是同一笔额度。其余按 EARLYFIFTH (1065) 后的合计及 AXISDIV §1.1，不多收一次。这里没有把真实历史的放大倍数代进 (335) 的平方根。可在 (1165) 前先去掉同一份 [TRIM (1070)](TRIM.md) 的例外，因为 (1179) 未舍入的上界加 $2^{-300}$ 仍小于 $.00000000017$。

## 6. 系数分界只针对 (1038) 的正项估计（P-GRH-120 续）

检索了本地 MARGINAL、FIRSTFACTORS、PRIMEMEAN、HIGHHISTORY 和 [基线 GROWTH](../n-tail-20261213/GROWTH.md)。以下是 (1038) 具体正项的检验，不使用外部素数分布定理，也不涉及真实的 9、25 能否达到此分界。

若在 (1164) 第三支将 $1+\epsilon$ 换成 1，同时把开始点 $Q$ 固定为 $2^{40}$，就没有与窗号无关的常数 $C_0$ 使 (1038) 的 $\mathcal A\le C_0 T^2$ 对所有满足 §2 约数条件的**整数表**成立。甚至全部 $r$ 都可为 $\le U$ 的平方自由数、最大素因子不超过 $Z$，无遗漏项，$T=1$。正向由 (1170) 可知每个 $\epsilon>0$（大于 1 的情形取更小上界），只需延至相应的 $Q$ 即有统一常数。若取固定 $Q=2^{40}$ 及 $0<\epsilon\le1$，(1171) 也给出依赖 $\epsilon$ 的有限常数，只用于此处的零斜率比较。

**构造。** 取 $y\ge e^{100}$，$L=\lceil4\log_2 y\rceil,\ j=2^L$。则 $H\ge.69 y^4,\ g_*\le4\log y,\ B\le1.5\log y,\ A_*<g_*$，所以全体 $Q<t\le y$ 的素数积的对数至多 $y\log y<H/g_*$。在这一区间 $R/v_t\ge y^2$，由 $y/(1+\log y)>\sqrt{\log y}$ 可知第三支总取第一项。以概率 $\delta_t=b_t/(t-1)$ 独立选取各个 $t$，用每个子集的积为 $r=E$，其概率作权。由于平方自由，所有约数条件均成立。

按 MARGINAL (1038) 逐个素因子展开，有
$$
 \mathcal A=\sum_{Q<\ell\le y}\delta_\ell^2
    \prod_{Q<t<\ell}\left((1+\delta_t)^2+(2t-4)\delta_t^2\right).             \tag{1180}
$$
因 $I_t=2,\ J_1(t)=t/2-1$，未要求 $t\mid d$ 时用两次 $1+\delta_t$，要求时用 $(2\delta_t)^2 J_1(t)$。每个局部因子至少 $1+(2b_t^2+2b_t)/t$。取对数后总的二次误差小于 $.01$，由 $\sum_{n>Q}(\log n)^2/(2n^2)$ 直接积分。故按 §3 同一分部求和的反向估计，写 $x=\log Q,\ v=\log\ell$，
$$
 \mathcal A\ge
   \frac{x\log x}{4e^{4+x}}
   \left(\log\log\log y-\log\log x-\frac{3.11}{x\log x}\right).               \tag{1181}
$$
具体地 $2b_t^2+2b_t=v_t-1-1/\log v_t$，故乘积至少为
$e^{v-x-4}(x/v)(\log x/\log v)$。再用 $b_\ell^2\ge v/4$，把 $1/(v\log v)$ 对 $d\mathcal A(v)$ 积分，此处 $d\mathcal A(v)$ 指 §3 的素数和测度。右边无界。

(1181) 表明在此边界连独立选因子的整数表都能令平方和发散。它没有给出同样大的实际历史增量。更不能由此推断固定底数的 GRH 推不出 (1165)。另一方面，[AXISDIV (1068)](AXISDIV.md) 的形式表也会破坏较宽的 (1165)，因为同样的 (1166) 与停止轮矛盾，真实域的 GRH 使用点和改动位置均同该文 §1.2。只用那里保留的分裂上界和整除计数仍不足够。

### 6.1 与后段扰动的区别（P-GRH-123 续，CONDITIONAL）

[TRIM §§2.1–2.3](TRIM.md) 的两张形式表在 (1066) 上不同，在 (1165) 上**两张都通过**，即使不先删 (1070)。使用该文构造时，只在改动前的真域上假设第一族 $(1,1,1)$ 和两族 $(m,1,1)$ 的 GRH，$m$ 的范围同 TRIM §2。确实，(1075) 的第一项给基础表所有允许模数至多 $.1 j^{-2}$。当 $L\ge164$，$B\ge41,\ 41^9>28^{10}$，故 $A_*>6$。该构造出现的窗远在此界之后。任意在 (1072) 那么多颗、保持 $C=1$ 的修改，给每个允许模数至多增加
$$
        X^{1/6}\cdot\frac{\sqrt X}{j^{10}}(2/X)^{2/3}
           < 2j^{-10} ,
$$
因为 (1069) 给 $Y/M\le M^{-2/3}$。此处没有用到 $b(a)$ 的放大，起作用的只是两截点中的第一个。

## 7. 证书和实测

[loose.py](code/loose.py) 以整数和有理数包络检验 (1170) 的前段比值、(1171) 的最大上界、(1173)–(1178) 的所有用到的数值比较，以及 (1179)。$B=28$ 时 $\xi$ 向上取至 $.9556699076$。$L\ge128$ 的比较在左端后可由 $2^L/L^4$ 递增、$(\log L)/L$ 递减直接延伸。另用 $3,5,7,37,41,43$ 与 $2^{40}$ 以上前五颗素数，$\epsilon=1,\ j=2^{62}$，后五颗的 $b_t$ 均向下取 3。对 2048 个平方自由数以有理概率精确枚举。逐项验证约数条件，再对 (1038) 的 2047 个非空 $(\ell,d)$ 直接累加，与 (1180) 包含小素数时的积（局部为 $(1+(I_t-1)\delta_t)^2+(t/I_t-1)(I_t\delta_t)^2$）相等，上界为 $.577637182695$。

[loosereal.py](code/loosereal.py) 读 [AXISDIV §2](AXISDIV.md) 的两批收据和压缩表，复查散列、两阶、$Y$ 与所有 129164 颗标签。令 $U=X^{1/A_*}, Z=X^{1/g_*}$，对相同的小窗做敏感性检验，数字为 (1165) 左侧乘 $j^2$。$j<39$ 时只测试小素数倍数 $11/10$；本身不在 (1166) 的适用范围内。

|$A_*,g_*$|非空模数及窗|其中系数变化|超 1 数，旧至新|原最大上界|新最大上界|新最大窗和模数|
|---|---:|---:|---:|---:|---:|---:|
|5.5,21|35|19|0 至 0|.53023223|.53023223|24,1|
|5.5,8|272|256|0 至 0|.61148128|.55589207|25,5|
|3.1,4|8416|7492|18 至 9|3.37655416|2.79054063|26,299|
|2.01,4|61613|54330|2818 至 2098|19.35492045|17.59538223|30,18957|

后一张表不包含关于极远段的推断。重放先按 AXISDIV §2.1 生成两批 axisflow。新脚本分别约 2、50 CPU 秒。

~~~sh
python3 -I -B -S code/loose.py | cmp - code/receipts/loose.txt
python3 -I -B -S code/loosereal.py | cmp - code/receipts/loosereal.txt
~~~
