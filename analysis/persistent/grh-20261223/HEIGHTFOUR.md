# 同时压低两个真阶的尾部费用

## 1. 两张四次矩表（P-GRH-109 续，PROVED）

本节不用零点假设。$p$ 取 $p>5,\ p\equiv3\bmod4$ 的素数，取任意子集也成立。用 [REPORT §3.1.1](REPORT.md) 的 $h,g,D=[h,g],q,r,k,\kappa,I$，$K=\kappa_q I(r)\le I(D)$。本篇临时用 $b=\lfloor\lg D\rfloor\ge1$，自然对数写 $\ln$。在同一个奇数 $D>1$ 上，把来自全部 $p$ 窗的对数质量分别按 (2998) 的两种分母归一化，
$$
 A_D=\sum_{p:D}\frac{\ln p}D,\qquad
 B_D=\sum_{p:D}\frac{\ln p}{(hg)^{2/3}} .                             \tag{3010}
$$
这些组都有限，因 $p\mid9^D-1$。$A_D$ 只在 $D$ 窗上估计，$B_D$ 可以给出全局界及衰减。以下 $\|\ \|_{\rho,b}$ 是 $2^b\le D<2^{b+1}$ 上的计数范数，省略 $b$ 即取全部奇数 $D>1$。
$$
 \boxed{\begin{split}
 \|A\|_{4,b}&\le44(b+1)^{1/4},\\
 \|B\|_4&\le2^{21},\qquad
 \|D^{1/96}B\|_4\le2^{29},\qquad
 \|D^{1/48}B\|_4\le2^{48}.
 \end{split}}                                                       \tag{3011}
$$
第一行直接用基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 [P-NTAIL-360 (M2)](../n-tail-20261213/NATIVE_CLIP.md) 第二式。和 [RATIOPRICE §2](RATIOPRICE.md) 一样，取两个辅助阶都为 $D$，因为 $D A_D\le\ln\gcd(9^D-1,25^D-1)$。降序第 $j$ 项至多 $44j^{-1/4}$，项数至多 $2^b$，调和和至多 $1+b\ln2$。这里不要求 $h=g$。

### 1.1 非零项的局部归一化

定义积性函数 $F(1)=1$，
$$
 F(\ell^e)=\sqrt{e+1}+\sqrt e,\qquad
 \sum_{[h,g]=D}\frac{1}{F(h)F(g)}=1 .                               \tag{3012}
$$
这里按全部正整数阶对求和，不事先限制命中。局部从 $0$ 至 $e$ 的倒数和等于 $\sqrt{e+1}$，平方后减去前一级的平方恰好为 1。这比先数阶比再用每个比的上界省掉一个与 $D$ 有关的因子。

令 $m_{hg}$ 为恰具此阶对的 $\ln p$ 之和，$c_*=\sqrt{\ln9\ln25}<3$。按固定行或固定列取乘积，
$$
 \sum_g m_{hg}\le h\ln9,\quad \sum_h m_{hg}\le g\ln25,\qquad
 m_{hg}\le c_*\sqrt{hg}.
$$
给 $3<\rho\le4,\ 0\le s<(\rho-3)/6$，有
$$
 \boxed{\ \sum_D D^s B_D^\rho
  \le c_*^\rho\prod_{\ell\ge3}
         \left(\sum_{e\ge0}
           \frac{(\sqrt{e+1}+\sqrt e)^{2\rho-2}}{\ell^{e(\rho/3-2s)}}\right)
  \le 3^\rho\left(1+\frac{1}{\rho/3-2s-1}\right)^{256}.\ }            \tag{3013}
$$
乘积只过奇素数。确实由 (3012) 的概率取凸函数 $x^\rho$，
$$
 B_D^\rho\le c_*^{\rho-1}
   \sum_{[h,g]=D} m_{hg}\frac{(F(h)F(g))^{\rho-1}}{(hg)^{(\rho+3)/6}} .
$$
乘 $D^s\le(hg)^s$ 后总和。在 $m_{hg}$ 测度上对两个单轴函数用 Cauchy，分别代入行和与列和；还原成同一个奇数级数，指数恰为 $\rho/3-2s$。最后 $F(\ell^e)^6\le(e+1)^8$，$e=1$ 直接核，$e\ge2$ 用 $64(e+1)^3$。又 $(e+1)^8\le\binom{255+e}{255}$，因为相邻比 $(1+1/(e+1))^8\le1+255/(e+1)$。故用 256 个相同的正整数和作上界，各自用积分即得。证明对有限素数集先做，再取上确界。

