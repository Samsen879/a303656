# 37 至 241 轮的真例外标签

## 1. 结论的使用范围

沿用 [REPORT §§3–4](REPORT.md) 的原 schedule C 和 D-CRIT §10 (12)。在 $2^{41}<p\le2^{256}$、真 $37\le q\le241$ 的这 42 轮，用第一次达到 $1/25$ 时的同一见证 $F$。§12.6 的 `plain` 列给以下付款，也适用于 (4405) 的任一可行点。

* $A\le\max(139,X^{1/8})$ 的全部标签，内积合计至多 $.018450091606998743966921$。
* 若仅用 P212 的 $k=100$ 对应的 $23/200$ 次幂，$A\le\max(94,X^{23/200})$ 的内积合计至多 $.011941984125220560322275$。
* 对第一组保留 $t_0=56$ 的合数分配，采用 `full`、§14 的 $h=20$ 和一般可行点的 (4394)，合计至多 $.019482240326$。这时还全额覆盖 $\omega(D)=1,\ A\le X^{1/5}$ 和 $\omega(D)=2,\ A\le X^{1/6}$ 等情形。若 $D>2^{164}$，要在这些轮还有剩余，至少须有两颗不同的未付真标签同阶，详见 §14.4。

§16 在 [SHAREDCUT (5660)](SHAREDCUT.md) 左边原权不变时，把 00、01、10、11 四列门槛依次提高为 $.036419233747,\ .042578624529,\ .020800244258,\ .028781053111$。另有 §16.4 的 `fit` 可同时保留全部旧权、增加全额覆盖并提高四个门槛。

以上选项分别使用，仍须按实际未付份额计价。另有 §5 的纯平方和版本直接作用于 (4100) 的 $G_0$ 输入。两种用途的区别见 (4306) 与 §13。未付例外、其余轮和远段的合计上界仍为 **UNRESOLVED**。

### 1.1 记号与同一见证（P-GRH-93 续，PROVED）

只取
$$
 \begin{gathered}
   2^{41}<p\le 2^{256},\qquad p\equiv3\bmod4,\qquad p\text{ 素},\\
   M=(p-1)/2,\quad h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,\quad
   n=(h,g),\quad D=[h,g],\quad k=D/n,\quad t=D/\max(h,g),\\
   q=P^+(D),\quad a=v_q(D),\quad r=D/q^a,\quad
   C=M/D,\quad A=Ct,\quad P=M^2/(hg),\\
   \mathcal Q=\{37\le q\le241:q\text{ 素}\},\qquad q\in\mathcal Q,\qquad
   j=\lfloor\lg p\rfloor,\quad X=2^j,\quad Y=2^{46}.
                                                                    \tag{4300}
 \end{gathered}
$$
这里 $(\ ,\ )$ 表 gcd，$[\ ,\ ]$ 表 lcm，$\lg$ 以 2 为底。$p$ 与 $M$ 在窗口上满足 $2^{j-1}<M<2^j$，因为 $M$ 是奇数。$I(r),\Gamma_p,Z_p(d)$ 逐字用 [REPORT §3.1.1](REPORT.md)，$\kappa_q=1$ 且 $E_0$ 不在这 42 轮。记
$$
 \begin{split}
   v_p&=\Gamma_p I(r)/D,\qquad
   \Lambda_p=\max\left(1,\min\left\{\Gamma_p,\
       \frac1{2C}+\frac{\sqrt p}n,\
       \frac1n+\max\left(2.08(k^2/D)^{1/3},4D/p\right)\right\}\right),\\
   1&\le\Lambda_p\le\Gamma_p\le t,\qquad C\Gamma_p\le A .
                                                                    \tag{4301}
 \end{split}
$$

对每个固定 parity 和逐颗预定的目标，在全体新旧标签的同一历史上，取 REPORT §4.1 的首次越线、单位见证 $0\le F\le 5$ 以及每个新坏点的唯一见证标签。$\alpha_p$ 为归到该颗的条件比例，未入面板或截取以后的颗取零。设 $\mu_p$ 为完整双周期上的 Haar 命中率，则
$$
       D\mu_p\le \Lambda_p,\qquad
       0\le\langle F,\alpha_p\rangle\le 5I(r)\Lambda_p/D .            \tag{4302}
