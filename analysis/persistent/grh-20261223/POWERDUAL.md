# 同一个 top 的各幂次共用一个价格

## 1. 显式充分条件（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

用 [STAIRCREDIT §§1、4](STAIRCREDIT.md) 的 D-CRIT §10 原 (12)、schedule C、固定 parity、目标与共同历史，沿用 (2851)–(2852) 的全部定义，特别是已经扣过 (2755)、(2764)、(2845)、(2808) 的 $\delta_p$。桥段仍取 $(2^{41},2^{256}]$ 的全部有序项。只对 $p>2^{256}$ 的惰性素数使用下列新定义。GRH 调用与 STAIRCREDIT §1 完全相同（含 [USEFIELDS](USEFIELDS.md) 的继承清单）。改变 Schur 权只用 [PRICE (45)](PRICE.md) 的初等筛，与 (2521) 同时使用时该表仍在 (2496) 用两族 $(d,d,1),(d,1,d)$、在 (2500)、(2525)、(2527) 用第一族 $(1,1,1)$。其余新步骤不调用零点条件。

### 1.1 逐颗

按 [DUALORDER (2532)–(2536)](DUALORDER.md) 取保留类型 $i$ 及各自的 $b_i,G_i,T_i$，空集取零。可放开零型的符号限制使输入只与 $p,h,g$ 有关。保留符号时须对四列分别检验。记 $D=q^a r,\ K=\kappa_q I(r)$，令
$$
 \begin{gathered}
 \eta=.000061484,\qquad \epsilon_0=.000001845,\qquad
 \omega_{qa}=1+\mathbf1_{a\ge2}\frac{q^{a-1}}{128a(a+1)},\\
 u_{pi}=\frac{T_i}{5\eta(q-1)\omega_{qa}},\qquad
 \phi_u(s)=\min_{0\le y\le s}(s-y+uy^2/2)
     =\begin{cases}us^2/2&us\le1,\\s-1/(2u)&us>1,\end{cases}\\
 L_{pi}(s)=[b_i\phi_{u_{pi}}(s)-\delta_p]_+,\qquad
 \Phi_{pi}(x)=\min_{0\le s\le1}\{L_{pi}(s)+xG_i(1-s)\},\quad
 \Phi_p(x)=\max_i\Phi_{pi}(x).                                        \tag{2867}
 \end{gathered}
$$
这里 $L,\Phi$ 是这次的归一值。$s$ 的解同 (2543)，将该处的 $a,u,w_p,\lambda$ 依次换成 $b_i,u_{pi},\delta_p,x$。特别在 $x\ge1$ 恒定。写 $\sigma_i=\max\{s\in[0,1]: L_{pi}(s)=0\}$。因 $L_{pi}$ 的斜率不超过 $b_i\le G_i$，当 $xG_i\ge b_i\min(1,u_{pi})$ 可取 $s=1$，否则取 $\max(\sigma_i,xG_i/(b_i u_{pi}))$。只用 $b_i>0$ 的保留类型。

### 1.2 按 $(q,r)$ 合并

写 $B=\sqrt{\mathfrak G_{\rm ax}}$，也可以用任何已证的上界代替这个 $B$，但两处要用相同的值。取 $0\le\epsilon\le\epsilon_0$，对每个奇素数 $q$ 与 $P^+(r)<q$ 的正奇数 $r$，用 [LOWDIAGONAL (2863)](LOWDIAGONAL.md) 的 $\mathcal L_q(r)$ 记
$$
 \begin{split}
 H_{qr}&=\sum_{a\ge1}q^{1-a} H_\dagger(q^a r),\\
 \epsilon_q&=\epsilon+B\mathbf1_{q\ge2^{255}},\qquad
 \rho_{qr}=\frac{5q\epsilon_q}{2\mathcal L_q(r)},\\
 R_{qr}^{\circ}
  &=\sup_{0\le x\le1}
       \left\{\sum_{a\ge1}q^{1-a}\sum_{p:D_p=q^ar}\Phi_p(x)
                        -H_{qr}x-\rho_{qr} x^2\right\}.                 \tag{2868}
 \end{split}
$$
注意 $H_{qr}$ 是可分给各幂次共用的实数。只要有一个 $q,r$ 用了多个 $a$，**这些幂次共用一个 $x$**，且合计只扣一次平方项。各素数和按非负有限部分和的上确界取，$R_{qr}^{\circ}\ge0$。

