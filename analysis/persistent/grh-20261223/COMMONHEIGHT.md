# 按真阶和完整 top 幂同时计共同指标的上端

## 1. 对远段左边的替换（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本篇给 [REPORT (3682)](REPORT.md) 的**远段左边**一个替换，另计 $2^{-46}$。所有新增项只在 (3721) 调用第一族 $(1,1,1)$，即 $\zeta_{\mathbb Q}$ 的 RH。证明独立于 LOGSPLIT (1144) 及原 (3507) 右端。若接回完整反证，须另核此前各笔付款、其各自用域以及余量，见 [CORRECTION](CORRECTION.md) 和 [USEFIELDS](USEFIELDS.md)。这里不宣称已证 (3682) 或 $\mathrm{GRH}\Rightarrow(\mathrm N)$。

取原 [D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md)、schedule C、同一份新旧全体历史。任取有限面板、固定 parity 和每颗一次给定的目标。$p$ 取 $p>2^{256},\ p\equiv3\bmod4$ 的素数，$\lambda=\ln p$，$\lg$ 以 2 为底。$(u,v)$ 表示 gcd，$[u,v]$ 表示 lcm，$\tau$ 表示约数数目。沿用 [REPORT §3.1.1](REPORT.md) 的 $A,B,P=AB,z,\delta_\ell,I,\kappa_q,\Gamma_p$，特别是 $I(d)=\prod_{\ell\mid d}(1-\delta_\ell)^{-1}$，积遍素因子，$\kappa_q\le4/3$。置
$$
 \begin{gathered}
 j=\lfloor\lg p\rfloor,\quad X=2^j,\quad M=(p-1)/2,\quad
 h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,\quad n=(h,g),\\
 D=[h,g],\quad C=M/D,\quad k=D/n,\quad q=P^+(D),\quad
 a=v_q(D),\quad Q=q^a,\quad r=D/Q,\quad K=\kappa_q I(r),\\
 b=\lfloor\lg D\rfloor,\quad i=\lfloor\lg Q\rfloor,\quad
 Y=2^b,\quad U=2^i,\quad R=2Y/U,\quad L=b+2,\quad
 \theta=\sqrt{I(r)\tau(r)} .
 \end{gathered}                                                     \tag{3720}
$$
这里的 $Q$ 总是最大素因子 $q$ 的完整幂。$r<R,\ 1\le a\le i\le b$。以下新付款只取 $b\ge256$，未达到时保留原逐颗价格。

### 1.1 本轮比例的一部分用平方价

令 $x=U^{1/a},\ x'=(2U)^{1/a}$。在如下最小值中，第三项只在 $i\ge16a$ 时参加。
$$
 \begin{split}
 Z&=\min\left\{x',\ 1+x'-x,\
                \frac{x'-x+.9(x')^{3/4}}{.69 i/a}\right\},\\
 S&=\min\{Y^{1/3},\ R^{1/3} Z^{2/3},\ \sqrt{RZ}\}.
 \end{split}                                                       \tag{3721}