### 1.2 (3011) 的有限乘积和尾项

取 $\rho=4,\ s=0,1/24,1/12$，写 $4/3-2s=1+1/d$。下表第二列为 (3013) 乘积到 $2^{16}$ 的以 2 为底对数上界，第三列为其余各项的同一对数上界的 20 倍，均已向上取整。

|$d$|有限段|尾段乘 20|取四次根并乘 3 后的二进指数|
|---:|---:|---:|---:|
|3|71|88|21|
|4|94|286|29|
|6|131|1049|48|

有限段设 $t=\ell^{-1-1/d}$，每个 $t$ 与平方根向上至 $2^{-64}$ 网格。前 32 项后用 $128\cdot33^3t^{32}$ 收尾，因 $t\le1/3$ 时余下的 $(e+1)^3t^e$ 相邻比小于 $1/2$。Horner 计算及累乘均向上取整。对 $\ell>2^{16}$，一次系数小于 198，从二次起至多 $128\cdot27t^2$，所以单项的自然对数至多 $200t$。$x=2^j,\ j\ge16$ 时，$(x,2x]$ 内素数全部整除 $\binom{2x}x\le4^x$，故至多 $2x/j\le x/8$ 颗。于是尾部以 2 为底的对数至多
$$
        \frac{25u^{16}}{.69(1-u)},\qquad
 u=.794,\ .841,\ .891\quad(d=3,4,6),
$$
各 $u$ 均大于相应的 $2^{-1/d}$。最后一列只用整数幂核验。特别从 $b\ge2304$ 起，整个窗 $\|B\|_{4,b}\le1$。

## 2. 四种可同时使用的减款（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

保持 [REPORT §§2–4](REPORT.md) 的 D-CRIT §10 (12)、原 schedule C、固定 parity、一次给定目标与同一新旧全历史。这里只改变 (2998) 的输入。GRH 各次调用仍为 REPORT §4（含 [USEFIELDS](USEFIELDS.md)、[MIXPLAN §1](MIXPLAN.md)、[TOPCUT §1](TOPCUT.md)），以下对真阶的估计不增加零点调用。令
$$
 \begin{split}
 T_p&=5K\left[\max\left\{\frac{\mathbf1_{C^6>X}}D,\
      \frac{2.1\mathbf1_{P^2>MX^{3z},\ A>2.1 X^z}}{(hg)^{2/3}}\right\}
                          -\frac{L_j(C)}M\right],\\
 H_p&=5K\max\left\{\frac1D,\frac{2.1}{(hg)^{2/3}}\right\}.
 \end{split}                                                          \tag{3014}
$$
$0\le T_p\le H_p$，此处无下标的 $A$ 为 REPORT 的半指数。仅在 $p>2^{256}$ 生效。

**结论。** 下面四种减款 $Y_{ip}$ 可任意取舍，使用的序列必须对所有行同时有效。一个放宽 (2998) 的充分条件是
$$
 \boxed{\qquad \sqrt{\mathfrak G_{\rm ax}}+
       \sum_{p>2^{256}}\left[T_p-\sum_{i=1}^4 Y_{ip}\right]_+
               \le .101430127144 .\qquad}                            \tag{3015}
$$
例如第二种使 $\ln p\ge 2^{59}(b+1)^3 R_b(q)^{3/4}$ 的**全部**标签不再出现，$R_b$ 只看光滑数，无须知道同阶还会遇到多少颗素数。仍未证明 (3015)。

### 2.1 任意非负序列（含不按整除排序的优先次序）

选 $u_D,v_D\ge0$ 满足
$$
 \begin{split}
 44\sum_{b\ge1}(b+1)^{1/4}\|u\|_{4/3,b}
    +\min_{(a,e)=(0,21),(1/96,29),(1/48,48)}
                   2^e\|D^{-a}v\|_{4/3}&\le2^{-44},\\
 Y_{1p}&=(\ln p)\left(\frac{u_D}{D}+\frac{v_D}{(hg)^{2/3}}\right).
 \end{split}                                                         \tag{3016}
$$
由 (3011) 后用 Hölder 直接得 $\sum_pY_{1p}\le2^{-44}$。若用分窗的第二项，也可以将上行的最小值换为 $\sum_b\min_{(a,e)}2^{e-ab}\|v\|_{4/3,b}$。

### 2.2 光滑数的累计权

取 $U=2^{b+1},\ q(n)=P^+(n),\ q(1)=1$。定义
$$
 R_b(y)=\sum_{\substack{1\le n<U,\ n\ {\rm odd}\\q(n)\le y}}
                          I(n)^{4/3},\qquad
 Y_{2p}=H_p\frac{\ln p}{2^{59}(b+1)^3 R_b(q)^{3/4}} .              \tag{3017}
