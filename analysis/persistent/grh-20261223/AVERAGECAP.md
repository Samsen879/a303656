# 按共同阶取矩，仍用原历史的临界常数

## 1. 从逐阶上界到一个和式（P-GRH-134 · PROVED）

取 [D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 的原 schedule C、固定 parity、一次选定的目标、同一新旧全体历史。用 [CONTROL (373)](CONTROL.md) 的停止约定，首次使新集平方价达到 $1/25$ 的轮**计入**，若无则到最后一轮。固定任意有限子表，在新集坏点上每点任取一个实际见证。给每个标签 $p$ 一份 $v_p\in[0,1]$，$t_q^v$ 只计本轮以这些标签作见证的部分，各点按其见证的份额计入。允许有任何其它标签同时参加历史。以下到 §6 的不等式不用 GRH。

用自然对数。取任意整数 $m\ge2$ 及实数
$$
 X\ge X_m=\exp(\exp(\max(10000,1024m^2))),\qquad
 c_{\rm H}=-2-\log 2,\qquad
 F(D)=\exp\sqrt{\tfrac12 t(\log t+\log\log t+c_{\rm H})_+},
 \qquad t=\log D .
$$
只对 $t>X^4$ 取正份额。$D=[h,g]$，$n=(h,g)$，$H_p=\max(h,g)$，$q=P^+(D)$，$r=D/q^{v_q(D)}$，$\Gamma_p$ 用 [UNIFORM (173)](UNIFORM.md)。记 $v=(r,n)$。对可解零型取 $R_p=L_p=J_p=1$；对非零型取
$$
 \begin{split}
 R_p&=\min\left\{\frac D{H_p},\
 \frac{v}{n}+\max\left(2.08\left(\frac{Dv}{n^2}\right)^{1/3},
                                        \frac{4D}p\right)\right\},\\
 L_p&=\min(R_p,\Gamma_p),\qquad J_p=\sqrt{L_p R_p},\\
 A_D&=\sum_{p:D_p=D}v_p L_p,\qquad B_D=\sum_{p:D_p=D}v_p J_p .
 \end{split}                                                       \tag{633}
$$
两和包括零型。任一系数可向上放大，尤其可全用 [FIRSTFACTORS §1](FIRSTFACTORS.md) 的 $1,D/H_p$。$\kappa_q=1/(4\delta_q(1-\delta_q))$，$\delta_q=1/4$ 对 $q\le31$，其余为 $1/2$。则
$$
 \boxed{\begin{split}
 Z_m&=\sum_D\frac{\kappa_q A_D}{D}
             \left(\frac{B_D}{F(D)}\right)^{2/(m-1)},\\
 \sum_{q\le q_*}\kappa_q\mathbf E(t_q^v)^2
     &\le 2 Z_m^{1-1/m}\,(4/X^8)^{1/m}.
 \end{split}}                                                     \tag{634}
$$
当 $h=g$ 时，$m=2$ 控制带权三次矩，$m=3$ 控制带权二次矩。还可用任意固定 $1+2/(m-1)>1$。$Z_m\le1$ 就足以抽掉这一份。该条件容许个别阶的重数高出 $F$ 一大截，但逐阶给 $F$ 并不自动给出和式。§6 可以同时使用两种额度。

## 2. 在同一历史上同时处理一次与二次费用

### 2.1 用于共同前缀的三种系数

令 $T_p(d)$ 为固定两轴模 $d\mid r$ 后其余按独立均匀分布取值时的命中比例。$\tau_p=T_p(r)$，$\mu$ 是 Haar。断言
$$
   0\le T_p(d)\le \frac{dR_p}{D},\qquad
   \int T_p(d)^2\,d\mu\le\frac{d L_p^2}{D^2}.                      \tag{635}
$$
零型用像群，见 [FIRSTFACTORS §2.1](FIRSTFACTORS.md)。非零型在长轴固定一条余类后至多一个取值可行，得第一支。按 [CENTER §1.1](CENTER.md)，写 $v_d=(n,d)$，每格在两个陪集上的乘积大小为 $P=Dn/(dv_d)$。命中数按 [UNIFORM (165)](UNIFORM.md) 取 $s=1$，所以
$$
 \frac{D T_p(d)}d\le
 \min\left\{\frac D{H_p},\frac{v_d}{n}+
 \max\{2.08(Dv_d^2/(d n^2))^{1/3},4D/(dp)\}\right\}\le R_p ,
$$
因 $v_d^2/d\le v_d\le v$。第二式由 (173) 与 $\sup T_p(d)\int T_p(d)\le d R_p^2/D^2$ 得到。下文零、非零可以混用。

固定 $q$ 和两个以它为 top 的阶 $D,D'$，记 $g_0=(r,r')$，$R=[r,r']$。定义非负函数
$$
 \begin{split}
 X_D&=\frac{D}{A_D}\sum_{p:D_p=D}v_p\tau_p,\\
 X_{DD'}&=\frac{DD'}{g_0 B_DB_{D'}}
       \sum_{p:D_p=D}\sum_{p':D_{p'}=D'}v_pv_{p'}\tau_p\tau_{p'} .
 \end{split}                                                       \tag{636}
$$
分母为零时整项为零。这两个函数的支撑可都用 $R$，前者实际只需 $r$。当 $p=p'$ 时仍取两份本轮的独立试验。对 $X=X_D$ 或 $X_{DD'}$ 有
$$
 \mu X\le1,\qquad
  \big\|\mu(X\mid\bmod d)\big\|_2\le\sqrt d
             \qquad(d\mid R).                                     \tag{637}
$$
单颗按 (635) 用 $(d,r)$。对一对，先按共同低位 $g_0$ 条件化，用 (635) 与 Cauchy，得 Haar 均值至多 $g_0 L_p L_{p'}/(DD')$。另一方面，给定模 $d$，先揭示 $p$ 的低位和本轮取样，再揭示 $p'$ 的低位及另一份本轮。两次已知的模数依次是 $(r,d)$ 和 $(r',[d,r])$。由 $d\mid R$ 二者乘积为 $d g_0$。用 (635) 左式得条件均值至多 $d g_0 R_p R_{p'}/(DD')$。该条件均值的二次矩至多为这两个上界的积。开方求和即得 (637)，此处产生几何平均 $J_p$。只对单颗有 $L^2$ 界，若把四重交直接按四份 $L_p$ 计价会缺少理由。

### 2.2 每一阶可以独立选择支付方法

在真实历史下分别记 $U_D=\mathbf E X_D,\ V_{DD'}=\mathbf E X_{DD'}$，则由 (4) 和 (637) 均至多 $I(R)$。写
$$
    W_D=\sum_{D':q'=q}\frac{g_0}{D'}\,\frac{F(D')}{F(D)}\,V_{DD'} .
$$
只对本表有份额的阶求和。对任一子集 $\mathcal D$，若只计该子集内的见证，其比例 $t$ 至多 1，也至多单颗比例加权和。一次界为 $\mathbf E t^2\le\sum_{D\in\mathcal D} A_D U_D/D$。二次界用
$2 B_DB_{D'}\le B_D^2 F(D')/F(D)+ B_{D'}^2 F(D)/F(D')$
及 $V$ 的对称性，得 $\mathbf E t^2\le\sum_{D\in\mathcal D} B_D^2 W_D/D$。先把阶按两上界中各自较小的加数分成两组。对两组用 $(s+t)^2\le2s^2+2t^2$，再以幂均值和 Hölder 合并，得到
$$
 \begin{split}
 \sum_{q\le q_*}\kappa_q\mathbf E(t_q^v)^2
 &\le2\sum_D\frac{\kappa_q}{D}
         (A_D U_D)^{1-1/m}(B_D^2 W_D)^{1/m}\\
 &\le2 Z_m^{1-1/m}\mathcal T_m^{1/m},\\
 \mathcal T_m&=\sum_q\kappa_q\sum_{D,D':q'=q}
            \frac{g_0 F(D)F(D')}{DD'}\, U_D^{m-1}V_{DD'} .
 \end{split}                                                       \tag{638}
$$
求和可只到停止轮。同一轮选组并未重启历史。把 (634) 的问题转成 $\mathcal T_m\le4/X^8$ 后，依赖 $p$ 的量已全部压入 (637)。特别是乘积 $U^{m-1}V$ 中各因子是**分别取期望**的。

## 3. 同时去除多个期望中的早期放大

固定 $q$，暂去掉 $\kappa_q$。记 $u=(D,D')$，$R_u=[r,r']$，
$w_u=g_0 F(D)F(D')/(DD')$。$Y_{uj}$，$1\le j\le m$，是 (636) 中的 $m-1$ 份 $X_D$ 和一份 $X_{DD'}$，各自满足 (637)。每个 $u$ 选同一子集 $T_u$，含 $R_u$ 的一些不同素因子，并置
$$
 g_{u\ell}=\begin{cases}I(\ell)&\ell\mid R_u,\ \ell\notin T_u,\\
                         1&\text{其它},\end{cases}
 \qquad G_u=\prod_\ell g_{u\ell}.
$$
对素数 $\ell<q$ 记 $R_{u,-}$ 为 $R_u$ 的 $<\ell$ 部分，保留全部幂次。对任意一组有序对 $\mathcal A$ 有
$$
 \begin{split}
 \sum_{u\in\mathcal A}w_u\prod_{j=1}^m\mathbf E Y_{uj}
 &\le \sum_{u\in\mathcal A}w_u G_u^m+
          m\sqrt{\sum_\ell I(\ell)^2 C_\ell/\kappa_\ell},\\
 C_\ell&=\sum_{u,z\in\mathcal A:\ell\in T_u\cap T_z}
    w_u w_z (I(R_u)I(R_z))^{m-1}
       \prod_{p>\ell}(g_{up}g_{zp})\\
 &\hspace{23mm}{}\cdot I([R_{u,-},R_{z,-}])\,(R_{u,-},R_{z,-}) .
 \end{split}                                                       \tag{639}
$$

**证明。** 对每个期望照 [CONTROL (377)](CONTROL.md) 从 Haar 逐步替换为真实核。单个上界为 $G_u+e_{uj}$，$e_{uj}\ge0$ 可取该文证明中的 $\sum_{\ell\in T_u}\mathbf E (r_\ell-1)P_{uj}^{<\ell}\prod_{p>\ell}g_{up}$，$P_{uj}^{<\ell}$ 是过去给定、其余按 Haar 的均值，$r_\ell$ 是历史核最高密度。由 (4) 每个期望另有上界 $I(R_u)$，且 $G_u\le I(R_u)$。逐因子望远镜得
$$
  \prod_j\mathbf E Y_{uj}
       \le G_u^m+I(R_u)^{m-1}\sum_j e_{uj}.
$$
对每个 $j$ 独立以 (377) 的证明控制误差和。计算其中的前缀乘积期望时，先按 (4) 只乘 $I([R_{u,-},R_{z,-}])$。转成 Haar 后，给定公共部分 $d=(R_{u,-},R_{z,-})$，两份前缀的其余变量独立，各自再平均就是 (637) 中的条件均值。因此其内积至多 $d$。这给出 $C_\ell$。若 $T_u$ 包含 $Y_{uj}$ 未实际使用的坐标，该步的真实增量是零，仍可付这个非负上界。证毕。

(639) 的关键是只对一个因子的核差作平方估计。把 $m$ 份历史合成直积后再估共同前缀，会把最后的公因子提高到 $m$ 次。

## 4. 对全部阶求和

### 4.1 两个指数和常数

先取 $q>e^X$，$x=\log q,\ a=\log x,\ H=x/a,\ b=\log2$。本节 $H$ 是实参数。用 [FIRSTFACTORS (382)](FIRSTFACTORS.md) 的 $A_p(s),J_p(s)$ 记二、四个幂次的非空局部和，本节 $p$ 只表示低位奇素数。取
$$
 i=0,m,\quad s_i=(a-i b)/x,\qquad
 M_i=x-(1-i b)H-240m^2 H/a,\quad
 K_i=\frac{e^{M_i}}{(q^{1-s_i/2}-1)^2}.
$$
则
$$
 \begin{split}
 2\log F(D)&\le M_i+s_i t,\qquad
 K_i\le4x\exp\{-x-(1-i b)H-240m^2 H/a\},\\
 S_i=\sum_{p<q} A_p(s_i)&\le 2^{-i}(1+6m/a)H,\qquad
 \sum_{p<q} J_p(s_i)\le400xH,\\
 \sum_{p\le q^{1-40m/a}} A_p(s_i)&\le e^{-32m}H,\qquad
 \sum_{p\le q^{1/3}}(A_p(s_i)+J_p(s_i))
                  \le 2^{-2m-10}H/a .
 \end{split}                                                       \tag{640}
$$

这里给出在 $m$ 可变时的细节。始终有 $\log a\ge1024m^2,\ a\ge e^{10000}$，故 $m^2\le a^{1/4}$，$2^{2m+12},e^{40m}\le a$，$x^{1/3}>a^{10}$。在 FIRSTFACTORS §3.1 的配方和凹性证明中取 $t_*=(1+10m/a)x^2/a$。对 $n(t)=\log t+\log\log t-2-\log2$，有
$$
 a<n(t_*)\le 2a-2+\frac{10m}a-\frac{\log a-10m/a}{2a}
                       \le 2a-2-\frac{500m^2}a .
$$
于是 $n(t_*)/(2s_i)\le M_i$（乘 $1-i b/a$ 展开），这以平方配方覆盖 $t\le t_*$ 的正部。$t\ge t_*$ 用同文的凹性和
$t_*(2\log F)'(t_*)^2<a+2<(1+10m/a)(a-m b)^2/a$，这里求导以 $t$ 为变量。由 $e^{s_i x}\le x$ 得 $K_i$ 的界。

沿用 (385) 的初等分部求和，只用基线 [GROWTH §2](../n-tail-20261213/GROWTH.md) 的常数 6。把 $u$ 取为 $a-i b$，则
$$
 \frac{1+2/u}{1-i b/a}\le1+4m/a,\qquad
 \sum_{p<q}A_p(s_i)
 \le2^{-i}(1+4m/a)H+48+\sqrt x a+2\sqrt x(a+12)+36.
$$
后四项之和小于 $2^{-m}H/a$。按 $A_p\le10p^{-1+s_i}$ 在上端 $x(1-40m/a)$ 截断，对 $u=a$ 用 (385) 的后一段 $1/v\le2/x$，得
$10(48+\sqrt x a+2e^{-40m}H)\le e^{-32m}H$。四次局部和沿用 $J_p\le298p^{-1+2s_i}$ 和 (384) 在 $i=0$ 的界。到 $q^{1/3}$ 用 $308x^{2/3}(a+12)< 2^{-2m-10}H/a$。所有估计含端点均可。

### 4.2 (639) 的主项

$R_u$ 的低位奇素因子分为 $p\le q^{1/3}$ 及
$$
 U=(q^{1/3},q^{1-40m/a}],\qquad V=(q^{1-40m/a},q).
$$
令 $h_0=\lfloor H/8\rfloor,\ h_1=\lfloor(1-80m/a)H\rfloor$。$u$ 在 $U$ 中有 $l$ 个，在 $U,V$ 中合有 $d$ 个，均只计不同素数。分三组：

|条件|$i$|$T_u$|
|---|---:|---|
|$l\ge h_0$|$m$|空|
|$l<h_0,\ d\le h_1$|0|$U,V$ 内全部|
|$l<h_0,\ d>h_1$|$m$|$U,V$ 内最小的 $h_1$ 个|

对两个 top 的幂次求和，在 $w_u$ 中以 (640) 放大 $F(D)F(D')$，可提 $K_i$，余下每个非空低位和为 $A_p(s_i)$。按顺序给出 (639) 主项除以 $K_i$ 后的**对数**上界（空和无需估计）：

1. $2^m S_m+2^m e^{24m}\sum_{p\in U} A_p(s_m)-24m h_0\le (1-m b)H$。这是每个 $U$ 中出现的素数先多收 $e^{24m}$，再取出必有的个数。
2. $S_0+2^m\sum_{p\le q^{1/3}} A_p(s_0)\le H+7m H/a$。
3. $2^m S_m-m b h_1\le(1-m b)H+70m^2 H/a$。每项确实省去 $2^{m h_1}$。

### 4.3 (639) 的余项

只看后两组。固定要消去的 $\ell$，令 $\ell\in U$ 时 $h=h_0$，$\ell\in V$ 时 $h=h_1$。$C_\ell$ 的两个有序对各自在此前的 $U,V$ 中不超过 $h$ 个因子。置 $z=1/(64\cdot2^m\sqrt x)$。给每个有序对在这些素数处的非空项乘 $z$，外提 $z^{-2h}$。则有
$$
 \begin{split}
 C_\ell/K_i^2\le{}&
 (2^{m-1} A_\ell)^2 z^{-2h}
 \prod_{p\le q^{1/3}}(1+2^{2m-1}J_p)\\
 &{}\cdot\prod_{q^{1/3}<p<\ell}
  (1+2^{m+1}z A_p+2^{2m-1}z^2 J_p)\ \mathcal P_+,\\
 \mathcal P_+&=
 \begin{cases}
   2^{2m h_1}\prod_{\ell<p<q}(1+A_p)^2,&i=0,\\
   \prod_{\ell<p<q}(1+2^m A_p)^2,&i=m .
 \end{cases}
 \end{split}                                                       \tag{641}
$$
局部和在 $s_i$ 取值。$\ell$ 在两对都出现，尚未当成过去。此前只要一对出现即付一次 $I_p$，另对出现的每一对付 $I_p^{m-1}$。此前在两对都出现时 (639) 中的公因子使两个最大幂的分母变成四个指数的最大幂，给 $J_p$。以后没有公共的公因子，按对独立求和。$i=0$ 一行必须利用总数 $\le h_1$，否则只凭 $2^m S_0$ 无法取得下面的一致常数。

小素数的乘积对数小于 $H/a$；中间乘积对数至多
$2^{m+1}z S_i+2^{2m-1}z^2\cdot400xH\le H$；$\log\mathcal P_+\le (2m b+3)H$。又 $z^{-2h}\le\exp(ah+(9+2m b)H)$，$2^{m-1}A_\ell\le10\cdot2^{m-1}x/\ell$。故
$$
 C_\ell/K_i^2\le \ell^{-2}\exp(ah+12mH).
$$
由 $\sum_{j>y}j^{-2}\le2/y$，$a h_0\le x/8,\ a h_1\le x-80mH$ 得
$$
 \sum_\ell\frac{I(\ell)^2 C_\ell}{\kappa_\ell K_i^2}
 \le8e^{12mH}\left(e^{-5x/24}+e^{-40mH}\right)
 \le e^{-26mH}.                                                    \tag{642}
$$
(639) 每组误差至多 $m K_i e^{-13mH}$，包括 $i=m$ 时 $K_i$ 本身的 $e^{(mb-1)H}$ 增益后仍足够。

### 4.4 两端汇总

由 (640)–(642)，对一个 $q>e^X$，包括三组的上界为
$$
     20x\exp(-x-160m^2H/a)\le \frac1{q(\log q)^{10}} .
$$
对所有这类 $q$ 之和至多 $2/X^9$。其余 $q\le e^X$ 按 [FIRSTFACTORS §5](FIRSTFACTORS.md) 的小 top 支撑线，$s=1/(2X)$，有 $F(D)^2\le e^{-X^3/4}D^s$。这里不用 (639)，直接用 $I(R)^m$。奇素数局部和 $A_p(s)\le10e^{1/2}/p$，$2^m\le X$，故低位乘积对数至多 $100 X^2$。$\kappa_q/(q^{1-s/2}-1)^2\le2$，所有这些轮合计至多 $2e^{X+100 X^2-X^3/4}<e^{-X^3/8}$。代回 (638) 即证 (634)。

## 5. 临界常数的反向检验（P-GRH-135 · CONDITIONAL）

本节的零点假设原文为

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

只用 [THRESHOLD (403)–(411)](THRESHOLD.md) 在**改动前**两族 $(M,u,u)$ 原域的 GRH，具体为 (23) 用 $(1,1,1)$，(411) 的分裂筛用 $(Dd,u,u),u\mid D$，及该文 §3.3 调用 (255)–(256) 逐域规定的 $(M,u,u)$。不假设改动表满足数域的函数方程。

对于每个固定 $m\ge2$，若把 (634) 中 $F$ 的 $c_{\rm H}$ 提到任意 $c>c_{\rm H}$，即用 $F_c$，则在 P111 的形式表中会有 $Z_m\le1$ 但 (634) 失败，即使要求保留该文 §1 所列投影、分裂误差、Euler 零极点及混合高度。取任意 $X\ge X_m$，为避免同名，用 $X'$ 表示该文的素数窗，用 $m'$ 表示该文的最后轮数。按其 (403) 取
$$
 \eta=\min(1,c-c_{\rm H}),\qquad
 a\ge\max(X,m,2^{30},(1024/\eta)^2).
$$
照该文原样选面板 $E$，$v_p=1$，全部目标为零，$h=g$，$A_D=B_D=N_D$。全体 $\log D>X^4$。在 $D_i=B\ell_i$ 上，$N_D\le\ell_i<F_c(D)$，故贡献至多 $k/B<1/4$。在最后一组 $D_{qR}=BGRq$ 上，由 (408)–(409)
$$
 \sum_{q,R}\frac{N_{D_{qR}}}{D_{qR}}\le\frac{m'}B\sum_{R\in\mathcal R}1/R\le2V^8,\qquad
 \frac{N_{D_{qR}}}{F_c(D_{qR})}
     \le 2G e^{-\eta H/16}\le e^{-\eta H/32}.
$$
这里 $H=e^a/a$，$2a<\log V<3a$，$\log G<16000(\log V)^2$。确实 $e^a>a^{1000}$，$\eta\ge1024/\sqrt a$，故 $\log(2G)<\eta H/32$，且 $\log(8 V^8)<\eta H/(16(m-1))$。$\kappa_q=1$，故最后一组也贡献 $<1/4$。由 (405)，停在第一次达到门槛的整轮时，左侧至少 $1/25$，右侧至多 $2(4/X^8)^{1/m}<1/25$。这只检验这批形式表在**改动值**下的有限代数和历史，不能给真素数作反例。

## 6. 接入 (336)

沿用上述 GRH 原文，使用处只有 [BLEND §2](BLEND.md) 的既有删除及 [REPORT §3.2](REPORT.md) 明列可选增加的原域；本节不增加任何 $L$ 函数。给 (336) 未付的每个类型一份 $s_{ip}$，$0\le s_{ip}\le\chi_{ip}$，正份额限 $\log D>X^4$。对每颗分别取 $\max_i s_{ip}L_{ip}$、$\max_i s_{ip}J_{ip}$，按 $D$ 合计为 $A_D,B_D$。若这些数给 $Z_m\le1$，可在 (336) 中用 $\chi_{ip}-s_{ip}$ 代替原上限，在 (337) **之外**另加范数
$$
       \sqrt2(4/X^8)^{1/(2m)}\le 2 X^{-4/m}<2^{-200}.             \tag{643}
$$
因为任一面板中按实际目标、实际见证取出的比例满足 (634)。另可先按 (389) 抽去不交的份额，另付 $2/X^4$。原四个 $t_c$ 的余量足够，不将该范数用在 (9)。对只希望逐窗检验的情况，在 $2^j\le D<2^{j+1}$ 取 $Z_m$ 的限制和至多 $1/(j(j+1))$ 也充分。对 $h=g$ 这仅需在该窗
$$
        \sum_D A_D^{1+2/(m-1)}/D
        \le \frac{3\, F(2^j)^{2/(m-1)}}{4j(j+1)} .
$$
对含有 $t>X^4$ 的窗，$F$ 在全窗非降。这个充分条件并不需要未取整的 $I(r)$。它仍是需要证明的无界算术约束。

若 $m$ 随尺度变化，可对 $e^{X_m^4}<D\le e^{X_{m+1}^4}$ 分别要求 (634) 的 $Z_m\le1$，只取 $m\ge3$。每段仍在同一历史使用三角不等式。这里 $X_{m+1}>X_m$ 对 $m\ge3$，且 $X_3=X_2$。由 $X_m\ge 2^{m(100+m)}$，各段的 (643) 总和小于 $2^{-300}$。故能把要求的次数渐近降至 1 的**上方**，并没有得到一次矩条件。

上面所有 $Z_m$ 检验都可按每个有限截断分别选份额。若全表使用固定规则，只要对每个 $D$ 枚举 $p\mid(9^D-1,25^D-1)$ 且 $[h_p,g_p]=D$ 的惰性素数即可定义两和，再在正和中取极限。本篇没有给出这样的无界验证，也没有把 $e^{X_m^4}$ 以前的任务视作可行计算。

## 7. 检验

[avgcheck.py](code/avgcheck.py) 用有理数核 (640)–(642) 的常数间隔，及 §5 将 $\sqrt a$ 放大为 $a$、取 $a=2^{30}$ 后的两个余量。该两式的右端次数 1000，左端各项非负而次数至多 4，故覆盖更大的 $a$。对 UNIFORM §4 的七颗大 $k$ 真素数在 parity 10、目标 4 核 (635) 的 56 个投影。对 $7<p\le500$ 的惰性素数、$q=5,7,11,13,17,\ r\le15$，四个 parity 取 0 或 $3^{c_1}+5^{c_2}$，无解者不计。用实际单颗各约数的最紧 $R,L$（分别为缩放的最大值、二次矩平方根）检验 (637) 的有序对。580 对的 1932 个公用投影含同颗重复 350 次。若 $f$ 为两整数命中数表相乘后按模 $d$ 归并的格和，则需验
$$
 \left(\frac{d (r,r')^2\sum f^2}{D^2 (D')^2}\right)^2
       \le (R_p^2 L_p^2)(R_{p'}^2 L_{p'}^2).
$$
另取 $D=21,35,105$ 的真实命中表和人造同方向表，在模 3、5 的两个低位分别用最大密度 $6/5,5/4$，后一次依赖前一次。只核 (638)–(639) 有限代数，放大倍数 $1,2,9,50$，$m=2,3,5,9$，权可任取正值。160 次 (638)，800 次 (639)，其中 48 次确实需要主项以外的误差。

**诊断（HEURISTIC）**。特意取远低于 (634) 起点的实算表，检验 $Z_m$ 对次数及重数的敏感度。用 [RARE §1](RARE.md) 的 $10^7<p\le2^{39},C\ge33$，限 $D>300001$，允许两种目标，逐颗取两个类型的最大系数，份额 1。未作任何 GRH 删除。用 long double 给示数，$Z_3$ 重复项列是该子表中至少两颗共享阶的**整阶**贡献。末列改用两个系数都等于 $D/H_p$。

|$C$ 下限|颗数|不同阶|重复阶|$Z_2$|$Z_3$|$Z_5$|$Z_3$ 重复项|旧权 $Z_3$|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|33|3241980|3240433|1546|.00005809|.00042125|.00175584|.00000180|.00125881|
|129|197566|197538|28|.00003633|.00010243|.00037702|.0000000164|.00070135|
|513|12360|12360|0|.00000126|.00001856|.00007527|0|.00003420|

这些样本有很少的重复阶；去掉 $C$ 下限、增加 $p$ 或固定 $D$ 改变统计口径后都不能照推。特别是这些小值不能支付所测前缀的真实账单。

~~~sh
python3 -I -B -S code/avgcheck.py | cmp - code/receipts/avgcheck.txt
python3 -I -B -S code/threshold.py | cmp - code/receipts/threshold.txt
# 按 RARE 重放过 0 至 256 块的 rare.sh 后
bash code/avgdata.sh 0 256
cmp .work/avgdata0_256.txt code/receipts/avgdata0_256.txt
~~~