$$
$Z$ 界住 $U\le q^a<2U$ 的全部奇素数 $q$ 的个数。前两项直接数整数，第三项对 $\psi(x')-\psi(x)$ 用 [DYADIC (121)](DYADIC.md) 的 $|\psi(t)-t|\le .45t^{3/4}$，只在 $t\ge2^{16}$ 使用 $\zeta_{\mathbb Q}$ 的 RH。端点不可能等于奇素数。也可在同一 $(i,a)$ 上统一改用确切个数。

定义四个高度，最后一个只在 $b\ge2304$ 时使用。
$$
 \begin{split}
 T_0&=2^{57}a^2L^3\sqrt{RS},\qquad
 T_1=2^{28}\sqrt a\,L R^{1/8}Y^{1/3},\\
 T_\Gamma&=2^{56}a^2L^6\sqrt{R Y^{1/4}\sqrt{Z/U}},\qquad
 T_F=2^{57}a^2L^7 R^{3/4}Z^{1/4}.
 \end{split}                                                       \tag{3722}
$$
对零目标取 $\nu=0,\ \Gamma_{p,0}=1$，非零取 $\nu=1,\ \Gamma_{p,1}=\Gamma_p$。先设
$$
 \begin{split}
 w_*&=\max\{\min(1,\lambda/(\theta T_0)),\
                        \mathbf1_{\lambda\ge\theta T_1}\},\\
 w_{p,\nu}'&=\begin{cases}
 w_*,&\Gamma_{p,\nu}=1,\\
 \min(w_*,\lambda/(\theta T_\Gamma)),&\Gamma_{p,\nu}>1,
 \end{cases}\\
 w_{p,\nu}&=\begin{cases}
 w_{p,\nu}',&b<2304,\\
 \max\{w_{p,\nu}',\min(1,\lambda/T_F)\},&b\ge2304 .
 \end{cases}
 \end{split}                                                       \tag{3723}
$$
对每颗实际目标，记 $\tau_p$ 为本轮条件命中比例。用 (12) 的范数 $\|V\|^2=\sum_q\kappa_q\,\mathbf E_{P_{q^-}} V_q^2$。对任一选出的子表，§2 证明
$$
 \boxed{\quad\left\|\left(\sum_{p:q_p=q}w_{p,\nu_p}\tau_p\right)_q
                           \right\|<2^{-47}.\quad}                  \tag{3724}
$$
允许不同素数使用不同支。该式在每个 $q$ 上包含全部有序交叉和自项。

### 1.2 剩余部分的两笔一次价

对 $\Gamma_{p,\nu}=1$ 还可用同核包直接支付一部分。令
$$
 \begin{split}
 T_2&=2^{25}L Y^{2/5},\\
 v_{p,\nu}&=\mathbf1_{\Gamma_{p,\nu}=1,\,\lambda\ge T_2}
                   \min\{1,\lambda/(I(r)T_2)\},\\
 u_{p,\nu}&=w_{p,\nu}+(1-w_{p,\nu})v_{p,\nu}.
 \end{split}                                                       \tag{3725}
$$
对非零目标，用 $E$ 表示两个完整陪集内和为目标的有序对数。令 $E_*$ 为以下可用项的最小值，第二项只在 $\lambda\ge100L^2$ 时使用。
$$
 \begin{split}
 E_*&=\min\{\min(h,g),\ 2^{17}L^6D/\lambda^2\},\\
 W_p&=\max\left\{\frac gh,\frac hg,\
       \frac UZ\frac gh\mathbf1_{Q\mid h},\
       \frac UZ\frac hg\mathbf1_{Q\mid g}\right\},\\
 d_p&=\frac{\lambda}{2^{60}L^8}
                  \max\{\sqrt{U/Z}, W_p/K\}.
 \end{split}                                                       \tag{3726}
$$
本篇的 $W_p$ 只在这笔一次价使用。§3 证明 $E\le E_*$，并且对任一实际子表
$$
 \sum_p5K\,v_{p,\nu_p}\,\mu_p<2^{-62},\qquad
 \sum_p\frac{5K d_p}{hg}<2^{-60}.                                  \tag{3727}
$$
$\mu_p$ 表示整周期命中率。

### 1.3 与原剩余输入的关系

用 [GAPCOVER (2493)](GAPCOVER.md) 的未付类型及 [ENVELOPE (2742)](ENVELOPE.md) 的记号，写
$$
 f_{0p}=C\mathbf1_{C^6>X},\qquad
 f_{1p}=\frac{2.1M}{(hg)^{2/3}}\mathbf1_{P^2>MX^{3z},\,A>2.1X^z}.
$$
在 $b\ge256$ 定义
$$
 \begin{split}
 \widehat f_{0p}&=(1-u_{p,0}) f_{0p},\\
 \widehat f_{1p}&=\left[(1-u_{p,1})\min\left(f_{1p},\frac{M E_*}{hg}\right)
                                       -\frac{M d_p}{hg}\right]_+ .
 \end{split}                                                       \tag{3728}
$$
其余 $b$ 取 $\widehat f_{\nu p}=f_{\nu p}$。若 $L_j(C)$ 是已另付的逐颗扣除量，原远段左边的每个非负项可作以下替换。
$$
 \boxed{\quad
 \frac{5K}{M}\,[\max(f_{0p},f_{1p})-L_j(C)]_+
 \quad\longmapsto\quad
 \frac{5K}{M}\,[\max(\widehat f_{0p},\widehat f_{1p})-L_j(C)]_+ .
 \quad}                                                            \tag{3729}
$$
全表共需额外余量 $2^{-46}$。该结论也可令 $L_j(C)=0$ 单用，或换用其付款已另核的非负逐颗扣除量。证明见 §4。

## 2. 平方价的证明

### 2.1 同一 top 上的行和

固定 $(b,i,a)$。在这一节所有和只取该组有限面板，另行声明的全体整数和除外。把每类实际目标同阶合并成
$$
 X_D=\sum_{p:D_p=D}\frac{w_{p,\nu_p}\Gamma_{p,\nu_p}}D.
$$
在固定 $q$ 上，$D$ 与 $r$ 一一对应。由 [PRICE (46)](PRICE.md)、[UNIFORM (173)](UNIFORM.md)，如 [KERNELPRICE §2.1](KERNELPRICE.md)，该轮二阶矩至多
$$
 \sum_{r,r'} X_{Qr}X_{Qr'} I([r,r'])(r,r').
$$
这里 inflation 只作用在两颗先前支撑的并集上，没有为子表另起历史。对称矩阵的第 $r$ 行和至多
$$
 \sum_{d\mid r}\varphi(d) I(r)\sum_{m\le R/d} I(m)
 \le RL I(r)\tau(r).
$$
第一步用 $(r,r')=\sum_{d\mid r,r'}\varphi(d)$，在 $r'=dm$ 处有 $I([r,r'])\le I(r)I(m)$。第二步用 $I(m)\le\tau(m)$ 和 $\sum_{m\le t}\tau(m)\le t(1+\ln t)$。用 $2xy\le x^2+y^2$，乘 $\kappa_q$ 并对 $q$ 求和，本组平方范数满足
$$
             \mathcal N_{bia}^2\le\frac43 RL\sum_D\theta^2 X_D^2.
                                                                    \tag{3730}
$$

### 2.2 同阶的对数和与同时很高的素数

记 $A_D=\sum_{p:D_p=D}\lambda/D$。如 [HEIGHTFOUR §1](HEIGHTFOUR.md) 和 [RATIOPRICE §2](RATIOPRICE.md)，在基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 [P-NTAIL-360 (M2)](../n-tail-20261213/NATIVE_CLIP.md) 取辅助阶均为 $D$。所需整除是
$D A_D\le\ln\gcd(9^D-1,25^D-1)$，无需 $h=g$。得到
$$
 \#\{D:A_D\ge s\}\le44^4/s^4\quad(s>0),\qquad
 \sum_D A_D\le1000\min(\sqrt Y,\ Z\sqrt R).                          \tag{3731}
$$
第二项对每个 $Q$ 用 (M2) 的倍数版本，也见 [HEIGHTFOUR (3021)](HEIGHTFOUR.md)。具体地，固定 $Q$，在 (M2) 第三式证明中把整数集的每个元素乘 $Q$，则差距和与归一化分母同乘 $Q$，故和至多 $1000\sqrt{Y/Q}$。$Y/Q<1$ 时至多 $r=1$，直接用 $A_D\le4$ 即够。最后数 $Q$ 用 (3721)。

若 $\sum_D A_D\le H,\ H>0$，则对 $s=192 H^{-1/3}$ 有
$$
 \sum_D A_D^2\le sH+2\cdot44^4/s^2\le 2^9H^{2/3}.
$$
其中高于 $s$ 的部分用 $s^2$ 乘尾频再加 $\int_s^\infty 2t\cdot44^4 t^{-4}\,dt$。按 (3731) 降序第 $m$ 项还至多 $44m^{-1/4}$，项数至多 $RZ$。结合这三种界得到
$$
                  \sum_D A_D^2\le 2^{16} S .                         \tag{3732}
$$

对 $T\ge100\ln(200Y)$ 令 $A_D(T)$ 只计 $\lambda\ge T$ 的素数。把同态 $(u,v)\mapsto9^u25^v\bmod p$ 的核相同者放在同一包中。每个核的指数恰是 $D<2Y$，因为两底数在循环群中生成阶为 $[h,g]$ 的群。各包互不相交，包中素数不除 15，非空包的对数和至少为 $T$。用 [PACKETWIDTH (3690)](PACKETWIDTH.md)，取指数上界 $2Y\ge10^6$，得到
$$
 \begin{split}
 \sum_D A_D(T)&\le 32\cdot10^{54} L Y^4/T^9,\\
 \sum_D A_D(T)^2&\le2^{133} L^{2/3}Y^{8/3}/T^6 .
 \end{split}                                                       \tag{3733}
$$
确实 (3690) 的包总质量上界是 $10^{49}T(2Y/T^2)^5\ln(2Y)\le10^{54}LT(2Y/T^2)^5$。除以 $Y$，再用上面的 $2^9H^{2/3}$ 和 $32\cdot10^{54}<2^{185}$。两个 $T_1,T_2$ 都大于 $100\ln(200Y)$，因为 $\ln(200Y)<2L$。

### 2.3 非零目标超过一单位的部分

由 $hg=D^2/k$ 及 [UNIFORM (173)](UNIFORM.md)，有
$$
 \frac{\Gamma_p}D\le\frac1D+
         \frac{3\mathbf1_{hg<4D^{3/2}}}{(hg)^{2/3}} .                \tag{3734}
$$
当 $\Gamma_p>1$ 时，$k^2/D>1/16$，所以向上取整后可用 $41+16^{1/3}<48$。设
$$
 B_D^*=\sum_{p:D_p=D,\,hg<4D^{3/2}}\frac{\lambda}{(hg)^{2/3}},
 \qquad m_{hg}=\sum_{p:(h_p,g_p)=(h,g),\,hg<4D_p^{3/2}}\lambda .
$$
有 $\sum_g m_{hg}\le h\ln9,\ \sum_h m_{hg}\le g\ln25$，因为行内素数均整除 $9^h-1$，列内均整除 $25^g-1$。于是 $m_{hg}\le c_*\sqrt{hg}$，其中 $c_*=\sqrt{\ln9\ln25}<3$。

取 [HEIGHTFOUR (3012)](HEIGHTFOUR.md) 的积性函数 $F(1)=1,\ F(\ell^e)=\sqrt{e+1}+\sqrt e$。由 $\sum_{[h,g]=D}1/(F(h)F(g))=1$，用 Cauchy 得
$$
 \begin{split}
 \sum_D(B_D^*)^2
 &\le c_*\sum_{h,g}\frac{m_{hg}F(h)F(g)}{(hg)^{5/6}}\\
 &\le2 c_* Y^{1/4}\sum_{h,g}\frac{m_{hg}F(h)F(g)}{hg}
 \le2^7\sqrt{a+1}\,L^6 Y^{1/4}\sqrt{Z/U}.
 \end{split}                                                       \tag{3735}
$$
中间一步用 $hg<4(2Y)^{3/2}<16Y^{3/2}$。末步中至少一轴含完整 $Q$。例如 $Q\mid h$ 时 $h=Qs,\ (s,q)=1,\ s<R$，从而
$$
 \sum_{h:\,\exists\, Q\mid h}\frac{F(h)^2}{h}
 \le4(a+1)\frac ZU L^6,\qquad
 \sum_{g<2Y}\frac{F(g)^2}{g}\le L^6 .
$$
第一和只对本组可出现的 $h$。这里 $F(s)^2\le\tau_6(s)$，$\tau_d$ 计有序 $d$ 因子分解，因为 $4e+2\le\binom{e+5}5$ 对 $e\ge1$ 成立。调和和用 $(1+\ln(2Y))^6\le L^6$。在 $m_{hg}$ 测度上用 Cauchy 并代入行和、列和，$Q\mid g$ 也同样计入，常数至多 $8c_*^2<2^7$。

### 2.4 不逐颗损失 $\theta$ 的一支

在 $b\ge2304$ 用 [HEIGHTFOUR (3011)](HEIGHTFOUR.md)，
$\|A\|_4\le44(b+1)^{1/4}$，$\|B^*\|_4\le2^{48}Y^{-1/48}\le1$。同时
$$
 \sum_D\theta^4\le Z\sum_{r<R}\tau(r)^4\le ZR L^{15}.
$$
确实 $(e+1)^4\le\binom{e+15}{15}$，比较相邻比 $(1+1/(e+1))^4\le1+15/(e+1)$ 即得。由 $\tau(r)^4\le\tau_{16}(r)$ 数前十五个因子后对最后一个取整。于是
$$
 \sum_D\theta^2(A_D+3B_D^*)^2
 \le 2(44^2\sqrt{b+1}+9)\sqrt{ZR}\,L^{15/2}
 \le2^{12}L^8\sqrt{ZR}.                                             \tag{3736}
$$

### 2.5 所有窗和完整幂一起求和

按 (3723) 逐项取上界，有
$$
 \theta X_D\le\frac{A_D}{T_0}+\frac{A_D(T_1)}{T_1}
                 +\frac{3B_D^*}{T_\Gamma}
                 +\frac{\theta(A_D+3B_D^*)}{T_F}.                    \tag{3737}
$$
最后一项在 $b<2304$ 时略去。第二项用 $\theta\ge1$，只有 $\lambda\ge\theta T_1$ 的付款才由该项承接。若 $\Gamma_{p,\nu}=1$，前面两项已足以处理 $w'_{p,\nu}$，否则在 (3734) 的第二项上用 $w'_{p,\nu}\le\lambda/(\theta T_\Gamma)$。因此没有把零目标也按大于 1 的价格计算。

把 (3737) 各项分别平方、对 $D$ 求和、乘 $RL$，按 (3732)、(3733)、(3735)、(3736) 依次至多为 $a^{-4}$ 乘下列四个数
$$
 2^{-98} L^{-5},\qquad 2^{-91}L^{-19/3},\qquad
 2^{-101}L^{-9/2},\qquad 2^{-102}L^{-5}.
$$
第三项用 $\sqrt{a+1}\le\sqrt L$。四者之和小于 $2^{-90}L^{-9/2}$，由四项 Cauchy 和 (3730) 得
$$
             \mathcal N_{bia}^2\le2^{-87}a^{-4}L^{-9/2}.            \tag{3738}
$$
对同一 $q$，给定 $a$ 则 $i$ 唯一，故跨组 Cauchy 权 $(ab)^{-2}$ 的和至多 $2/255<2^{-6}$。对 $q$ 总和后再按组用 (3738)，余下
$$
 \sum_{b\ge256}\sum_{a=1}^b\sum_{i=a}^b
            (ab)^2 a^{-4}L^{-9/2}
 \le2\sum_{b\ge256}b^{-3/2}\le4/\sqrt{255}<1/2 .
$$
全表平方范数小于 $2^{-94}$，证得 (3724)。

## 3. 两笔一次价的证明

### 3.1 同核包的整周期价格

若 $\Gamma_{p,\nu}=1$，则 $\mu_p\le1/D$，零型由核大小，非零型由 [UNIFORM (173)](UNIFORM.md) 在条件模数 1 的平方价。此处**合并同一个 $b$ 的所有 $q$**。对 $T_2$ 用 (3733) 第一行的原证明，按指数 $D<2Y$ 的全体核打包，得到
$$
 \sum_{p:\,b}5K v_{p,\nu_p}\mu_p
 \le\frac7{T_2}\sum_D A_D(T_2)
 \le\frac{7\cdot32\cdot10^{54} L Y^4}{T_2^{10}}
 <2^{-62}L^{-9}.                                                    \tag{3739}
$$
即使 $\Gamma_{p,\nu_p}>1$ 时本式不给任何折扣，也没有漏计 $v_{p,\nu_p}$，因为此时它等于零。

### 3.2 非零和的逐颗计数

在 $\lambda\ge100L^2$ 时用 [RATIOHEIGHT (1548)–(1550)](RATIOHEIGHT.md)，在该文的符号上加撇以免混淆，取
$$
 k'=1+\lfloor(\lg n)/4\rfloor,\qquad q'=16k'.
$$
有 $k'\le L,\ \binom{q'}{k'}\ge16^{k'}>n$，$j\ge\lambda\ge100(k')^2$，且 $j<4D$ 源自 $p\mid9^h-1$。按 (1548) 有
$$
 L'\ge .47j/(k')^2,\qquad U'V'\ge j^2/(80(k')^4),\qquad k'V'\le j .
$$
(1549) 的 $g_3(V')\le1+(1+\lg j)/2\le L$。取出两侧的线后按中央线数计，用 $r'\le32k'$ 得
$$
 W(U',V')\le32k'(32k'+L)\le1056L^2,\qquad
 E\le\frac{D W(U',V')}{U'V'}\le\frac{2^{17}L^6D}{\lambda^2}.          \tag{3740}
$$
若没有两侧线可取，直接数中央线即可。$\mu_p=E/(hg)$，且给定一轴时另一轴至多有一个取值，故总可取 $E\le\min(h,g)$。

### 3.3 行与列只对实际阶收费

以下 $m_{hg}$ 改取本组所有素数的对数和，不再要求 $hg<4D^{3/2}$。沿用 §2.3 的两条行列不等式。首先
$$
                  \sum_{p:\,b,i,a}\frac{\lambda W_p}{hg}
                       \le 2(\ln 9+\ln25)L <12L .                  \tag{3741}
$$
例如 $g/h$ 一项至多 $(\ln9)\sum_{h<2Y}1/h$。带 $Q\mid h$ 的一项，只需对可能的 $h$ 计 $1/h$。和至多 $(Z/U)L$，恰可抵消 $U/Z$。另两项换为 $g$。

其次，在 $Q\mid h$ 时 $I(r)\le I(h/Q)I(g)$。对当前各素数以 $\lambda$ 为测度用 Cauchy，第一因子的平方至多
$$
  (\ln9)\sum_{Q}\sum_{s<R}\frac{I(s)^2}{Qs}
         \le(\ln9)(Z/U)L^4 .
$$
这里对本组实际可能的 $Q$ 求和，同一个 $h$ 的 $Q$ 就是其最大素因子的完整幂。用了 $I(s)^2\le\tau_4(s)$。第二因子的平方至多 $(\ln25)L^4$。对 $Q\mid g$ 同样计入后，
$$
 \sum_{p:\,b,i,a}\frac{\lambda K}{hg}\sqrt{U/Z}
           \le \frac83 c_* L^4 \le 16 L^4 .                         \tag{3742}
$$
故本组 $\sum 5K d_p/(hg)$ 小于 $140\cdot2^{-60} L^{-4}$。对 $b\ge256$，组数至多 $b^2$，$\sum b^{-2}\le1/255$，得到 (3727)。这里没有把不同真阶的同一个 $h$ 或 $g$ 各自当成占满一行或一列。

## 4. 在原历史上的衔接

令 $0\le F_{\rm test}\le5,\ \|F_{\rm test}\|=1$ 为首次越过 $1/25$ 时采用的原检验函数。给定面板和实际目标，本轮未付命中比例的和按 $w$ 及其余比例线性拆开。已归入其它组的素数仍在完整历史内。由 (3724) 和 Cauchy，$w$ 部分的内积小于 $2^{-47}$。其余中 $v$ 部分按原 [BARE §2.2](BARE.md) 的一次价，每颗至多 $5K v\mu_p$。余下比例为 $(1-w)(1-v)=1-u$。

[GAPCOVER (2491)–(2494)](GAPCOVER.md) 付款后，以下三类才需付剩余价。

* 零型，只在 $C^6>X$ 需付 $1/D$。按 (3728) 第一行。
* 非零型且 $10000P^2\le M$，也只在 $C^6>X$ 需付 $1/D$。因 $P=C^2 k,\ M=CD$，有 $10000C^3 k^2\le D$，所以 $\Gamma_p=1$，$u_{p,1}=u_{p,0}$。仍按第一行。
* 其余非零型只在 $P^2>MX^{3z},\ A>2.1X^z$ 需付。此时 $\mu_p\le\min\{2.1/(hg)^{2/3}, E_* /(hg)\}$。按 (3728) 第二行及 (3727) 第二笔付，逐颗放宽到正部。

每颗只有一个实际目标。再减去此前已另付的 $L_j(C)$ 时，只需用 $x\le y+[x-y]_+$ 对 $x,y\ge0$，分别取 $x=\max(\widehat f_{0p},\widehat f_{1p})$ 和 $y=L_j(C)$。这就证明 (3729)。新增总价
$$
                       2^{-47}+2^{-62}+2^{-60}<2^{-46}.             \tag{3743}
$$
没有重算已付项的分裂计数，或假设各个分裂误差能独立达到极值。原判据对本轮并集的上界仍用逐颗比例之和，不需要为同一颗的两个比例生成独立事件。

## 5. 明确覆盖的区域和仍未覆盖的部分

### 5.1 所有非零和

若
$$
          \lambda\ \ge\ 2^{26} L^5 D^{1/3}(Z/U)^{1/6},               \tag{3744}
$$
则 $\widehat f_{1p}=0$。事实上实际 $Z\ge1,\ U\le D$，故 (3740) 已适用。立方后由 $2^{78}L^{15}\ge2^{77}L^{14}$，得到 $E_*\le d_p$。在 $b\ge256$ 的 (3744) 内总有 $10000P^2>M$，因为 $\lambda> 3\ln D+2$ 给出 $M>D^3,\ C>D^2$。所以 (3744) 的非零目标无需再由 $\widehat f_{0p}$ 兜底。这个区域只用 (3727) 的第二笔付款。

### 5.2 两种目标同时消失

令 $\sigma=\ln Q/\ln D\in(0,1]$，定义
$$
 \begin{split}
 \gamma_0&=\min\left\{
   \frac23-\frac{\sigma}2,\
   \frac{2(1-\sigma)}3+\frac{\sigma}{3a},\
   \frac{3(1-\sigma)}4+\frac{\sigma}{4a},\
   \frac13+\frac{1-\sigma}8\right\},\\
 \gamma&=\min(2/5,\gamma_0).
 \end{split}                                                       \tag{3745}
$$
有逐颗充分条件
$$
 \boxed{\quad\lambda\ge2^{65}a^2L^6\theta\,D^\gamma
       \quad\Longrightarrow\quad \widehat f_{0p}=\widehat f_{1p}=0 .
       \quad}                                                       \tag{3746}
$$
若 $\gamma=2/5$，用 $\theta\ge I(r)$、(3725) 和 (3744)。若用 $\gamma_0$，先由 $R\le4D^{1-\sigma},\ U\ge Q/2,\ Z\le 2D^{\sigma/a}$ 写出 (3722) 中 $\min(T_0,T_1)$ 的四支，即至多 $2^{65}a^2L^6D^{\gamma_0}$。若 $\sigma<4/9$，四个指数均大于 $1/3$，故再用 (3744)。若 $\sigma\ge4/9$，$T_\Gamma$ 的相应指数为
$$
 \gamma_\Gamma=5/8-3\sigma/4+\sigma/(4a)\le\gamma_0 .
$$
确实四支减去它分别为 $1/24+\sigma(1-1/a)/4,\ 1/24+\sigma(1+1/a)/12,\ 1/8,\ -1/6+\sigma(5/8-1/(4a))$，全都非负，常数同样至多 $2^{65}a^2 L^6$。所以 $w_{p,0}=w_{p,1}=1$。

若只用幂次，有一个统一显式下端。对每个整数 $m\ge4$，
$$
 b\ge2^{8m},\qquad \ln p\ge D^{\gamma+1/m}
             \quad\Longrightarrow\quad\widehat f_{0p}=\widehat f_{1p}=0 .
                                                                    \tag{3747}
$$
对 $\tau(r)$ 以素数 $2^{4m}$ 为界，小素数每个至多给 $L$，大素数按重数总数至多 $b/(4m)$，故
$\lg\theta\le\lg\tau(r)\le2^{4m}\lg L+b/(4m)\le b/(2m)$。又 $65+8\lg L\le b/(2m)$。两处在 $b=2^{8m}$ 用 $\lg L\le8m+1$，即 $4m(8m+1)\le 2^{4m}$ 及 $2m(73+64m)\le2^{8m}$，从 $m=4$ 起两式均由右边增长得更快。随后用 $(\lg L)/b$ 递减即可。

|$\sigma$|$a=1$|$a=2$|$a=4$|$a=16$|
|---|---:|---:|---:|---:|
|$1/2$|$19/48$|$19/48$|$3/8$|$11/32$|
|$1$|$1/6$|$1/8$|$1/16$|$1/64$|

两个表都只比较指数函数。精确 $\sigma=1/2$ 会给 $D=Q^2$，与 $q^a\Vert D$ 冲突，真素数须代回实际比值。上表是 (3745) 的 $\gamma$，需要 (3746) 的因子或 (3747) 的附加指数。例如 $D=q^2$ 时可以把下端大幅提前，$b\ge4096$ 及 $\ln p\ge D^{.15}$ 就够。此时 $r=1,\ R=2,\ Z\le(2Y)^{1/2}$，故 $T_0\le2^{60}L^3 D^{1/8},\ T_\Gamma\le2^{60}L^6$。在 $b=4096$ 代入 $\lg L\le13$ 即分别有 $60+3\lg L\le b/40,\ 60+6\lg L\le.15b$，然后仍用单调性。

### 5.3 范围限制

(3745) 第一支是 [RATIOPRICE (473)](RATIOPRICE.md) 在辅助阶均为 $D$ 且局部价为一单位时对应的 $D^{2/3}/\sqrt Q$ 幂形，完整 $Q$ 的使用见 [TOPPOWER (527)](TOPPOWER.md)。第二、三支额外利用 $D$ 中完整幂的个数及倍数界，第四支用 (3690) 对所有同核包合计后再作平方价。第一支本身不算新的幂次结果。非零目标的 (3744) 通过两个真阶的行列和直接合计 (1550)，不要求对每一阶比单列价格。

对于 $C$ 只和 $X^{1/4}$ 同量级而 $D$ 仍是 $X$ 的固定正幂的区域，通常 $\ln p$ 远小于上述整颗删除高度。此时 (3728) 仍可扣一部分，但没有证明剩下的真素数级数满足预算。本篇也不声称这些区域内存在任意多真实素数。

## 6. 只在零目标保留实际共同方向

这里把 §5 的同时删除范围继续扩大，仍在 $2^{-46}$ 内。限制 $b\ge256,\ 10000P^2>M$，只对零型作下列改变。令
$$
 \begin{gathered}
 \eta=I(r)\sqrt{\tau(r)},\qquad
 T_3=2^{60}a^2L^3\min\{R^{1/4}Y^{1/4},\ R^{1/2}Z^{1/2}\},\qquad
 T_4=2^{27}aL R^{1/22}Y^{4/11},\\
 \boxed{\quad
 u_{p,0}^{+}=\max\left\{u_{p,0},\
           \min(1,\lambda/(\eta T_3)),\
           \mathbf1_{\lambda\ge T_4}\min(1,\lambda/(\eta T_4))\right\}.
 \quad}                                                            \tag{3748}
$$
在 (3728) 第一行及其后的 (3729) 用 $u_{p,0}^{+}$ 替代 $u_{p,0}$，其余全不变。$10000P^2\le M$ 时之所以保留原值，是因为 §4 的第二类非零目标也会借用第一行的价格。

### 6.1 每条投影线只收一次相容素数总量

固定 $(b,i,a)$ 及当前 $q$，写
$$
 \Lambda_p=\{(u,v)\in\mathbb Z^2:9^{Qu}\equiv25^{Qv}\pmod p\}.
$$
它的指数为 $r$。对 $e\mid r$，$\Lambda_p$ 投影到模 $e$ 的像是一条原始线 $\xi_p(e)$，即某个原始线性同余式的核。确实原群的 $Q$ 次幂像循环，阶恰为 $r$，两个坐标在这个循环群的指数连同 $r$ 的 gcd 为 1。换到 $(2x+c_1,2y+c_2)$ 后，零目标命中必须满足这条线的条件。

给任一非负权 $w_p$。按 [ALIGN (503)](ALIGN.md) 的展开，把相同 $(q,e,\xi)$ 的项合并，得到本组平方范数上界
$$
 \sum_{q,e,\xi}\kappa_q J_I(e)
    \left(\sum_{p:\,q_p=q,\, e\mid r_p,\,\xi_p(e)=\xi}
                 \frac{I(r_p)w_p}{D_p}\right)^2,\qquad
 J_I(e)=\sum_{d\mid e}\mu(e/d)d/I(d)\in[0,e].
$$
此处 $\mu$ 是 Möbius 函数。该展开不需要 (503) 后的见证条件。具体地，在共同低位模数 $d=(r,r')$ 上，两条原始线相交的点数为最大满足 $\xi_p(e)=\xi_{p'}(e)$ 的约数 $e\mid d$。局部把第一条线化为水平轴，交点数即第二个线性同余在该轴上解的数目，等于横坐标系数与模数的 gcd。所有相容投影恰为该最大约数的各因子。乘 inflation $I([r,r'])=I(r)I(r')/I(d)$ 后，交点数除以 $I(d)$ 至多等于交点数除以其自己的 $I$ 值。展开后者即可，低位交点数与 $1/(DD')$ 相乘来自两条线的 Haar 概率和两个新块各自的平均。符号不相容时实际比例为零。

对上述每个内和，$\Lambda_p$ 均包含于同一指数为 $e$ 的整格，即 $\xi$ 的原像。基线同前，用 [P-NTAIL-350 (L5)](../n-tail-20261213/SHORT_DIRECTIONS.md) 对相容的**全部**素数取一次界，有
$$
 \sum_{p:\,q,e,\xi}\frac{\lambda}{D_p}
        \le \frac{1000 Q R^{3/2}}{eY}\le\frac{4000\sqrt R}{e}.
$$
设所加的权至多 $\lambda/(\eta T)$。用 Cauchy 将内和的平方界为
$$
 \frac1{T^2}
   \left(\sum_{p:\,q,e,\xi}\frac{\lambda}{D_p}\right)
   \left(\sum_{p:\,q,e,\xi}\frac{\lambda}{D_p\tau(r_p)}\right).
$$
第一因子的 $1/e$ 抵消 $J_I(e)$，第二因子的每颗素数恰有 $\tau(r_p)$ 个投影。因而本组总平方范数至多
$$
                  2^{13}\frac{\sqrt R}{T^2}\sum_D A_D .
$$
取 $T_3$ 时用 (3731)，得到 $2^{-97}a^{-4}L^{-6}$。取 $T_4$ 时因 $\lambda\ge T_4>100\ln(200Y)$ 可把 $A_D$ 改为 $A_D(T_4)$，用 (3733) 第一行得到 $2^{-99}a^{-11}L^{-10}$。合并两者后本组至多 $2^{-95}a^{-4}L^{-9/2}$。如 (3738) 跨组 Cauchy，新增平方范数小于 $2^{-102}$。这是对正差 $u_{p,0}^{+}-u_{p,0}$ 的直接估计，因为该差至多两支相加。故 (3743) 再加 $2^{-51}$ 仍小于 $2^{-46}$。未对非零目标使用零线结构。

### 6.2 同时删除的新指数

写
$$
 \begin{split}
 \gamma_N&=\frac13-\frac{\sigma}6+\frac{\sigma}{6a},\\
 \gamma_{\rm line}&=\min\left\{\frac12-\frac{\sigma}4,\
       \frac{1-\sigma}2+\frac{\sigma}{2a},\
       \frac4{11}+\frac{1-\sigma}{22}\right\},\\
 \gamma_+&=\min\{\gamma,\max(\gamma_N,\gamma_{\rm line})\},\\
 \boxed{\quad \lambda\ge2^{65}a^2L^6\eta\,D^{\gamma_+}
        \quad\Longrightarrow\quad\widehat f_{0p}=\widehat f_{1p}=0
              \quad\text{采用 (3748) 时}.\quad}
 \end{split}                                                       \tag{3749}
$$
$\eta\ge\theta$。若取 $\gamma$，用 (3746)。否则前提保证 $\lambda>3\ln D+2$，所以投影付款可用。将 $R\le4D^{1-\sigma},\ Z\le2D^{\sigma/a},\ U\ge Q/2$ 代入 (3744) 和 (3748)，得到 $\gamma_N$ 与 $\gamma_{\rm line}$。常数分别至多 $2^{27}L^5$ 和 $2^{62}a^2L^3$。在 (3747) 也可把 $\gamma$ 改为 $\gamma_+$，因为 $\lg\eta\le(3/2)\lg\tau(r)\le3b/(4m)$，且 $65+8\lg L\le b/(4m)$ 在同一下端成立，用 $4m(73+64m)\le2^{8m}$。

|$\sigma$|$a=1$|$a=2$|$a=4$|$a=16$|
|---|---:|---:|---:|---:|
|$1/2$|$3/8$|$3/8$|$5/16$|$17/64$|
|$1$|$1/6$|$1/8$|$1/16$|$1/64$|

表中是 $\gamma_+$。例如 $\sigma=1/2,\ a=1$ 时，方向的作用是把 (3730) 中原先随 $R$ 增长的损失改用 $\sqrt R$ 乘一阶矩。这里所需的是相容素数的总量上界。

## 7. 重放与检验边界

在本篇目录运行

```sh
TMPDIR="$PWD/.work" python3 -I -B -S code/commonheight.py | cmp - code/receipts/commonheight.txt
```

[程序](code/commonheight.py) 和 [收据](code/receipts/commonheight.txt) 用整数、分数和有向整数根检验常数、两张指数表、(3740) 的 5000 组参数。对 $q<2^{19}$ 的 43389 个奇素数，指数 $1\le a\le12$ 共测 1404 个幂区间，其中 234 个启用 (3721) 的 $\psi$ 支。它们只作数值检验。

用 fibrekit 的全部 $7\le p<2^{18}$ 惰性素数共 11526 颗，按真阶逐行逐列验整除、同阶总量和 (3730) 的 71829 个有序交叉及自项。对 $p\le500$ 核 196 份 parity 纤维。对 $p<2^{12}$ 的同组同轮共 476 对，直接求两幂相等的线并核对 §6.1 的相容投影。283 对的公共模数大于 1，其中 62 对在该模数的方向不同。测试用的 $\lambda$ 上界为 $.694\,\operatorname{bitlength}(p^{64})/64$。这些小素数不在付款范围内，未用它们替代 $b\ge256$ 的证明或核包定理。