$$
还可将 $q(n)$ 换为每窗单独指定的任意实值函数，只须 $h\mid D\Rightarrow q(h)\le q(D)$，同时替换 (3017) 的两处排序值。$K$ 始终按真 top 定义。同一窗只选一套，也可取凸组合。

**证明。** 按分值升序合计，记各级总重为 $d_i$，$s_i=\sum_{j\le i}d_j$。因 $s_1\ge1$，$I(n)^{4/3}\le n^2$，右端点积分给
$$
 \sum_{n<U,\ n\ {\rm odd}}\frac{I(n)^{4/3}}{R_b(q(n))}
        =\sum_i\frac{d_i}{s_i}\le1+\ln(U^3)\le 3(b+1).               \tag{3018}
$$
对 $1/D$ 这一项，先不带 $5/[2^{59}(b+1)^3]$，按 (3011) 第一行与 (3018) 得至多 $44(b+1)^{1/4}(3(b+1))^{3/4}$。对另外一项保留两个真阶。由 $K\le I(D)\le I(h)I(g)$ 及分值的整除单调性，
$$
 \frac{K}{(hg)^{2/3}R_b(q(D))^{3/4}}\le
 \frac{I(h)}{h^{2/3}R_b(q(h))^{3/8}}
 \frac{I(g)}{g^{2/3}R_b(q(g))^{3/8}}.
$$
在 $\ln p$ 测度上做 Cauchy，再用 §1.1 的行列和，所得上界为
$$
 c_*\!\!\sum_{n<U,\ n\ {\rm odd}}
        \frac{I(n)^2}{n^{1/3}R_b(q(n))^{3/4}}
 \le 3(3(b+1))^{3/4}
         \left(\sum_{n\ {\rm odd}} \frac{I(n)^4}{n^{4/3}}\right)^{1/4}
 \le 3(3(b+1))^{3/4}\,256 .                                        \tag{3019}
$$
末个级数至多 $(\sum n^{-4/3})^{16}\le4^{16}$，因为 $I(\ell^e)^4\le16\le\binom{15+e}{15}$（$e\ge1$）。以上两项乘回 $5$ 和第二项的 $2.1$ 后合计小于 $2^{15}(b+1)$。用 $\sum_{b\ge1}(b+1)^{-2}<1$ 得 $\sum_pY_{2p}<2^{-44}$。这一估计在 (3011) 对 $B_D$ 的开端常数较大时也可用。

### 2.3 单轴或窄区间

第三种选 $a_f,c_f\ge0$ 满足 $\sum_{f\ge1}(a_f+c_f)\le1$。取
$$
 Y_{3p}=2^{-44}(\ln p)
                \left(\frac{a_h}{h\ln9}+\frac{c_g}{g\ln25}\right).
                                                                    \tag{3020}
$$
总价立即由 §1.1 的行列和给出。

