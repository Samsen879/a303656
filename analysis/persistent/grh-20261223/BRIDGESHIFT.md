# 桥段与远段在同一轮时的平方扣项

## 1. 共同见证的平移（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [NETDUAL §§1、3.1](NETDUAL.md) 全部输入。即 D-CRIT 的 (12)、原 schedule C、同一份新旧全体历史、每列 parity 分别处理、各素数的单一目标预先选定。所有素数为 $3\bmod4$。桥段为 $(2^{41},2^{256}]$，远段为 $p>2^{256}$。下面的论证只用内积；继承的付款逐项使用 [USEFIELDS](USEFIELDS.md)、[POWERDUAL §1](POWERDUAL.md) 和 NETDUAL §§1、3.1 列出的域，特别 (2933) 使用两族 $(d,d,d)$ 及第一族 $(1,1,1)$。无新增零点假设。

取 $M=(p-1)/2,\ D=[\operatorname{ord}_p9,\operatorname{ord}_p25]=q^ar$，$q=P^+(D)$，$(q,r)=1$，$K=\kappa_q I(r)$。保留类型 $i$、$b_i,G_i,u_{pi}$ 用 (2532)–(2536)、(2867)。在 (2922)、(2925) 中取 $\Delta=\delta''_p$ 如 (2933)。沿用其 $\Psi_p,\lambda_{pi}$，空集最大值为 0。记
$$
 \begin{gathered}
 P_{qr}(x)=\sum_{a\ge1}q^{1-a}\sum_{p\ {\rm 远段}:\ D=q^a r}\Psi_p(x),
 \qquad H_{qr}=\sum_{a\ge1}q^{1-a}H_\dagger(q^a r),\qquad
 c_{qr}=\frac{5q}{2\mathcal L_q(r)},\\
 \ell_{qr}=\sum_{\substack{p'\ {\rm 桥段}\\q'=q}}
       \frac{\Gamma_{p'} I(r')}{D'}\,z_{p'}(e)\frac e{I(e)},
                  \qquad e=(r,r').
 \end{gathered}                                                       \tag{2939}
$$
$H_\dagger,\mathcal L$ 分别为 (2852)、(2863)，$\Gamma,z$ 用 [BARE (1608)](BARE.md)、[AXISCOUPON (1874)](AXISCOUPON.md)。特别地 $z_{p'}(e)$ 是轴周期折扣，与指定的目标无关。每个 $q$ 取所有 $P^+(r)<q$ 的正奇数，含 1。

取实数 $R>0,\ 0\le\epsilon\le\epsilon_0=.000001845$，置
$$
 \begin{split}
 \alpha_{qr}&=\min(1,\ell_{qr}/(5R)),\\
 T_{qr}&=\sup_{0\le x\le1}\left\{
     P_{qr}(x)-H_{qr}x-c_{qr}\big[\epsilon x^2+
                                 R(x-\alpha_{qr})_+^2\big]\right\}.
 \end{split}                                                        \tag{2940}
$$
**定理。** 在所列 GRH 下，如果每列有一组参数使
$$
 \boxed{\quad \frac R2+\frac{\mathfrak G_{\rm ax}}{2R}
             +5\sum_{q,r}\frac{K}{qr}T_{qr}
         \le .101275996229+(\epsilon_0-\epsilon)/2,\quad}             \tag{2941}
$$
则有 (12)、(N)、LP，另加 A2、V 得 [REPORT §3.1](REPORT.md) 的密度结论。这里 $\mathfrak G_{\rm ax}$ 是 (1875) 对桥段取全部有序对，包括自项。允许用上界代替它和各 $\ell_{qr}$。同 POWERDUAL §1.2 的有限解释，$T_{qr}\ge0$，可以核验所有远段有限面板，$R,\epsilon$ 不随面板改变。**(2941) 尚未证明。**

取 $R=B>0$，$B^2\ge\mathfrak G_{\rm ax}$，则前两项至多 $B$。$q\ge2^{255}$ 时 $\alpha_{qr}=0$，其余各组增加非负扣项。所以 (2924) 蕴涵 (2941)。即使两段在同一轮，只要 $\ell_{qr}<5R$，也能在 $x>\alpha_{qr}$ 时使用新增扣项。

### 1.1 证明

在完整轮首次达到 $1/25$ 的假设下，如 POWERDUAL §3 在实际低位空间取同一个检验函数 $F$，$0\le F\le5,\ \|F\|=1$，内积为 $\sum_q\kappa_q\mathbb E_{P_{q^-}} f_qg_q$。用 $\tau_p$ 表示新标签在到期轮的条件比例，别轮置零。取实际面板中桥段标签之和 $V=\sum_{p'}\tau_{p'}$。按 (1875)，$\|V\|^2\le\mathfrak G_{\rm ax}$。置 $W=F-V/R$，则
$$
 \langle F,V\rangle=\frac R2+\frac{\|V\|^2}{2R}-\frac R2\|W\|^2.
                                                                    \tag{2942}
$$
对任意实际保留的远段标签有
$$
           \langle V,\tau_p\rangle\le\frac{K G_i}{D}\ell_{qr}.      \tag{2943}
$$
确实，换到 Haar 并给定共同低位 $e$，两边的 $D\eta_{p,e},D'\eta_{p',e}$ 分别有 (2535)、(1874) 的界。Cauchy 给乘积均值至多 $eG_i\Gamma_{p'}$，用桥段的逐点上界和远段的均值又至多 $e t_{p'}(e)b_i$。取小并用 $b_i\le G_i$，恢复 $\kappa_q I([r,r'])/(DD')$ 即为 (2943)。不同轮内积为零。

对 $F,W$ 分别使用 [CAPPED §1.1](CAPPED.md) 的投影，得到非负的 $t,t'$，写 $S_r(t)=\sum_{d\mid r}t_{qd}$。有
$$
 \begin{gathered}
 \sum_{q,d}\frac{\kappa_q t_{qd}^2}{j_*(d)}\le 1,\qquad
 \sum_{q,d}\frac{\kappa_q (t'_{qd})^2}{j_*(d)}\le\|W\|^2,\qquad
 j_*(d)=\sum_{e\mid d}\mu(d/e)e/I(e),\\
 \langle F,\tau_p\rangle\le\frac{KG_i}D S_r(t),\qquad
 \langle W,\tau_p\rangle\le\frac{KG_i}D S_r(t').
 \end{gathered}                                                      \tag{2944}
$$
第二个投影不假设 $W$ 同号。具体地对同轮非负组合，(2535) 与给定共同约数后的 Cauchy 给出 CAPPED §1.1 的范数比较，其右侧向量为 $Y_{p,qd}=\mathbf1_{d\mid r}I(r)G_i/D$（只在本轮），坐标权为 $\kappa_q j_*(d)$。取非负组合使 $\langle W,\sum\lambda_p\tau_p\rangle-\|\sum\lambda_pY_p\|^2/2$ 最大，正对角和非负交叉保证有最大点。沿各坐标右导数非正，沿已取组合伸缩的导数为零。所以 $t'_{qd}=j_*(d)\sum\lambda_pY_{p,qd}$ 满足后一内积界，且其加权范数至多 $\|W\|$。本步不对 $W$ 用逐点截断。

由 (2943)–(2944) 以及 $F\le5$ 的均值界，对同一组的所有幂次和各实际类型同时可取
$$
 x_{qr}=\min\{1,\ S_r(t)/5,\ \alpha_{qr}+S_r(t')/5\},
 \qquad
 \langle F,\tau_p\rangle\le(5K/D)G_i x_{qr}.                        \tag{2945}
$$
用 NETDUAL §1.2 的三份分摊，余项至多 $\sum 5K P_{qr}(x_{qr})/(qr)$。其中 $H_{qr}x_{qr}$ 只用第一次投影，付款与 (2872) 之前的第一笔相同。对 (2940) 的两个平方项分别用 (2859)，注意 $(x_{qr}-\alpha_{qr})_+\le S_r(t')/5$。加权合计至多 $\epsilon/2+R\|W\|^2/2$。后一项恰由 (2942) 抵消。其余 (2858)、(2871)、(2934) 完全不动，由 (2941) 仍得总内积严格小于 $.2$，矛盾。

## 2. 两个可直接使用的比较式

### 2.1 可移走多少二次项

给定一行，任选 $0\le H'\le H_{qr}$，置 $t=H'/(c_{qr}R)$，$\alpha=\alpha_{qr}$。定义
$$
 \begin{split}
 L(t,\alpha)&=\inf_{0<x\le1}
       \left(\frac t x+(1-\alpha/x)_+^2\right)\\
 &=\begin{cases}
     t+(1-\alpha)^2,&t\ge2\alpha(1-\alpha),\\
     t/\alpha-t^2/(4\alpha^2),&0\le t<2\alpha(1-\alpha).
    \end{cases}                                                     \tag{2946}
 \end{split}
$$
取 $y=1/x\ge1$，这是直线与非负部分平方之和，右导数 $t-2\alpha(1-\alpha y)_+$ 单调。导数在 1 非负则取 1，否则取 $(2\alpha-t)/(2\alpha^2)$。包括 $\alpha=0$ 时的 $1+t$ 和 $\alpha=1$ 时的 $t$。这个系数既允许小于 1 也允许大于 1。

于是 (2926) 的右端可改为
$$
                c_{qr}\{\epsilon+R L(t,\alpha)\}.                   \tag{2947}
$$
对剩下的类型只能再扣 $(H_{qr}-H')x$ 和 (2947) 减去已移走各型所耗后的系数乘 $x^2$。这是逐个 $x$ 的比较；可以只移走某些类型，或一行全部移走。特别 (2927)、(2935) 可以把 $\epsilon_q$ 换为花在该支的相应系数除以 $c_{qr}$。不把新旧值相加。当 $H'\ge c_{qr}R$ 时，即使全不使用 $\ell_{qr}$ 的信息，也能取 $\epsilon+R$，因为 $L\ge t$。当 $H'=0$，只要 $\alpha>0$，就不能保证正的额外**统一**二次系数；这时直接用 (2940) 仍可获益。

### 2.2 只用真阶超额的交叉式

在 (2873) 中同样改为 $\Delta=\delta''_p$。具体地，$\sigma_i$ 是 $b_i\phi_{u_{pi}}(s)\le\Delta$ 在 $[0,1]$ 的最大解，$g_p^*=\max_i G_i(1-\sigma_i)$，
$$
 U_{qr}=\left[\sum_{a\ge1}q^{1-a}\sum_{p\ {\rm 远段}:\ D=q^ar}g_p^*-H_{qr}\right]_+ .
$$
令 $g_q^2$ 为 $\mathfrak G_{\rm ax}$ 的第 $q$ 个子和。定义
$$
 \begin{split}
 E_q&=\frac{\kappa_q}{q^2}\sum_{r,s}
          \frac{I([r,s])}{[r,s]}U_{qr}U_{qs},\qquad
 J_q=\sum_r\frac{\kappa_q I(r)}{qr}\ell_{qr}U_{qr},\\
 A_q&=g_q^2+E_q+2\min\{g_q\sqrt{E_q},J_q\}.
 \end{split}                                                         \tag{2948}
$$
也可把 (2941) 这一条**整体**换成
$$
                  \boxed{\quad\sum_q A_q\le .101276918729^2.\quad}   \tag{2949}
$$
仍系未证输入。没有声称 (2941)、(2949) 互相蕴涵。(2860) 给 $E_q\le S_q$，故同 $\Delta$ 的 (2874) 蕴涵 (2949)。

**证明。** 在 (2945) 对每颗试 $s=\sigma_i$，则 $\Psi_p(x)\le xg_p^*$，扣掉已付的 $H_{qr}x$ 后只剩至多 $xU_{qr}$。取同一投影 $t$。用 $w_q=\|F\|_q$，$V_q$ 表示 $V$ 的该轮分量。由 $x\le S_r(t)/5$，本轮的超额内积不超过 $w_q\sqrt{E_q}$。确实对 $t_{qd}$ 用带权 Cauchy 后的另一因子平方为
$$
       \kappa_q\sum_d j_*(d)
         \left(\sum_{r:d\mid r}\frac{I(r)U_{qr}}{qr}\right)^2=E_q,
$$
展开并用 $\sum_{d\mid e}j_*(d)=e/I(e)$。这给本轮连桥段的上界 $w_q(g_q+\sqrt{E_q})$。

另取任意 $R_q>0$ 在本轮单独用 (2942)–(2945)。取 $W_q=F_q-V_q/R_q$，此时 (2942) 的首项为 $R_qw_q^2/2$，$t$ 不动。由 $5x\le\ell_{qr}/R_q+S_r(t')$，超额内积不超过 $J_q/R_q+\|W_q\|\sqrt{E_q}$。与 $-R_q\|W_q\|^2/2$ 合并，连桥段至多
$$
                 R_q w_q^2/2+(g_q^2+2J_q+E_q)/(2R_q).
$$
取下确界，和上一界取小得 $w_q\sqrt{A_q}$。零分量或零代价用极限或径取零。全程 $H_{qr}$ 的上界只取决于 $t$，可以在各轮取小后统一支付。最后按 $\sum w_q^2=1$ 用 Cauchy，取 $\epsilon=0$。先在任一有限面板做完以上运算，各个上界对 $U$ 单调，不用对无穷列求投影。

## 3. 有限检验

~~~sh
python3 -I -B -S code/bridgeshift.py | cmp - code/receipts/bridgeshift.txt
~~~

(2946) 对 $\alpha=0,1/20,\ldots,1$ 和 $t=0,1/16,\ldots,2$，另从原变量 $x$ 逐段检查剩下的二次多项式非负且有零点，共 1386 段。另取 $q=17,37,53,197,503,1009$，每个 $q$ 在桥段生成 16 颗、远段 24 颗，$M=q^a3^l5^k7^j11^w$。清单由脚本的固定循环和 [收据](code/receipts/bridgeshift.txt) 两端样本确定。

对每个候选的每个素因子 $d\mid p-1$ 都找到 $a$ 使 $a^{p-1}=1\bmod p$ 且 $(p,a^{(p-1)/d}-1)=1$，并已全分解 $p-1$。故对任一素因子 $s\mid p$，相应 $a$ 模 $s$ 的阶含足 $d$ 幂，所有 $d$ 合起来给 $p-1\mid s-1$，确证 $p$ 为素数。两轴阶均逐个素因子试除，验最后的幂和各次幂，桥段再比 fibrekit。没有把 64 位判素器用于 256 位以上的数。

仅检验交叉式，**人为**给每个远段标签单位高度，即按 $q^{1-a}$ 合成 $U$，不声称样本有实际超额。$R=.1$，只用生成的桥段子表，144 行中 129 行 $0<\alpha<1$，15 行为 1。逐对合计与 (2948) 的 $J_q,E_q$ 完全一致；在这六张稀疏表上 $J_q^2<10^{-9}g_q^2E_q$。这并非一般比例估计。本节对照 (173)、(185)、(1875)、(2535)、(2859) 和 (2872)，没有引入未核文献。