**定理。** 以下是一个仍未证明的算术输入。在上述 GRH 下，它蕴涵 (12)，从而得 (N)、LP，再加 A2、V 得 [REPORT §3.1](REPORT.md) 的密度结论，
$$
 \boxed{\qquad
    B+5\sum_{q,r}\frac{\kappa_q I(r)}{qr} R_{qr}^{\circ}
       \le .101275996229+(\epsilon_0-\epsilon)/2 .
 \qquad}                                                               \tag{2869}
$$
可为各列单独选 $\epsilon$。即使 $\epsilon=0$，高于桥段的平方项仍有 $B$ 那一部分，右端为 $.101276918729$。取真 $B$ 时 (2854) 对每个 $\epsilon$ 均蕴涵 (2869)。同 [ONEPRICE (2584)–(2585)](ONEPRICE.md) 相比，(2868) 保留幂次中的共同线性泛函，先合并每个 $r$，再使用统一适用于无界支撑的对角元。另有 (2867) 中的 $\omega_{qa}$ 和具体余量。没有使用平均的跨幂次人数。

**有限解释。** 固定有限个 $p$，对其所在的 $q,r$ 检验 (2868)–(2869)。对于每个 $q,r$，即使某些幂次在面板内没有出现也可扣全 $H_{qr}$。检验全部有限面板等价于全式，因为上确界可与递增的非负输入交换，最后再取有限组的和。面板内 (2868) 为分段至多二次，逐段试端点和内部驻点即可，分点包括每颗两个型的交点，如 DUALORDER §3.1。

$H_{qr}$ 中，台阶 $2^e\mathbf1_{D\ge2^l}$ 的贡献等于 $2^e q^{2-n}/(q-1)$，其中 $n\ge1$ 最小使 $q^n r\ge2^l$。$H_2/64$ 的贡献恰为 $\sqrt q/(2^{20}Z_q\sqrt{\kappa_q L_q})$，最后一个素数项的贡献为 $q^{1/3}\mathbf1_{q\ge2^{240}}q/(q-1)$。余下 $H_1/32$ 的对数项在 $t=\lg D\ge65536$ 时
$$
            2^{53+\sqrt{t\lg t}/2}\le2^{t/16},
$$
比 $t$ 后只需验左端。故 $a>A$ 的这部分至多 $q r^{1/16} q^{-15(A+1)/16}/(1-q^{-15/16})$，这里 $A$ 为任意非负整数。按 (2543a) 的有理区间计算。对有 $N\ge1$ 个非空组的固定面板，逐组下逼近 $H_{qr}$ 到 $2^{-k}/(3N)$ 误差，以 $5K/(qr)\le20/9$ 得总误差小于 $2^{-k}$，可对所有 $k\ge1$ 给右端加 $2^{-k}$ 检验。若式中其余数据需逼近，也可用 (2543a) 的区间算法并另留同阶余量。不假设任意实数的相等都可判定。

## 2. 完整 top 幂如何进入每一行

