# 按实际零线的相合深度分配平方项

## 1. 同一个约数投影可以有多条方向（P-GRH-45 续，PROVED）

本节为初等不等式，不用 GRH。$q$ 为奇素数，$r,d,s$ 取 $P^+(r)<q$ 等的正奇数（含 1）。用 [LOWDIAGONAL §1](LOWDIAGONAL.md) 的 $c_r=I(r)/r,\ j_*(d)=\sum_{l\mid d}\mu(d/l)/c_l>0$。写 $\mathcal P_r$ 为 $(\mathbb Z/r)^2$ 中本原线性式的核的集合，$\mathcal P_1$ 只有一个元素。$\theta_d$ 为 $\theta\in\mathcal P_r$ 在 $d\mid r$ 的约化。两条线 $\theta,\eta$ 在模 $r$ 以内的最大相合约数记为 $e(\theta,\eta)$，即对每个 $\ell\mid r$ 取约化相同的最高次幂再相乘。因 CRT，在恰好 $e$ 的全部约数处相合。

对每个 $r$ 给 $\mathcal P_r$ 上任意概率分布 $\mu_r$。给每个奇素数 $\ell<q$ 选 $0<z_\ell<1$。写
$$
  b_r=\prod_{\ell^i\Vert r}(\ell z_\ell)^i,\qquad
  U_z(r)=\prod_{2<\ell<q}U_{\ell,v_\ell(r)},\qquad
  U_{\ell,0}=1+\frac{I(\ell)z_\ell}{1-z_\ell},\quad
  U_{\ell,i}=\frac1{1-z_\ell}+\sum_{k=1}^i(\ell z_\ell)^{-k}\ (i>0).
$$
在每行的正支撑上任选 $a_{r\theta}>0$（缺省取 1），置
$$
 B_z(r)=\max_{\theta:\mu_r(\theta)>0}
          \sum_{\eta:\mu_r(\eta)>0}
          \frac{\mu_r(\eta)a_{r\eta}}{a_{r\theta}}\,
                       \frac{b_{e(\theta,\eta)}}{b_r}U_z(e(\theta,\eta)).
                                                                    \tag{2959}
$$
可以混合有限种 $z$，所用概率 $\omega_z$ 在该 $q$ 的各行相同，正权 $a_{r\theta}$ 可随 $z$ 变化。定义 $\mathcal D_q(r)^{-1}=\sum_z\omega_z/B_z(r)$。对任意有限支撑的有号实数列 $t_{d,\xi}$，$\xi\in\mathcal P_d$，有
$$
 \boxed{\quad
   \sum_r\frac{c_r}{\mathcal D_q(r)}
       \sum_{\theta}\mu_r(\theta)\left(\sum_{d\mid r}t_{d,\theta_d}\right)^2
       \ \le\ \sum_{d,\xi}\frac{t_{d,\xi}^2}{j_*(d)}.
       \quad}                                                       \tag{2960}
$$
若按 (2863) 取 $z$ 及概率（合并不再变化的尾部），且 $a_{r\theta}=1$，则 $\mathcal D_q(r)\le\mathcal L_q(r)$；支持有至少两条不同的线时严格小于。

### 1.1 证明

固定 $z$，记
$$
       h_d=j_*(d)\sum_{s:d\mid s}c_s b_s,\quad
       \sum_{d\mid r}h_d
       =\sum_s \frac{c_s b_s}{c_{(r,s)}}=b_r U_z(r).               \tag{2961}
$$
由于只在有限个素数上取几何级数，和有限。第二个等号逐素数验证，$i=v_\ell(r)>0$ 时，$v_\ell(s)\ge i$ 的项除以 $(\ell z)^i$ 后给 $1/(1-z)$，其余项给有限和。特别 $b_e U_z(e)$ 严格随整除增加。于是取 $a=1$ 有 $B_z(r)\le U_z(r)$ 且非单点时严格。

取行向量 $Y_\theta$，坐标 $(d,\xi)$ 为 $\sqrt{h_d}\mathbf1_{d\mid r,\ \xi=\theta_d}$。于是
$$
      (Y_\theta,Y_\eta)=\sum_{d\mid e}h_d=b_e U_z(e).
$$
对任意实 $x_\theta$，有
$$
   \left\|\sum_\theta\mu_r(\theta)x_\theta Y_\theta\right\|^2
       \le b_r B_z(r)\sum_\theta\mu_r(\theta)x_\theta^2.