$$
事实上，零目标的完整比例为 0 或 $1/D$，包括可解时的整条直线。非零目标依次用 [UNIFORM (173)、(165)](UNIFORM.md) 在完整周期的估计和 [CENTER (104)](CENTER.md)。这里 $D>300001$ 沿用 [P208 §5](../n-tail-20261213/SMOOTH.md) 的小阶收据，$(hg)^{1/3}/n=(k^2/D)^{1/3}$。按 [D-CRIT (4)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 对该颗所读的到期以前的低位至多乘 $I(r)$，再用 $F\le5$，得第二式。特别地，以下任何单端价格都能与原证明的其它项在同一个 $F$ 上相加。

### 1.2 两种分拆（P-GRH-47 续，PROVED）

用 [LOWDIRECT (3860)](LOWDIRECT.md) 的 $\mathcal L_q,\mathcal U_q$，即在 (4300) 这一轮将 $M\le Y,\ P^+(M)=q$ 归为 $\mathcal L_q$，其它归为 $\mathcal U_q$。另设
$$
 \begin{split}
 \mathcal X&=\{p:M\le Y,\ l=P^+(M)>q,\ l\le503,\ P^+(M/l)\le241\},\\
 \mathcal A&=\{p:\min(h,g)\le4096\},\\
 \mathcal N_e&=\{p:Y<M\le2^e,\ P^+(M)\le241\}.
                                                                    \tag{4303}
 \end{split}
$$
小写 $l$ 只在 $\mathcal X$ 指 $M$ 的最大素因子。$\mathcal A$ 仅在其余已付集合外使用。若 $M\le Y$ 且 $C\le503$，则整颗在 $\mathcal L_q$ 或 $\mathcal X$。因为 $l>q$ 时 $l\mid C$，且若 $P^+(M/l)>241$ 就有 $C\ge251^2>503$。同理，$M\le Y,\ P^+(M)\le241$ 者全部已覆盖，$C$ 不限。

在整个 (4100) 余桥中，将 $q\notin\mathcal Q$ 的算术平方和记作 $G_{\rm rest}$。对这 42 轮的系数 $0\le x_p\le1$ 记
$$
 \mathcal G(x)=\sum_{q\in\mathcal Q}
   \sum_{p,p'\text{ 在该轮}} x_px_{p'}v_pv_{p'}\,\frac{d}{I(d)}
                 \min\{Z_p(d),Z_{p'}(d)\},\qquad d=(r_p,r_{p'}).    \tag{4304}
$$
内层为有序对含对角。于是 $G_0=G_{\rm rest}+\mathcal G(1)$。若给出一笔
$$
      \sum_{q\in\mathcal Q}\sum_{p\text{ 在该轮}}
                       \theta_p\langle F,\alpha_p\rangle\le L,
                    \qquad 0\le\theta_p\le1,                       \tag{4305}
$$
则原证明中对余桥所需的**内积**可以取
$$
                  L+\sqrt{G_{\rm rest}+\mathcal G(1-\theta)} .     \tag{4306}
$$
确实，未付部分的比例逐颗乘 $1-\theta_p$，在其它轮仍取 1，用 [AXISCOUPON (1875)](AXISCOUPON.md) 上界其范数平方，再对同一个 $F$ 用 Cauchy。已付部分直接用 (4305)，两边可能同轮。没有丢掉平方中的新旧交叉，也不把逐项取小的核视作正定。式 (4306) 没有声称上界 $\sqrt{G_0}$ 本身，后一个用途另见 §5。

## 2. 低表和 $M$ 的最大素因子不在本轮的部分（P-GRH-84 续，FINITE COMPUTATION）

### 2.1 重读旧的第一行

在 [低表程序](code/lowdirect.cpp) 的最后一次整除合计后，检查过 `maxweight==data[0]`。序号 0 是 $d=1$。故 [收据](code/receipts/lowdirect_low.txt) 的倒数第三列不仅给出最大格，也是本轮的 $2^{54}u_1$。由 (3860) 的定义、(4302) 和 42 行的整数和，得
$$
   \sum_q\sum_{p\in\mathcal L_q}\langle F,\alpha_p\rangle
   \le 5\sum_q u_1
   =5\,\frac{8693369819820}{2^{54}}.                                 \tag{4307}
$$
这里包括旧表的所有 $C,\Gamma_p$。无论其中是否留有通过必要检验的合数，值都在上侧。§5 与本节不在同一次估计上重付这部分。

### 2.2 跨 top 的实际素数

[新程序](code/lowexception_low.cpp) 按 $M=lN$ 枚举，$l$ 是素数。设 $s=P^+(N)$。所需范围为
$$
  2^{40}<lN\le2^{46},\qquad
  41\le l\le503,\qquad 37\le s\le\min(l,241),\qquad N\text{ 奇}.       \tag{4308}
$$
包含 $l=s$。若 $p\in\mathcal X$，由 $l\mid C$ 有 $D\mid N$，故 $s\ge q$，且
$$
          9^N=25^N=1\bmod (2lN+1).                                 \tag{4309}
$$
反过来，在通过 (4309) 的真素数上算两阶并只留 $37\le P^+([h,g])<l$，所得全在 $\mathcal X$。由 $D\mid N$ 自动满足 $P^+(D)\le241$。同一 $M$ 不会因 $l$ 重复出现。

从 $N=s$ 开始，只许乘不超过上一步的奇素数，故每个 $N$ 的非增素因子表只走一次。该 $s$ 允许的最小 $l$ 给出递归上限。叶上按 (4308) 取 $l$ 在有序素数表中的连续区间。对 3 至 97 的 24 个奇素数，用十个互素的小乘积预存可用位，取交恰好保留 $2lN+1$ 与这 24 个素数互素的候选。在 $l>241$ 的批中也可按四个模数一起算 $(3^N)^2$，指数相同，每步各自取模。未满四个时算 $9^N$。

模数 $m=2lN+1$ 为奇数，运算用 $R=2^{64}$ 的 Montgomery 剩余。$x\gets x(2-mx)$ 从 1 作六次得 $mx=1\bmod R$，因误差每次平方。以 $aR\bmod m$ 表 $a$，两格乘积 $z$ 改成 $(z+m(-zx\bmod R))/R$，减至 $[0,m)$。该值取整前的分子小于 $m^2+mR$，商小于 $2m$，这里 $m<2^{47}$，§7 的相同运算也有 $m<2^{57}$。程序中对低 64 位的乘法有意模 $R$，其余中间乘加用无符号 128 位。

通过 (4309) 后依次试 $2\le b\le128$。若 $b^{m-1}\ne1\bmod m$ 可排除，因为模素数非零数的乘法置换给出等式。若 $b^{m-1}=1$ 且对每个素因子 $d\mid m-1$ 都有 $b^{(m-1)/d}\ne1$，则有 $m-1$ 个不同的单位，$m$ 必素。未定时试至 $\sqrt m$。分别从 $N$ 中按素因子尽量除去两底的指数，理由同 LOWDIRECT §4.1。[复核](code/lowexception_low.py) 对留下的每一行重验素性证据、两阶和全部 top 关系。

[独立计数](code/lowexception_count.cpp) 记 $\Psi(Y,b)$ 为 $Y$ 以下或等于 $Y$ 的奇数中所有素因子 $\le b$ 者的个数，含 1。筛前的总数对每个 $l$ 用
$$
 \left[\Psi\left(\lfloor2^{46}/l\rfloor,\min(l,241)\right)-
        \Psi\left(\lfloor2^{46}/l\rfloor,31\right)\right]
       -\left[\text{同式将 }46\text{ 换成 }40\right].                 \tag{4310}
$$
把素数按奇偶序号分成两列，分别列出至所需上限的全部乘积。$ab\le Y$ 时 $a,b$ 至少一个 $\le\sqrt Y$。从两边各用这一条件与二分计数，减去两者都小的长方形，就得 $\Psi$。逐 $l$ 的[收据](code/receipts/lowexception_count.txt) 另算到 63000 以估计规模，只有至 503 用于这里的完备性核对。

|$l$ 的批次|候选 $M$|试除后|通过 (4309)|其中真素数|属于 $\mathcal X$|
|---|---:|---:|---:|---:|---:|
|[41–241](code/receipts/lowexception_low_00041.txt)|1466705297|528039669|5921|5847|5162|
|[242–503](code/receipts/lowexception_low_00242.txt)|3245228487|1111152780|2645|2534|2534|
|全部|4711933784|1639192449|8566|8381|7696|

在 $2^{12}<M\le2^{25}$ 用独立奇数循环重建 $N$ 及其最大素因子，对通过 (4309) 者试除并与 fibrekit 的 `is_inert,order` 核对。$41\le l\le1019$ 和 $242\le l\le1019$ 两种实现各留 9、2 个真标签，所有中间计数和最终标签都相等。

### 2.3 价格

[收据](code/receipts/lowexception_lowprice.txt) 中 $\mathcal X$ 有 14 颗 $\Gamma>1$，最大 $\Gamma=163/16$。用 $2^{-80}$ 向上取整每颗 $v_p$ 后相加，得
$$
 \sum_{p\in\mathcal X}\langle F,\alpha_p\rangle
        \le 5\cdot2731473586106110672\cdot10^{-24}.                  \tag{4311}
$$
另为 §5 计算 $j(d)=\sum_{b\mid d}\mu(d/b)b/I(b)$，此处 $j(d)$ 为约数权，$\mu$ 为 Möbius 函数。由 [BARE §2.1](BARE.md)，$j(d)\ge0$，且 $\sum_{d\mid r}j(d)=r/I(r)$。令 $y_p=2^{-80}\lceil 2^{80}v_p\rceil$，
$$
     X_q'=\sum_d j(d)
               \left(\sum_{\substack{p\in\mathcal X\text{ 在本轮}\\d\mid r_p}}
                           y_p\right)^2,\qquad
     \sum_{q\in\mathcal Q}X_q'
             \le21894785782523317\cdot10^{-24}.                      \tag{4312}
$$
程序逐个真标签枚举 $d\mid r$，原格质量为 $x$ 时加 $j(d)y_p(2x+y_p)$，故包括对角和双向交叉。$j(d)$ 以 $2^{-20}$ 为单位，程序检查每个 $r$ 最多 10 个不同素因子，每一素底的 $j$ 因子分母整除 4。共 446320 格，822322 次写入。去掉 $\Gamma$ 并向下取整 $I(r)/D$ 的相同平方和是未加权版的下界，连同 (1876) 给该子集真实 $\mathfrak G_{\rm ax}$ 至少 $21184936993560900\cdot10^{-24}$。这一下界仅指 (1875) 的算术量。

## 3. 小的一轴和另一轴的所有允许素底（P-GRH-84 续，FINITE COMPUTATION）

这里不枚举另一轴的全部指数。设
$$
 u=\min(h,g)\le U=4096,\quad v=\max(h,g),\quad
 L=\prod_{\substack{\ell\le241\\\ell\text{ 奇素数}}}
                      \max\{\ell^b:b\ge0,\ \ell^b<2^{96}\}.           \tag{4313}
$$
若 $u=h$ 取 $x=3,\ b=25$，若 $u=g$ 取 $x=5,\ b=9$。相等时两种都可取。因为 $P^+(D)\le241$，$u,v$ 都只含这些素底。先看 $v\mid L$。以 $s=x^u\bmod p\in\{\pm1\}$ 写
$$
       m(x,u,s)=\prod_{d\mid u}(x^d-s)^{\mu(u/d)},\qquad
       W=\gcd(m(x,u,s),b^L-1).                                      \tag{4314}
$$
按 [COMPLETE §1.1](COMPLETE.md)，$x=3,\ 3\mid u$ 时只留 $s=-1$，$x=5,\ 5\mid u$ 时只留 $s=1$。因 $u$ 为奇数，该处的平方性证明可直接用 $u$。真素数 $p$ 整除 $x^u-s$，但不整除 $x^d-s$ 对任何 $d\mid u,\ d<u$，否则 $(x^2)^d=1$。程序逐个检查 (4314) 的有理乘积为正整数，所以 $p\mid W$。

[程序](code/lowexception_axis.cpp) 只在 $m>2^{41}$ 时作一次模幂。$L$ 的二进位数为 4848，见[收据首行](code/receipts/lowexception_axis_00001.txt)。对 $W>2^{41}$ 者，[复核](code/lowexception_axis.py) 先去尽 2、各 $\ell\le241$ 和 $2iu+1,\ 1\le i\le65536$ 的公因子。所有除数都小于 $2^{41}$，不会删掉本节要核的素数。若余数仍大，保持其中所求素数的另一轴阶整除 $z$，初值 $z=L$。每次选择仍在处理的素数 $\ell\mid z$，取
$$
            B=\gcd(W,b^{z/\ell}-1),\qquad W'=W/B .                   \tag{4315}
$$
在 $W'$ 去尽与 $B$ 的公因子。$B$ 支改用 $z/\ell$，再试该素数。$W'$ 支保留 $z$，但再不试 $\ell$，因为在此支阶的 $\ell$ 次数已与 $z$ 相等。支撑降至 $2^{41}$ 即可停。所有素底处理完的支上 $z=v$，$D=[u,z]$ 已知。只须试奇数
$$
           1\le i\le W/\max(2D+1,2^{41}+1),\qquad
                i\mid W,\quad p=W/i,\quad 2D\mid p-1 .              \tag{4316}
$$
此处 $W$ 是当前支的余数。再按 (4300) 的同余、大小和 top 过滤。对可能的 $p$ 可多留合数，不需要证明每一候选的素性。

共有 1160 个 $u$、3844 个带符号格、3798 次大模幂和 2001 个非单位 gcd。222 项 $W>2^{41}$，最大 110 位，7 项进入 (4315)。[最终检查](code/receipts/lowexception_axis_run.txt) 的 3 个末支中 2 个只能在 $M\le Y$ 的 241-smooth 低表，1 个不在 (4300)。另对 $u\le101$ 以 $x^u-s$ 除去真约数处的原生部分，独立递推 $m$ 并比较 177 项，含所有应当留空者。完整结论要重放 C++ 的空行检查。因此
$$
        p\in\mathcal A,\quad p\notin\mathcal X\cup\bigcup_q\mathcal L_q
               \quad\Longrightarrow\quad v\nmid L .                \tag{4317}
$$

## 4. 在剩余分支直接计价（P-GRH-98 续，PROVED）

(4317) 蕴涵 $v$ 有一素数幂 $\ell^b\Vert v,\ \ell^b\ge2^{96}$。由 $I(z)\le z$ 和每一素底最多取 2，
$$
   I(r)\le I(u) I(v)\le 2U v/2^{96},\qquad
   \Gamma_p\le D/v\le U,\qquad v_p\le 2U/2^{96}.                    \tag{4318}
$$
每颗仍整除 (4314) 的一个 $m$，这些整数的二进位数合计 10682826。故人数不超过 $N=\lfloor10682826/41\rfloor=260556$。这里只用不同素数的乘积整除全体 $m$ 的乘积。由 (4302)，整批余款满足
$$
  L_{\mathcal A}\le\frac{10NU}{2^{96}}<2^{-62}.                     \tag{4319}
$$

还有供 (4100) 原式用的范数界。在 [LOWDIRECT (3881)](LOWDIRECT.md) 中，一颗按全额、所有约数合计的平方至多
$$
 v_p^2\sum_{d\mid r}j(d)=\frac{\Gamma_p^2 I(r)}{Dq^a}
          \le\frac{2U^2}{37\cdot2^{96}}.                           \tag{4320}
$$
最后用的是一个 $\Gamma_p\le U$ 和另一个 $\Gamma_p\le D/v$。只对 (4317) 左侧的集合使用这一付款。

## 5. 可直接代回算术平方和的一列（P-GRH-98 续，PROVED）

仍用 [LOWDIRECT §§8–11](LOWDIRECT.md) 的 (3880) 版 $\rho_p^\sharp$ 和 $\alpha=1/2$。在该文 (3881) 去掉 $\mathcal X,\mathcal A$ 中各颗，所得 $E_d$ 记作 $E'_d$。可以只对余下的 $\mathcal J_q$ 按 (3877)–(3879)、(3880) 重作分配，让去掉的标签只取原 $\rho_p$。因为 (3880) 的合数位置未被任何真标签使用，原 (3882) 对这样的分配仍成立。置
$$
 \begin{split}
   (\mathcal D')^2&=\sum_{q\in\mathcal Q,d}j(d)\int_0^1
                           [E'_d(x)-F_d/2]_+^2\,dx,\\
   B_{\rm low}&=\sqrt{\sum_{q\in\mathcal Q}
                 \left(\sqrt{P_q(1/2)}+\sqrt{X_q'}\right)^2}
                     +N\sqrt{\frac{2U^2}{37\cdot2^{96}}}.
                                                                    \tag{4321}
 \end{split}
$$
则
$$
 \boxed{\qquad G_0\le G_{\rm rest}+
                  \big(B_{\rm low}+\mathcal D'\big)^2,
                       \qquad B_{\rm low}<.030402 .\qquad}          \tag{4322}
$$

**证明。** 在 (3892) 的余项中把 $E_d$ 拆成 $E'_d$ 和删去的两组。对非负 $y$ 用 $[z+y]_+\le[z]_++y$，$\mathcal X$ 列按全额及 $Z\le1$ 用 (4312)，$\mathcal A$ 只加尚未计入其它组的颗，用 (4320)。各次三角在以 $j(d)\,dx$ 加权的函数空间及 $q$ 的欧氏直和使用。未将 (1875) 的核当作正定核。[合计表](code/receipts/lowexception_lowprice.txt) 按 (3891) 的同一 $P_q(1/2)$、所有开根向上到 $10^{-24}$ 给 (4321) 第一项不超过 $.030400157494$。第二项小于 $2^{-20}$，因为 $NU<2^{30},\ \sqrt{2/37}<1/4$。由此得 (4322)。此列保留了全部低表、旧的普通高标签和 $F_d/2$ 门槛，下一列将会用另一种方式支付它们。

## 6. 将其余 $M$ 唯一分为两部分（P-GRH-98 续，PROVED）

### 6.1 每个 $M$ 只用一次

对 (4300) 的每颗素数写
$$
      M=w m,\qquad
      w=\prod_{\ell>241,\ \ell\ {\rm prime}}\ell^{v_\ell(M)},
       \qquad m=s^\nu z,\quad s=P^+(m),\quad s\nmid z .              \tag{4323}
$$
$w=1$ 允许。因为 $D$ 仅有不超过 241 的素因子，有
$$
      D\mid m,\qquad w\mid C,\qquad q\le s\le241,\qquad
      r\mid z,\qquad I(r)\le I(z).                                   \tag{4324}
$$
特别是 $q<s$ 时，$D$ 不含 $s$，于是 $D\mid z$。这是在 $s$ 上合计时能覆盖较小真 top 的原因。整个 $\mathcal Q$ 合用同一张 $M$ 表。给定 $M$，$p=2M+1$ 唯一，不再按各个可能的 $q,C$ 重复收费。

取整数 $46\le e\le f<95$。在 (4303) 的 $\mathcal N_e$ 整批付清，在 $w=1,\ e<j\le f$ 另存一张必要筛通过者的质量表。给定非减实数 $T_j\ge1$，$41\le j\le255$，要求
$$
                    T_{46}<251,\quad T_{95}<16384,\quad
                      T_j<2^{j-1}\ (96\le j\le255).                \tag{4325}
$$
本篇的数值选择见 §12.6。在已经去掉 $\mathcal L_q,\mathcal X,\mathcal A,\mathcal N_e$ 后，对每颗剩余素数先给份额
$$
   \tau_p=\mathbf1_{w\le T_j}
       \min\left(1,\frac{T_j I(z)}{C\Lambda_p I(r)}\right),\qquad
   \tau_p\langle F,\alpha_p\rangle
          \le5\mathbf1_{w\le T_j}\frac{T_j I(z)}{M}.                 \tag{4326}
$$
直接由 (4302) 得到。$w=1$ 时必有 $M>2^e$，因为所有较低的 $M$ 已由 (4303) 或 $\mathcal L_q$ 处理。$w>1$ 且 $j\le46$ 时由 (4325) 无需支付这一份。

由 $w\mid C$，只要
$$
                 C\Lambda_p\le T_j                                 \tag{4327}
$$
就已付全。特别覆盖 $C\Gamma_p\le T_j$，也覆盖 $A\le T_j$。更精确地，只需 $w\le T_j$ 且 $C\Lambda_p I(r)\le T_j I(z)$。若 $T_j\ge4$ 且 $C\le T_j$，则下式也足以给出 (4327)：
$$
               2.1\,(P^2/M)^{1/3}\le T_j .                          \tag{4328}
$$
事实上 $P=C^2k$，所以 $(P^2/M)^{1/3}=C(k^2/D)^{1/3}$。又有
$$
   \frac{C/n}{C(k^2/D)^{1/3}}=(Dn)^{-1/3}<1/64,\qquad
   4CD/p<2 .
$$
在 (4301) 的第三个候选中，第一支用 $2.08+1/64<2.1$，第二支用 $T_j/(2.1\cdot64)+2<T_j$。最后用 $C\le T_j$ 对付零目标。

### 6.2 已用的合数份额也能保留

在 $\mathcal U_q$ 按 [LOWDIRECT (3865)、(3877)–(3880)](LOWDIRECT.md) 用 $\rho_p,\rho_p^\sharp$。$w=1,\ s=q$ 时
$$
    \rho_p=\frac{I(z)}{C\Gamma_p I(r)}\le\tau_p .
$$
其余未付标签 $P^+(M)>q$ 故 $\rho_p=0$。可取
$$
        \eta_p=\min\{1,\tau_p+\rho_p^\sharp-\rho_p\},\qquad
                       \eta_p\ge\rho_p^\sharp .                     \tag{4329}
$$
可以照原表分配，也可只在上述已付集合之外且 $\tau_p<1$ 的标签上重做非负剩余需求的分配。每个合数位置仍只有一个归属。下方的 `owner` 数值保留这一项。

把 $w=1,\ j>e$ 的 (4326) 右端拆成一个单位和 $T_j-1$ 单位。第一单位是 $5I(z)/M$。另由 (3879)，(4329) 中加给 $\tau_p$ 的部分，按 (4302) 的 $\Lambda_p\le\Gamma_p$，可以用每个已分配位置 $m'=q^b z',\ P^+(z')<q$ 的 $5I(z')/m'$ 收费。各个 $q$ 的位置由 top 分开。而且 (3880) 保证 $2m'+1$ 合数，所以与所有前述真 $M$ 不交，**包括** $s>q$ 的真端点。两笔总共至多
$$
      5\sum_{s\in\mathcal Q}\quad
        \sum_{\substack{m=s^\nu z>Y,\ \nu\ge1,\ P^+(z)<s\\
                    m\ {\rm odd},\ (2m+1,111546435)=1}}
                              \frac{I(z)}m .                        \tag{4330}
$$
可在这里利用 (3884)–(3888) 的 $d=1$ 列。此时 $B_d^0$ 的权恰为 $I(z)/m$，因为 $s\nmid15015$。将 (4330) 中 $111546435$ 改为 $15015$ 后，可从变大的一笔减去
$$
               5\sum_{s\in\mathcal Q}
                 \frac{c_{s,46-\lfloor\lg s\rfloor}}s .              \tag{4331}
$$
只取 $d=1$ 的已有下界。这里换用单端付款后没有再把 (4321) 中 $d>1$ 的保留量减一次。

另一种数值列 `plain` 只用 $\eta_p=\tau_p$。此时去掉整项 (4330)，将 $w=1,\ j>e$ 的支付系数 $T_j-1$ 换回 $T_j$。两列的剩余假设不同。

## 7. 较近的 241-smooth 半周期（P-GRH-84 续，FINITE COMPUTATION）

[程序](code/lowexception_near.cpp) 枚举 $s\in\mathcal Q$ 及 $M=s^\nu z,\ P^+(z)<s,\ M$ 奇，取 $Y<M<2^f$。对每个 $s$，以 $s^\nu$ 开头递归地乘严格更小的素数幂，每个素底的正指数一次选好。每个候选恰有一种表示。与 §2 相同先要求 $2M+1$ 与 3 至 97 的奇素数互素，再用 [LOWDIRECT (3873)](LOWDIRECT.md) 的必要检验
$$
      2^M\equiv
       \begin{cases}
       -1\bmod (2M+1), &2M+1\equiv3\bmod8,\\
        1\bmod (2M+1), &2M+1\equiv7\bmod8 .
       \end{cases}                                                   \tag{4332}
$$
同一 $j$ 的四个模数一起逐位更新。一个数位的步骤是平方并在指数该位为 1 时加倍，与对每一颗分别作模幂相同。未满四个只读有效项。

在 $47\le j\le e$，对 (4332) 的通过者，用 $M=\prod_{i=1}^h p_i^{a_i}$ 的全部素数幂给两个真阶定值。此式的 $h$ 暂指素因子个数。对一段乘积 $R$，维护底 $x=9,25$ 的 $x^{M/R}\bmod (2M+1)$。在 $R=R_1R_2$ 拆为前后两半时，分别取 $R_2,R_1$ 次幂就得到两个子段的值。在叶 $R=p_i^{a_i}$，令 $y=x^{M/R}$，返回
$$
       p_i^b,\qquad b=\min\big(\{0\le j'<a_i:y^{p_i^{j'}}=1\}
                                      \cup\{a_i\}\big).             \tag{4333}
$$
真素数上，$x$ 的阶整除 $M$，所以 (4333) 就是阶的 $p_i$ 部分。所有叶相乘得阶。合数上返回的同样是 $M$ 的因子，仅作非负的额外记录。两轴 lcm 的 top 小于 37 时不取本颗。其余按完整 $D$ 和真 top 算 $\Gamma_p$ 与 $I(r)$，包括 $q<s$ 的情况，**不因 $M$ 的最大素因子消失而丢掉标签**。

取 $S=2^{76}$，在每个 $s,j$ 记录
$$
  \begin{split}
   B_{s,j}&=S^{-1}\!\sum_{\text{通过 (4332) 且保留的记录}}
                                \lceil S\,\Gamma_p I(r)/D\rceil
                                        &&(j\le e),\\
   V_{s,j}&=S^{-1}\!\sum_{\text{通过 (4332) 的记录}}
                                  \lceil S\, I(z)/M\rceil
                                        &&(47\le j\le f).
  \end{split}                                                       \tag{4334}
$$
$B_{s,j}$ 付 $\mathcal N_e$ 的完整价格，$V_{s,j}$ 只用于其后若干窗。收据最后两列是两值乘 $S$，未计算 $B$ 时置零。两类计数均可能含合数，§2 与 §12.4 的表另在输出前证明了素性。

程序在 $j\le56$ 算 (4333)。若 $t=1$ 或 $16k^2\le D$ 直接取 $\Gamma=1$。其余情形二分 $16\Gamma$ 的第二个候选，暂用 $r'$ 表二分变量。对 $D<2^{52}$ 直接比较 $(r')^3D$ 与 $41^3 k^2$，较大的 $D$ 用 $D=kn$ 约去 $k$，比较 $(r')^3n$ 与 $41^3 k$。二分上端 $r'=2^{25}$ 足够，因为 $41^3 k<2^{73}$。第一种比较的两边小于 $2^{128}$，第二种由 $n<4\sqrt D<2^{30}$ 得两边小于 $2^{106}$。若有 $u$ 个不超过 31 和 $v$ 个其余的低位素数，则 $I=2^{2u+v}/3^u$。程序逐项检查 $u\le10,\ 2u+v\le25,\ 16\Gamma_p\le2^{25}$，总和逐次检查 128 位不溢出。

每个 $s,j$ 的筛前候选数另用 (4310) 的两列法核对，直接取
$$
      \Psi(\lfloor2^j/s\rfloor,s)
             -\Psi(\lfloor2^{j-1}/s\rfloor,s).                       \tag{4335}
$$
[独立核验](code/lowexception_near.py) 在 $2^{12}<M<2^{24}$ 以最大素因子去一份后直接遍历余数。在 $j\le21$ 用每个素数幂的原指数逐项模幂，核 504 个 $s,j$ 格的全部计数和两列整数价格，前 5000 个测出的真素数两阶也与 fibrekit 一致。该小例覆盖 372390 个 $M$，包括 60134 个通过必要检验的记录，精算区内保留 16703 条。只有整数价格而无需两阶的批次可在递归中只存 $u,v$ 两个计数，这条路径也与同一小表全部 504 格核对。这里对低阶小例只测程序，不用它替代 $D>300001$ 的 (173)。

## 8. 平滑数带小素数筛的单端质量（P-GRH-98 续，PROVED）

记 $R=15015$，$w=1$ 或 $251\le w\le16384$ 的素数。除 1 外每个不超过 16384、与 $\prod_{\ell\le241}\ell$ 互素的正整数必为这样的素数，因为 $251^2>16384$。对 $47\le j\le95$ 取
$$
     H_w(j)\ \ge\
       \sum_{\substack{s\in\mathcal Q,\ \nu\ge1,\ P^+(z)<s\\
                    m=s^\nu z\ {\rm odd},\ wm>2^{j-1}\\(2wm+1,R)=1}}
                       \frac{I(z)}m .                               \tag{4336}
$$
乘数 $w$ 不在分母中。这里和下节的平滑数和都含无限次幂，但每个素底的正幂形成收敛几何级数，素底只有有限个。

### 8.1 递推与上整

置 $U=32,\ \ell_p=\lceil U\lg p\rceil$，
$\lambda(f)=\sum_{p^a\Vert f}a\ell_p$，约定 $\ell_1=\lambda(1)=0$。将素底按 $3,5,\dots,241$ 递增处理，在加入 $p$ 前保存 $i=0,\ldots,94U+1$、$a\bmod R$ 的
$$
   T_i(a)=\sum_{\substack{f\ {\rm odd},\ P^+(f)<p\\
                   \lambda(f)\ge i,\ (2af+1,R)=1}}\frac{I(f)}f .
$$
空表时只有 $T_0(a)=\mathbf1_{(2a+1,R)=1}$。令 $V_i(a)$ 表在上式追加 $p$ 的任意正幂后，调整长度、模数和分母，但不乘 $I(p)$ 的质量。取出第一份 $p$ 得
$$
    V_i(a)=\frac{T_d(pa)+V_d(pa)}p,\qquad d=[i-\ell_p]_+.
                                                                    \tag{4337}
$$
若 $p\in\mathcal Q$，就在此时向 $H_w(j)$ 加入该素底的一项
$$
    V_{[U(j-1)+1-\ell_w]_+}(w).
                                                                    \tag{4338}
$$
因为 $\ell_w+\lambda(m)\ge U\lg(wm)$，$wm>2^{j-1}$ 时必达到该格的整数下界。再以 $T_i(a)+I(p)V_i(a)$ 替换 $T_i(a)$。于是这些递推上界 (4336)。

[程序](code/lowexception_smooth.cpp) 取 $2^{-56}$ 为单位，所有正项除法向上。$i=0$ 的 $V$ 先用常数 $\lceil\max_a T_0(a)/(p-1)\rceil$ 初始化，应用 (4337) 同步替换 64 次。初值上界整个正幂和，而且是向上取整映射的上解。故每次替换都保留上界，也不增大。更高 $i$ 依次用 (4337)，保持 $V_i(a),T_i(a)$ 对 $i$ 非增。在每个素底开始时检查 $\max T_0\le2^{62}$，于是 $V_i\le2^{61}$，$4V_i+2<2^{64}$，更新后的 $T_i<2^{64}$。加到 $H_w(j)$ 时每次检查无符号加法不溢出。长度从奇数 $p^U$ 的二进位数读出，$p=1$ 单列，未用浮点对数。

### 8.2 复核（P-GRH-84 续，FINITE COMPUTATION）

[小表](code/receipts/lowexception_smooth_test.txt) 用 $R=105,\ U=8,\ p\le43,\ j=12,\ldots,22$ 和 $w=1,251,257,263$。另以 $2^{-100}$ 为单位下整，直接算 $V_0$ 的循环和。因为 $R$ 无平方因子，从 $pa$ 开始的 $p$ 倍轨道已是纯周期。若周期长 $b$，(4337) 的精确解为
$$
       V_0(a)=\frac{\sum_{j=1}^b p^{b-j}T_0(p^ja)}{p^b-1}.
$$
对 $i>0$，先取幂到把长度降至 0，再用此循环和。与 C++ 的 77 格对照，全部夹住，按 $2^{-100}$ 为单位最大差为 65230444908141。[复核程序](code/lowexception_smooth.py) 同时检查正式表每行非增、所有 $s,w$ 的覆盖，以及 $w=1$ 时对 $s$ 合计一致。见[全表](code/receipts/lowexception_smooth_full.txt) 与[核对结果](code/receipts/lowexception_smooth_run.txt)。全表除了表头有 1890 行，其中 `rough` 行就是 $2^{56}H_w(j)$，$j=47,\ldots,95$。

## 9. 直接按真阶另付一笔（P-GRH-98 续，PROVED）

### 9.1 正项级数

令 $m=0,10,16$，在本节仅作筛素数个数用。$P_m$ 记最小的 $m$ 个奇素数构成的集合。定义
$$
  \begin{split}
     \beta_m(D)&=\prod_{\ell\in P_m,\ \ell\nmid D}(1-1/\ell),\\
     H_{q,a,m}(b)&\ \ge\
       \sum_{\substack{D=q^\nu z>2^b,\ \nu\ge1\\
                          P^+(z)<q,\ z\ {\rm odd}}}
                  \frac{I(z)\beta_m(D)}{D^{a/3}},
             \qquad W(b)=\sum_{q\in\mathcal Q}H_{q,3,0}(b).
                                                                    \tag{4339}
  \end{split}
$$
计算 $b=0,\ldots,255$，$(a,m)=(3,0),(2,0),(5,0),(5,10),(5,16)$。注意 $a$ 在此暂为价格的指数参数。记
$\omega_p=p/(p-1)$ 若 $p\in P_m$，其余取 1。于是
$\beta_m(D)=\beta_m(1)\prod_{p\mid D}\omega_p$，乘积只过素数。

算法用 $U=64,\ V=2^{360}$，步长 $\ell_p=\lceil U\lg p\rceil$。将 $p^{-a/3}$ 向上到 $v_p'/V$，采用整数条件 $(v_p')^3p^a\ge V^3$ 的最小解。初始化 $T_0=V$，其余至 $255U+1$ 取 0。对 $p=3,\ldots,241$ 的奇素数依次计算
$$
 \begin{split}
   S_0&=\left\lceil\frac{v_p'T_0}{V-v_p'}\right\rceil,\qquad
   S_i=\left\lceil\frac{v_p'(T_d+S_d)}V\right\rceil,\qquad
                d=[i-\ell_p]_+,\quad i>0,\\
   H_{p,a,m}(b)&=V^{-1}\lceil \beta_m(1)\omega_p S_{Ub+1}\rceil
                                                      \quad(p\ge37),\\
   T_i&\gets T_i+\lceil I(p)\omega_p S_i\rceil .                      \tag{4340}
 \end{split}
$$
从正幂中去一份 $p$，再将第一份对应的 $I(p),\omega_p$ 留到更新 $T$ 时计算，恰是 (4337) 的无余类版。$S_0$ 直接用整条级数。$p$ 为最大素底时只乘 $\omega_p$，因为 $I$ 只含此前的素底。因此 (4340) 上界 (4339)。下面也会将 (4339) 的 $D$ 换成 (4323) 中的 $m$，那时 $q$ 相应地改为 $s$，不需要这个数是真阶。

### 9.2 真阶超过门槛的整颗付款

对固定 $D$，(4300) 只允许 $0<C<2^{255}/D$ 的奇数。对 $P_m$ 中不整除 $D$ 的每个素数 $\ell$，$C$ 不能落在使 $2CD+1$ 被 $\ell$ 整除的那个剩余类。对任意子集的交由中国剩余定理得模 $2\prod\ell$ 的一个类。长度 $x$ 的任一开区间内个数与 $x/(2\prod\ell)$ 的差至多 1。容斥取上界，并在 $m=0$ 单用奇数个数的误差，得到
$$
  \#\{C\}\le \frac{2^{254}}D\beta_m(D)+\epsilon_m,\qquad
     \epsilon_0=1/2,\quad \epsilon_{10}=2^{10},\quad
                           \epsilon_{16}=2^{16}.                    \tag{4341}
$$
每个 $C$ 至多贡献一个 $p$。由 $k\le D$ 和 $\lceil x\rceil\le x+1$，有
$\Lambda_p\le\Gamma_p\le (41D^{1/3}+1)/16\le(21/8)D^{1/3}$。若 $D>2^{30}$，还可由 (4301) 第三个候选取 $\Lambda_p\le2.081D^{1/3}$，因为 $4D/p<2$，而 $1/n\le1<.001 D^{1/3}$。置 $\gamma_b=21/8$ 对 $b<30$，$\gamma_b=2.081$ 对 $b\ge30$。对 $D>2^b$ 的本轮标签全部用 (4302)，总内积至多
$$
   \Delta_{q,b}=5\gamma_b
     \min_{m=0,10,16}\left(2^{254}H_{q,5,m}(b)
                               +\epsilon_m H_{q,2,0}(b)\right).
                                                                    \tag{4342}
$$
每一轮可独立选 $m$。

### 9.3 门槛以下按 $C$ 的倒数计价

取 $r_0=22$，$d_q$ 是 $18\le b\le254$ 中首个使 $\Delta_{q,b}\le2^{-r_0}$ 的 $b$，存在性由下表核实。给 (4300) 的每颗标 $b=\lfloor\lg D\rfloor\ge18$。$D$ 为奇数，故 $D>2^b$。对 $18\le b<d_q$，定义
$$
 \begin{split}
  L(-5)&=0,\qquad L(z)=2^z(1.347+.347\max(z,0))\quad(z\ge-4),\\
  Z_{q,b}&=\max\{z\in\mathbb Z:z\ge-5,\
                       5H_{q,3,0}(b)L(z)\le 2^{-r_0}\}.             \tag{4343}
 \end{split}
$$
程序检查 $H_{q,3,0}$ 正且非增，故 $Z_{q,b}$ 存在且非减。若 $b\ge d_q$，取 $\xi_p=1$。若 $b<d_q$ 且 $Z_{q,b}=-5$，取 $\xi_p=0$。在其余格写 $z=Z_{q,b},\ z_+=\max(0,z)$，取
$$
   \xi_p=\min\left\{1,\frac{2^z}{C\Lambda_p}
            \begin{cases}
               1,&C\le 2^{z_+},\\
               1/\max(1,255-b-z_+),&C> 2^{z_+}.
            \end{cases}\right\}.                                   \tag{4344}
$$
在 (4329) 已付的 $\eta_p$ 以上，直接付到
$$
       \theta_p=\min(1,\eta_p+\xi_p).
                                                                    \tag{4345}
$$
此前整颗已付者仍取 1。$Z_{q,b}\ge0$ 且 $C\Lambda_p\le 2^{Z_{q,b}}$ 必给 $\theta_p=1$，因为 $C\le C\Lambda_p$。

为计算 (4344) 的总价，先把 $C$ 放宽到所有奇数，令 $B=2^{z_+}$。对 $C>1$ 在 $[C-1,C+1]$ 平均 $1/t$，由凸性得
$$
   \sum_{\substack{1\le C\le B\\ C\ {\rm odd}}}\frac1C
       \le 1+\tfrac12\ln B,\qquad
   \sum_{\substack{B<C<2^{255-b}\\ C\ {\rm odd}}}\frac1C
       \le\tfrac12[(255-b-z_+)\ln2]_+ .
$$
事实上 $B>1$ 为偶数，第二段非空时积分区间从 $B$ 开始即可。$B=1$ 时首区间只含 1，第二段的首个格从 2 开始。用 $\ln2<.694$（$\sum_{a=0}^5 .694^a/a!>2$）及 (4302)，对每个 $D$ 得
$$
    \sum_{\text{同一 }D}\xi_p\langle F,\alpha_p\rangle
                  \le\frac{5I(r)}D L(Z_{q,b})\qquad (b<d_q).
                                                                    \tag{4346}
$$
在 $b=17$ 约定 $Z_{q,17}=-5$，把非减系数写成相邻差之和。每个差可直接乘 (4339) 的尾和，即使将超过 $d_q$ 的阶也放进这个尾和，仍为上界。总附加额至多
$$
   L_{\rm tier}=\sum_{q\in\mathcal Q}\left(
       \Delta_{q,d_q}+
        \sum_{b=18}^{d_q-1}5H_{q,3,0}(b)
                         [L(Z_{q,b})-L(Z_{q,b-1})]\right).
                                                                    \tag{4347}
$$
这里方括号只是普通差。与 §§6–8 同时使用靠的是正项上界，没有假设 $C$ 与 $M$ 的光滑部分独立。

## 10. 完整单端价（P-GRH-98 续，PROVED）

设 $V_j=\sum_{s\in\mathcal Q}V_{s,j}$，$\delta_j=T_j-T_{j-1}$。在 $\mathcal L_q,\ \mathcal X,\ \mathcal A,\ \mathcal N_e$ 取 $\theta_p=1$，相交者只出现一次。第一笔固定上界为
$$
   L_0=5\left(\frac{8693369819820}{2^{54}}
       +2731473586106110672\cdot10^{-24}
       +\sum_{s\in\mathcal Q,\ 47\le j\le e} B_{s,j}\right)
       +\frac{10NU}{2^{96}},\qquad U=4096 .                         \tag{4348}
$$
依次用 (4307)、(4311)、(4334)、(4319)。小轴项只要求覆盖其余集合以外的端点。§9 的 $U$ 用在 (4340) 后已结束。按是否采用 (4329)，二选一的第二笔为
$$
 \begin{split}
   L_{\rm owner}&=5\left(H_1(47)
           -\sum_{s\in\mathcal Q}\frac{c_{s,46-\lfloor\lg s\rfloor}}s\right),\\
   L_{\rm plain}&=5\left(\sum_{j=e+1}^{f}V_j+H_1(f+1)\right).
                                                                    \tag{4349}
 \end{split}
$$
前者用 (4330)–(4331) 和 (4336)。后者只对 (4326) 的真端点在 $w=1$ 时的第一个单位收费，可用 (4334) 的必要检验。下列另算的系数在这两种选择中相同。

### 10.1 到第 95 窗的差分

按 $w=1$ 的较近部分、其余部分和 $w>1$ 分三笔取
$$
 \begin{split}
 L_1&=5\sum_{j=e+1}^{f}(T_j-1)V_j,\\
 L_2&=5\left((T_{f+1}-1)H_1(f+1)
                      +\sum_{j=f+2}^{95}\delta_jH_1(j)\right),\\
 L_3&=5\sum_{\substack{251\le w\le T_{95}\\w\ {\rm prime}}}
        \ \sum_{j=47}^{95}\left(T_j\mathbf1_{w\le T_j}
               -T_{j-1}\mathbf1_{w\le T_{j-1}}\right)H_w(j)/w .
                                                                    \tag{4350}
 \end{split}
$$
在固定 $w$ 时，把非减系数写成前面全部增量的和。对第 $j$ 个增量只需 $wm>2^{j-1}$ 的尾质量，故可用 (4336)。这里每个 $H_w(j)$ 同时包含所有 $s$，也覆盖第 95 窗以后的同一 $w$，因此其后只须支付新增量。即使 $w\le T_j$ 是在 $j$ 第一次成立，也已经按整个 $T_j$ 处理。$j\le46$ 没有 $1<w\le T_j$ 的项。

### 10.2 后续窗的差分

对 $j\ge96$ 按 (4339) 的无筛尾质量给上界。令 $\mathcal W$ 表大于 1 且全部素因子超过 241 的奇数。对 $k\ge7$ 写
$$
 \begin{split}
    c_{w,j}&=T_j\mathbf1_{w\le T_j}
               -T_{j-1}\mathbf1_{w\le T_{j-1}},\\
    R_{j,k}&=
      \begin{cases}
       \displaystyle\sum_{\substack{w\in\mathcal W\\2^k\le w<2^{k+1}}}
                 c_{w,j}\,2^{-68}\left\lceil 2^{68}/w\right\rceil,
                    & 7\le k\le15,\\
       .347 T_j,     & k\ge16 .
      \end{cases}                                                   \tag{4351}
 \end{split}
$$
对 $k\ge16$ 仍有 $R_{j,k}\ge\sum_w c_{w,j}/w$，因为先放宽到所有奇数，再按 (4346) 前的积分得倒数和 $\le(\ln2)/2<.347$。$k\le15$ 的和先用与全体小素数乘积的 gcd 判定成员，再建倒数前缀表。区间 $w\le T_{j-1}$ 的系数是 $\delta_j$，$T_{j-1}<w\le T_j$ 的系数是 $T_j$。

若 $w<2^{k+1}$ 且 $wm>2^{j-1}$，则 $m>2^{j-k-2}$，由 (4325) 所用的 $j-k-2$ 非负。两笔相应上界为
$$
 \begin{split}
       L_4&=5\sum_{j=96}^{255}\delta_jW(j-1),\\
       L_5&=5\sum_{j=96}^{255}\ \sum_{7\le k\le\lfloor\lg T_j\rfloor}
                             R_{j,k}W(j-k-2).
                                                                    \tag{4352}
 \end{split}
$$
不必要求 $W$ 是前面筛后质量在某个截点的精确延续。所有系数增量都非负，可以分别用有利的上界。

### 10.3 总内积

合计得到 (4305) 的三列
$$
 \begin{array}{c|l|l}
 & \theta_p\text{ 在 (4348) 的各组以外}& L\\ \hline
 {\rm plain}& \tau_p &L_0+L_{\rm plain}+\sum_{i=1}^5 L_i\\
 {\rm owner}& \eta_p &L_0+L_{\rm owner}+\sum_{i=1}^5 L_i\\
 {\rm tier}& \min(1,\eta_p+\xi_p)
       &L_0+L_{\rm owner}+\sum_{i=1}^5 L_i+L_{\rm tier}.
 \end{array}                                                       \tag{4353}
$$
余下的 $\mathcal G(1-\theta)$ 始终用 (4304) 中的**真阶** $D,r$ 和真实的 $q$。只有 (4353) 中的各笔以 $M$ 的分解或筛候选作上界。对固定的 $\theta$，该式和 (4306) 合用，不再单独另加 (3894) 的 $.030279871447$。

### 10.4 两轴相差很大时不限共同指标的一笔

这一笔适合 $v=\max(h,g)$ 大却 $C\Lambda_p$ 也大的颗。它只使用短轴 $u=\min(h,g)$ 的素底，不需要 $p-1$ 或 $C$ 光滑。对 $12\le a=\lfloor\lg u\rfloor\le159$，将 $P^+(u)$ 分成 8 组。依次以
$$
      7,\quad 13,\quad 31,\quad 61,\quad 97,\quad
                       149,\quad199,\quad241
$$
为包含在内的各组上端，第一组从 3 开始。以 $t$ 标该上端，组间不交。设
$$
 \begin{split}
   c(u)&=1.585(2-\mathbf1_{3\mid u})
              +2.322(2-\mathbf1_{5\mid u})+1/16,\\
   N_{a,t}&\ge\sum_{\substack{2^a<u<2^{a+1},\ u\ {\rm odd}\\
                    P^+(u)\ {\rm 在组}\ t}}c(u)\varphi(u),
       \qquad N_a=\sum_t N_{a,t},\qquad
       N^*_{a,t}=\min(N_a,8N_{a,t}).
                                                                    \tag{4354}
 \end{split}
$$
这些 $N$ 与 (4319) 中的整数不同。对本组真素数，必有
$$
         \sum_{p\ {\rm 在组}\ (a,t)}\lfloor\lg p\rfloor\le N_{a,t}.
                                                                    \tag{4355}
$$

**证明。** 对固定 $u$，每颗必整除 (4314) 的某个 $m(x,u,s)$，按该节保留符号。若两轴相同，任选一轴。因 $u$ 为奇数，$m(x,u,1)=\Phi_u(x)$，$m(x,u,-1)=\Phi_{2u}(x)$。这也说明全为正整数。事实上，从 $X^u-1$ 的根按确切阶分组得到 $\prod_{d\mid u}\Phi_d(X)$，依次用首一整多项式长除得到整系数，作 Möbius 反演即可。对加号用 $X^{2d}-1=(X^d-1)(X^d+1)$ 即得。由 (4314)
$$
   \left|\ln m(x,u,s)-\varphi(u)\ln x\right|
       \le\sum_{d\ {\rm odd}}\frac1{3^d-1}
       \le\frac32\sum_{d\ {\rm odd}}3^{-d}
       =9/16<\ln2 .                                                 \tag{4356}
$$
用到 $|\ln(1-sy)|\le y/(1-y)$ 和
$\sum_{d\mid u}\mu(u/d)d=\varphi(u)$。最后的不等式可把 $[1,2]$ 分成两个半区间取下矩形。由整数幂比较，$\lg 3<1.585,\ \lg 5<2.322$。因每个奇素数幂 $r^i$ 均有 $\varphi(r^i)\ge r^{i/2}$，整个 $\varphi(u)\ge\sqrt u>64$。所以至多四份误差 1 的合计小于 $\varphi(u)/16$。同一个 $u$ 的全部真素数互异，它们的乘积整除这些 $m$ 的乘积。取对数再按组加总即为 (4355)。

在上述各组取
$$
    \zeta_p=\min\left(1,\frac{2^{-22} jD}
                           {5 N^*_{a,t} I(r)\Lambda_p}\right),\qquad
       L_{\rm ht}=2(159-12+1)2^{-22}.                               \tag{4357}
$$
不在组中令 $\zeta_p=0$。若某个 $N_{a,t}$ 为零，该组不含真素数。因
$1/N^*_{a,t}\le1/N_a+1/(8N_{a,t})$，在固定 $a$ 时，(4355) 上界第一项的加权和为 1，第二项逐组上界为 $1/8$。由 (4302) 得
$$
   \sum_p\zeta_p\langle F,\alpha_p\rangle\le L_{\rm ht}.
                                                                    \tag{4358}
$$
据此在 (4353) 的 `tier` 列，另取
$\theta_p=\min(1,\eta_p+\xi_p+\zeta_p)$ 并多付 $L_{\rm ht}$，(4348) 中的组照旧付全。下称 `height` 列。由 $\Lambda_p\le D/v$，只要
$$
                5\cdot 2^{22}N^*_{a,t} I(r)\le jv                  \tag{4359}
$$
就能删掉该颗，$C$ 不限。这里用的是 (4305) 的单端付款，未动同一实际方向的平方估计。

### 10.5 短轴的平滑和（P-GRH-84 续，FINITE COMPUTATION）

[整数程序](code/lowexception_height.py) 以 $U=256$、上下两组长度
$\ell_p^\pm=\lceil U\lg p\rceil,\ \lfloor U\lg p\rfloor$
和它们的完全加性延长 $\lambda^\pm$ 计重。两个方向各用同一精确递推。把 $3^i5^j$ 对应的全部权 $2000c(3^i5^j)\varphi(3^i5^j)$ 加到长度格上。以后每个奇素底 $p\ge7$ 不再改变 $c$。若 $T_n$ 是当前列，新素底正幂贡献为
$$
     V_n=(p-1)T_{n-\ell_p}+pV_{n-\ell_p},\qquad
                         T_n\gets T_n+V_n .                          \tag{4360}
$$
负下标为零。第一项给一次幂，其后用 $\varphi(p^{i+1})=p\varphi(p^i)$。在各组端点减去上一次端点的列，第一组取全部。只保留长度 $<160U$。从 $\lambda^-\le(a+1)U-1$ 的合计中扣去 $\lambda^+\le aU$ 的合计，除以 2000 得 $N_{a,t}$。后者一定包含于前者，而且 $u$ 为奇数，不会扣掉所需区间中的任何项。

为给出不另查 $I(r)$ 的阈值，记 $d_*=\max_q d_q$，对 $B\ge6$ 记
$$
   J(B)=\max_{i,k}(4/3)^i 2^{k-1}.                                  \tag{4361}
$$
其中 $0\le i\le10,\ 1\le k\le42$，只取最小 $i$ 个奇素数和最小 $k$ 个超过 31 的素数之积小于 $2^B$ 的组合。当 $D<2^B$，必有 $I(r)=I(D)/2\le J(B)$。在还未被 (4342) 整颗删去的标签中，若 $2^b<v<2^{b+1}$，则 $D\le uv<2^{a+b+2}$ 且 $D<2^{d_*}$，于是 (4359) 只需
$$
    5\cdot 2^{22}N^*_{a,t}J(\min(d_*,a+b+2))
                           \le\max(41,b+1)2^b.                       \tag{4362}
$$
还有一处可提前停表。取首个满足所有 $q$ 均有 $Z_{q,B}\ge255-B$ 的 $B$，这里及以下只在读已付区时约定 $Z_{q,b}=999$ 对 $b\ge d_q$。若 $v\ge2^B$，则 $D\ge v$ 且 $C\Lambda_p\le A=M/v<2^{255-B}$，所以无须再用 (4359)。程序对 $a\le b<B$ 逐格核 (4362)，并核只用 $N_a$ 或另给 $I(r)$ 上界的形式。

在 [短轴收据](code/receipts/lowexception_height.txt) 中，`support` 行在 $a$ 后为各组的 $2000N_{a,t}$。对 $2^{12}<u<2^{17}$ 的奇数另按整数筛出最大素因子和 $\varphi(u)$，直接核对 14190 项、40 格。正式表 $d_*=228$，上述 $B=188$，在 $B$ 的最小 $Z$ 为 68。本节附加额为 $37/524288$。`limit` 行在每个 $a$ 给出最小的整数 $b_0$，使按选定检验可付清所有 $v\ge 2^{b_0}$。下表第一列用 $N_a$，中间列限定 $P^+(u)$ 所在组，最后一列只要求 $I(r)\le 2^{10}$。列出的是 $a$ **恰等于**该行的情形，行间不作插值。

|$a$|任意素底|3–7|11–13|17–31|37–61|67–97|$I(r)\le 2^{10}$|
|---:|---:|---:|---:|---:|---:|---:|---:|
|12|54|49|52|54|54|54|54|
|24|79|67|71|75|78|79|73|
|48|125|101|106|113|119|122|109|
|64|153|122|128|137|144|148|131|
|80|176|144|150|159|166|170|153|
|96|188|160|166|176|185|188|174|
|112|188|177|183|188|188|188|188|

这说明在第 255 窗也能支付 $2^{48}<u<2^{49},\ v\ge2^{125}$ 的全部标签。若该小轴只有 $3,5,7$ 三种素底，$v\ge2^{101}$ 已足够。还可在任何一列中，再对 $D>2^b$ 的所有标签多付 $\sum_q\Delta_{q,b}$。例如 $b=224,222,220$ 时，这些价分别小于 $.000021912,\ .000153644,\ .001075078$。不必同时选择这三笔。

### 10.6 只计符合真实共同指标形状的位置（P-GRH-98 续，PROVED）

还可以专门处理 [LOWDIRECT (3881)](LOWDIRECT.md) 中的 $P^+(M)=q$ 与 $P^+(M)>q$。前一类自动满足 $P^+(C)\le q$。后一类中，若 $P^+(M)\le241$，则 $P^+(C)\le241$。一般地，(4323) 的 $w$ 恰为 $C$ 的超过 241 的全部素数幂的乘积。这些条件都可以对固定真阶来计数，不必枚举 $M$。以下每个条件只用于这 42 轮。

给一个奇数集 $\mathcal C$，记
$$
    N_{\mathcal C}(B)\ge\#\{C\in\mathcal C:1\le C<2^B\},
                         \qquad 1\le B\le237.                         \tag{4363}
$$
集合可以依赖 $q$，$q$ 固定后不再依赖 $D$。对 $b\ge18$ 的阶尾 $D>2^b$，只需 $B=255-b$。对任意常数 $T\ge0$，可给这些端点中 $C\in\mathcal C$ 的各颗份额 $\min(1,T/\Lambda_p)$。其内积上界为
$$
                5 T N_{\mathcal C}(255-b) H_{q,3,0}(b).              \tag{4364}
$$
若 $b\ge30$，全额还有上界
$$
                5\cdot2.081\,N_{\mathcal C}(255-b) H_{q,2,0}(b).
                                                                    \tag{4365}
$$
这是因为每个固定的 $D$ 和 $C$ 至多给一颗素数，(4302) 在第一式中至多按 $5TI(r)/D$，在第二式中用 (4342) 前的 $\gamma_b D^{1/3}$。两式都不要求这些位置独立。

取 (4343) 的 $d_q$。在 $30\le b<d_q$ 中首个使 (4365) 不超过 $2^{-26}$ 的 $b$ 记为 $d_{\mathcal C}$，无解则记作 $d_q$。依次取
$$
        t=0,\ 2,\ 4,\ 8,\ 12,\ 16,\ 24,\ 32,\ 48,\ 64 .
$$
令 $b_t$ 为 $18\le b<d_{\mathcal C}$ 中首个使 (4364) 在 $T=2^t$ 时不超过 $2^{-26}$ 的 $b$，无解记作 $d_{\mathcal C}$。若 $b=\lfloor\lg D\rfloor$，则对 $C\in\mathcal C$ 取
$$
   y_{p,\mathcal C}=
   \begin{cases}
       1,& b\ge d_{\mathcal C},\\
       \displaystyle\min(1,\max_{t:\ b_t\le b}2^t/\Lambda_p),
                                        & b<d_{\mathcal C}
   \end{cases}                                                       \tag{4366}
$$
其中空集最大值为 0。不在该集合的颗取 0。已有 (4345)，所以 $b\ge d_q$ 的一支不再另付。令 $t^-$ 为所列序列的前一项，首项的 $2^{t^-}$ 约定为 0。新增一笔的上界为
$$
 \begin{split}
 L_{q,\mathcal C}={}&
  \mathbf1_{d_{\mathcal C}<d_q}\cdot 5\cdot2.081\,
                      N_{\mathcal C}(255-d_{\mathcal C})
                      H_{q,2,0}(d_{\mathcal C})\\
      &+\sum_{t:\ b_t<d_{\mathcal C}}
          5(2^t-2^{t^-})N_{\mathcal C}(255-b_t) H_{q,3,0}(b_t).
                                                                    \tag{4367}
 \end{split}
$$
确实，$b_t$ 随 $t$ 非减。在 $b<d_{\mathcal C}$ 时，收所有已过门槛的增量即可得到 (4366) 中分子的最大值。次数相同的门槛也适用。把两支的各个尾扩大到无上端只能增大各笔。于是可以在 `height` 列再取
$$
  \begin{split}
    y_p&=\max_{\mathcal C}y_{p,\mathcal C},\qquad
      \theta_p=\min(1,\eta_p+\xi_p+\zeta_p+y_p),\\
      L_{\rm idx}&=\sum_{q,\mathcal C} L_{q,\mathcal C}.             \tag{4368}
  \end{split}
$$
加付 $L_{\rm idx}$ 即可，仍在 (4348) 的各组取 1。下称 `index` 列。各组上界可重复覆盖同一素数，实际付款绝不超过一整份。对于同一颗的四种补充份额，也可先减掉已付部分再按上述方式相加。

### 10.7 各类的计数（P-GRH-84 续，FINITE COMPUTATION）

见[程序](code/lowexception_index.py)。所有计数上界都再与 $2^{B-1}$ 取小。下述 $\Psi_y(B)$ 是 $2^B$ 以下的 $y$-smooth 奇数个数的上界。置 $U=128$，每个素底用下步长 $\ell_p=\lfloor U\lg p\rfloor$。从全为 1 的前缀列 $T_i$ 开始，每次加奇素数 $p$，对 $i=\ell_p,\ldots,237U-1$ 递增作 $T_i\gets T_i+T_{i-\ell_p}$。后一项已可含 $p$，故每个含 $p$ 的正幂分解都恰计一次。取 $p=y$ 更新后的 $T_{BU-1}$。因为真乘积小于 $2^B$ 必有长度小于 $BU$，所求上界成立。另记 $r_a$ 为 $[2^a,2^{a+1})$ 中全部素因子超过 241 的奇数个数上界，含 1，$r_0=1$。到 $a=15$ 用 gcd 精确求，$a\ge16$ 在奇数个数和
$$
          2^{a-1}\prod_{\ell\in P_i}(1-1/\ell)+2^i,
                     \qquad 1\le i\le52                              \tag{4369}
$$
的各下整中取最小。这里 $P_i$ 是最小的 $i$ 个奇素数。按 (4341) 的相同容斥，只将每个素数所禁的类换成 0。令 $B_d(n)$ 是 $c^d<2^n$ 的奇正整数 $c$ 的个数，由整数二分精确得出。

|收据代号|$\mathcal C$ 的条件|参数|$N_{\mathcal C}(B)$ 的候选|
|---|---|---|---|
|`unit`|$C=1$|无|$1$|
|`S`|$P^+(C)\le y$|$y=3,7,13,31,61,97,149,199,241,503,997$|$\Psi_y(B)$|
|`Sq`|$P^+(C)\le q$|本轮的 $q$|$\Psi_q(B)$|
|`R`|$w<2^l$|$l=12,16,32,48,64$|$\sum_{0\le a<\min(l,B)}r_a\Psi_{241}(B-a)$|
|`P`|$C=c^d$，$d\ge m$|$m=2,3,4,6,8,12,16$|$1+\sum_{d=m}^{B-1}(B_d(B)-1)$|
|`K`|$C=u c^2$，$u<2^k$|$k=16,32,64$|$\sum_{0\le a<\min(k,B)} 2^{[a-1]_+}B_2(B-a)$|

条件涉及的 $u,c$ 均为正整数，1 满足各素底限制。`R` 行按 $w$ 所在二进窗取 $C/w<2^{B-a}$。`P` 行分离 $c=1$，其余 $c\ge3$ 自动有 $d<B$。`K` 行只按 $u$ 的二进窗计奇数个数，不需要 $u$ 无平方因子。`P` 和 `K` 两行可把不同表示全部计入。

### 10.8 在同一张表上利用 parity（P-GRH-93 续，PROVED）

令 $\Lambda_{p,1}$ 是 (4301) 的内层最小值，去掉外面的 $\max(1,\cdot)$。对每个固定 parity $\varepsilon=(\varepsilon_1,\varepsilon_2)$ 令
$$
  \Lambda_{p,\varepsilon}=
   \begin{cases}
      \Lambda_p,&3^{M\varepsilon_1}5^{M\varepsilon_2}=-1\bmod p,\\
      \Lambda_{p,1},&\text{其余情形}.
   \end{cases}                                                       \tag{4370}
$$
若知道实际目标非零，也可始终用 $\Lambda_{p,1}$。零目标可解必须有
$-3^{\varepsilon_1}5^{-\varepsilon_2}\in\langle9,25\rangle$，故其 $M$ 次幂为 1。由于 $M$ 奇，$3^M,5^M\in\{1,-1\}$，得第一行的条件。其余情形零目标命中率为零，非零目标照 (4302)，所以统一有 $D\mu_p\le\Lambda_{p,\varepsilon}$。

注意本篇 (4353)、(4357)、(4368) 直接付款的实际证明都给
$$
    5\sum_p \theta_p I(r)\Lambda_p/D\le L.
$$
若 (4348) 左侧有重叠，只按一次计算。全部估计中各颗单端的 $\Lambda_p$ 只用上界，不用随机性。因此可把实际已付份额换成
$$
       \theta_{p,\varepsilon}=
         \min(1,\theta_p\Lambda_p/\Lambda_{p,\varepsilon}),           \tag{4371}
$$
保持相同的 $L$ 和 (4305)。下节再加一项时也先按 $\Lambda_p$ 证明该式所需的单端上界，再使用 (4371)。例如 $w\le T_j$ 且
$C\Lambda_{p,\varepsilon}I(r)\le T_j I(z)$ 时已付全。这里 $\theta_p$ 只在 $\tau_p$ 及其增强各列中使用 (4371)，(4322) 仍按原来的纯平方价。

记 $x=C\Lambda_{p,\varepsilon}$。当适用 (4370) 第二行时，
$$
  \begin{split}
    x&\le\tfrac12+\sqrt{2+1/M}\,P/\sqrt M
                    \le\tfrac12+1.415P/\sqrt M,\\
    P\le\sqrt M/3&\ \Longrightarrow\ x\le1,\\
    T\ge4,\quad 2.1(P^2/M)^{1/3}\le T
                         &\ \Longrightarrow\ x\le T .               \tag{4372}
  \end{split}
$$
第一式用 $C/n=P/M$。最后一式仍用 (4328) 的两支证明，这次不要求 $C\le T$。尤其在 parity 00，或 $3^M=5^M=1\bmod p$ 时，(4372) 对全部预定目标都适用。

### 10.9 当 $M$ 的 241-smooth 部分很大时（P-GRH-98 续，PROVED）

即使 $w>T_j$，也有一笔不要求 $C$ 有特殊形状的额度。先注意对任意 $G\ge1$，
$$
             x\le G\quad\Longrightarrow\quad
                 w\le C\le G D^{1/3}\le G m^{1/3}.                  \tag{4373}
$$
若 $\Lambda_{p,\varepsilon}\ge1$ 则显然。否则只须看 (4301) 后两支。第二支用 $(C\sqrt p/n)^2\ge2 C^3 k^2/D$，第三支用 $2.08 C(k^2/D)^{1/3}$，均给 $C^3\le G^3D$。

令 $\mathcal W$ 同 (4351)。记
$$
    H(i)\ \ge\ \sum_{\substack{w\in\mathcal W\cup\{1\}\\w<2^i}}1/w
                            \qquad(0\le i\le255).
$$
对 $0\le k<16$，在 $[2^k,2^{k+1})$ 的每个允许位置向上到 $2^{-68}$。对 $k\ge16$ 该段的倒数和取下列数的最小值，再向上到 $2^{-68}$，
$$
     .347,\qquad .347\prod_{\ell\in P_i}(1-1/\ell)+2^{i-k}
                    \quad(1\le i\le52).                              \tag{4374}
$$
第一项同 (4351)。从 $2^k$ 到任一 $Y\le2^{k+1}$，按 (4369) 的容斥，计数至多
$(Y-2^k)\prod_{\ell\in P_i}(1-1/\ell)/2+2^i$。用
$1/w=2^{-k-1}+\int_w^{2^{k+1}}t^{-2}\,dt$ 加起来，常数误差变为 $2^{i-k}$，主项乘 $\ln2$，即得第二项。

本节以 $b=\lfloor\lg m\rfloor$ 标 **$m$** 的窗，$18\le b\le254$。对整数 $z'\ge0$ 置
$$
     i(b,z')=\min\{255-b,\ z'+\lceil(b+1)/3\rceil\},\qquad
     R_b(z')=2^{z'} H(i(b,z')) .
$$
取 $Z_b^m$ 是 $0\le z'\le255$ 中最大的使 $5W(b)R_b(z')\le2^{-20}$ 者，记 $R_b=R_b(Z_b^m)$。无解则取 $Z_b^m=-1,\ R_b=0$。另取 $R_{17}=0$。为 (4368) 再加
$$
 \begin{split}
    \psi_p&=\mathbf1_{Z_b^m\ge0,\ w<2^{i(b,Z_b^m)}}
          \min\left(1,\frac{2^{Z_b^m} I(z)}
                                   {C\Lambda_p I(r)}\right),\\
    L_{\rm rough}&=5\sum_{b=18}^{254}[R_b-R_{b-1}]_+ W(b).
                                                                    \tag{4375}
 \end{split}
$$
这里 $z=m/s^\nu$ 的含义仍是 (4323)，空格的 $\psi_p$ 直接取 0。称 $\theta_p=\min(1,\eta_p+\xi_p+\zeta_p+y_p+\psi_p)$、再按 (4371) 计算的列为 `full`。此列另付 $L_{\rm rough}$，(4348) 各组仍取 1。

**证明。** 按 (4302) 的单端价，固定 $m$ 先对全部 $w$ 加权，每个 $wm$ 只允许一颗 $p$。总价不超过 $5R_b I(z)/m$。每个 $R_b$ 至多为此前全部正增量的和，所以 (4339) 的无筛尾和逐个对应这些增量，得 (4375)。若 $Z_b^m\ge0$ 且 $x\le 2^{Z_b^m}$，(4373) 给出 $w<2^{Z_b^m+\lceil(b+1)/3\rceil}$，又有 $wm<2^{255}$。由 $I(r)\le I(z)$，使用 (4371) 后整颗已付。

还可按 $j$ 直接读覆盖范围。若 $0\le\mu<1$ 且 $x\le X^\mu$，(4373) 给
$$
    2^{j-1}<wm\le X^\mu m^{4/3},\qquad
       b\ge\left\lfloor 3((1-\mu)j-1)/4\right\rfloor .
                                                                    \tag{4376}
$$
从此下标到 254 若每个 $Z_b^m\ge\lceil\mu j\rceil$，就付清这一整窗的上述全部标签，不限 $w$。例如适用 (4372) 时，这是对 $P^2\le M X^{3\mu}/(2.1)^3$ 和 $X^\mu\ge4$ 的条件。此处没有把非零目标的较小均值用于可解的零目标。

## 11. 见证在这 42 轮所占的平方质量

### 11.1 仅需一维最大值（P-GRH-47 续，PROVED）

为每个 parity $\varepsilon$ 选任意有限非空组数对 $(L_i,g_i)$。每列给这 42 轮的桥段中一部分以 (4305) 的价格 $L_i$ 单独支付，剩余在这 42 轮的范数不超过 $g_i$。可取以下任意多列。

* (4353) 或其 `height`、`index`、`full` 增强列，$L_i$ 同前，
  $g_i=\sqrt{\mathcal G(1-\theta_{p,\varepsilon})}$，其中 (4371) 按本列计算。幂指数和系数可因列而异。
* (4322) 给 $(0,B_{\rm low}+\mathcal D')$。这一列在 (4304) 内只取这 42 轮时，正是 §5 去掉 $G_{\rm rest}$ 后的范数上界。
* 如要比较，也可放入 $(0,\sqrt{\mathcal G(1)})$。

设 $h_*=\sqrt{G_{\rm rest}}$，置
$$
  B_\varepsilon=\max_{0\le x\le1}\left\{
        h_*\sqrt{1-x^2}+
             \min\left(\frac{x^2}5,\ \min_i(L_i+g_i x)\right)
                                     \right\}.                       \tag{4377}
$$
在首次越线的反证中，(4306) 可用这个较小的数取代。尤其
$$
             B_\varepsilon
                    \le\min_i\left(L_i+\sqrt{G_{\rm rest}+g_i^2}\right).
                                                                    \tag{4378}
$$

**证明。** 取 REPORT §4.1 首次越线的 $\alpha$ 和 $F=\alpha/\|\alpha\|$。因为取的是完整轮，$\|\alpha\|$ 可能严格大于 $1/5$。只把最终内积中每个非负贡献同时乘
$$
     \lambda=(5\|\alpha\|)^{-1}\le1,\qquad
             \lambda\alpha=F/5,\qquad \langle F,\lambda\alpha\rangle=1/5 .
                                                                    \tag{4379}
$$
前面所有预算上界对缩小后的贡献继续成立。这里没有在过程里更改任何概率、目标、历史、截点或 $F$。取 $x=\|F|_{\mathcal Q}\|$，即在所有 $q\in\mathcal Q$ 的轮上保留 $F$，其余置零后的范数。在这些轮上，余桥的整项是 $\lambda\alpha$ 的一部分，故它与 $F$ 的内积不超过 $x^2/5$。另一方面每列以 (4305) 和本组轮上的 Cauchy 给 $L_i+g_i x$。其它轮的余桥以 Cauchy 给 $h_*\sqrt{1-x^2}$。这些都是同一 $x$ 上的上界，先取小再求最大便得 (4377)。对 $(x,\sqrt{1-x^2})$ 再用 Cauchy 得 (4378)。此论证仅适用于与 (4379) 同时使用的上界，未声称 (4377) 单独上界未乘 $\lambda$ 的余桥内积。

(4377) 不需要连续搜索。试 $0,1$，所有不同斜率直线的交点，直线与抛物线的非负交点，以及下列各段的内部驻点，只取在 $[0,1]$ 内的值。
$$
      \frac{L_j-L_i}{g_i-g_j},\qquad
      \frac{5g_i+\sqrt{25g_i^2+20L_i}}2,\qquad
      \frac{g_i}{\sqrt{g_i^2+h_*^2}},\qquad
                \sqrt{1-25h_*^2/4}.                                \tag{4380}
$$
分母为零或根号为负时省略。因为相邻交点间达到最小值的直线或抛物线固定，分别求导即得。恒等的两条线只留一条即可。求值时仍在各列间取小。[区间程序](code/lowexception_witness.py) 以 $10^{-28}$ 为单位夹住每次开根，在候选点区间的左端用递减项，右端用递增项，给出最大值上界。例如仅为核对公式，取 $h_*=.06,\ (L_1,g_1)=(.03,0)$，则 (4377) 是 $.03+.06\sqrt{.85}<.085318$，而 (4378) 右侧为 $.09$。此例没有估计真素数。

### 11.2 原定理的条件接口（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

令 $\mathcal R_{4100}$ 是 [REPORT (4100)](REPORT.md) 左侧除 $\sqrt{G_0}$ 以外的整项，包括系数 5、$L_j(C)$、$J_p$ 和正部。若有
$$
         \boxed{\qquad
             \max_{\varepsilon\in\{0,1\}^2} B_\varepsilon
              +\mathcal R_{4100}\le .101611277229 ,
                                  \qquad}                            \tag{4381}
$$
则得到 [D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md)、(N) 及按 REPORT §4.2 的 P1 所得 LP，再加该节 A2、V 得 $\operatorname{density}(E)=0$。

**证明。** 在 REPORT §4.1 的同一份内积估计中，应用 (4379)，仅把 $E_0$ 以外余桥的上界改成 (4377)。其余各项仍用原来的未缩小上界，因每项都是非负贡献的上界。四个 parity 仍用同一个 $.101611277229$，保留 $E_0$、远段各次额外支出及严格差至少 $181770\cdot10^{-18}$。于是 $\langle F,\lambda\alpha\rangle<1/5$，与 (4379) 矛盾。D-CRIT 旧标签和后续推论用同一证明。这里只替换首次越线证明的一部分，(4381) 不必蕴涵原算术和 (4100)。本篇至 §11.1 不新增任何零点估计。仅本条件推论引用 REPORT §4.1 逐处已列的零点假设，域表、附加平方根及删去 $E_0$ 的列同 [USEFIELDS](USEFIELDS.md)、[FULLMASS](FULLMASS.md)、[BRIDGETOP](BRIDGETOP.md)、[COMMONHEIGHT](COMMONHEIGHT.md)、[COMMONPAIR](COMMONPAIR.md)。特别保留原两族 $(Cr,C,C)$、$(C,C,C)$、$(q^a d,u,u)$（$d\mid r,\ u\mid d$）的用途，也保留第一族 $(1,1,1)$ 的 RH。无新增域。

(4381) 为 **UNRESOLVED**。其余 top、这 42 轮尚未付完的端点和远段均需联合上界。选若干列同时用时，要对同一个实际 $x$ 取这些列的较小值，不把任何两列的已付部分相加。

### 11.3 可选的整窗附加额（P-GRH-98 续，PROVED）

以下一步可以放在 (4371) 之后，在所选的列直接加价并降低 $g_i$。适用于固定 parity 的所有目标。若 $x_p=C\Lambda_{p,\varepsilon}$，则有
$$
          G=1\ \text{或}\ G\ge4,\quad x_p\le G
                 \quad\Longrightarrow\quad w\le Gm^{1/3}/2 .        \tag{4382}
$$
在 (4373) 的 $\Lambda_{p,\varepsilon}\ge1$ 情形用 $m\ge D>8$。第二支有 $2 C^3 k^2/D\le(G-1/2)^2$。若 $G=1$，右端为 $1/4$，若 $G\ge4$，则至多 $G^3/4$。第三支有 $2.08^3 C^3 k^2/D\le G^3$，同样足够。

取任意非减列 $G_j$，$41\le j\le255$，每项为 0、1 或至少 4。可在所有 $x_p\le G_j$ 的颗上直接置 $\theta_{p,\varepsilon}=1$。为此设
$b=\lfloor\lg m\rfloor,\ k=\lfloor\lg w\rfloor$，本小节的 $k$ 只作窗号用。则
$$
         18\le b\le254,\qquad 0\le k\le254-b,\qquad
         j\le j^*=\min(255,b+k+1+\mathbf1_{k>0}).
$$
实际 $k=0$ 时 $w=1$，其余只用 $wm<2^{b+k+2}$。用 (4374) 的同一分段上界 $h_k=H(k+1)-H(k)$。置
$$
  \begin{split}
    R_b^*&=\sum_{\substack{0\le k\le254-b,\ j^*\ge41\\
               2^{3(k+1)}<G_{j^*}^{\,3}2^{b+1}}}G_{j^*}h_k,\qquad
      S_b^*=\max_{18\le u\le b}R_u^*,\qquad S_{17}^*=0,\\
    L_{\rm win}(G)&=5\sum_{b=18}^{254}(S_b^*-S_{b-1}^*)W(b).
                                                                    \tag{4383}
  \end{split}
$$
这就是所需附加额。事实上每个 $m,w$ 至多一颗 $p$，其内积至多 $5G_j I(z)/(wm)$，由 (4382) 必通过 (4383) 的严格比较。先固定 $m$ 合计，再把 $S_b^*$ 写成相邻差之和即得。由 $W(b)$ 非增，(4383) 对 $G$ 逐项非减。这里由 $\theta_{p,\varepsilon}$ 在原来的分拆中占用新额度，(4383) 的估计可以把此前已付过的标签也包含在内。

[整数及有理数计算](code/lowexception_window.py) 取 $\mu=0,1/10,1/8,1/6,1/5,1/4$，对每个 $\mu$ 在 $j\ge J_\mu$ 令 $G_j=2^{-48}\lceil2^{48+j\mu}\rceil$，此前令 $G_j=0$。所有非零幂列从 $j=41$ 起都大于 4，$\mu=0$ 的非空项恰为 1。取最小的 $41\le J_\mu\le256$ 使 (4383) 至多 $2^{-r}$，再按 $j$ 取这六列的最大值重算 (4383)。上整只会增加价格、扩大覆盖。$J_\mu=256$ 表示该列不启用。这一补充直接给每颗满足 $x_p\le X^\mu$ 且 $j\ge J_\mu$ 的标签付全，无须再检查 $m$ 的大小。

## 12. 数值与核验（P-GRH-84 续，FINITE COMPUTATION）

### 12.1 只用阶与共同指标的几笔

[阶尾表](code/receipts/lowexception_tail.txt) 直接取 $D<8192$，对 (4339) 以更小的幂权重逐项累加，五组参数共核 87215 个单项加入。所有截断和都小于相应无限上界。`tier` 每行在 $q,d_q$ 和 (4342) 的筛素数个数后是 $Z_{q,b}$，$18\le b<d_q$。在 $r_0=22$ 时，
$$
         L_{\rm tier}\le .000458462459350802915341202908 .
$$

[指标表](code/receipts/lowexception_index.txt) 直接分解 $2^{16}$ 以下的 32768 个正奇数，对 27 个固定集合各核 16 个前缀，共 432 格。其 `Sq` 行复用同一平滑递推，按真实 $q$ 取截点。合用全部 28 类时，
$$
         L_{\rm idx}\le .000120153828964490349223011658 .
$$
下表给 (4366) 足以付全的 $\lfloor\lg D\rfloor$ 下端，按指定 $q$ 范围取最大。各列标题是 $\Lambda_p$ 的上界，“任意”列不需此上界。若降到每个 $q$，直接用收据的 `cut` 行。各个 $q$ 不要求相同的 $C$。

|$C$ 的条件|$q$|1|16|256|$2^{16}$|$2^{32}$|任意|
|---|---:|---:|---:|---:|---:|---:|---:|
|$C=1$|全部|78|85|93|107|133|176|
|$P^+(C)\le7$|全部|106|113|119|131|155|206|
|$P^+(C)\le31$|全部|132|138|143|153|173|221|
|$P^+(C)\le q$|37–97|130|134|138|146|162|193|
|$P^+(C)\le q$|101–149|145|149|153|161|176|211|
|$P^+(C)\le q$|151–199|156|160|164|171|186|223|
|$P^+(C)\le q$|211–241|161|165|169|176|191|228|
|$P^+(C)\le241$|全部|161|165|169|176|191|228|
|$w<2^{16}$|全部|168|172|176|183|197|228|
|$C$ 为某个至少二次的整幂|全部|157|161|164|171|185|220|
|$C$ 为某个至少四次的整幂|全部|130|135|139|148|166|207|
|$C=u c^2,\ u<2^{32}$|全部|171|175|178|185|198|228|

例如在 $P^+(M)=q$ 这一整支，$q\le97$ 时 $D>2^{193}$ 或 $D>2^{130},\ \Gamma_p=1$ 均已付全。对照 (3894) 时，这里没有再要求真阶在 $\mathcal J_q$ 之外。这张表也没有要求 $C$ 必须小于表列出的某个常数。

[粗因子表](code/receipts/lowexception_rough.txt) 逐个 $w$ 核过 $16\le k\le19$ 的四个 (4374) 上界，并按相同精度上整每个被加数。得
$$
        L_{\rm rough}\le .000046677026068623340894998591.
$$
当 $m$ 超过以下二的幂后，$x_p=C\Lambda_{p,\varepsilon}$ 不超过表列上界的所有标签都已付清。

|$\lg x_p$ 上界|0|2|4|8|12|16|20|24|32|48|64|80|96|112|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|$\lfloor\lg m\rfloor$ 下端|74|78|82|90|97|104|111|118|131|156|179|201|222|242|

按 (4376) 只给 $j$ 的下端，在 $\mu=0,1/10,23/200,1/8,1/6$ 时，依次为 $100,156,169,178,226$。尤其在 $j\ge100$，只要是不能命中零目标的 parity 且 $P^2\le M/9$，就不再看 $C$ 或 $w$。另见下表的整窗价格。

[一维最大值复核](code/receipts/lowexception_witness.txt) 在 49 组参数中给 333 个候选点夹住最大值，另用 $x=2t/(1+t^2),\ t=i/256,\ 0\le i\le256$ 的有理数逐一比较 12593 次，均不超过所给上端。它只核 (4380) 的计算。

### 12.2 任选的一行整窗价格

[整窗表](code/receipts/lowexception_window.txt) 的 `windows` 行中，$r$ 后为六个下端，其后两数为六列各算一次的总价与合并后的价格，都乘 $10^{30}$ 上整。下面末列将**合并价**再上整。只付所选行的价一次。$\mu=1/4$ 在所有行都给 256，故未列出。

|$r$|$\mu=0$|$1/10$|$1/8$|$1/6$|$1/5$|附加额上界|
|---:|---:|---:|---:|---:|---:|---:|
|10|64|106|122|161|208|.004364243|
|12|70|113|130|171|219|.001141215|
|14|76|120|138|180|229|.000287705|
|16|82|128|146|189|239|.000067397|
|18|87|134|153|198|248|.000017976|
|20|93|141|161|206|254|.000004186|

例如取 $r=14$，在 (4370) 第二行的全部标签上，$j\ge76,\ P^2\le M/9$ 或 $j\ge138,\ (2.1)^3 P^2\le M X^{3/8}$ 都可付清，$C$ 不限。这只在这 42 轮内用。若某颗同时落入前面的表，按 (4371) 的份额直接补至 1。

### 12.3 在同一张上整长度表中再筛 19 个素数（P-GRH-98 续，PROVED）

最终价还用以下两次有限加强。第一处降低 (4336) 的尾质量。原 (4336) 的上界包含步长上整产生的额外位置。利用这些位置的合数贡献时，**全程保留 (4338) 的上整长度条件**。如果只在真实的 $wm>2^{j-1}$ 上估计删去量，会损失靠近下端的一些筛选。

仍用 §8 的 $U=32,\ R=15015$。给定 $w,j$，取 $m=s^\nu z$ 的奇数范围和最大素底范围同 (4336)，只要求 $\lambda(m)+\ell_w\ge U(j-1)+1$，暂不施加任何剩余类限制。置
$$
   C_d=\sum_{\substack{m\text{ 在上述范围}\\d\mid2wm+1}}\frac{I(z)}m,
      \qquad X_d=\mathbf1_{d\mid 2wm+1}.
$$
$C_d$ 在本节只指质量。对 $B=\{5,7,11,13\}$ 和 $T_\tau=\{17\le t\le\tau:t\text{ 为素数}\}$ 有
$$
 \begin{split}
 &\mathbf1_{(2wm+1,R)=1,\ \exists\,t\in T_\tau:\ t\mid2wm+1}\\
 &\quad\ge
       (1-X_3)\left(1-\sum_{\ell\in B}X_\ell\right)
                    \sum_{t\in T_\tau}X_t
          -\sum_{\substack{s<t\\s,t\in T_\tau}}X_sX_t .              \tag{4384}
 \end{split}
$$
若有 $R$ 的素因子筛掉该位置，右边非正。否则由 $n-\binom n2\le\mathbf1_{n>0}$ 即得，其中 $n=\sum_t X_t$。因此 (4384) 左侧的加权和至少为
$$
   D_{w,j}(\tau)=\sum_{t\in T_\tau}
       \left(C_t-C_{3t}-\sum_{\ell\in B}(C_{\ell t}-C_{3\ell t})
                         -\sum_{\substack{v\in T_\tau\\v<t}}C_{vt}\right).
                                                                    \tag{4385}
$$
设 $D^-_{w,j}(\tau)$ 为 (4385) 的下界。定义
$$
 \widehat H_w(j)=\min_{47\le i\le j}
           \left\{H_w(i)-\max\left(0,\max_{\tau=23,61,97}D^-_{w,i}(\tau)\right)
           \right\}.                                                \tag{4386}
$$
§8 的 $H_w(i)$ 上界**完整的**上整长度表中通过 $R$ 的质量。由 (4384)–(4385)，每次减去的量都只来自这张完整表，且与真素数互斥，因为真素数大于 97。即使其中有 $wm\le2^{i-1}$ 的位置，也不会影响证明。只在真素数上用 (4336) 时，尾质量对 $j$ 非增，所以外层逐个取小仍为上界。于是 (4350) 和 (4349) 的 $L_{\rm plain}$ 可用 $\widehat H$ 代 $H$。对 $L_{\rm owner}$，已分配的合数也满足 (3880) 的前一个条件，只能使用 $T_{23}$ 这次筛选。相应地在该行使用
$$
     5\left(H_1(47)-
         \max\left\{\sum_{s\in\mathcal Q}
              \frac{c_{s,46-\lfloor\lg s\rfloor}}s,\
                                     D^-_{1,47}(23)\right\}\right).
                                                                    \tag{4387}
$$
此处取两次独立下界中的较大者。不能再从已经按 $T_{97}$ 筛完的列中扣去 (4331)。

**FINITE COMPUTATION（P-GRH-84 续）。** [程序](code/lowexception_rebate.cpp) 计算 $C_d$ 时，以模 $d$ 的 $T_0(a)=\mathbf1_{d\mid2a+1}$ 开始，用 (4337)–(4338)，跳过所有 $p\mid d$，因为 $d\mid2wm+1$ 不允许 $p\mid m$。正号项以 $2^{-56}$ 为单位向下，$V_0$ 从全零开始，迭代 64 次。其余各层及更新 $T_i$ 也下整。负号项照 §8 向上。幂级数系数均非负，最后才合并正负项，得所需的下界。下整列每步对整个 $T$ 数组检查最大项 $\le2^{62}$，上整列照 §8 只需查首层。因此 $V$ 全部不超过 $2^{61}$。模数最大 $89\cdot97=8633$。各批的有符号合计用 128 位，绝对值至多 $361\cdot42\cdot2^{61}$，输出逐项核低于 $2^{62}$。按 $t$ 分成三批，交叉的 $vt$ 总归在较大的 $t$ 所在批，累加后才按 (4386) 取较大者。

[复核](code/lowexception_rebate.py) 在 $U=8,\ R=105,\ s\le43$ 时用 $B=\{5,7\},\ T=\{11,13,17\}$。模数条件用独立的单位群循环求和，正负号反向取界，精度 $2^{-100}$。21 项合并后的 44 格全部夹住，上下端差最多 $927736183982760\cdot2^{-100}$。另按 $X_3$、分组命中数重验 (4384) 的 200 种情形。[合计](code/receipts/lowexception_rebate.txt) 的三批分别含 33、153、175 个带符号模数。每批累加后在 $1848\cdot49=90552$ 格都使此前上界下降。对 $w=1$，
$$
  \begin{array}{c|rrr}
   & j=47 & j=53 & j=57\\ \hline
   2^{56}\widehat H_1(j)&22789779534132&3727531866699&1055020057701 .
  \end{array}
$$
(4387) 使用 $2^{56}D^-_{1,47}(23)=3246406064318$。此处以 17、19、23 合计的较小筛定合数下界。原分配中的合数位置不要求通过 29 至 97 的筛。

### 12.4 半周期中超过 241 的部分取 251 至 503（P-GRH-84 续，FINITE COMPUTATION）

第二处加强覆盖早期的 $1<w\le503$。令
$$
    \mathcal X^+=\{p: 2^{46}<M\le2^{52},\ 1<w\le503\},\qquad
    L^+=5\cdot2^{-80}\sum_{p\in\mathcal X^+}\lceil 2^{80} v_p\rceil.
                                                                    \tag{4388}
$$
$w$ 同 (4323)，在这里必为素数。因 $D\mid m$，每个实际标签通过 (4309)，以 $N=m,\ l=w$ 代入。这次 $P^+(N)\le241<l$，按 §2.2 原样枚举，通过两阶后只留 $37\le q\le241$，每颗恰一次。模数现在 $<2^{53}$，Montgomery 的 128 位界仍适用。以小底数初始化时实际相乘的两个数至多 $2^{53}$ 与 128，未发生 64 位溢出。[独立计数](code/receipts/lowexception_earlycounts.txt) 用 (4310) 的两个端点改为 52 和 46，得 27105189382 个筛前候选，与四批逐一核对。

$L^+$ 加入 (4348)，$\mathcal X^+$ 上直接取 $\theta_p=1$。在 (4350) 的 $L_3$ 中，对 $w\le503$ 从 $j=53$ 才开始求和。首项中的 $T_{52}\mathbf1_{w\le T_{52}}$ 置零，仍收 $T_{53}\mathbf1_{w\le T_{53}}$ 全额。其余各步和 $w>503$ 的起点及增量不变。这样每个未付真端点所需的 (4326) 金额仍由此前所有增量望远相消得到。跨轮仅用真 top 划分，不把 $P^+(M)$ 误当成真 top。

[核验及价格](code/receipts/lowexception_earlyprice.txt) 的 `batch` 行在区间后列出递归到达和有候选的 $N$ 个数，继而为下表的各数、最终标签数和该批的 $2^{80}$ 格数。每个通过素性检查者都留下，原因是 $q\le241<l$，这批实际也没有出现 $q<37$ 的小 top。$q$ 的下限始终由程序另行检查。

|$w$ 范围|候选|试除后|两模幂通过|真素数并保留|
|---|---:|---:|---:|---:|
|[251–293](code/receipts/lowexception_early_00251.txt)|6572077126|2343096544|7721|7666|
|[294–359](code/receipts/lowexception_early_00294.txt)|6612443461|2353413833|5179|5126|
|[360–431](code/receipts/lowexception_early_00360.txt)|6659042303|2366323146|3685|3635|
|[432–503](code/receipts/lowexception_early_00432.txt)|7261626492|2576819886|2832|2780|
|合计|27105189382|9639653409|19417|19207|

[逐颗复核](code/lowexception_early.py) 与 §2.2 一样，另查完每颗输出的素性、两阶、真 top 和 $s$。其中 9 颗有 $\Gamma>1$，最大 $40/16$。因此
$$
       L^+=5\cdot\frac{334667044890723553}{2^{80}}
                    \le .000001384150455970101597 .
$$

### 12.5 让复用合数的价格也从 $2^{56}$ 开始（P-GRH-98 续，PROVED）

原 (4387) 允许从 $m'>Y$ 开始使用所有 (3880) 的合数。这里另给一种更便宜的覆盖。固定 $46\le t_0\le e=f$，在 (3877)–(3878)、(3880) 的合数位置上只留 $m'>2^{t_0}$，由此给出 $\rho_p^\sharp(t_0)$。在 (4329) 及其后各式中按这张分配定价。令 $D^-_{1,i}(23)$ 取 §12.3 的第一批下界，$L_{\rm owner}$ 此处指 (4387)。则所有 `owner` 及其后续列中这一笔可改为
$$
 \begin{split}
   L_{\rm owner}(t_0)=\min\bigg\{L_{\rm owner},\quad
       5\min_{47\le i\le t_0+1}
             \big(H_1(i)-[D^-_{1,i}(23)]_+\big)\bigg\}.
 \end{split}                                                        \tag{4389}
$$
理由是 $w=1$ 的未付真端点全部有 $M>2^e$，而辅助合数位置也全都超过 $2^{t_0}$。因此两类合起来只占用 $2^{t_0}$ 以上且通过 $R^+=111546435$ 的位置，各至多一次。上式每个候选都是这些位置的上界。后续付的 $T_j-1$ 份只在真实素数上，用 (4386)，不因缩小辅助集合而改变。

若保持原 (3880) 用的 $\mathscr R$ 及需求顺序，只按 $m'$ 截短，则每个 $q r_p>2^{t_0}$ 的标签仍有 $\rho_p^\sharp(t_0)=\rho_p^\sharp$。每个能分给该 $r_p$ 的位置至少为 $q r_p$，保留下来的位置的最大可分配 $r$ 不变，(3878) 对它读到的整行都不变。比如 $a=1$ 且 $D>2^{56}$ 时，$t_0=56$ 也保留原归属。对 $q r_p\le2^{t_0}$ 的行不能照搬原份额。另一极端是完全不用合数，$\eta=\tau$，第二笔改为 $5\widehat H_1(f+1)$。这个选择同样可加上 (4347)、(4357)、(4368)、(4375) 及其它附加项。不同选择分别成为 (4377) 的不同列。

### 12.6 价格汇总（P-GRH-84 续，FINITE COMPUTATION）

[合计程序](code/lowexception_price.py) 用整数、Fraction 和已核验的各张输入表。[收据](code/receipts/lowexception_price.txt) 除幂参数、窗号、组号外以 $10^{-24}$ 为单位，支出向上、可减量向下。相邻差使用未向十进制上整的有理数。`initial` 行的前两列是 $e=f=56$。`carry` 行先列 $t_0$，其后为 (4389) 的支出和相对 `carry 46` 可减的数。`nocarry` 行是不用合数时对应的两个数。

[近表合计](code/receipts/lowexception_near_run.txt) 取 $w=1,\ 2^{46}<M<2^{56}$。下表按 $s=P^+(M)$ 分组。后两列是通过必要检验且两阶 lcm 的 top 至少 37 的记录，以及其中 $q<s$ 的记录。还可能有少量合数。和 §2、§12.4 的真素数个数不得混用。

|$s$|候选|试除后|通过 (4332)|保留|$q<s$|
|---|---:|---:|---:|---:|---:|
|37–97|910922113|407997825|90968556|90967657|11540|
|101–149|4882011314|1980193769|445635003|445634875|24769|
|151–199|16061420008|6118836814|1376591639|1376591581|38768|
|211–241|19181240798|7048703716|1583194711|1583194687|27948|
|37–241|41035594233|15555732124|3496389909|3496388800|103025|

其中 $D<M$ 的记录 419417320 个，$\Gamma>1$ 的记录 120922 个。将 $B$、$V$ 两列各自乘 $S=2^{76}$ 后，合计分别是 7147889754803402542、4770516685620640693。对 $s=37,\ j=56$ 由 [Python](code/lowexception_large.py) 另用逐个素底非降乘法枚举 619576 个候选，逐个素数幂算两阶，对照该格的 68326 个保留记录与两列整数合计。其中有 5 颗走 $D\ge2^{52}$ 且 $\Gamma>1$ 的约分分支，见[核验收据](code/receipts/lowexception_large.txt)。

在 $10^{-24}$ 单位下，$L_0$ 的 $\mathcal L_q,\mathcal X,\mathcal A,\mathcal N_{56}$ 四项按此顺序分别至多 2412894833886403134216、13657367930530553360、134705、473007666067183144457，$L^+$ 另付 1384150455970101597。(4389) 在 $t_0=46$ 时至多 1840733026566912511335，$t_0=56$ 时至多 85728832959833245476，完全不用合数时则至多 73206722468813212324。这两种变动相对于 $t_0=46$ 可减的格数分别至少 1755004193607079265859、1767526304098099299011。下面把相应的上界减去这些下界，再向上到 $10^{-12}$。

幂参数取 $T_j=\alpha\,2^{-48}\lceil 2^{48+j\mu}\rceil$。下表从左至右给 `full` 用 $t_0=46,56$ 和完全不用合数的三种合价，最后为 `owner` 用 $t_0=56$、未加额外各项的合价。均未加 (4383) 及 §§13–14。若只用真实的 $F$，不需要 §13 的费用。

|$\mu$|$\alpha$|`full` 46|`full` 56|`full` 不用合数|`owner` 56|
|---:|---:|---:|---:|---:|---:|
|$1/10$|$1$|.010033233791|.008278229597|.008265707487|.007582364383|
|$1/9$|$1$|.012911826773|.011156822579|.011144300469|.010460957366|
|$23/200$|$1$|.014405375644|.012650371450|.012637849340|.011954506236|
|$1/8$|$1/8$|.007026555002|.005271550808|.005259028698|.004575685594|
|$1/8$|$1/4$|.008696747472|.006941743278|.006929221168|.006245878064|
|$1/8$|$1/2$|.012161551277|.010406547083|.010394024973|.009710681870|
|$1/8$|$3/4$|.016086171678|.014331167484|.014318645374|.013635302270|
|$1/8$|$1$|.020913483125|.019158478932|.019145956821|.018462613718|
|$1/8$|$5/4$|.027277026124|.025522021931|.025509499820|.024826156717|
|$1/8$|$3/2$|.035695063586|.033940059392|.033927537282|.033244194178|
|$1/8$|$2$|.061316841676|.059561837483|.059549315372|.058865972269|
|$1/7$|$1$|.071699661756|.069944657562|.069932135452|.069248792348|

例如 $\mu=1/8,\ \alpha=1$ 时，$L_1=0$，$L_2,L_3,L_4,L_5$ 上整到 $10^{-24}$ 的格数分别为 13219761243058732015432、2249325450767328466834、136796409358134024、6717375954425069975。`full` 56 的合价至多 $.019158478931287743105533$。全桥段 $37\le q\le241$ 的 $A\le X^{1/8}$ 标签因此**全额支付**。对该列再取 §14 的 $h=20$，真实见证至多 $.019478389932$，再按 (4394) 适配一般 (4405) 可行点，合计至多 $.019482240326$。继续加 (4383) 的 $r=14$，合计至多 $.019769945326$。这些额外支付有相应的额外覆盖，三种数字都只上界已付标签或份额。

若只要求 P212 取 $k=100$ 的长轴门槛，则 $\mu=23/200,\alpha=1$ 即可。`full` 56 的合价至多 $.012650371449509559460886$。同样加 §14 的 $h=20$ 和 §13 的通用价差后至多 $.012974132844$。

若仅付 `plain` 列，仍保留 (4326)、(4371) 及所有精算整组，不加 (4347) 以后的各笔，(4390) 上的替换不需加价。下述两档给出了全额覆盖，不要求剩余标签满足假设。
$$
\begin{array}{c|l|l}
   \mu&\text{至少全额覆盖的标签条件}&L_{\rm plain}\text{ 连同其余基础款}\\ \hline
  23/200&C\Gamma_p\le\max(94,X^{23/200})& .011941984125220560322275\\
   1/8&C\Gamma_p\le\max(139,X^{1/8})& .018450091606998743966921 .
\end{array}
$$
这两数直接取 `price` 行的 `plain_sum` 列。确实 $j\ge57$ 时分别有 $94^{200}<2^{1311}$、$139^8<2^{57}$，由 (4327) 足够。$j\le56$ 时 $C\le139$ 蕴涵 $w=1$，已经整组付清。两行的 $C\Gamma_p$ 都可以换成 $A$ 作充分条件，也可在真实见证与一般可行点上分别改成 $C\Lambda_p$ 与 $C\Lambda^G_p$。不得只靠 $\Lambda_{p,\varepsilon}$ 在未核 $w$ 的低窗上这样替换。

还有两种取法。`fixed` 在 $j\le46$ 用 $T_j=\min(x,241)$，以后用 $x$。`mixed` 将该列和 $\mu=1/8,\ \alpha=1$ 的幂列逐个 $j$ 取大。尽管 $x>241$ 时低端截小了 $T_j$，$\mathcal L_q,\mathcal X$ 已付清所有 $j\le46,\ C\le503$ 者。因此对 $x\le307$，两列都在全部桥段付清本组 $C\Lambda_p\le x$，后者还付清 $C\Lambda_p\le X^{1/8}$。下表全部采用 `full`，尚未加 (4383) 和 §§13–14。

|$x$|固定 46|固定 56|固定不用合数|取大 56|
|---:|---:|---:|---:|---:|
|1|.005437542259|.003682538066|.003670015955|—|
|3|.005583955704|.003828951511|.003816429400|—|
|5|.005730369149|.003975364955|.003962842845|—|
|7|.005876782594|.004121778400|.004109256290|—|
|15|.006462436374|.004707432180|.004694910070|—|
|31|.007633743933|.005878739740|.005866217629|—|
|63|.009976359052|.008221354859|.008208832748|—|
|127|.014661589290|.012906585097|.012894062986|.019158478932|
|191|.019346819528|.017591815335|.017579293224|.021109675059|
|241|.023007155652|.021252151458|.021239629348|.024142682326|
|251|.026562552215|.024807548021|.024795025911|.027524284892|
|257|.029917983881|.028162979687|.028150457577|.030761752378|
|263|.033365537715|.031610533522|.031598011411|.034099909954|
|271|.040039174594|.038284170401|.038271648290|.040573556092|
|281|.047239706349|.045484702156|.045472180045|.047578319941|
|293|.055090644418|.053335640224|.053323118113|.055252983888|
|307|.060526629658|.058771625464|.058759103354|.060573680904|

最后，`limits` 行给 (4344) 本身就足以付清的范围。前五列的标题为 $\mu$，单元为在 $C\Lambda_p\le X^\mu$ 时的 $j$ 下端。因 $C\le X^\mu$，有 $D>2^{(1-\mu)j-1}$，所以只需检查 $Z_{q,\lfloor(1-\mu)j\rfloor-1}\ge\lceil\mu j\rceil$。后五列的标题为 $\nu$，单元为在 $\Lambda_p\le D^\nu$ 时的 $b=\lfloor\lg D\rfloor$ 下端。这时 $C\Lambda_p<2^{255-(1-\nu)b}$，检查 $Z_{q,b}\ge\lceil255-(1-\nu)b\rceil$ 即可。$b\ge d_q$ 的格不再检查。

|$q$|$1/8$|$1/6$|$1/5$|$1/4$|$13/50$|$0$|$1/8$|$1/6$|$1/4$|$1/3$|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|37–97|93|111|128|167|178|174|187|192|202|209|
|101–149|106|125|148|195|209|180|194|200|210|217|
|151–199|115|140|164|222|236|185|200|205|216|225|
|211–241|122|147|173|234|252|188|203|208|220|228|

## 13. 与 [BRIDGEGRAM (4405)](BRIDGEGRAM.md) 的接合

### 13.1 两种使用方式（P-GRH-47 续，PROVED）

在 (4405) 只取任意可行点，记同一颗的两格合计为 $\widehat b_p,\widehat B_{pp'}$。即使 (4300) 内有某些颗不在优化表中，也可在下式全部补零。记
$$
 \begin{split}
 \Lambda^G_{p,1}&=\min\{\Gamma_p,1/(2C)+\sqrt p/n\},\qquad
 \Lambda^G_p=\max(1,\Lambda^G_{p,1}),\\
 \Lambda^G_{p,\varepsilon}&=
    \begin{cases}\Lambda^G_p,&3^{M\varepsilon_1}5^{M\varepsilon_2}=-1\bmod p,\\
                  \Lambda^G_{p,1},&\text{其余情形}.\end{cases}\\
  \widehat b_p&\le5I(r)\Lambda^G_{p,\varepsilon}/D .
                                                                    \tag{4390}
 \end{split}
$$
事实上 (4401) 给 $E^+\le hg/p+\sqrt p$。以 $a_1,a_2,l$ 表其中的三个指数，将右端同乘 $a_1a_2$ 后减去 (4401) 中未取整的分子，得
$$
     (a_1+a_2+l-2)\sqrt p-(a_1+a_2+l-3)+1/p>0 .
$$
因 $hg=nD$，得 $m_p\le D/p+\sqrt p/n<1/(2C)+\sqrt p/n$。非零格用此式，零格只在 (4390) 第一支活跃，再用两格的 $\pi_i$ 之和为 1。

**原付款金额。** 对上文任一单端列含 (4383) 的可选补充，用本列的 $\theta_{p,\varepsilon}$。无需改动任何数值价格，把份额换为
$$
   \widetilde\theta_{p,\varepsilon}=
      \min(1,\theta_{p,\varepsilon}\Lambda_{p,\varepsilon}/
                                            \Lambda^G_{p,\varepsilon})
       \quad\Longrightarrow\quad
   \sum_p \widetilde\theta_{p,\varepsilon}\widehat b_p\le L .
                                                                    \tag{4391}
$$
由于 (4371) 及 (4383) 的证明实际都给
$5\sum_p\theta_{p,\varepsilon} I(r)\Lambda_{p,\varepsilon}/D\le L$，
此式直接由 (4390) 成立。可提高 (4391) 的份额，把分母逐颗减至 (4401) 实际使用的两活跃格之最大值，即 $\min\{\Gamma_p,m_p\}$ 及若活跃时的 1 中的最大者。分母为零者取份额 1。

**保留全额范围。** 另一种方式是从 (4326) 开始，把公式中全部 $\Lambda_p,\Lambda_{p,1},\Lambda_{p,\varepsilon}$ 各自代以 (4390) 中同样下标的量，全部原整数门槛保持不变。对 (4348) 的整组、(4388)、$\mathcal A$ 和合数归属的收费只用 $\Gamma_p$，故仍成立。各笔分母中的 $\Lambda^G$ 与 (4390) 抵消。唯一要增加支出的两处是 (4342) 的高阶和 (4367) 第一项。由 $D>2^{30}$ 时
$$
       \Gamma_p\le (41D^{1/3}+1)/16 < 2.563 D^{1/3},
$$
在这两处把 2.081 改为 2.563 即可。即使对应项不再满足原来定义门槛时的不等式，也照用原整数门槛，因为求和证明只用这些门槛决定计入哪些尾。具体地，令
$$
    d_{\rm tier}=\frac{482}{2081}\sum_q\Delta_{q,d_q},\qquad
    d_{\rm idx}=\frac{482}{2081}
       \sum_{q,\mathcal C:\ d_{\mathcal C}<d_q}
             5\cdot2.081\,N_{\mathcal C}(255-d_{\mathcal C})
                             H_{q,2,0}(d_{\mathcal C}).             \tag{4392}
$$
表中所有 $d_q\ge30$。`plain` 与 `owner` 两列保持原价，`tier` 与 `height` 只加 $d_{\rm tier}$，`index` 与 `full` 加 $d_{\rm tier}+d_{\rm idx}$。可选 (4383) 的额外价格也保持。因 (4373) 仅剩第二支需要检查，其推导不变，(4382) 同理。按 $C\Gamma_p$ 或 $A$ 得到的付清范围不变，(4372) 前两行和 (4359) 不变。涉及 $\Lambda$ 本身的范围一律按新量读。特别地，(4328)、(4372) 最后一行及 §12.2 引用其中 $2.1$ 的例子只对真实见证或另有相同第三支上界的点保证。若对 (4405) 另加 $b_{p1}\le 5 I(r)\Lambda_{p,1}\pi_{p1}/D$，真实见证按 (4302) 仍可行，以上全部原价及原范围就都可保留。

### 13.2 同一张 Gram 表的平方与内积（P-GRH-47 续，PROVED）

(4322) 本身是纯算术上界，依 (4407) 直接上界相应的 $\widehat B$ 之和。对任一 (4405) 可行点，(4377) 同样上界该点的目标值，其中对每一列独立采用 §13.1 的任一可用价格和份额。具体地，取 (4405) 末行矩阵的 Gram 表示 $f,X_i$，由对称非负二次型取商即可得到，$\|f\|=1$。$X_i$ 在不同真 $q$ 间正交。令 $x$ 为 $f$ 在真 $q\in\mathcal Q$ 的 $X_i$ 张成子空间上的投影范数。若该组的目标值为 $a$，则
$$
     a^2\le x^2\sum_{i,j\ {\rm 在组内}} B_{ij}\le x^2 a/5,
                      \qquad a\le x^2/5 .                           \tag{4393}
$$
第一式是 Cauchy，第二式由整行约束与 $B_{ij}\ge0$。另一方面对每列中未付的比例 $1-\theta_p$ 在同一子空间使用 (4415) 和 Cauchy，给 $a\le L+x\sqrt{\mathcal G(1-\theta)}$。其它真轮使用正交补投影与相同方法，得至多 $\sqrt{1-x^2}\sqrt{G_{\rm rest}}$。合并即得 (4377)。若其它轮另取更强的范数上界，仍能在同一式替换。若其它轮先有直接付款，另加该款，$G_{\rm rest}$ 换为其未付款平方上界。

以上也适用于按 [BRIDGEGRAM (4423)–(4432)](BRIDGEGRAM.md) 另行安排 $q<P^+(M)$ 的份额。可在单端付款后仅对未付份额或其子组按该文 (4415)–(4426) 处理，保留同一真轮的交叉与每份预算的一次使用。这里没有把 $P^+(M)$ 在其它轮使用的平方额度重新按真 $q$ 领取。(4379) 所用的逐点关系只对真实见证断言。式 (4393) 对一般 Gram 点仅需投影和整行约束。

### 13.3 独立核算与一个反例（P-GRH-84 续，FINITE COMPUTATION）

[核验](code/lowexception_gram.py) 的[收据](code/receipts/lowexception_gram.txt) 使用原来的 $d_q,d_{\mathcal C}$ 和未经末步上整的 $H_{q,2,0}$，共 911 项 $d_{\mathcal C}<d_q$。得
$$
     d_{\rm tier}<.000001388674,\qquad
     d_{\rm idx}<.000002461721,\qquad
     d_{\rm tier}+d_{\rm idx}<.000003850394 .                       \tag{4394}
$$
还可以对单点说明区别。取 parity 00，取 §2 表中的
$$
 \begin{gathered}
 p=22455565807819,\quad h=2291851991,\quad g=4864431,\\
 n=70499,\quad D=158137787379,\quad k=2243121,\quad q=Q=59,\quad
 r=2680301481,\quad I(r)=16384/2187,\quad \Gamma_p=65/8 .
 \end{gathered}
$$
$2$ 是模 $p$ 的满阶证据，逐个素因子重验，其余两阶也各自重验。取 $\pi$ 为选择非零目标的点质量。对这颗的非零格 $i$，令
$$
       b_i=5I(r)\Gamma_p/D=51200/26603641615221,\qquad
                    B_{ii}=b_i^2 .                                \tag{4395}
$$
其它的 $b,B$ 都取零。可以单独用这一颗，也可在全表上给其它颗任取一个活跃格的点质量后照此延拓。由 (4401) 得 $E^+=4738742\ge n\Gamma_p$。对 (4402) 的 $u=38844949,v=4864431$，有
$$
 W_{11}\ge\min\{((E^+)^2+(uv-1)p)/n^2,\ k+uv E^+/n^2\}
     =180164475219>25 I(r)\Gamma_p^2 .
$$
由 (1876) $K_{pp}=I(r)\Gamma_p/(DQ)=L_i/Q$，且 $r\ge25 I(r)\Gamma_p$，故 $V_{ii}\ge b_i^2$。对角 $U_{ii}=V_{ii}$。还有 $5b_i\le1$，末行矩阵秩为 1，(4405) 全部满足。另一方面
$$
    y=\Gamma_p-1/n>4D/p,\qquad y^3>2.08^3 k^2/D .
$$
所以 $\Lambda_p<\Gamma_p$，这颗违反直接用 $\widehat b_p$ 取代 (4302) 中内积的不等式。反例不涉及真实历史，也不否定按 $\Gamma_p$ 证得的任何整组付款。

### 13.4 对 (4400) 的直接用法（P-GRH-47 续，PROVED）

记 $B_\varepsilon^G$ 为 (4377) 采用 §13.1 中给一般可行点的列所获上界，$c=\varepsilon$。由 (4393) 对所有可行点取上确界得到 $\mathbf B_c\le B_\varepsilon^G$。因此 [REPORT (4400)](REPORT.md) 的每个 parity 可直接使用这一上界，远段 $\mathcal R_c$ 和分母 $a_c$ 保持原值。也可以只对 (4406) 的真实点用 $B_\varepsilon$。此时没有 $\mathbf B_c\le B_\varepsilon$ 的结论，只是该次反证中所需的桥段余表内积不超过 $B_\varepsilon$。这里两项都是有限表的内积界，不涉及 GRH。(4400) 接到 (N) 的条件推论仍是 REPORT §§3.1、4.1 的原推论，其零点使用逐字见该处。(4381) 单列的是 (4100) 这一较早接口。

## 14. 按真阶的不同素因子个数付清整片，并隔出需要同阶重复的余项

### 14.1 付款的次序（P-GRH-98 续，PROVED）

本节可接在一个已付清 $\mathcal L_q,\mathcal X,\mathcal A,\mathcal X^+,\mathcal N_{56}$ 的单端列之后。对 (4405) 的一般可行点用 §13.1 第二种价格，以下的 $\lambda_p$ 取 $\Lambda^G_{p,\varepsilon}$。对真实见证用 §10.8，取 $\Lambda_{p,\varepsilon}$。在两种情形下，只须检查每颗 $5I(r)\lambda_p/D$ 的单端上界。

记 $b=\lfloor\lg D\rfloor$，按
$$
        l=\min(9,\omega(D)),\qquad \omega(D)=\#\{\ell\text{ 素}:\ell\mid D\}
$$
分成 9 组。取 $a=3,2$。定义
$$
 W_{l,a}(b)\ \ge\
    \sum_{\substack{D>2^b,\ D\ {\rm odd},\ P^+(D)\in\mathcal Q\\
                         \min(9,\omega(D))=l}}\frac{I(r)}{D^{a/3}},
       \qquad 0\le b\le255.
$$
$l=9$ 时直接用 (4339) 的 $\sum_q H_{q,a,0}(b)$。$l\le8$ 时沿用同一递推 (4340)，初态的 1 放在第 0 层。每个新素数 $p$ 在第 $l-1$ 层的 $T$ 上算正幂列 $S$，把对应尾加入第 $l$ 组的 $W$（$p\in\mathcal Q$ 时），再将整列乘 $I(p)$ 向上加进第 $l$ 层 $T$。$l$ 递减处理，$S$ 从未乘本素数的层开始，能包含本素数的所有正幂。因此每个数只按不同素因子个数标层。各列沿用 $U=64,\ V=2^{360}$，$W$ 和 $H$ 都已除以 $V$。

若给每个 $D$ 的全部未付标签合计再付 $\sum_p \lambda_p\,\Delta\theta_p\le D^{1-a/3}Y_{l,b}$，则增加的内积价为
$$
 \begin{split}
   \mathcal T_{l,a}(Y)
      &=5\sum_{b=18}^{254}
                 (\widehat Y_{l,b}-\widehat Y_{l,b-1})W_{l,a}(b),\\
     \widehat Y_{l,b}
      &=\max_{18\le i\le b}Y_{l,i},\qquad \widehat Y_{l,17}=0 .
 \end{split}                                                        \tag{4396}
$$
取 $Y_{l,b}\ge0$。这由 $I(r)/D$ 对同阶相同和逐个非负增量计入相应的尾直接得到。此处的 $Y_{l,b}$ 是每阶可用总量，不要求在每个 $C$ 或每个 $j$ 上另分摊。以下先付整窗，再用另一额度处理不论 $C$ 大小的同阶标签。两次都按未付份额支付，$\theta_p$ 最多增至 1。

### 14.2 两种整窗覆盖（P-GRH-98 续，PROVED）

取
$$
   \mu=0,1/10,1/8,1/7,3/20,1/6,1/5,2/9,1/4,1/3,
       \qquad x_p=C\lambda_p .
$$
对同一 $l$，在 $J\le j<K$ 中全额处理下列两种组之一。
$$
 \begin{array}{c|l}
     m&\text{组内条件}\\ \hline
     0& C\le X^\mu,\quad x_p\le X^\mu\\
     1& x_p\le X^\mu
 \end{array}
$$
$m$ 在本节是组号。第一组特别覆盖 $A\le X^\mu$ 和 $C\Gamma_p\le X^\mu$。第二组包括零目标不活跃时允许 $C>X^\mu$ 的情形。$41\le J\le K\le256$。在 $\mu>0$ 时 $X^\mu>4$。依 (4382) 的同一证明，第二组有 $C\le X^\mu D^{1/3}/2$。确实那里在 $\lambda_p<1$ 时直接得到 $C^3\le X^{3\mu}D/8$，而 $\lambda_p\ge1$ 时由 $D>8$ 得到。

固定 $D$。有 $X\le 2CD<2^{b+2}C$，故 $\lambda_p\le 2^{(b+2)\mu} C^{\mu-1}$。未付者的 $C$ 为奇数，且满足
$$
 \begin{gathered}
   C\ge \max\{\min(509,1+\lfloor2^{51-b}\rfloor),\
              \min(251,1+\lfloor2^{55-b}\rfloor),\
                      1+\lfloor 2^{J-2-b}\rfloor\},\\
   C < 2^{K-1-b},\qquad
   C\le 2^{((b+2)\mu+m((b+1)/3-1))/(1-\mu)} .
 \end{gathered}                                                     \tag{4397}
$$
因为若 $M\le2^{52}$，未付者必有 $w>503$，从而 $C\ge509$。否则 $CD>2^{52}$。若 $M\le2^{56}$，未付者必有 $w>1$，从而 $C\ge251$。否则 $CD>2^{56}$。其余是 $2^{j-1}<CD<2^j$ 和前述两种组的上界。

用 $c_0,c_1$ 表 (4397) 中最小、最大可取的奇数。若为空或 $J\ge K$，下式按 0。其余情形定义
$$
 G_m(b,J,K,\mu)
  = 2^{(b+2)\mu}
    \left(\mathbf1_{c_0=1}+
      \frac{\mathbf1_{c_1\ge3}}{2}\int_{\max(c_0,3)-1}^{c_1+1}
                                               t^{\mu-1}\,dt\right).
                                                                    \tag{4398}
$$
用这个数的上界作 $a=3$ 时的 $Y_{l,b}$ 就能付清整组。每个 $C$ 至多给一颗素数，$C=1$ 单列，其余由 $t^{\mu-1}$ 的凸性在 $[C-1,C+1]$ 上平均，给 (4398)。程序令 $A_*=2^{72}$，用整数幂比较求 (4397) 的上端下整。$\mu>0$ 时积分中的上端幂向上、下端幂向下到 $1/A_*$，作差再除以 $\mu$。$\mu=0$ 时以 $.694\lceil\lg((c_1+1)/(\max(c_0,3)-1))\rceil$ 上界积分。前面的乘数和末步乘积均向上到 $1/A_*$。这些上整对缩短积分区间仍非增。

取整数 $h$，分别对每个 $l,m,\mu$ 以 $K=256$ 取最小的 $J=J_{m,\mu}$，使上整后的 (4398) 代入 (4396) 价格不超过 $2^{-h}$。收据均核有 $J_{0,\mu}\le J_{1,\mu}$。最后用
* $m=0$ 时 $K=\min(\{J_{1,\mu}\}\cup\{J_{0,\mu'}:\mu'>\mu\})$，
* $m=1$ 时 $K=\min(\{256\}\cup\{J_{1,\mu'}:\mu'>\mu\})$。

若 $K\le J$ 就跳过。给定 $j$，在同一组只须使用该窗已启用的最大 $\mu$。若第一组的最大指数在第二组也已启用，第二组已全覆盖它。这说明所有原本允付的真实标签仍被覆盖。对同一个 $b$ 把保留的各个 (4398) 上整值先相加，再付 (4396)。这个合价不会因其中有两组同指某一真实端点而漏掉费用。

### 14.3 只剩同阶重复才须另付的部分（P-GRH-98 续，PROVED）

取
$$
      t=0,1,2,3,4,8,12,16,24,32,48,64,80,96,128 .
$$
在每个 $l$ 上，固定 $a=3$ 或 2，设 $g_3=1,\ g_2=21/8$。对每个 $t$ 取 $18\le b\le254$ 中首个满足 $5g_a2^t W_{l,a}(b)\le2^{-h}$ 的值记作 $b_{a,t}$，无解记作 255。置
$$
     N_a(l,b)=\max\big(\{2^t:b\ge b_{a,t}\}\cup\{0\}\big).
$$
这时在 (4396) 中用 $Y_{l,b}=g_a N_a(l,b)$。$a=3$ 的量可给每个 $D$ 上尚未支付的前 $N_3$ 个单位的 $\lambda$ 质量。$a=2$ 的量还可给 $N_2$ 颗任意重的真素数全额，因为 $\lambda\le\Gamma\le(21/8)D^{1/3}$。对 $l=1$ 只用 $a=3$。此时 $D=q^\nu$，两阶之一等于 $D$，$\Gamma=1$，故该组的 $N_3$ 也是任意重档的额度，收据把两列印为相同，不重复支付。

此外 $l=1$ 还可再付每阶一个单位。事实上 $q\le97$ 时由 [COMPLETE §1](COMPLETE.md) 有 $D>2^{20}$。$q\ge101$ 时 $q^2\le241^2<300001$，故 $D\ge101^3>10^6$。令 $R_q$ 为首个超过 $10^6$ 的 $q$ 正幂。对 $l=1$ 有 $I(r)=1$，因此额外款
$$
                  L_{\rm pp}=\sum_{q\in\mathcal Q}
                          \frac{5q}{R_q(q-1)}
$$
足够。没有对 $97$ 以外的其它 $q$ 使用 COMPLETE 的 $2^{20}$ 排除。

具体地，在 §14.2 之后记 $a_p=(1-\theta_p)\lambda_p$。对每个 $D$ 令
$$
   R_D=\sum_{p:D_p=D}a_p,\qquad
   B_D=N_3(l,b)+\mathbf1_{l\ge2}\,(21/8)D^{1/3}N_2(l,b)+\mathbf1_{l=1}.
$$
已加入 $L_{\rm pp}$，若不用则去掉最后一项。在同阶内按 $\lambda_p$ 非减排序依次支付，相同者先付较小的 $p$，直到总量 $\min(R_D,B_D)$ 用尽，最后一颗可部分支付。这是与 (4118) 相同的真阶内分配步骤，这次使用的总量由不同素因数个数和 $D$ 确定。总内积上界由 §14.2、各个 (4396) 及 $L_{\rm pp}$ 相加。余下同阶恰有 $[R_D-B_D]_+$ 的单端质量。仍可用 (4304) 的真实双端价，或对任意一批余项直接付 $5\sum_D I(r)[R_D-B_D]_+/D$。

只需若干颗同阶才会出现的余项也可显式写出。若 $B_D>0$，对任一整数 $s\ge1$，令 $c=B_D/s,\ u_p=\min(1,a_p/c)$，则
$$
 [R_D-B_D]_+\le
       \sum_{p:D_p=D}[a_p-c]_+
       +c\sum_{\substack{P\ \text{为该阶的真标签子集}\\|P|=s+1}}
                                    \ \prod_{p\in P}u_p .            \tag{4399}
$$
确实，去掉第一项后只需上界 $c[\sum u_p-s]_+$。以独立的 Bernoulli 变量、各自概率 $u_p$ 作一次**辅助计数**。若命中总个数为 $n$，则 $\mathbf E[n-s]_+\ge[\mathbf E n-s]_+$，并且 $[n-s]_+\le\binom n{s+1}$，因为固定前 $s$ 个后还可任取一个。最后的期望就是子集和。此独立性仅指对实数 $u_p$ 作辅助计数，未在原历史里假设独立。

例如 $l\ge2,\ N_2\ge1$ 时取 $s=N_2$，则 $c\ge(21/8)D^{1/3}$，第一项消失。$l=1$ 时取 $s=N_3+1$，也无第一项。于是要产生正的未付额，必须至少有 $s+1$ 个不同的桥段真素数，均具有**完全相同的** $D$，而且每一颗在既有付款和 §14.2 的整组付款之后仍有正的未付份额。这个数目条件不需要计算最后的子集和。反过来若有更多真素数，仍只按实际剩余额度计，不能仅由数目断言预算超支。

### 14.4 数值（P-GRH-84 续，FINITE COMPUTATION）

[分层程序](code/lowexception_support.py) 及[收据](code/receipts/lowexception_support.txt) 对 $D<2^{16}$ 的全部 7923 个符合最大素因子限制的奇数，两种幂权各核一次 $9\cdot16$ 格。对 13 个 $b$、5 个 $J,K$ 对、10 个 $\mu$ 和两种组号，各枚举 $1\le C<1024$ 的奇数，按 (4397) 幂次整数比较选入 79594 项，将其 $2^{(b+2)\mu} C^{\mu-1}$ 的下整和与 (4398) 比较，均未超出。$L_{\rm pp}\le.000054003093850017997169857105$。下表各行可任选一行，价格已含 $L_{\rm pp}$。末两笔的各阶段已按 (4396) 作差计算。

|$h$|整窗|$N_3$|$N_2$|含 $L_{\rm pp}$ 的合价|
|---:|---:|---:|---:|---:|
|16|.001799371|.001287913|.001114908|.004256193|
|18|.000463536|.000317757|.000277199|.001112494|
|20|.000116343|.000078971|.000070595|.000319911|
|22|.000030026|.000020739|.000017461|.000122228|
|24|.000007647|.000005126|.000004186|.000070961|

例如 $h=20$，每列为对应的 $J_{m,\mu}$。前四列使用 $m=0$，后三列使用 $m=1$。组号 9 仍是 $\omega(D)\ge9$。

|$l$|$1/8$|$1/6$|$1/5$|$1/4$|$0$|$1/8$|$1/6$|
|---:|---:|---:|---:|---:|---:|---:|---:|
|1|41|41|41|54|41|49|58|
|2|41|41|60|73|46|66|77|
|3|41|64|72|88|55|79|93|
|4|65|74|83|101|62|91|107|
|5|72|82|93|114|69|102|120|
|6|79|90|102|125|75|111|132|
|7|85|97|110|136|80|120|143|
|8|90|104|117|145|85|128|153|
|9|114|137|162|218|97|169|215|

例如全部 42 轮中，$D=q^a$ 且 $A\le X^{1/5}$ 或 $\omega(D)=2$ 且 $A\le X^{1/6}$ 者，不需要任何其它素数计数即可从 $j=41$ 付到最后。按 (4372) 前两行，若零目标不活跃且 $P^2\le M/9$，那么 $\omega(D)\le3$ 时从 $j=55$ 就付清，对全部真阶从 $j=97$ 付清。这些例子在 (4390) 的相应版本上也成立。

还可读出一个只要求 $D$ 下界的全额范围。固定 $D$ 最多有 $n_b=2^{254-b}$ 颗，因 $C<2^{255-b}$ 为奇数。下述条件任一成立就能在 §14.3 的顺序中付清相应部分。

* $l=1$ 且 $N_3+1\ge n_b$，则全部付清。
* $l\ge2$ 且 $N_2\ge n_b$，或 $l\ge2$ 且 $8N_3\ge 21(n_b-N_2)2^{(b+1)/3}$，则全部付清。因为 $B_D\ge(21/8)D^{1/3} n_b$。
* $l\ge2$ 且 $N_3+(21/8)2^{b/3}N_2\ge n_b2^z$，则 $\lambda_p\le2^z$ 的全部付清。这部分标签在排序里最先得到支付。

[整数复核](code/lowexception_collision.py) 对以上条件取三次幂比较，从每一 $b$ 核到 254。下表取 [收据](code/receipts/lowexception_collision.txt) 的 $h=20$，给出 $b$ 的充分下界。标题为 $\lambda_p$ 的上界。最后一列不要求任何 $\lambda_p$ 限制，**各列均不要求 $C$ 有上界或特殊分解**。比如恰有两个不同素因子的 $D$，$D>2^{178}$ 即整批付清，也不需要检验同阶个数。第 9 组的 230 可在使用 (4347) 时降回该项本身的 228。

|$l$|1|16|256|$2^{16}$|$2^{32}$|$2^{48}$|$2^{64}$|任意|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1|154|154|154|154|154|154|154|154|
|2|154|154|154|154|165|174|178|178|
|3|154|157|160|166|167|174|189|190|
|4|154|157|160|166|178|179|189|190|
|5|158|162|165|166|178|189|190|190|
|6|162|162|166|174|178|190|195|195|
|7|166|168|168|174|183|190|201|201|
|8|166|169|172|174|189|192|202|206|
|9|186|187|190|196|205|214|222|230|

更低的阶从分层收据的 `general` 读出同阶需重复的次数。仍取 $h=20$，当 $l=1,\dots,9$ 时，$b$ 依次至少
$$
  25,\ 55,\ 67,\ 77,\ 86,\ 95,\ 102,\ 110,\ 164
$$
便都至少能容纳一颗任意重的标签。$l=1$ 还有 $L_{\rm pp}$ 的一颗。门槛为
$$
  34,\ 68,\ 80,\ 90,\ 100,\ 108,\ 117,\ 124,\ 186
$$
时，依次至少能容纳 256 颗。也就是说，任一过了相应门槛的 $D$ 若在本节付款后还有余项，则在 §14.2 之后至少有 257 颗不同的真素数同阶且都有正剩余。同阶取一颗的说法也可在余项只涉及孤立 $D$ 时直接用。[复核](code/receipts/lowexception_collision.txt) 还以 4 个有理数的 625 种选法、两种额度、4 个 $s$ 逐一检验 (4399)，共 5000 次。

### 14.5 同阶抽查（P-GRH-84 续，FINITE COMPUTATION）

[独立检查](code/lowexception_sample.py) 先取有完整逐颗收据的 $\mathcal X\cup\mathcal X^+$。这 26903 颗有 26903 个不同的 $D$。再**固定这批 $D$**，对每个 $D$ 列出所有 $C\le503$ 的 (4300) 真素数，再合并原有标签。对 $p=2CD+1$ 试 $9^D=25^D=1\bmod p$ 及对每个 $\ell\mid D$ 的素因子试
$$
              (p,9^{D/\ell}-1,25^{D/\ell}-1)=1 .
$$
这里只在 gcd 中用三个输入。这里将 [Q31RANGE (4113)](Q31RANGE.md) 的符号检验放宽为平方检验，所有通过者仍必为素数。确实每个素因子上的两轴 lcm 恰为 $D$，否则会有一项 gcd 非 1。每个素因子因此至少为 $2D+1$，而 $p=2CD+1<(2D+1)^2$。反向对具有该真阶的素数各条件都必要。程序再独立计算两阶，并检查原表中 $C\le503$ 的每颗都重新出现。

[收据](code/receipts/lowexception_sample.txt) 在 $p>2^{41}$ 留 6630202 个位置，试除至 241 留 2516148 个，两模幂先后留 33449、26251 个，gcd 后有 25993 颗。合并后新增 1830 颗，其中一颗 $\Gamma>1$。全部新增都在既有整组付款内，不再计价。合表中各有 1、2、3 颗的阶数为 25102、1772、29。例如 $D=1235562764385$ 同时有 $C=1,5,439$，$q=197$。这就排除了在这些轮逐阶假定唯一标签。还不足以限制未付集合的同阶个数，$C>503$ 的部分也只纳入了原集合内已有的标签。

## 15. 重放及资源（P-GRH-84 续，FINITE COMPUTATION）

在 `analysis/persistent/grh-20261223` 执行。用 Bash、GNU coreutils、g++ 支持 C++17 和 128 位整数、GMP 的 C++ 接口、Python 3 标准库与基线的 `fibrekit.py`。[重放脚本](code/lowexception_replay.sh) 将 `TMPDIR` 指向本目录的 `.work`，设置 `ulimit -v 860160`（KiB）、禁 core dump、单线程。中间结果只用本系列文件名，按行比较只取标准输出。各行可独立在同一 checkout 依次执行。原 [LOWDIRECT §§6、10–11](LOWDIRECT.md) 的输入仍用该文收据，不在本脚本重建。

~~~sh
mkdir -p .work
bash code/lowexception_replay.sh counts
bash code/lowexception_replay.sh smooth
bash code/lowexception_replay.sh rebate
bash code/lowexception_replay.sh axis
bash code/lowexception_replay.sh low 41 241
bash code/lowexception_replay.sh low 242 503
bash code/lowexception_replay.sh early 251 293
bash code/lowexception_replay.sh early 294 359
bash code/lowexception_replay.sh early 360 431
bash code/lowexception_replay.sh early 432 503
bash code/lowexception_replay.sh near 37 149
bash code/lowexception_replay.sh near 151 181
bash code/lowexception_replay.sh near 191 199
bash code/lowexception_replay.sh near 211 229
bash code/lowexception_replay.sh near 233 241
bash code/lowexception_replay.sh mid 37 149
bash code/lowexception_replay.sh mid 151 181
bash code/lowexception_replay.sh mid 191 199
bash code/lowexception_replay.sh mid 211 229
bash code/lowexception_replay.sh mid 233 241
bash code/lowexception_replay.sh high 37 149
bash code/lowexception_replay.sh high 151 181
bash code/lowexception_replay.sh high 191 199
bash code/lowexception_replay.sh high 211 229
bash code/lowexception_replay.sh high 233 241
bash code/lowexception_replay.sh verify
~~~

`low` 与 `early` 的参数是 $l$ 或 $w$ 的闭区间。`near`、`mid`、`high` 的区间一律按 $s=P^+(M)$，分别对 $46<\lg M<52,\ 52<\lg M<54,\ 54<\lg M<56$，相邻批的空隙没有素数 $s$。每个精算批各自一次调用。`verify` 快速重做两套小例与第 56 窗 $s=37$ 的全表，重验 §2 和 §12.4 的真标签及素性，检查各批计数、整数价格、辅助表和所有末步合计。要验证完整枚举和所有空行须再跑相应的 C++ 批次。

[单项检查](code/lowexception_check.py) 与[收据](code/receipts/lowexception_check.txt) 用 $\mathcal X$ 的 7696 颗以及 LOWDIRECT §7.2 的一颗真标签。逐颗检查 (4323)–(4327) 中取 $\Lambda=\Gamma$ 的付款、(4355) 的已知子表、零目标的 parity 和 (4372)–(4373) 所用的整数比较。另穷举 744009 个 (4341) 的剩余类计数小例及 5189 次倒数和、差分与积分上界检查。

实测单线程分批结果如下。CPU、墙钟是各次之和，最长单批按墙钟，单位秒。最后一列为该组中记录的最大 RSS，单位 KiB。分批编译与最后的 Python 合计不计入扫描组。机器同时有其它任务，重放时以单批命令为单位。

|扫描组|批数|CPU|墙钟|最长单批|最大 RSS|
|---|---:|---:|---:|---:|---:|
|`early`|4|2378.979|4464.003|1285.56|2048|
|`near`|5|2216.254|5209.535|1422.38|1664|
|`mid`|5|2275.831|3816.031|962.344|1664|
|`high`|5|3821.351|3823.591|936.445|1664|
|`rebate` 的 17–97 三组|3|598.68345|1125.4742|833.185|482204|
|`counts` 中 $s\le241,f=56$|1|40.4241|108.625|108.625|322568|

全套原始表各生成一次，`verify` 另实测墙钟 108.903 秒，user 107.051 秒，sys 1.571 秒。它独立核验所列子表，不把读取原始收据视作全表重扫。保留文件均小于 5 MB。

## 16. 保留 (5660) 的全部既付份额，另给 (5600) 的充分条件

以下只使用 [SHAREDNORM](SHAREDNORM.md) 和 [SHAREDCUT](SHAREDCUT.md) 给出的**矩阵约束和有理价格**。不调用分裂定理。将满足 (5600) 的结论用于 (12) 时，仍须用 SHAREDCUT §4.1 原有的条件推论和其中列出的全部 GRH 输入。此处 $\mathcal A_{\rm br}$ 专指该文的桥段，避免与本文 (4303) 重名。

### 16.1 同一份额的直接价格（P-GRH-98 续，PROVED）

以下每种列都在 (5615) **组 1** 的同一颗上给两格同样的权 $w_i$。给出 $\sum_{i\text{ 在桥段组 1}}w_i b_i\le\beta$。由 (5608)–(5609)，§13.1 可以逐点使用。先取 SHAREDNORM §6.1 的原权，在 $\mathcal L_q$ 取 1，其余取同一 $\rho_p^\sharp$，相同的 $29$ 至 $997$ 试除范围、需求顺序和归属，合数位置只要求 $m'>Y$。称此列为 `same`。此时
$$
    \beta_{\rm same}
       =5\left(\frac{8693369819820}{2^{54}}
                     +\frac{26527758632113}{2^{56}}\right)
       <.004253627860453315645551 .
$$
事实上 (4307) 的 $u_1$ 已按 $\Gamma_p$ 上整。其余 $\rho_p$ 的正项只在 $P^+(M)=q,\ M>Y$ 出现，按 (4390) 每颗至多 $5I(z)/M$。$\rho_p^\sharp-\rho_p$ 由 (3879) 按每个分到的位置收 $5I(z')/m'$。两种位置互斥，故整笔由 (4330)、(4387) 的 $D^-_{1,47}(23)$ 分支给出。不需要本篇 $M>2^{46}$ 的近表。用同样的上界也可让所有 $\mathcal U_q$ 只取 $\rho_p$。

### 16.2 让已付的整组也用上 (4387) 中的第一个单位（P-GRH-98 续，PROVED）

若使用 $t_0=46$ 且已付清 $\mathcal N_{56}$ 的 `owner` 及其后续列，可以将每颗真 $\mathcal N_{56}$ 的 $5I(z)/M$ 也放入 (4330)、(4387)。因为这些真实的 $M$ 互异，$s=P^+(M)\in\mathcal Q$，通过 $R^+$，且此前只有 $M>2^{56}$ 的真位置及 (3880) 的合数位置在使用这笔预算。这里按 $s$ 收费，真轮仍为 $q$。

此时在 (4348) 的 $B$ 项只须支付真素数的 $5(\Gamma_p I(r)/D-I(z)/M)$。对 (4334) 的**每个保留记录**，包括合数，都有
$$
                 \frac{\Gamma_p I(r)}D\ge\frac{I(z)}M .
$$
确实在模拟阶上 $D\mid M$，$\Gamma_p\ge1$。若 $q=s$ 则 $z/r\mid C$。若 $q<s$，则 $s^\nu\mid C$，且 $z=q^a r\cdot(C/s^\nu)$，因此 $I(z)\le2I(r)\cdot C/s^\nu$。所以保留的合数也可在差值表中照收。令 $n_j,e_j$ 为第 $j$ 窗保留数、通过 (4332) 的数。$V_{s,j}$ 中计入了未保留的记录。由于前 14 个奇素数的积 $307444891294245705>2^{56}$，$s$ 去掉后 $z$ 至多有 12 个不同素因子。由此可从原来 $5\sum B_{s,j}$ 的付款减去
$$
  5\sum_{j=47}^{56}
     \left(\sum_s V_{s,j}-\frac{n_j}{2^{76}}
                       -(e_j-n_j)\frac{2^{12}}{2^{j-1}}\right)
       \ \ge\ .000315647553083099452002 .
$$
对保留的每项只补回 $V$ 上整的一个单位。未保留的每项用 $I(z)/M\le2^{12}/2^{j-1}$，这个上界已在 $2^{-76}$ 格上，故也覆盖上整。上述减法是在同一张表上逐项配对，未从真素数上界中扣去另一个独立上界。这里没有给 `plain` 或 $t_0=56$ 的列这笔减价。

称 $x=1$ 的 `fixed`、`owner` 的这一改进为 `one`。再采用 `full`、(4394) 的一般可行点价差和 §14 的 $h=20$ 叫 `plus`。两者保持 (3880) 的整套原归属，包括在已付清的组上也不把原位置转给其它颗。由 (4329)、(4371) 和 §13.1，未付清组在这些列取的权也至少为原来的 $\rho_p^\sharp$。特别地 (4371) 中的 parity 补足只会提高权，因为两种版本的 $\Lambda_{p,\varepsilon}$ 均不大于各自的 $\Lambda_p$。将 `plus` 中的 1 改成任意 $1\le x\le241$，令 $T_j=x$，所需上界为
$$
   \beta_{\rm plus}(x)=\beta_{\rm plus}(1)
                   +5(x-1)\frac{1055020057701}{2^{56}}.
$$
只有 (4350) 的 $L_2$ 变化，用 (4386) 的 $\widehat H_1(57)$。$T_j<251$，不增加 $w>1$ 的项。于是除旧的已付范围外还包括本组全部 $C\Gamma_p\le x$，特别是全部 $A\le x$，并享有 §14.4 的同阶数目限制。

### 16.3 同时限制组 1 内的前缀和桥段（P-GRH-47 续，PROVED）

对 [SHAREDCUT (5656)](SHAREDCUT.md) 的任意一个 $c,J,\mathcal D$ 和任一可行点。组 0、2、3 的桥段权一律照 (5660)，故组 0 的内积至多 $l_0=.000095757180879718$，组 2 的 nonzero 二次型至多 $m=.008844915889698844$，组 3 权全零。组 1 的权用任一内积上界 $\beta$，例如上面两节。记
$$
 \begin{gathered}
    Q=Q'_c,\quad u=W_c(\{1\}),\quad v=W_c(\{2\}),\quad
    z=W_c(\{1,2\}),\\
    P_*=z-v,\qquad N_*=u-P_*,\qquad
    O_*=Q-u+m+2\sqrt{mv}.
 \end{gathered}
$$
这里 $P_*$ 恰为 (5618) 中支撑在组 1 的两条 P 行之和。确实 P 的切点依次为 $3,5,37,101,251,401,\ldots$，组 1 恰为 $[37,101),[101,251)$。其它类能触及组 1 的行均允许 $\nu=0$ 的全部交，也就触及组 2，故不在 $z-v$ 中。

任取 $0\le t\le1,\ \eta>t/5$，把桥段组 1 的每格权由 $w_i$ 提高为 $\bar w_i=t+(1-t)w_i$，其它组不变。则
$$
 \boxed{\displaystyle
 \mathbf K_{c,J}(\mathcal D)
   \le \mathcal U_{c,J}(\mathcal D,\bar w)+l_0+
      (1-t)\beta+\eta+
        \frac{(1-t)^2 P_*+N_*}{4(\eta-t/5)}
       +\frac{O_*}{4\eta}.}
$$
同式右端可将 $\bar w$ 换回 $w$，因为目标各项非负。这里 $t$ 只在本节作分配系数，$\eta$ 与 (4329) 中的逐颗份额无关。

**证明。** 在给定点将 $\mathcal A_{\rm br}$ 的 $1-\bar w_i$ 部分和远段的 $s_i$ 全部放入 (5659) 的目标。组 1 的 P 项及本组全部桥段内积之和，由 (5608)、(5616) 至多 $\theta_1/5$，$\theta_g=\sum_\nu x_{(\nu,g)}$。其中取 $t$ 倍。剩下组 1 的已付桥段内积由 $(1-t)\beta$ 控制，P 项也只需付 $1-t$ 倍。用 (5620) 的带权 Cauchy，P 在组 1 的这两行代价变成原来的 $(1-t)^2$ 倍，令
$$
  n'=\sum_{s:d_s\ne{\rm P}}\sum_{\nu}
                 \frac{v_\nu}{v_{d_s\nu}}\,y_{s,(\nu,1)}
                      \ \le N_* .
$$
所以组 1 除直接付款外至多 $\sqrt{\theta_1((1-t)^2P_*+n')}$。在组 1 外按 (5622) 对其它三组作 Cauchy，目标至多
$$
 \sqrt{(1-\theta_1)\big(Q-P_*-n'+m+2\sqrt{mv}\big)} .
$$
这是因为两条专属 P 行不能给其它组使用，剩余各行给组 1 的实际消耗为 $n'$，且 $z_2\le v$。应用 $\sqrt{ab}\le h a+b/(4h)$，对组 1 取 $h=\eta-t/5$，对组 1 外取 $h=\eta$。加上 $t\theta_1/5$ 后所有含 $\theta_1$ 的项合为 $\eta$。$n'$ 的系数非负，故在两处同时代入 $N_*$。再按 (5659) 对未付目标取最大即得所述不等式。空可行域约定同 (5656)。

这一步允许在不增加价格的情况下，把组 1 的每个未付份额再乘以 $1-t$。若 $t=0$，取 $\eta=\tfrac12\sqrt{Q+m+2\sqrt{mv}}$，所得正是只用一次价、另收组 2 二次价的直接上界 $l_0+\beta+\sqrt{Q+m+2\sqrt{mv}}$。未将 $\beta^2$ 当作任何 Gram 二次型上界。

### 16.4 (5660) 可以改用的数值（P-GRH-84 续，FINITE COMPUTATION）

置 $d_c$ 如 (5629)。从 $d_c$ 减去 §16.3 方框中除 $\mathcal U$ 以外的全部项，下整到 $10^{-12}$ 格。若
$$
       \sup_{J\ge257}\ \min_{\mathcal D\in\mathscr D_{c,J}}
                        \mathcal U_{c,J}(\mathcal D,\bar w)
$$
不超过相应门槛，便满足 (5600) 的该列。表中各门槛以 $10^{-12}$ 为单位。每个 parity 单独选择一行，不同列不能再作加法。左边仍是同一个可行域和同一份 $s_i$。尤其第一种选择可在 (5660) **左端原权不变**时直接提高四个右端。

|$c$|原 (5660)|`same`|`same` 的 $10^{10}t$|$10^{10}\eta$|`one`|`plus`|
|---|---:|---:|---:|---:|---:|---:|
|00|34141233798|36419233747|1873337307|584325065|36279319099|35458764665|
|01|39082543792|42578624529|1199706685|623000922|42427229234|41543655809|
|10|16525858103|20800244258|878968722|671487050|20643388230|19730130391|
|11|24773022259|28781053111|980111694|654524707|28625920204|27722060510|

还可以采用更大的 $x$，让四个门槛仍同时严格大于 (5660)，且新增全额覆盖。下表 `fit` 用 §16.2 的 $\beta_{\rm plus}(x)$，列出同一上界允许的 $x$ 和所用参数。后三列对应分别改用 §12.6 的 $23/200$ `plain`、$1/8$ `plain` 和 $1/8$ `full` 56 加上 (4394) 与 §14 的 $h=20$，均为 $\alpha=1$。后三列一般不保留原合数份额，需按各自的实权计算 (5659)。

|$c$|$x$|`fit` 的 $10^{10}t$|$10^{10}\eta$|`fit` 门槛|`pplain`|`eplain`|`e56`|
|---|---:|---:|---:|---:|---:|---:|---:|
|00|23|2130869747|589106236|34181801713|30399828438|25493511377|24725393563|
|01|41|1773939398|631332726|39088277718|36202905317|31123015023|30333435711|
|10|52|1677988432|683051165|16535579688|14271517319|9145611358|8353060297|
|11|48|1701601536|664864219|24795351066|22300707975|17188347694|16396483845|

例如 10 列可以保持原权只要求余项至多 $.020800244258$。或把桥段组 1 的权提高到 `fit52` 的权并再对剩余乘 $.8322011568$，要求余项至多 $.016535579688$。此时完整覆盖 $A\le52$、§14.4 的整片，且本组若有 $D>2^{164}$ 仍未付清，则至少两颗未付真标签同阶。两式均未把原有未付项置零。

[核算程序](code/lowexception_join.py) 读 [SHAREDNORM 收据](code/receipts/sharednorm.txt) 的 $Q,u,v,z$ 向上数。以 $10^{-18}$ 为单位，从 $z-v$ 再减一格给出 $P_*$ 下界；$N_*$ 用 $u$ 上界减这个下界，$Q-u$ 用两上界之差加一格。$\sqrt{mv}$ 用 $10^{-36}$ 格上端。参数搜索仅为选候选，最终对每一对有理数 $(t,\eta)$ 核对范围并直接算方框右侧的价格。没有连续最优性要求。[收据](code/receipts/lowexception_join.txt) 中 `beta` 行以 $10^{-24}$ 为单位向上，`support` 行以 $10^{-18}$ 为单位依次为 $P_*,N_*,O_*$ 的下、上、上界。`joint` 行在 $c$ 和列名后依次是 (5660) 原门槛、$t=0$ 可用门槛、$10^{10}t,10^{10}\eta$ 和最终门槛。另列出的数字标签采用 `plus` 的对应 $x$，`p46`、`p56`、`e46` 均按 `e56` 的 `full` 加价规则改取指数或 $t_0$，其中 $t_0=46$ 才享有 §16.2 的减价。独立于 §15 的重放为

~~~sh
TMPDIR="$PWD/.work" python3 -I -B -S code/lowexception_join.py | cmp - code/receipts/lowexception_join.txt
~~~

**尚未解决。** 没有证明表中任何一列的剩余最大值达到要求。对组 1 尤其缺少 $D\le2^{164}$ 且 $C\Lambda^G_p$ 较大、未被整组或 $h=20$ 覆盖的真标签的总价，这些标签不必同阶重复。对更高的 $D$，可先尝试只数满足 §14.3 全部剩余条件的同阶真素数组，再在 (5659) 上统一计入，保留其它所有轮和远段。