在 [DUALORDER (2537)–(2538)](DUALORDER.md) 的同一个 Schur 和中，将每个权 $g_p=1/(M\log^2 M)$ 乘 $\omega_{qa}$，包括已付第二类的端点。固定本行和 $d\mid r$，对方若 $D'=q^b r'$、$d\mid r'$，则 $M'=q^b d l$，$I(r')\le I(d)I(l)$。权中的 1 仍用原来 $qd$ 的 (45) 第一界。权中的额外部分按每个 $b\ge2$ 使用 $q^b d$ 的同一界，此时
$$
      \frac{J(q^b d)}{q^b d}=\frac{J(d)}{d(q-1)q^{b-1}},
        \qquad \max(\log(q^bd),255\log2)\ge\max(\log(qd),255\log2).
$$
额外部分放宽到全部这类 $l$，不必判断 $q$ 的准确次数。行和至多乘
$$
       1+\sum_{b\ge2}\frac{\omega_{qb}-1}{q^{b-1}}=\frac{257}{256}.
$$
本行还有自身的 $1/\omega_{qa}$。未付端点用 (2536) 的同一非负约数覆盖。已付第二类按 [GAPCOVER (2500)](GAPCOVER.md) 的约数展开，用 (45) 第一界替换原第二界。关键是两个不等式同时成立，
$$
 \left(6\log2+\frac6{255}\right)\frac{257}{256}<4.2,\qquad
   6\left(1+\frac1{255\log2}\right)\frac{257}{256}<.97\frac{25}4 .
                                                                        \tag{2870}
$$
于是 (2537) 对未付端点的 $t_i^*$ 可用 $T_i/((q-1)\omega_{qa})$。已付第二类总平方由 (2500)、(2503)、(2529) 的逐行非负上界、[LOGGRID (2521)](LOGGRID.md)，降到 $.97s_2^2$，$s_2^2=3780219886853324\cdot10^{-24}$。这里的 $.97$ 乘在每一行的上界外，未在任何一次项或素数计数内使用。两个方向上的交叉仍用同一个 $g$ 系统作算术几何平均。

沿用 [STAIRCREDIT §4](STAIRCREDIT.md) 中第二类的开根预算 $\eta$，但把其平方和任何未付端点的绝对份额 $y_p$ 放在一起。由 (2870) 和 $(\eta^2-.97s_2^2)/\eta>.000001845$，有
$$
 \sqrt{.97s_2^2+\sum_p \frac{K b_i}{D}
            \frac{T_i y_p^2}{(q-1)\omega_{qa}}}
    \ \le\ \eta-\epsilon_0/2+
       \sum_p\frac{5K}{D} b_i u_{pi} y_p^2/2.                         \tag{2871}
$$
将每颗另有的 $s_p-y_p$ 份按 $(5K/D)b_i$ 支付，选 $y_p=\min(s_p,1/u_{pi})$，即得 $\phi$。每颗按 (2851) 扣 $\delta_p$ 仅一次，余额按 (2867) 的 $L_{pi}$ 取正部，固定费用已经计入 (2858)。

## 3. 一次投影，两个平方扣项

取首次到达轮的同一个非负单位见证 $F\le5$，记各轮分量的范数为 $w_q$，故 $\sum_q w_q^2=1$。如 [ONEPRICE (2575)、(2581)](ONEPRICE.md)，有共同的 $t_{qd}\ge0$，令
$$
 x_{qr}=\min\left(1,\frac15\sum_{d\mid r}t_{qd}\right),\qquad
     \kappa_q\sum_d t_{qd}^2/j_*(d)\le w_q^2 .
$$
对每颗未付的实际类型，单颗内积至多 $(5K/D)G_i x_{qr}$。当未截断和超过 1，用 (2535) 的 $b_i\le G_i$。对 $1-s_p$ 用此界，$s_p$ 用 §2，故可选 (2867) 的最小点；选型取大后每颗的余额至多 $(5K/D)\Phi_p(x_{qr})$。在各幂次相加 **以前** 这些 $x_{qr}$ 已同时成立，不需要反求最优解是否来自一个 $t$。

由 (2868)，除 $R^\circ$ 外需支付两笔。第一笔是
$$
    \sum_{q,r}\frac{5K}{qr} H_{qr}x_{qr}
      \le \sum_D H_\dagger(D)\frac{K}D\sum_{d\mid r}t_{qd}.
$$
与 [ONEPRICE §3 (2582)](ONEPRICE.md) 相同，按 52 个 top 片分别估计 (2852) 的台阶，在同一个 $w$ 下与已付各类合并。具体地在一片 $\mathcal S$ 用 Cauchy 得到
$\sqrt{\sum_{q\in\mathcal S} w_q^2}\sqrt{\mathcal E_{\mathcal S}(H_{\rm step})}$，后一个根按 STAIRCREDIT §4 的平方表。等价于在此片沿 $w$ 分配这个长度，仍支撑在表中允许的 32 段子集。$H_1/32,H_2/64$ 与素数项仍用 (2858)、(2857) 中的总价。这也说明使用没有在面板中出现的幂次时为何无需额外预算。

第二笔，逐个 $q$ 对 $t_{qd}$ 用 [LOWDIAGONAL (2859)](LOWDIAGONAL.md)，
$$
 \sum_r\frac{5K}{qr}\rho_{qr}x_{qr}^2
    =\frac{\epsilon_q}2\sum_r
          \frac{25\kappa_q I(r)}{r\mathcal L_q(r)} x_{qr}^2
    \le\frac{\epsilon_q}2\,w_q^2 .                                    \tag{2872}
$$
置 $v=\sum_{q\ge2^{255}}w_q^2$。桥段 $M<2^{255}$，其内积至多 $B\sqrt{1-v}$。因此桥段加第二笔至多
$$
           B\sqrt{1-v}+\frac{\epsilon+B v}2\le B+\epsilon/2.
$$
以 (2871) 退回的 $\epsilon_0/2$ 抵账，此即 (2869)。剩余各项与 (2858) 相同，仍得总内积严格小于 $.2$，与首次到达轮矛盾。

**与 (2854) 的比较。** $b_i\le b_p$，$G_i\le\Gamma_p$。$b_p>0$ 时分别试 $s=1,\ \min(1,\delta_p/b_p)$，用 $\phi_u(s)\le s$ 得
$$
                \Phi_p(x)\le x_p\min(\alpha_p,x).
$$
当 $b_p=0$ 没有实际保留的命中项。舍去平方扣项，每个幂次各自取最大，再按 (2853) 合计即有 $R^\circ_{qr}\le\sum_a q^{1-a}R_{q^ar}$。乘以 $5K/(qr)$ 得到所需蕴涵。不存在无穷大相减，负项由 §1 的 $H_{qr}<\infty$ 控制。

## 4. 两个不做逐组最大化的版本

只用各幂次的加权超额。令
$$
 \begin{split}
   g_p^*&=\max_i G_i(1-\sigma_i),\qquad
   U_{qr}=\left[\sum_{a\ge1}q^{1-a}
          \sum_{p:D_p=q^ar}g_p^*-H_{qr}\right]_+,\\
   Y_{qr}&=\sum_{a\ge1}q^{1-a}\sum_{p:D_p=q^ar}\max_i L_{pi}(1).
 \end{split}
$$
空集取 0。分别试 $s=\sigma_i,1$。当 $\rho_{qr}>0$ 时，
$$
  R_{qr}^{\circ}\le
     \min\left\{Y_{qr},\ U_{qr},\ \frac{U_{qr}^2}{4\rho_{qr}}\right\}.   \tag{2873}
$$
在 $\rho=0$ 时去掉最后一项即可。这个版本保留 $q^{1-a}$，只对**全组**截断。当 $0<U_{qr}<4\rho_{qr}$ 时二次项严格小于 $U_{qr}$。

还可以直接对 $U_{qr}$ 用开根。取
$$
 S_q=\sum_{r:P^+(r)<q}
       \frac{\kappa_q I(r)\mathcal L_q(r)}{q^2 r}\,U_{qr}^2,\qquad
 g_q^2=\mathfrak G_{\rm ax}\text{ 的第 }q\text{ 个子和}.
$$
那么在同一 GRH 下，下列任一条也可推出原 (12)，
$$
 \boxed{\quad
     \sum_q(g_q+\sqrt{S_q})^2\le .101276918729^2
 \quad}                                                               \tag{2874}
$$
$$
 \boxed{\quad
 \left(\sqrt{\mathfrak G_{\rm ax}}+\sqrt{\sum_{q<2^{255}}S_q}\right)^2
      +\sum_{q\ge2^{255}}S_q\le .101276918729^2 .
 \quad}                                                               \tag{2875}
$$
确实，在 §3 径取 $s=\sigma_i$，用同样一笔 $H$ 后，每轮余项至多 $\sum_r 5K x_{qr}U_{qr}/(qr)\le w_q\sqrt{S_q}$，最后一步正是 (2872) 的平方和界配 Cauchy。桥段逐 $q$ 加在相同的 $w_q$ 上，然后用 $\sum w_q^2=1$。不再收取 $\epsilon/2$。用低轮三角不等式由 (2875) 推出 (2874)。两个版本均未证，若要免读符号，在 $g_p^*$ 的取大中放开 (2532) 即可。

## 5. 可算检验及范围

本地对照 [TOPPOWER (527)](TOPPOWER.md)、(2536)–(2538)、(2575)–(2585)、(2599)–(2602)。TOPPOWER 使用的是另一种二次型比较，此处 $\omega_{qa}$ 要与 (2521) 共用 Schur 行。除本目录和所引基线的证明外没有使用未核文献。

~~~sh
python3 -I -B -S code/powerdual.py | cmp - code/receipts/powerdual.txt
~~~

以有理数包围 $\log2$，(2870) 第二个左端除以 $25/4$ 至多 $.969202538611$，第一个左端至多 $4.198750043934$，可退回的两倍费用大于 $.000001845503963$。在 20 万以内用 fibrekit 取了 9005 个惰性位置，按 $a=1,2,3,\ge4$ 各 8863、119、15、8 个。8842 个 $(q,r)$ 中 56 个有多个不同幂次；逐颗核 $q^b d$ 的约数关系、$J$ 比值与权增量。另独立核 4950 组分段斜率、拐点和与 (2853) 的逐颗比较。构造 375 组有理分段线性输入，试各分点和区间内驻点，再与细网格交叉比较，372 组在未扣平方时已因共用 $x$ 而比各幂次分别取最大更省。合成费用检验只涉及代数式。
