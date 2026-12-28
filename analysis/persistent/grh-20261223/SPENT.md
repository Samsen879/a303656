# 用已经历的轮次控制两轴分裂后的一次平均

## 1. 定理（P-GRH-120 续 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

用原 schedule C 和 D-CRIT (12) 的同一完整历史，任意固定 parity，逐颗固定目标。假如 (12) 越线，按 [HISTORY (269)](HISTORY.md) 保留首次越线轮 $q_*$ 及以前的全部试验。只对 $q_p\le q_*$ 的候选使用以下估计。事实上定理只需一个有限历史，对相关轮满足
$$
      \sum_{\ell<q_*}\mathbf E_{P_{\ell^-}}\alpha_\ell^2\le1.                    \tag{933}
$$
$\alpha_\ell$ 是新旧全体在该轮的实际并集比例。由 [TOPLINES (767)](TOPLINES.md) 的旧集平方价上界及新集严格前缀平方价 $<.04$，其平方根之和 $<1$，故这不添加待证条件。$\ell$ 一律指奇素数。额外的素数和位数可按 Haar 补齐。

用 [FOURGROUPS §1](FOURGROUPS.md) 的 $M,h,g,n,D,q,r,C,k,P,Y$。给定 $j\ge2048$，$X=2^j,V=\log X$，$X<p\le2X$ 中惰性素数，$D>300001$。$P_p$ 指**仅检验**这颗的一个固定目标的平均比例，早于 $q_p$ 的轮用本历史，$q_p$ 本轮取 Haar。检验目标可以与历史目标不同，不重算历史。令
$$
   Y_p'=\begin{cases}C,&\text{零目标},\\Y,&\text{非零目标}.\end{cases}
$$

给定正奇数 $m,u,v$，$u\mid m,\ v\mid m$。取整数 $4\le A_0\le256$，令
$$
 H=\log(X/m),\quad U=\exp(H/A_0),\quad B_0=2^{A_0+1},\quad
 K_{A_0}=2^{60 B_0^2}.