$$
确实逐对用 $2x_\theta x_\eta\le x_\theta^2 a_{r\eta}/a_{r\theta}+
x_\eta^2 a_{r\theta}/a_{r\eta}$。取 $x_\theta=\sum_{d\mid r}t_{d,\theta_d}$，将该向量与 $t_{d,\xi}/\sqrt{h_d}$（只取 $d\mid r$）作内积，用 Cauchy 得
$$
       \frac{1}{B_z(r)}
       \sum_\theta\mu_r(\theta)x_\theta^2
          \le b_r\sum_{d\mid r,\xi} t_{d,\xi}^2/h_d .
$$
乘 $c_r$ 遍加 $r$，由 (2961) 中 $h_d$ 的定义右侧正是 (2960) 的右侧。先对有限行集做再放大亦可。按 $\omega_z$ 合并即证。不需要在不同 $r$ 上协调 $\mu_r$ 的边际。

### 1.2 一个不读具体分布的界

令 $0<s\le1/2$，单用 $z_\ell=\ell^{-s}$、$a_{r\theta}=1$。记 $P_q(s)=\prod_{2<\ell<q}(1-\ell^{-s})^{-1}$。对每个 $a\ge1$，在 $D=q^a r$ 上的各条**不同完整线**给非负权，最大权 $w_a$；本段取有限表。按 $q^{1-a}$ 加权后投到 $\mathcal P_r$，以总量 $\Lambda>0$ 归一为 $\mu_r$。有
$$
               \Lambda\mathcal D_q(r)
       \le (q+1)\,r^s P_q(s)^4\sum_a w_a.                          \tag{2962}
$$
这是按每个幂次最大的一条完整线收费。它与 $a$ 上没有衰减时的无穷相加不同。

**证明。** 每个局部 $U$ 不超过 $1+2/(\ell^s-1)\le(1-\ell^{-s})^{-2}$，而 $b_e/b_r=(e/r)^{1-s}$。固定 $\theta$，用 $e^{1-s}\le\sum_{d\mid e}d^{1-s}$。写 $P(d)=d\prod_{\ell\mid d}(1+1/\ell)$。按两坐标至少一个是单位的原始对除以单位数，$\#\mathcal P_{\ell^k}=\ell^k+\ell^{k-1}$。以一个单位坐标归一化，模 $\ell^j$ 的每条线升到模 $\ell^k$ 有 $\ell^{k-j}$ 种（$1\le j\le k$）。CRT 给 $\#\mathcal P_D=P(D)$，模 $d$ 指定的线在模 $D$ 恰有 $P(D)/P(d)$ 个 lift，含 $d=1$。所以
$$
 \Lambda \mathcal D_q(r)
 \le P_q(s)^2 r^{s-1}
      \sum_a q^{1-a} w_a P(q^a r)
                \sum_{d\mid r}d^{1-s}/P(d).
$$
这里 $P(q^ar)=(q+1)q^{a-1}P(r)$，$P(r)/r$ 及最后的约数和都不超过 $P_q(s)$。这给 (2962)。

## 2. 同时处理零型和非零型的充分条件（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

使用 [BRIDGEGAP §2](BRIDGEGAP.md) 的全部付款及其用域明细，包括 [USEFIELDS](USEFIELDS.md)、[POWERDUAL §1](POWERDUAL.md)、[NETDUAL §§1、3.1](NETDUAL.md)。除此不调用 GRH。沿用原 (12)、schedule C、事先一次选定的目标、同一份新旧全体历史。固定一列 parity $c=(c_1,c_2)$。在 (2957) 用同一桥段 $B\ge\sqrt{\mathfrak G_{\rm ax}},\ B>0$ 和参数 $0\le\epsilon\le\epsilon_0$。取任一有限的远段惰性素数面板。用 (2532)–(2536) 的保留类型、(2867) 的 $u_{pi}$，以及 (2922)、(2925) 中的 $\Delta=\delta''_p$。这里 $p>2^{256}$，
$$
 M=(p-1)/2,\quad D=[\operatorname{ord}_p9,\operatorname{ord}_p25]=q^a r,
 \quad q=P^+(D),\quad(q,r)=1,\qquad K=\kappa_q I(r).