第四种按辅助阶取任意可数批。每批参数为互素正奇数 $\xi,\zeta$，$k'=\xi\zeta,\ l=\max(\xi,\zeta)$，正奇数 $d$，$Y=2^b,\ b\ge1$，以及非空集合
$$
 \mathcal D\subseteq\{D=k'w\ \text{奇}:Y\le D<2Y,\ d\mid w\}.
$$
令 $N=\#\mathcal D,\ \Delta=(\max\mathcal D-\min\mathcal D)/Y$。本批的标签须 $D\in\mathcal D,\ h\mid\xi w,\ g\mid\zeta w$，不要求恰取这两个阶。定义
$$
 \begin{split}
 V(\mathcal D)&=\min\left\{\frac{4N}l,\
      \frac{44}{\sqrt{k'}}\sum_{n=1}^N n^{-1/4},\
      \frac{1000}{k'}\sqrt{\frac Yd},\
      \frac{30}{\sqrt{k'}}\sqrt{N(1+2\sqrt{N\Delta})}\right\},\\
 Y_{4p}&=2^{-44}\frac{\ln p}{D}
           \sum_{\text{含本颗的批}}\frac{\pi_{\rm 批}}{V(\mathcal D)},
      \qquad \pi_{\rm 批}\ge0,\quad\sum_{\rm 批}\pi_{\rm 批}\le1.
 \end{split}                                                         \tag{3021}
$$
每批对 $\sum(\ln p)/D$ 的上界即为 $V$；可任取子集。前三项是 (M2)、[RADICAL (698) 之前](RADICAL.md) 的缩放，及 [RATIOPRICE §2](RATIOPRICE.md) 的辅助阶用法。具体地
$$
 \sum_{\text{本批固定 }w}\ln p
    \le\ln\gcd(9^{\xi w}-1,25^{\zeta w}-1).
$$
第二项用降序第 $n$ 位，第三项在 (M2) 第三式的证明取 $U=Y/(k'd)$，把距离表中的点同乘 $d$。左边的命中下界分母及右侧的距离均多一个因子 $d$，相消后正是所列数。非空保证 $U>1/2$。

**最后一项。** 设一组有 $t$ 个不同的 $w$，对应 $D$ 的跨度至多 $2Y/t$。若 $t+1<4l^2/k'$，则 $4t/l<8\sqrt{t/k'}$。否则在 [NATIVE_CLIP §2.1](../n-tail-20261213/NATIVE_CLIP.md) 的矩形估计取 $T$ 为这些 $w$ 再加 0，保留从 0 出发的边。其余边的距离和至多 $t^2/4$ 乘全跨度（对每个间隔数跨越的边）。本组对数和除以 $Y$ 最多
$$
 \frac{12\sqrt{k'/(t+1)}}{Y}
       \left(\frac{2tY}{k'}+\frac{t^2}4\frac{2Y}{tk'}\right)
               \le 30\sqrt{t/k'} .
$$
当 $\Delta>0$，把总区间均分 $m=\lceil\sqrt{N\Delta}\rceil$ 份，交界点只分给一份。各份再按最多 $\lfloor2m/\Delta\rfloor$ 个分组，每组满足上述跨度要求。因 $\lfloor2m/\Delta\rfloor\ge m/\Delta$，非空组数至多 $m+N\Delta/m\le1+2\sqrt{N\Delta}$。对 $\sqrt t$ 求和用 Cauchy 即得，$\Delta=0$ 直接取单组。特别当 $N\Delta\le2$ 可以把最后一项直接换成 $30\sqrt{N/k'}$。由按批求和可知 $\sum_pY_{4p}\le2^{-44}$。对有不同优先级的批可以按优先级的超水平集再分批，低于同批最大值的部分不用补到最大值。

### 2.4 核算

四笔一起至多 $4/2^{44}=1/4398046511104<.000000000000650$。按 [REPORT §4 的 14_cut 比较](REPORT.md) 在向下取整前可用 $.101430127144650$，故 (3015) 足够。这里对非负项取部分和，不对两个无穷大作抵消。只需在目标式中逐颗减去所给的量再取正部，不改变历史、零型分裂范围或非零型的投影界。若在 (2999)、(3007) 的替代证明中使用，**只**把 $T_p\le\sum_iY_{ip}$ 且原分配给该颗的一次上界不超过 $T_p$ 的项单独提出支付，仍用 (2858) 及其后的实际余量；各版本不叠加。无此上界时，(3017) 的整颗删除条件仍可用，因为该条件直接支付 $H_p$，由 (2533)、(2851) 它界住保留类型在共同见证上的一次项。已经不保留的类型无需处理。

## 3. 核查与界限

查阅了基线 DIFFERENCE、NATIVE_CLIP 和本目录 SUPPORT、BANDS、RATIOPRICE、PAIRDEGREES、RADICAL。这里没有把 (M2) 当作第三次矩，没有假设不同阶比独立。没有使用基线对无条件大阶的其它研究。

~~~sh
python3 -I -B -S code/heightfour.py | cmp - code/receipts/heightfour.txt
~~~

[收据](code/receipts/heightfour.txt) 按根号内整数合并，核对 (3012) 的前 75 级；分别对 6541 个奇素数重核三个乘积，核四项合计。另在 $5<p\le 2^{18}$ 的 11526 颗真惰性素数、11407 个阶、5701 个按窗和 top 的增量上核查。检验使用 $\ln p$ 上界 $.7\lceil\lg p\rceil$，并以 $2^{-64}$ 外舍入。两套四次和逐窗最大值向上取整均为 1。排序检验用 $4^{\omega(n)}$ 的有理表验证右端点求和，只对实际出现的阶累计。还对实际阶、两种单轴扩充或同时取 $D$ 的辅助阶取 $d=1,3,15$，按窗、比和 $d$ 去重，计 1062 个非空批。对全集、前四分之一向上取整与从首项起隔七项的子集，各验 (3021) 四个分支和切段法。3186 次中有 380 次多行且 $N\Delta\le2$。此处数值仅检验推导和程序，不能估计全段 (3015)。