$$
记 $m_0$ 为 $m$ 中 $\ell\le\exp(H/(A_0+1))$ 的完整素数幂之积。要求 $m\le\sqrt X$，$muv U\le\sqrt X/(60 V)$。对任何上述候选子集 $\mathcal P$，其每颗满足 $m\mid M,\ u\mid M/h,\ v\mid M/g$，有
$$
 \boxed{\qquad
 \sum_{p\in\mathcal P}\frac{M}{Y'_p}P_p
             \le K_{A_0} I(m)^2\sqrt{m_0}\,\frac{X}{Vuv\varphi(m)} .\qquad}                \tag{934}
$$
这里的 $u,v$ 按底数 9、25 排列。仅在 §3 的 (940) 调用 GRH，两域均取 $(ma,u,v)$，$a$ 为正奇整数 $a\le U$。无需零目标的直线结构，也不假定任意非零目标在不同素数上均匀。

(934) 的关键是左边为真实历史下的平均，同时右边保留 $1/V$。逐个用 $I(r)$ 控制全部低位后再按指标求和，通常会失去这个因子。和 [ANGLEMEAN (478)](ANGLEMEAN.md) 比，这里容许不同轴的不同指标和非零目标，使用 (933)，且保留 $I(m)^2\sqrt{m_0}$，常数也不同。

## 2. 一颗素数的低位和先行轮

### 2.1 投影

写 $f_p=(M/Y_p')\mathbf 1_{F_p}$。记 $f_{p,d}$ 为在 Haar 分布下按两个指数模 $d$ 的条件平均，$d\mid r$。用 (173)、FIVEFACTORS §2 的 $C\Gamma_p\le (21/8)Y$，以及零目标的线，得
$$
   \mu f_p\le3,\qquad \mu f_{p,d}^2\le9d .                                    \tag{935}
$$
对 $d\mid r_p,e\mid r_t$ 置 $b=(d,e)$。只对模 $b$ 条件化后，由 CRT，其余读入的两组位在 Haar 下条件独立（较高位只在一组）。所以 $\mu(f_{p,d}f_{t,e})=\mu(f_{p,b}f_{t,b})\le9b$。实际历史对这两个投影的内积至多
$$
    9 I(d) I(e)(d,e) .                                                       \tag{936}
$$
用的是 D-CRIT (4) 对支撑并的上界。$p=t$ 以及两个支撑不同均允许。

### 2.2 逐颗截点

对一颗的 $N=M/m$ 依次试整数 $h'=A_0+1,A_0+2,\ldots$。写 $y=\exp(H/h')$，取使 $e=\prod_{\ell\le y}\ell^{v_\ell(N)}\le U$ 的首个 $h'$。为免与轴阶混淆，下文把这个整数写成 $b$，$b_0=A_0+1$。若 $b=b_0$，令 $z=y,\ w=e$。若 $b>b_0$，令 $z=\exp(H/(b-1))$，从 $e$ 起乘入 $y<\ell\le z$ 的因子（含重数），在首次超过 $U$ 前一步停下，记所得为 $w$。如 (479)，有
$$
 e\mid w,\quad w\mid N,\quad w\le U,\quad P^+(w)\le z,\qquad
             b>b_0\ \Longrightarrow\ w>U/z.                                 \tag{937}
$$
$z\ge3$，因为初始时 $H\ge V/2>700,\ b_0\le257$，迟到时前一截点的乘积大于 $U$。

令 $E_p$ 为 $r_p$ 中所有 $\ell\le y$ 的完整素数幂的乘积。记 $N_{p,<\ell}$ 为 $N$ 中所有严格小于 $\ell$ 的素数幂的乘积。用同样记法写 $E_{p,<\ell}$。在 $\ell\mid E_p$ 时有
$$
 E_{p,<\ell}\mid m_0 N_{p,<\ell},\qquad
 N_{p,<\ell}\mid e,\qquad \ell\nmid m\ \Longrightarrow\ \ell N_{p,<\ell}\mid e .
$$
$N$ 中大于 $y$ 的不同素数的最大密度乘积至多
$$
 R_b=\min(2^b,2^{B_0^2}\exp(H/(2A_0+2))).
$$
一方面至多 $b$ 个不同的素数，另一方面可对 $\ell\le B_0^2$ 逐个收 2，余下用 $2\le\ell^{1/(2A_0+2)}$。

### 2.3 逐轮比较

**只在截点后一次丢掉所有余位。** 夹在前段的 $\ell\mid m$ 仍须保留在后轮的投影里。准确地有
$$
 \frac{M}{Y_p'}P_p\le I(m)R_b\left(
    \mu f_p+2\sum_{\ell\mid E_p,\ \ell\nmid m}
               \mathbf E_{P_{\ell^-}}\alpha_\ell f_{p,E_{p,<\ell}}
                       \right).                                               \tag{938}
$$
对 $q$ 本轮先按定义平均。再从末到初对 $y$ 之后的各轮按 D-CRIT (4) 放宽，最多损失 $R_b\prod_{\ell\mid m,\ell>y}(1-\delta_\ell)^{-1}$。早于 $q$ 且在 $y$ 以内的部分只剩下 $f_{p,E_p}$ 的实际历史平均。对 $\ell\mid E_p$，紧接在该轮之后的 Haar 投影是 $f_{p,E_{p,\le\ell}}$，在本轮上取 Haar 后得到 $f_{p,E_{p,<\ell}}$。D-CRIT §3 的实际条件密度逐点至多 $1+2\alpha_\ell$，也至多 $(1-\delta_\ell)^{-1}$。前一个界在 $\alpha_\ell\le\delta_\ell\le1/2$ 用 $1/(1-\alpha_\ell)$，其余用 $1/(1-\delta_\ell)\le1+2\delta_\ell$。故 $\ell\nmid m$ 时，两实际均值的差至多
$2\mathbf E_{P_{\ell^-}}\alpha_\ell f_{p,E_{p,<\ell}}$。在 $\ell\mid m$ 时两均值间只付乘法因子 $(1-\delta_\ell)^{-1}$。不在 $E_p$ 的轮在这里保存均值。依次合并，各个非负加项至多乘一次每个因子，给出 (938)。这里的 $\alpha_\ell$ 使用完整历史，包括没有进入该颗投影的先行坐标。

## 3. 对每个截点和轮的条件计数

以 $\mathcal P_b$ 表示固定截点的一组。令
$$
  s=\begin{cases}
       0,&b=b_0,\\
       \min\{\log B_0/\log z,A_0/(2A_0+1)\},&b>b_0,
   \end{cases}\quad
  \rho_b=(z/U)^s,\qquad
  L_m=\frac{X}{Vuv\varphi(m)}.
$$
由 (937) 有 $1\le\rho_b w^s$，且 $z^s\le B_0$。下文 $\omega_{<\ell}$ 只计严格小于 $\ell$ 的不同素因子。对奇素数 $\ell\le y,\ \ell\nmid m$ 和 $P^+(d)<\ell$ 的奇正整数 $d$，定义
$$
 \begin{split}
 T_b(\ell,d)&=
  \sum_{\substack{p\in\mathcal P_b:\ \ell\mid E_p,\\d\mid N_{p,<\ell}}}
                                     2^{\omega(N_{p,<\ell})},\\
 Z(s,\ell)&=\prod_{3\le t\le z,\ t\ {\rm prime}}
       \left(1+c_t \frac{t^{s-1}}{1-t^{s-1}}-\frac1{t-1}\right),
 \qquad c_t=\begin{cases}2,&t<\ell,\\1,&t\ge\ell.\end{cases}
 \end{split}
$$
$P^+(1)=1$。$Z(s,1)$ 取全体 $c_t=1$。有
$$
 \boxed{\quad
 |\mathcal P_b|\le L_m\rho_b Z(s,1),\qquad
 T_b(\ell,d)\le L_m\rho_b\,
             \frac{2^{\omega(d)}(d\ell)^s}{\varphi(d)\varphi(\ell)}
                         Z(s,\ell).\quad}                                      \tag{939}
$$

**证明。** 用篇首 GRH 的两域 $(ma,u,v)$，$a$ 为正奇整数且 $a\le U$。由 (3) 和 $muv U\le\sqrt X/(60V)$，与 (923) 同样有
$$
 \#\{p\in\mathcal P:a\mid N\}\le L_m/\varphi(a).                                \tag{940}
$$
没有要求 $a,m$ 互素。对 $T_b$ 中的每颗，$d\ell\mid w$，而 $N$ 中所有 $<\ell$ 的幂已在 $w$。写 $w=d\ell g$，该颗的权不超过
$$
  \rho_b(d\ell)^s\,2^{\omega(d)} F(g),\qquad F(g)=g^s2^{\omega_{<\ell}(g)}.
$$
$F(g)=\sum_{a'\mid g}J(a')$，其中 $J$ 乘性且 $J(t^i)=F(t^i)-F(t^{i-1})\ge0$。逐项用 (940) 的 $a=d\ell a'\le w\le U$，再去掉 $a'$ 大小限制，保留素因子 $\le z$ 的条件。用 $\varphi(d\ell a')\ge\varphi(d)\varphi(\ell)\varphi(a')$，每颗素数的局部和为
$$
  1+\sum_{i\ge1}\frac{J(t^i)}{\varphi(t^i)}
           =1+c_t\frac{t^{s-1}}{1-t^{s-1}}-\frac1{t-1}.
$$
对第一式直接展开 $w^s$，不提 $d\ell$。此处展开幂的**差分**使 $s=0$ 时两个区域的乘积分别只付一份对数和 1。

## 4. 各轮一次增量的平方和

### 4.1 两个 Euler 乘积

对 $z\ge3,\ z^s\le B_0$，用 [EARLY (65)](EARLY.md) 和 [ANGLEMEAN §4.1](ANGLEMEAN.md) 已核过的初等界。由凸性，$a=s$ 或 $2s$ 均有
$$
 \sum_{3\le t\le z,\ t\ {\rm prime}}\frac{t^a-1}t
         \le \frac{z^a-1}{\log z}(\log z+.61)\le2 z^a .
$$
故
$$
 \begin{split}
  Z(s,1)&\le 2^{24 B_0},\qquad
  Z(s,\ell)\le 2^{24 B_0}(2\log\ell),\\
  \sum_{P^+(d)<\ell,\ d\ {\rm odd}}\frac{4^{\omega(d)}d^{1+2s}}{\varphi(d)^2}
      &\le 2^{104 B_0^2}(2\log\ell)^9,\qquad 3\le\ell\le y.                      \tag{941}
 \end{split}
$$
第一行中 $s=0$ 时只有 $t<\ell$ 的 $(1-1/t)^{-1}$，全乘至多 $2\log\ell$；全体 $c_t=1$ 时为 1。每个局部因子至少为 1，从 $s=0$ 到 $s$ 的对数增量不超过因子增量，即
$$
 \frac{c_t(t^s-1)}{t(1-t^{s-1})(1-1/t)}\le8\frac{t^s-1}t ,
$$
因 $s\le1/2,\ t\ge3$。$16<24\log2$ 给出第一行。

第二行的局部因子为
$1+4(1-1/t)^{-2}t^{2s-1}/(1-t^{2s-1})$，$s=0$ 时至多 $1+9/(t-1)\le(1-1/t)^{-9}$。对 $t\le2B_0^2$，由 $1-2s\ge1/(2A_0+1)$，有
$(1-t^{2s-1})^{-1}\le(2A_0+1)/(1-1/t)$。所以每个因子不超过 $1+9(2A_0+1)\cdot3/2<2^{13}$，共至多 $2^{26 B_0^2}$。对 $t>2B_0^2$ 有 $t^{2s-1}\le1/2$，对数增量不超过 $27(t^{2s}-1)/t$。因 $54<78\log2$，合计给出第二行。这里 $P^+(d)<\ell$ 限制中包含 $d=1$，其余所有幂均保留。

### 4.2 把所有素数放回同一历史

记
$$
 G_\ell=\sum_{\substack{p\in\mathcal P_b:\ \ell\mid E_p\\ \ell\nmid m}}
                        f_{p,E_{p,<\ell}} .
$$
只需 $\ell\le y,\ell<q_*$。由 (936)，每一对的公共模数至多 $m_0(N_{p,<\ell},N_{t,<\ell})$，两个 inflation 各至多 $I(m)2^{\omega(N_{p,<\ell})}$ 及其 $t$ 版本。把最大公因数上界成所有公因数之和，得
$$
 \mathbf E G_\ell^2\le9 I(m)^2 m_0
      \sum_{P^+(d)<\ell,\ d\ {\rm odd}}d\,T_b(\ell,d)^2 .
$$
在同一个 $P_{\ell^-}$ 里求期望很重要。代 (939) 和 (941)，由 $\ell^s\le B_0$ 及
$$
  \sum_{\ell\ge3}\frac{(2\log\ell)^{11}}{(\ell-1)^2}<2^{60}
$$
得到
$$
 \begin{split}
 \sum_{\ell}\mathbf E\alpha_\ell G_\ell
 &\le \left(\sum_\ell\mathbf E G_\ell^2\right)^{1/2}\\
 &\le 3 I(m)\sqrt{m_0} L_m\rho_b\,
               2^{24B_0+52B_0^2+30}B_0.                                    \tag{942}
 \end{split}
$$
首步是 (933) 和 Cauchy。数值和允许取全部整数，由 $(2\log x)^{11}x^{-1/2}\le (44/\exp 1)^{11}<32^{11}$，再用 $(\ell/(\ell-1))^2\le9/4$ 及 $\sum_{n\ge3} n^{-3/2}\le2$ 即得。

### 4.3 截点总和

由 (935)、(938)、(939)、(942)，每个截点的左端总和至多
$$
      2^{56B_0^2} I(m)^2\sqrt{m_0} L_m R_b\rho_b .
$$
取首个截点 $R_b\rho_b\le B_0$。若 $b>b_0$ 且 $s=\log B_0/\log z$，则
$$
 R_b\rho_b\le 2^b B_0\exp(-sH/A_0)=
                         2 B_0\,2^{-(b-1)/A_0}.
$$
求和至多 $4A_0 B_0$（可用从 $b_0$ 起的等比尾）。其余截点 $s=A_0/(2A_0+1)$，有
$$
 R_b\rho_b\le B_0\,2^{B_0^2}\exp\big(-H/((2A_0+1)(2A_0+2))\big).
$$
这类截点至多 $2H$ 个，因 $z\ge3$。用 $x\exp(-x)\le1$，再加前两类，$\sum_b R_b\rho_b\le 2^{2 B_0^2}$。这证明 (934)，未用未注明的零点假设或素数分布结论。

## 5. 有限验证及范围

~~~sh
python3 -I -B -S code/spent.py | cmp - code/receipts/spent.txt
~~~

[代码](code/spent.py) 在每个允许的 $A_0$ 复核各个常数比较。用 40 组局部 Euler 式（连几何尾）和 15000 个奇数权展开检查 (939) 的差分。另取实际旧素数 $7,11,31,43,71,211$，依原 schedule C 在 $3,5,7$ 三轮逐点建立条件分布，四种 parity 共触发 934 次小分支和 6 次大分支。用 19 颗另取的真实素数检验三个目标中的全部非空者，直接计算 864 个投影边际（704 非零、160 零型）和 4416 个投影对。349 个边际大于 Haar 值，(938) 中的加项不能一律丢掉。588 个只丢后缀的比较通过。这里在小 $D$ 上按实际投影二阶矩检验 (936) 的条件独立和密度步骤，(935) 用 (173) 的适用范围照旧。没有在小窗使用 (940) 的次数裕量。

本篇只得 (934) 这一条件平均。$m$ 的取法需与各颗的指标匹配，任意换成完整指标并不能满足 $muvU$ 上限。