$$
以下 $e\mid D$，所需的真方向为 [RAYPRICE §1](RAYPRICE.md) 的
$$
          \Theta_p(e)=\{(A,B')\bmod e:
                  9^{AD/e}\equiv25^{B'D/e}\pmod p\}.
$$
实际只需在一颗有保留零型的素数上读方向。它是本原线，因为 $9,25$ 共同生成阶 $D$ 的循环群，二者指数和 $D$ 的共同 gcd 为 1；约化到 $d\mid e$ 正好是 $\Theta_p(d)$。

### 2.1 算术输入

对每个有保留零型的 $p$ 任取有限 $0\le l_p\le\lambda_{p0}$。无零型令 $l_p=0$。在 (2939) 的 $P_{qr}(x)$ 中，对取大用的两型作如下替换，得 $\widetilde P_{qr}(x)$，
$$
    \widetilde\Psi_{p0}(x)=\max_{0\le y\le x}
                  \{\Psi_{p0}(y)-l_p y^2\},\qquad
    \widetilde\Psi_{p1}(x)=\Psi_{p1}(x).                              \tag{2963}
$$
仍只在保留类型取大，空集为零。$l_p=0$ 时没有变化，因 (2922) 非减；$l_p=\lambda_{p0}<\infty$ 时零型直接移走。

在每个 $D$ 上，每条完整线 $\zeta\in\mathcal P_D$ 取权
$$
 L_{D,\zeta}=\max_{p:D_p=D,\ \Theta_p(D)=\zeta}l_p ,
 \quad W_{qr,\theta}=\sum_{a\ge1}q^{1-a}\!
                 \sum_{\zeta\in\mathcal P_{q^a r}:\ \zeta_r=\theta}
                                         L_{q^a r,\zeta},\qquad
 \Lambda_{qr}=\sum_\theta W_{qr,\theta}.                              \tag{2964}
$$
空集最大值为 0。若 $\Lambda_{qr}>0$，在 §1 以 $\mu_r(\theta)=W_{qr,\theta}/\Lambda_{qr}$ 得 $\mathcal D_q(r)$，否则任取单点分布即可。每个 $q$ 可选自己的有限混合和权，依 §1 该混合在本轮的 $r$ 上相同。

对 $T>0$ 定义（这里 $T$ 仅为实变量）
$$
 \begin{split}
 d_{qr}(T)&=
 \begin{cases}
  f_{qr} T/(1+ f_{qr}T),& q<2^{255},\\
  1,&q\ge2^{255},
 \end{cases}\qquad f_{qr}=2^{-26}r^{1/n}/Z_q\quad(q<2^{255}),\\
 A_{qr}(T)&=\frac{5q}{2T}(\epsilon+B d_{qr}(T)).
 \end{split}                                                        \tag{2965}
$$
$n,Z_q$ 用 (2950) 的表。每个 $q$ 取 $0\le\gamma_q\le1$，要求
$$
               \Lambda_{qr}\le\gamma_q A_{qr}(\mathcal D_q(r))
                      \quad\text{对全部 }r.                          \tag{2966}
$$
(2966) 可以取 $\mathcal D$ 的上界代替，因为 $A$ 递减。每行 $\Lambda$ 的权与 (2963) 用同一组 $l_p$。记 $H_{qr}$ 如 (2868)。

**定理。** 在所列 GRH 下，以下单一算术条件蕴涵 (12)、(N)、LP，另加 A2、V 得 [REPORT §3.1](REPORT.md) 的结论。每列有 $B,\epsilon$，对每个有限面板可取上述满足 (2966) 的参数，使
$$
 \boxed{\begin{split}
 B+5\sum_{q,r}\frac K{qr}
   \sup_{0\le x\le1}\{\widetilde P_{qr}(x)-H_{qr}x
       -(1-\gamma_q) A_{qr}(\mathcal L_q(r)) x^2\}
       \le .101275996229+(\epsilon_0-\epsilon)/2.
 \end{split}}                                                       \tag{2967}
$$
**未证。** 取 $l_p=\gamma_q=0$，由 $\mathcal L_q(r)\ge1$ 有 $d_{qr}(\mathcal L_q(r))\ge d_{qr}$（右侧用 (2956)），所以 (2957) 蕴涵此式。新的选择同时允许只付每个候选零型的一部分，且同一 $q$ 的幂次可以共用本轮系数。

### 2.2 证明

首次完整轮越线的假设下沿用 [BRIDGESHIFT (2942)–(2945)](BRIDGESHIFT.md) 的 $R=B,\ V,F,W=F-V/B$。把 (2945) 的量记为 $x_{qr}$。在每个 $q$ 上还对 $F,W$ 用 [RAYPRICE §2.1](RAYPRICE.md) 的零线投影，得到非负的 $u,u'$，以 $S_{r,\theta}(u)=\sum_{d\mid r}u_{qd,\theta_d}$ 记
$$
 \begin{gathered}
 \kappa_q\sum_{d,\xi}u_{qd,\xi}^2/j_*(d)\le\|F\|_q^2,
 \qquad
 \kappa_q\sum_{d,\xi}(u'_{qd,\xi})^2/j_*(d)\le\|W\|_q^2,\\
 y_{qr,\theta}=\min\{x_{qr}, S_{r,\theta}(u)/5,\
                     \alpha_{qr}+S_{r,\theta}(u')/5\}.
 \end{gathered}                                                       \tag{2968}
$$
$\alpha_{qr}$ 用 (2940)。对实际命中的零型，
$\langle F,\tau_p\rangle\le(5K/D)y_{qr,\Theta_p(r)}$。确实单颗条件比例是 $q^{-a}$ 乘 $(2a'+c_1,2b'+c_2)\bmod r$ 在 $\Theta_p(r)$ 中的指示函数（$a',b'$ 为指数坐标）。$W$ 有符号，投影只对这些完整指示函数使用 (2944) 的右导数证明，不去截断 $W$。恢复 $V/B$ 用 (2943)，此处 $G_0=1$。若按新并集对点指定见证，只在最终对非负 $F$ 的内积处以完整比例上界子集。

按 (2871) 和 NETDUAL §1.2，同时对每颗实际零型用 $y$、对实际非零型用 $x$ 做三份分配。(2963) 及 $0\le y\le x$ 给出普通余项 $\widetilde P$ 和零型新增项 $l_p y^2$。同 $D$ 同完整线的实际活跃零事件逐点相等，故在上界新并集时只须保留其中一颗实际零标签，不改变任何一次历史。保留的那一颗用它**自身**的 $\Delta,u_{p0},l_p$。只在上界 $l_p y^2$ 时按 (2964) 取大，不指定未选中标签替它付款。即便最大权来自另一颗实际非零标签，也不对后者多取一次 $\Delta$。新增项合计至多
$$
              5\sum_{q,r}\frac K{qr}\Lambda_{qr}
                          \sum_\theta\mu_r(\theta)y_{qr,\theta}^2.
$$
由 (2966)，现在只需支付下列两个表达式在每轮的**凸组合**，系数分别为 $1-\gamma_q,\gamma_q$，
$$
    5\sum_r\frac K{qr} A_{qr}(T_r)
                 \sum_\theta\mu_r(\theta)Y_{r,\theta}^2 .
$$
普通项取 $T_r=\mathcal L_q(r),Y=x_{qr}$（单点），用 (2859)。方向项取 $T_r=\mathcal D_q(r),Y=y_{qr,\theta}$，用 (2960)。两者各自上界都是
$$
  \frac\epsilon2\|F\|_q^2+\frac B2\|W\|_q^2
       +\mathbf1_{q<2^{255}}\frac{2^{-26}}{2B} g_q^2 .              \tag{2969}
$$
前两项在 (2968) 或 (2945) 取对应投影。对含 $B$ 的那部分，低轮先用
$d_{qr}(T_r)Y^2\le(Y-\alpha_{qr})_+^2+f_{qr}T_r\alpha_{qr}^2$；
乘 $1/T_r$ 后最后一项的 $T_r$ 消去，$\mu_r$ 总量 1，故由 (2950) 得 (2969) 的末项。高轮 $\alpha=0$。两次独立投影的预算没有相加。$H_{qr}$ 仍只按普通的 $x_{qr}$ 由原 $t$ 支付。和遍 $q$，(2942) 消掉 $W$ 的平方，(2958) 的同一笔余量足够，按 (2941) 的证明即得矛盾。

## 3. 检查与重放

~~~sh
python3 -I -B -S code/anglediagonal.py | cmp - code/receipts/anglediagonal.txt
~~~

在 $11\le p\le2^{20}$ 的惰性素数中取 $q\le23,\ r\le256,\ 3^D\equiv-1\bmod p$，即 parity 10 的活跃条件。不筛 (2505) 的远段门槛。用 fibrekit 的两轴阶和最大素因子 $q$，由 $D$ 的分解取完整 $q$ 幂。所有完整线试用单位权，按 $q^{1-a}$ 投影。两配置 $z_\ell=1/(\ell+1),1/2$ 各占一半，$a_{r\theta}=1$。

[收据](code/receipts/anglediagonal.txt) 有 150 颗、150 对不同的 $(D,\zeta)$、145 对应的 $(q,r,\theta)$，在 101 行检查 202 个局部行和、251 个有序对相合的全体约数以及 40 次带符号的 (2960) 有限和。相对同一混合的无方向价，36 行严格下降，最小比值发生在 $q=13,r=105$，为 $3735786821/6403216698$。没有在这张表看到重复完整线，故另对原键各赋三种人工权测试最大值，共 450 项。不把这里的单位权当成真实 $\lambda$，也不由这个例子估算 (2967) 的全和。内部对照 (503)、(2590)、(2596)、(2859)、(2863)、(2944)，(2960) 的新步骤为有限行矩阵的初等计算。
