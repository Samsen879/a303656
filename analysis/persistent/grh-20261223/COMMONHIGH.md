# 大于四次根的共同指标，合数支撑和低位方向的加权分布

## 1. 在 (5659) 的每个可行点上使用（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

固定 [SHAREDCUT (5640)–(5656)](SHAREDCUT.md) 的任意 $J$、parity、允许的 $\mathcal D$ 以及任意可行点。只讨论 $\mathcal T_J$ 的零格 $i=(p,0)$，包含 $h=g$，不另限两轴。以下 $p$ 均为 $3\bmod4$ 的真素数。采用 [COMMONPAIR (3911)](COMMONPAIR.md) 的
$$
 \begin{gathered}
 M=(p-1)/2,\quad h=\operatorname{ord}_p 9,\quad g=\operatorname{ord}_p 25,
 \quad D=[h,g],\quad C=M/D,\quad q=P^+(D),\quad Q=q^a\Vert D,\quad r=D/Q,\\
 j=\lfloor\lg p\rfloor,\quad X=2^j,\quad V=\ln X,\quad H=\ln V,\quad
 \alpha=\ln C/V,\qquad \theta=\ln Q/V .
 \end{gathered}                                                    \tag{5800}
$$
$\omega$ 不计重数，$\Omega$ 计重数，$\operatorname{rad}(1)=1$。取 $n_{\le z}=\prod_{\ell\le z}\ell^{v_\ell(n)}$、$\omega_z(n)=\omega(n_{\le z})$，乘积下标 $\ell$ 只过素数。定义两份固定的零格集合 $\mathcal F,\mathcal G$。结论为
$$
 \boxed{\qquad
 \sum_{i\in\mathcal F\cup\mathcal G}s_i
       \le \sum_{i\in\mathcal F\cup\mathcal G}b_i < 2^{-400}.
 \qquad}                                                          \tag{5801}
$$
所以 (5659) 中的最大值，至多为**同一个可行域上**将目标中的这两份 $s_i$ 省掉后的最大值加 $2^{-400}$。原有 $\mathscr D_{c,J}$、$\mathbf K_{c,J}$ 和全部矩约束不改，(5660) 的预算不变。每个 $J$ 只加一次。**最终范围和使用条件见 §10 (5879)–(5880)**。§7 将 §1.2 的上端推至 $1/3-2/\lfloor(\lg H)/4\rfloor$，§8 将 §1.1 换成 (5842)，再按两轴的实际重叠和不同指标删去 (5853)。§9 利用 (5651) 将 (5804) 的 $Q$ 下端降到 $C/V^{1.40}$，§10 还允许每份联合投影选择 (5875) 的方向名单。对所有这些集合的并集仍只付一次 $2^{-400}$。本篇不要求先选到有效的 (5642) 迭代名单，也没有把 (5801) 解释成逐颗 $R_i$ 的总和上界。

### 1.1 不限 $C$ 的上端，一起计真指标、真阶和 top

在 $H\ge128$、$\alpha\ge1/4$ 时设
$$
 \begin{split}
 T(n)&=\frac{(1-1/H)\ln(n/\operatorname{rad}(n))+
                        (H-4\ln H)\omega(n)}V,\\
 \chi(d)&=\min\{2\ln d/V,\ 1/2-\ln d/V\},\\
 A_p&=\max\left\{T(M),\ T(C)+T(D),\
                \max_{d\mid C,\ d\le X^{.4}}\big(T(d)+\chi(d)\big)\right\},\\
 \mathcal F&=\{i:\ A_p+[\theta-\alpha+T(C)]_+\ \ge\ \alpha+4/H\}.
 \end{split}                                                       \tag{5802}
$$
本行所列范围以外不选入 $\mathcal F$。$d$ 可合数、含重复素因子，也可取 1。这里只在 §2 计 $d\mid C$ 的位置时用两族 $(d,d,d)$ 的 GRH。下表各行是 $H\ge5000,\ \alpha\ge1/4$ 时分别足以入选的条件。$s$ 表素数。

|$\alpha$ 上端|附加条件|
|---:|---|
|$.317$|存在 $d\mid C,\ \sqrt C\le d\le X^{.16}$，且 $Q\ge C X^{.0008}$|
|$.44$|存在 $d\mid C,\ X^{.166}\le d\le X^{.167}$，且 $\theta\ge2\alpha-.331$|
|$.375$|$s^2\mid C,\ X^{.084}\le s\le X^{.12}$，不限 $Q$|
|$.42$|$s^3\mid C,\ X^{.056}\le s\le X^{.076}$，不限 $Q$|
|$.41$|$a\ge2,\ \theta\ge.548$|
|$.475$|$a\ge16,\ \theta\ge.492$|
|$.385$|$\omega(C),\omega(r)\ge .10 V/H,\ \theta\ge.49$|
|$.42$|$\omega(C)\ge .18 V/H,\ \omega(r)\ge .25 V/H$，不限 $Q$|
|$.33$|$q\le V^2$|

特别地，平方、立方两行都可以取 $s$ 以外含任意个素因子的 $C$。第一、二、五至七行利用同一 top 下的二次价。

### 1.2 有近平方根约数时，完整的 $\omega(r)$ 两端和小 $q$ 支

以下常数有意留余量。取
$$
 \begin{gathered}
 H\ge2^{512},\qquad \tfrac14\le\alpha\le .317,\qquad
 d=\max\{n\mid C:n\le X^{.16}\},\qquad d\ge\sqrt C,\\
 R=2^{400}+\ln H,\quad T_0=\exp(32R),\quad
 B=\lceil32R\rceil,\qquad Z=X^{1/B},\qquad Y=X^{1/128},\\
 \mathcal L=\{1,2,\ldots,\lfloor H\rfloor\}\cup\{H\},
 \qquad L_t=\exp(\exp t),\quad
 \Delta_t=48\left(R+\sqrt{(t+1)R}\right).
 \end{gathered}                                                    \tag{5803}
$$
取 $\mathcal G$ 为 (5803) 全部限制下符合以下任一行的零格
$$
 \boxed{\begin{array}{ll}
 \mathrm{a}& d^2/C>T_0,\\
 \mathrm{b}& D_{\le Z}>Y,\quad\text{或}\quad
                 D_{\le Z}/\operatorname{rad}(D_{\le Z})>T_0,\\
 \mathrm{c}& |\omega_{L_t}(r)-t|>\Delta_t\quad\text{对某个 }t\in\mathcal L,\\
 \mathrm{d}& Q\ge C/V^{.24}.
 \end{array}}                                                     \tag{5804}
$$
因 $D\ge X^{1-\alpha}/2>Y$，$\mathrm b$ 含 $q\le Z$ 的全支。$\mathrm c$ 含 $|\omega(r)-H|>\Delta_H$，且 $\Delta_H/H<10^{-5}$。这两条均不限 $Q$。$\mathrm d$ 不要求 $\omega(r)$ 小或 $C$ 有大素因子。起点远大于 $j=2^{8192}$，本篇没有解决早窗。例子是 $C$ 含两颗不同素数、两者各约 $X^{.15}$ 时，(3918) 的 $C^3/\sqrt X$ 对应 $X^{.4}$，(5804) 将二次价适用的 $Q$ 下端降到 $C/V^{.24}$。这不主张此类真素数必有无穷多个。

这里新增的 GRH 调用如下，本篇不使用 LOGSPLIT (1144)。

* §3.2 对奇 $d\le X^{.16},\ w\le Y$ 用两族 $(dw,d,d)$。
* §3.3 对 $w\le Y,\ E\mid w,\ i,l\le X^{1/1024}$ 用两族 $(dw[i,l],v,v)$，$v\mid dE$。其中 $w$ 为奇数，$i,l$ 为奇平方自由数。用 [SUBFIELD §2](SUBFIELD.md) 和 [ANGLEMEAN (482)–(484)](ANGLEMEAN.md) 的子群与筛权。
* §§6、7 的剩余形状只需再用 §2 的 (5802)。§7 将方向筛的支撑扩大到 (5836) 后列出的域。§8 再取两族 $(m,u,v)$，$m\le X$ 为奇数，$u\mid m,\ v\mid m$，各自的用处列在 (5842)、(5849) 后及 §8.4 的三行表中。§9 用同样的方向筛，§10 在 (5876) 取两族 $(dF[i_1,i_2],v,v)$，$v\mid dF$。各步只要求开头两族的零点假设。接回 (5659) 的原用域仍以 SHAREDCUT 和 REPORT 为准。

## 2. 证明 (5802) 的全表上界

### 2.1 同一素支撑的两个计数

在每窗内都用该窗的 $V,H,T$。记 $\tau_0(n)$ 为正约数个数。对 $H\ge128,\ 1\le n\le X$ 有
$$
 \tau_0(n)\le X^{.9/H},\qquad 0\le T(n)<3,\qquad
 \sum_{n\le U}X^{T(n)}\le U X^{8/H^2}\quad(1\le U\le X).          \tag{5805}
$$
先按 $V^{.8}$ 分开素数，小的每个给 $\ln\tau_0(n)$ 至多 $\ln(2j)\le H+2$，大的合计至多 $(\ln2)V/(.8H)$。用 $H(H+2)e^{-.2H}<.001$ 得第一式，$2^{\omega(n)}\le\tau_0(n)$ 给第二式。第三式对每个 $n$ 用 $U/n$ 放大，再取 Euler 积。其对数至多
$$
 \frac{V}{H^4}\sum_{s\le X,\ s\ {\rm prime}}
             \frac{1}{s(1-s^{-1/H})}\le\frac{8V}{H^2}.
$$
因为 $(1-s^{-1/H})^{-1}\le1+H/\ln s\le2H$ 且 $\sum_{s\le X}1/s\le4H$，后者用 [COMMONPAIR §8.2](COMMONPAIR.md)。这里的 $\omega$ 折扣和重因子折扣在同一个 $T(n)$ 内相加。

固定 $m=\lfloor\lg C\rfloor,\ n=\lfloor\lg Q\rfloor,\ a=v_q(D),\ k=\lfloor V T(C)\rfloor$，设
$$
 W=2^m,\quad P=2^n,\quad U=X/W,\quad u=k/V,\quad
 g_*=\left[\frac{\ln(2P/W)+1}V+u\right]_+,\quad
 A_*=\frac{\ln W}V+\frac4H-g_*.
$$
只取该组属于 $\mathcal F$ 的格。它们均有 $A_p\ge A_*$，$U/4\le D<U$。记该组在**固定一个真阶 $D$** 时的颗数上界为 $N_C$，全组总数为 $N$。有
$$
 N_C=2W X^{8/H^2-u},\qquad N\le80j X^{1+16/H^2-A_*}.              \tag{5806}
$$
确实固定 $D$ 后，$C$ 唯一决定 $p$，故 (5805) 给首项。对 $T(M)$ 过线，用 $M<X$ 得到 $X^{1+8/H^2-A_*}$。对 $T(C)+T(D)$ 过线，用 $C<2W,D<U$ 得到 $2X^{1+16/H^2-A_*}$。二者均没有把 $M$ 的不同分解认作不同素数来求下界。

对剩下的约数支，固定奇 $1<d\le X^{.4}$。由两族 $(d,d,d)$ 的 GRH，[SPLIT (3)](SPLIT.md) 给出
$$
 \#\{p:\ j,\ d\mid C\}
 \le X/(Vd^2\varphi(d))+8\sqrt X \le X/d^3+8\sqrt X .             \tag{5807}
$$
这里用 $\ln(60d^3)\le1.21V$ 和 $d/\varphi(d)\le32H\le V$，同 COMMONPAIR §9.1，该证明只需 $d$ 奇且在上端内。若 $L\le d<2L$ 为二进段，则 $\chi(d)\le\chi(L)+2\ln2/V$，所以本段能过线的 $d$ 至多 $8L X^{8/H^2+\chi(L)-A_*}$ 个。其中 $d=1$ 直接用人数至多 $X$ 即可。乘 $9\max(X/L^3,\sqrt X)$，用 $L\max(X/L^3,\sqrt X)=X^{1-\chi(L)}$，每段至多 $72X^{1+8/H^2-A_*}$。段数至多 $j$。这就证明 (5806)。

### 2.2 逐真阶的计数放在搭档端

对同轮的两个零格，分别在 [SHAREDNORM (5604)、(5608)](SHAREDNORM.md) 取 [BRIDGEGRAM (4401)–(4404)](BRIDGEGRAM.md) 或全低位两线交点上界，有
$$
  b_i\le5\kappa_q I(r)/D,\qquad
  B_{ii'}\le \frac{\kappa_q I([r,r'])(r,r')}{DD'},\qquad
  \left(\sum_{i\in S} b_i\right)^2
         \le\sum_q\sum_{i,i'\in S:\ q_i=q_{i'}=q}B_{ii'}.          \tag{5808}
$$
$S$ 可横跨多轮。末式因各轮作正交直和，$\sum_q f_q^2=1$，取 $f$ 和所选 $X_i$ 之和的 Cauchy。不同素数的交点数至多 $(r,r')$，自项也成立。这里的 $X_i,B_{ii'}$ 均为矩模型的量，$X_i$ 并非素数窗的端点。以后把同组同轮固定，第一个 $i$ 也固定。$a$ 固定使所有搭档 $Q'=Q$。

对于 $e\mid r$，$r'$ 至多有 $U/(Qe)$ 个倍数位置，因而
$$
 \sum_{i':\,Q'=Q,\ e\mid r'}\frac1{D'}\le\frac{4N_C}{Qe}.
$$
所以用 $(r,r')=\sum_{e\mid r,\ e\mid r'}\varphi(e)$ 以及 $I(r)\le\tau_0(r)$、$I([r,r'])\le I(r)I(r')$，得
$$
 \sum_{i\text{ 本组}}b_i\le27 X^{.9/H}N/U,\qquad
 \left(\sum_{i\text{ 本组}}b_i\right)^2
           \le\frac{64}3 X^{2.7/H}\frac{N_C N}{P U}.              \tag{5809}
$$
取 $g_*=0$ 用首式，得到 $2160j X^{16/H^2-3.1/H}$。取 $g_*>0$ 用后式，因 $X^{g_*}=2\exp(1)P X^u/W$，平方至多 $2^{15}j X^{24/H^2-1.3/H}\le 2^{15}jX^{-1/H}$。因此每组至多 $2^{12}j X^{-1/(2H)}$。$(m,n,a,k)$ 至多 $4j^4$ 组，本窗合计
$$
     \sum_{i\in\mathcal F:\ j} b_i
       \le 2^{14} j^5 X^{-1/(2H)}\le j^{-4}.
 \qquad \sum_{i\in\mathcal F} b_i<2^{-500}.                        \tag{5810}
$$
最后两步由 $H\ge128,\ j=e^H/\ln2$，$e^H/(2H)>14+9(H+1)$，且 $j>2^{184}$。这笔合计已容许 $\mathcal D$ 的任意选择。

**§1.1 的表。** 前两行分别取 $\chi(d)\ge\alpha,\ \chi(d)\ge.332$。第三、四行取 $d=s^2,s^3$，因 $\ln d/V>1/6$，有 $\chi(d)+T(d)\ge .5-\ln s/V-.4/H$。第五、六行有 $T(D)\ge(1-1/H)(1-1/a)\theta$。第七、八行用 $T(n)\ge .993H\omega(n)/V$。第九行因 $\ln\operatorname{rad}(D)\le2H\omega(D)$，故 $T(D)\ge .993(1-\alpha-\ln2/V)/2$。这些端点均能代回 (5802)。

## 3. 任一可行点的低位分布和 $\omega$ 的指数权

[ANGLEMEAN §§2–4](ANGLEMEAN.md) 已给出根据小素数部分选择筛高的方向平均，[COMMONPAIR §10](COMMONPAIR.md) 在窄区间中还对超出固定截断的例外用了矩。这里需要在**整个** $X^{.125}\le d\le X^{.16}$ 上同时控制小素数个数的上下尾、重复素因子和截断的深度。为此在方向筛上附加指数权，并把截断深度的尾和保留到最后。本节假定 $H\ge 2^{512}$，$R,B,T_0,Y,Z$ 如 (5803)。

### 3.1 一份各颗通用的测度

给定奇素数幂坐标按素数递增的联合分布 $\nu$。只要求在给定此前各块时，本块相对于 Haar 的密度至多 2。需要的坐标有限，允许高位和表外素数独立补 Haar。对任一真素数记
$$
      P_p(\nu)=Q^{-1}\nu\{(x,x')\bmod r\in \xi_p(r)\},\qquad
      \xi_p(n)=\{(x,x')\bmod n:
               (9^x25^{-x'})^{D/n}=1\bmod p\}\quad(n\mid D).         \tag{5811}
$$
这就是到期块用 Haar 的方向比例。在任一可行点，$\tau=0$ 时 (5604)、(5608) 已令 $b_i=0$。否则取 (5647) 的 $\rho/\tau$ 作轨道串联合分布，在每个给定的串上对各轨道独立均匀取点。因轨道质量上界是 $\nu_v/(1-\delta_q)\le2\nu_v$，给定前面各具体点后仍满足所需密度。串的前缀质量不会被其后层的分解改变。[SHAREDCUT (5654)](SHAREDCUT.md) 取单格、$d$ 在该式中取 $r$，用**第一步**和 $h_u\le\rho_u$，得到
$$
             s_i\le b_i\le5\kappa_q\tau P_p(\nu)
                               \le(20/3)P_p(\nu).                  \tag{5812}
$$
这里没有在每一颗使用不同的 $\nu$。单独用完全 Haar 的另一份分布时，$P_p=1/D$，后文据此计真素数的倒数和，不要求该分布本身对应一个可行点。

固定奇 $1\le d\le X^{.16}$，在 $d\mid C$ 的全部位置写
$$
 m=M/d,\quad \mathcal A_d=\frac X{Vd^2\varphi(d)},\qquad
 y_l=X^{1/l},\quad E_l=m_{\le y_l},\quad
 l_0=1024,\quad l_*=\min\{l\ge l_0:E_l\le Y\}.
$$
此处 $m$ 换指余因子，$l$ 取整数。对任一 $3\le L\le X$ 设 $\mu_L=\sum_{3\le s\le L,\ s\ {\rm prime}}1/s$。用 $P_p=P_p(\nu)$，以下各和均只过本窗惰性真素数且 $d\mid C$：
$$
 \boxed{\begin{aligned}
   \sum D P_p\exp\{\lambda(\omega_L(m)-\mu_L)\}
        &\le \mathcal A_d\exp(2^{399}+\lambda^2\mu_L)
                         &&(-1/2\le\lambda\le1/2),\\
   \sum_{l_*>B} D P_p &\le \mathcal A_d e^{-10R},\\
   \sum_{l_*\le B}D P_p
        (m_{\le Z}/\operatorname{rad}(m_{\le Z}))^{1/4}
        &\le\mathcal A_d\exp(2^{399}).
 \end{aligned}}                                                     \tag{5813}
$$
全表取 $p\le2^J$ 时即可使用这些上界。若需多计表外位置，按前述方法一次性补坐标。

### 3.2 深度超过 $H^4$ 的代价

记 $l_\infty=\lfloor H^4\rfloor$。对任意奇 $w\le Y$，在 $d\mid C,\ w\mid m$ 的位置，两族 $(dw,d,d)$ 的 GRH 给
$$
      N(d,w)\le 2\mathcal A_d/\varphi(w).
                                                                    \tag{5814}
$$
这一步同 COMMONPAIR §10.2，$d^2\varphi(dw)\le X^{.48+1/128}<X^{.49}$，故 SPLIT (3) 的误差 $8\sqrt X$ 不超过该主项的上界 $\mathcal A_d/\varphi(w)$，并用 $\varphi(dw)\ge\varphi(d)\varphi(w)$。

若 $l_*>l_\infty$，则 $m$ 有一个 $y_{l_\infty}$-smooth 约数 $Y/y_{l_\infty}<w\le Y$，依次乘因子、越线前停下即可。令 $z=y_{l_\infty},\ \sigma=1/\ln z\le1/4$。对这些 $w$ 的 $1/\varphi(w)$ 插入 $(w z/Y)^\sigma$，如 (3963) 前的 Euler 积，所得上界为 $\exp(1-l_\infty/128+30H)$。这里 $s^\sigma\le e^1<3,\ s^{\sigma-1}<1/2$ 对 $3\le s\le z$，且 $\sum_{s\le X}1/(s-1)\le5H$，均只取素数。故这些位置的总数不超过 $\mathcal A_d e^{-H^4/256}$。

另取 $b$ 为 $m$ 的最小 $\lfloor\omega(m)/128\rfloor$ 个不同素因子之积。由于这些因子的对数平均不超过所有不同素因子的对数平均，$b\le X^{1/128}=Y$，空积为 1。由 $16^{\omega(m)}\le2^{512}(2^{512})^{\omega(b)}$ 和 (5814)，
$$
       \sum 16^{\omega(m)}
          \le 2^{513}\mathcal A_d
               \prod_{3\le s\le X}\left(1+\frac{2^{512}}{s-1}\right)
          \le\mathcal A_d\exp(2^{515} H).                            \tag{5815}
$$
乘积仍只取素数。按 (5811) 的逐块密度，$D P_p\le2^{\omega(m)}$。第一行的指数权至多 $2^{\omega(m)} e^{2H}$。Cauchy 给 (5813) 前两行在 $l_*>l_\infty$ 上的贡献都至多 $\mathcal A_d\exp(2H+2^{514}H-H^4/512)<\mathcal A_d e^{-20R}$。第三行因 $B<l_\infty$ 不含此段。

### 3.3 方向筛的主量在本处的形式

令 $l_*=l\le l_\infty$，$y=y_l,\ E=E_l$。$l=l_0$ 时取 $w=E,\ z=y$；$l>l_0$ 时取 $z=y_{l-1}$。后一情形下，从 $E$ 起把 $y<s\le z$ 的素因子按大小含重数乘入，首次超过 $Y$ 以前一刻停下。由 $E_{l-1}>Y$，得到 $w$ 具有
$$
  w\mid m,\quad w\le Y,\quad w_{\le y}=E,\qquad
  P^-(m/w)>y,\quad P^+(w)\le z,\qquad
                       w>Y/z\quad(l>l_0).                          \tag{5816}
$$
$P^-(1)=\infty,\ P^+(1)=1$。在奇数模数的平方群指数中，记 $9,25$ 对同一生成元的指数为 $\lambda_1,\lambda_2$。令 $\mathbf v=(\lambda_1/d,\lambda_2/d)\bmod E$，$F$ 为此向量的加法阶。因 $d\mid C$，二指数可除以 $d$，且 $F=D_{\le y}$。按 ANGLEMEAN (480)，两项相等时也计两项，
$$
       D P_p\le2^l\sum_{\nu'=\nu,\nu_F}
                 F\int\mathbf1_{\mathbf v\cdot(x,-x')=0\bmod E}
                       \,d\nu'.                                    \tag{5817}
$$
确实，在 $q>y$ 时，前面用 $\nu$ 的小素数边缘，余下每个素数块对 Haar 的增幅至多 2，只需 $\omega(m/E)\le l$ 次。在 $q\le y$ 时 $F=D$，用 $\nu_F$，即严格早于 $P^+(F)$ 各块的 $\nu$ 边缘，再补 Haar。$F=1$ 的第二份测度可任取 Haar。两支都只用同一套测度，第二份按 $F$ 定，与不同素数的自适应选择无关。

对固定 $l,w$ 去掉 (5817) 的外因子 $2^l$。所余各项对符合 (5816) 的全部位置求和，至多为
$$
                 \frac{41\mathcal A_d}{\ln y}\frac{B_*(w)}w,
 \qquad B_*(w)=\prod_{s\mid w,\ s\ {\rm prime}}(1+5/s).              \tag{5818}
$$
具体用 ANGLEMEAN (481)–(484)，这里核对与该文参数不同的部分。

* 固定 $E=w_{\le y},F\mid E,x,x'$ 后，向量条件放宽为 $F\mathbf v=0,\ \mathbf v\cdot(x,-x')=0$。子群大小 $F(F,x,x')$；$\int(F,x,x')\,d\nu'\le\prod_{s\mid F}(1+2/s)$，因共同被 $u\mid F$ 整除的概率至多 $2^{\omega(u)}/u^2$。仅此处与 (5817) 需要对轨道串的密度约束。
* 平方筛的两个指标 $i_1,i_2$ 是 $\le y$ 的奇平方自由数。以 $u=d,\ e=E$ 代入该文的子群计数，GRH 仅在两族 $(dw[i_1,i_2],v,v)$，$v\mid dE$ 使用。$dw[i_1,i_2]\le X^{.16+1/128+2/1024}<X$，$dE\mid dw[i_1,i_2]$，域次数 $\varphi(dw[i_1,i_2])(dE)^2/(F(F,x,x'))\le X^3$。由 SUBFIELD §2 对 ATOMS (201) 第一行的转用，(482) 仍可取误差 $16V\sqrt X$。所用零点系数为 $(5.95+8.75\cdot .701)/6<2.02$，同 COMMONPAIR §10.1。按 (483) 的平方筛计数和 (484) 的积分，给
$$
        \left(\frac{9\mathcal A_d}{\ln y}
                   +32\sqrt X\,Y^2 y^2\right)\frac{B_*(w)}w.
$$
* 因 $d^3Y^2 y^2 V^2\le X^{.48+2/128+2/1024}V^2\le\sqrt X$，此式至多 (5818)。这里直接取 $Y=X^{1/128}$，没有借用 (478) 的终值常数。

### 3.4 同一个 Euler 积给出三种权

设 $t_0=\exp\lambda,\ |\lambda|\le1/2$，先付第一行指数权，第二、三行取 $\lambda=0$。由 $\omega_L(m)\le\omega_L(w)+l$，非中心部分的权至多 $2^l t_0^{\omega_L(w)}$。若 $\lambda$ 为负，用 $\omega_L(m)\ge\omega_L(w)$ 即够。第三行因 $l\le B$ 有 $m_{\le Z}\mid E\mid w$。故三种权都可用下列和，连同 (5817) 的外因子共取 $4^l$：
$$
       \sum_w \frac{B_*(w)}{w}
             t_0^{\omega_L(w)}(w/\operatorname{rad}(w))^{1/4}.
$$
初段 $l=l_0$ 取 $\sigma=0$，其余取 $\sigma=384\ln2/\ln z\le1/8$，因为 $l\le H^4$。用 $(zw/Y)^\sigma$ 放大，和至多
$$
 \left(\frac zY\right)^\sigma
 \prod_{3\le s\le z}
     \left(1+\frac{(1+5/s)t_s s^{\sigma-1}}{1-s^{\sigma-3/4}}\right),
 \qquad t_s=\begin{cases}t_0&s\le L,\\1&s>L,\end{cases}             \tag{5819}
$$
乘积只过素数。后者不含首因子时至多为
$$
       l(\ln z)\exp\left(2^{390}+(t_0-1)\mu_L\right).               \tag{5820}
$$
给出常数细节。对 $v\ge3$ 有 $\ln\ln v-2\le\mu_v\le\ln\ln v+3$，由 COMMONPAIR §§2.1、10.3 的调和和比较，扣掉 $1/2$ 即得。取对数后先收 $\sum t_s/s=\mu_z+(t_0-1)\mu_{\min(L,z)}$，换成 $\mu_L$ 的损失至多 $\ln l+5$。再由凸性 $s^\sigma-1\le2^{384}\ln s/\ln z$ 和 $\sum_{s\le z}(\ln s)/s\le2\ln z$，第二笔 $\sum t_s(s^\sigma-1)/s\le4\cdot 2^{384}$。最后 $(1+5/s)/(1-s^{\sigma-3/4})-1\le13 s^{-5/8}$，故第三笔不超过 $26\sum_{n\ge2}n^{-3/2}\le52$。合起来得到 (5820)。

代回去，$\ln z/\ln y\le2$ 且 $\exp\lambda-1-\lambda\le\lambda^2$。每个 $l$ 的贡献至多
$$
 \mathcal A_d\exp(2^{390}+\lambda^2\mu_L)\,82l\,4^l
 \begin{cases}
      1&l=1024,\\
      2^{387-3l}&l>1024.
 \end{cases}                                                       \tag{5821}
$$
第二行用了 $(z/Y)^\sigma=2^{384-3(l-1)}$。从 $l=1024$ 求和，最后的常数乘数小于 $2^{2100}$。只从 $l>B$ 求和时，$82\cdot2^{387}\sum_{l>B}l\,2^{-l}\le2^{-B/2}$，乘 $e^{2^{390}}$ 后小于 $e^{-11R}$，这里用 $16\ln 2>11.08$。加上 §3.2 便证明全部 (5813)。

## 4. 对所有近平方根约数合计

### 4.1 选最大允许约数

在 (5803) 内，若 $d>X^{.159}$，则 $\chi(d)>.318$，由 (5802) 已付。下文只需处理 $d\le X^{.159}$。设
$$
              e=C/d,\qquad A=C_{\le X^{.001}},\qquad d=A f .
$$
最后的等式和下列限制都由最大性得到：
$$
       P^-(e),P^-(f)>X^{.001},\qquad
          e A\le d,\qquad \frac C{d^2}\le\frac1A .                 \tag{5822}
$$
若 $e$ 有一个 $\le X^{.001}$ 的素因子，乘上 $d$ 会更大仍不过上端，矛盾。故 $A\mid d$。从 $e\le d$ 逐次乘入 $A$ 的素因子，若第一次超过 $d$，所得仍不超过 $d X^{.001}\le X^{.16}$，又矛盾。因而在所有这些 $d$ 上可用
$$
     \sum_d\frac1{\sqrt A\varphi(d)}\le e^{30}.                     \tag{5823}
$$
此处及以下对 $d$ 只按整数值计一次，因为 $A=d_{\le X^{.001}}$。写 $d=Af$，第一项的 Euler 和 $\sum_{A\ {\rm odd}}1/(\sqrt A\varphi(A))$ 的对数至多 $3\sum_{n\ge2} n^{-3/2}\le6$。第二项 $\sum_f1/\varphi(f)$ 仅用 $X^{.001}<s\le X$ 的素数，乘积对数至多 $\sum_s s/(s-1)^2\le \ln1000+5+4$，由 §3.4 的素数和以及 $s/(s-1)^2\le1/s+4/s^2$ 得到。该界允许重复素因子，未把 $e$ 认作素数。

### 4.2 (5804) 的前三行

全用 (5812)，逐颗至多 $(40/3)(C/X)D P_p$。先在本窗固定 $d$，求和时 $C$ 可以不同。第一行 $\mathrm a$ 有 $C/d^2\le(A T_0)^{-1/2}$。用 (5813) 第一式 $\lambda=0$，再对 $d$ 用 (5823)，本窗此笔至多
$$
       \frac{40e^{30}}{3V}\exp(2^{399}-16R).
$$
以后都用 $C/d^2\le1/A$。若 $D_{\le Z}>Y$，则 $l_*>B$。所有 $l_*>B$ 的位置一起先用 (5813) 第二式。其余若 $D_{\le Z}/\operatorname{rad}(D_{\le Z})>T_0$，这个比值在 $m$ 上不小于它在 $D$ 上的值，用第三式。因此第二行未计 $d^2/X$ 的方向和至多
$$
          \mathcal A_d(e^{-10R}+\exp(2^{399}-8R)).
$$

对第三行，因 $m=eQr$ 且 $P^-(e)>X^{.001}$，$\omega_{L_t}(m)$ 与 $\omega_{L_t}(r)$ 差至多 $1001$。用 $|\mu_{L_t}-t|\le3$，若第三行发生，则有
$$
    |\omega_{L_t}(m)-\mu_{L_t}|>
                 24\left(R+\sqrt{(t+1)R}\right).
$$
在 (5813) 第一行分别取 $\lambda=\pm\min\{1/2,\sqrt{R/(t+3)}\}$。有 $\lambda^2\mu_{L_t}\le R$，而 $24|\lambda|(R+\sqrt{(t+1)R})\ge12R$。两边各付一次，加总至多 $H+1$ 个 $t$，得到本行相应方向和小于 $\mathcal A_d e^{-8R}$。连同前两行、(5823) 以及 $d^2\mathcal A_d/X=1/(V\varphi(d))$ 得
$$
 \begin{split}
   \sum_{\mathrm{a,b,c}:\ j,\ d\le X^{.159}} b_i
                      &\le\frac{e^{-4R}}V,\\
   \sum_{p\ {\rm 满足}\ (5803):\ j,\ d\le X^{.159}}\frac1D
                      &\le V^{-1+.0001}.
 \end{split}                                                       \tag{5824}
$$
第二行把 $\nu$ 换为 Haar，(5813) 第一行在 $\lambda=0$ 时给 $2e^{30+2^{399}}/V$，用 $H\ge2^{512}$ 即可。这里第二行不要求任一 a–d 过线。

## 5. 用当前的 $\omega$ 范围筛搭档，越过 $Q=C$

只计前几步未付的位置，保留 (5803) 且 $d\le X^{.159}$。以下以 $\eta=10^{-4}$ 记误差余量。$R/H\le 2^{-111}$，$\Delta_t\le10^{-5}H$，因为 $(2^{400}+\ln H)/H$ 在下端以后递减。未被 $\mathrm b,\mathrm c$ 收取给出
$$
 \begin{gathered}
  q>Z,\quad a\le B,\quad
  \Omega(r)-\omega(r)\le(\ln T_0)/\ln2+B\le10^{-5}H,\quad
                            \Omega(r)\le(1+\eta)H,\\
  \#\{s\mid r:s>L_t,\ s\ {\rm prime}\}\ge H-t-2\eta H
                               \qquad(t\in\mathcal L).              \tag{5825}
 \end{gathered}
$$
大于 $Z$ 的素因子连重数不超过 $B$。这里用的是从同一个 $D$ 来的 $r$ 和 $q$。下文 $W=2^m\le C<2W$，$m$ 又指二进段。

### 5.1 固定真阶时得到三个对数因子

对任意真阶 $D$，本窗本段余下的 $C$ 数至多
$$
                              W V^{-3+.0001}.                     \tag{5826}
$$
为证此式，取 $A,f,e$ 如 (5822)，有 $A\le T_0$，
$$
       \sqrt W\le Af\le\sqrt{2W T_0},\qquad
       W/(Af)\le e<2W/(Af).
$$
两个待筛未知数 $f,e$ 都大于 $X^{.12}$。以下使用 [COMMONPAIR (3922)–(3923)](COMMONPAIR.md) 的筛，写出截断。设 $N\ge X^{.11}$，在 $N\le u<2N$ 上要求 $P^-(u)>X^{.001}$，若 $\epsilon=1$ 再要求 $2tu+1$ 为素数，其中 $t$ 为正整数。可用的个数至多
$$
           2^{23} J_0(2t)^\epsilon N V^{-1-\epsilon},
           \qquad J_0(v)=v/\varphi(v),\quad\epsilon=0,1 .           \tag{5827}
$$
确实在 (3922) 将筛素上端取 $X^{.001}$，乘积上端 $X^{.008}$，每个禁根 0 都取，第二个禁根在 $\epsilon=1,\ s\nmid 2t$ 时取。真素数 $2tu+1$ 大于筛素上端。因 $(X^{.008})^2(1+.008V)^2\le N/V^2$，误差仍可吸收。乘积截断时 $\ln d$ 期望至多筛素上端对数的四倍，如 (3923) 仍付两倍完整乘积的倒数。故系数取 $2 e^1 1000^{1+\epsilon}+1\le2^{23}$ 即足够。

固定 $A,f$ 后，取 $t=DAf,\ \epsilon=1$ 筛 $e$，用 $J_0(2t)\le32H$（非空组 $2t\le2X$）。再对 $f$ 取 $\epsilon=0$，从 $\sqrt W/A$ 起按二倍段求 $\sum_f1/f$，至多 $(3+\ln T_0)2^{23}/V$。最后 $\sum_{A\le T_0}1/A\le1+\ln T_0$。所以本段每一 $D$ 最多 $2^{51}H(3+\ln T_0)^2 W/V^3$ 个位置，给 (5826)。此处既用了 $e,f$ 各自没有小素因子，也用到二者的相对大小。不要求知道 $e,f$ 的素因子数。

### 5.2 用互补因子个数限制共同低位的大投影

再固定同一轮 $q$ 和同一 $a$。在 (5808) 第二式保留
$$
   I([r,r'])(r,r')=I(r)I(r')
              \sum_{\substack{v\mid r\\v\mid r'}}J_I(v),\qquad
    J_I(v)=\sum_{u\mid v}\mu(v/u)\,u/I(u)>0 .                        \tag{5828}
$$
这是 [COMMONPAIR (3915)–(3917)](COMMONPAIR.md) 的反演，$\mu$ 为 Möbius 函数。对固定 $i,\ v\mid r$，写 $U_v=X/(WQv)$。搭档的 $r'=v l$ 要求
$$
         U_v/4\le l<U_v,\qquad \omega(l)\le (1+\eta)H-\omega(v).
$$
后者用 $\omega(l)\le\Omega(r')-\Omega(v)$，不要求 $(l,v)=1$。因为 $r$ 本身合格，$U_v>1$，上式右端非负。用 (3921) 第一支在 $U_v/4$ 和 $U_v/2$ 起的两倍段，$T=\ln U_v,\ t_0=3/4$，得到整数 $l$ 可能值数至多
$$
     \frac{2^{10}U_v}{\max(1,\ln U_v)^{1/4}}\,
                (4/3)^{(1+\eta)H}(3/4)^{\omega(v)} .              \tag{5829}
$$
该式的 $m_A(l)\le\omega(l)$，故每个允许值的权至少为 $(3/4)^{(1+\eta)H-\omega(v)}$。若 $\ln U_v<700$，直接用 $U_v$ 即够。

现在证明对每个保留的 $r$ 都有
$$
 \sum_{v\mid r}\frac{J_I(v)}v\,
           \frac{(3/4)^{\omega(v)}}{\max(1,\ln U_v)^{1/4}}
       \le 20\cdot 2^{10}(11/8)^{\omega(r)}
               2^{\Omega(r)-\omega(r)} e^{-H/4+2\eta H}.           \tag{5830}
$$
先去分母，记所得和为 $G$。按素数各幂取乘积，$s^b\Vert r$ 在 $s>31$ 时的因子至多 $1+3b/8\le(11/8)2^{b-1}$，$s\le31$ 时至多 $1+9b/16\le 2(11/8)2^{b-1}$。因此 $G$ 由 (5830) 的 $2^{10}(11/8)^{\omega(r)}2^{\Omega(r)-\omega(r)}$ 上界。以各项除以 $G$ 选约数 $v$，各素数幂独立。对任一素数，选到整个幂的概率至多 $1/2$，因该幂的局部项至多 $9/16$，且有常数项 1。

按整数 $1\le t\le\lceil H\rceil$ 分段，$e^{t-1}\le\max(1,\ln U_v)\le e^t$，边界可归入任一段。$r/v<U_v\le L_t$，故 $r$ 中大于 $L_t$ 的全部素数幂都要选到。本段概率至多 $2^{t-H+2\eta H}$，由 (5825)，当 $t>H$ 取平凡界即可。于是分母给出的期望因子至多
$$
        \sum_{t=1}^{\lceil H\rceil} e^{-(t-1)/4} 2^{t-H+2\eta H}
            \le20 e^{-H/4+2\eta H},
$$
其中倒序几何比为 $e^{1/4}/2$。这一步使 (5829) 中即使很短的互补因子段也能一起享受 $V^{-1/4}$。

### 5.3 合计所有 $q,a,m,j$

同一 $j,q,a,m$ 上取 $\mathrm d$ 中的未付格。对每个固定 $i$，从 (5808)、(5826)–(5830) 得
$$
              \sum_{i'}B_{ii'}
                \le \frac{W}{QD}V^{-1.255}.                       \tag{5831}
$$
逐项来看，(5829) 每一个 $l$ 确定一个 $D'=Qvl$，其上用 (5826) 及 $1/D'\le4W/X$。于是 $U_v$ 消去 $X/W$ 后给 $1/(Qv)$。两端 $I$ 合计至多 $4^{(1+\eta)H}$，$\kappa_q\le4/3$。取 (5830)，常数乘数小于 $2^{28}$，包括上述 4、$2^{10}$、$20\cdot2^{10}$ 及 $\kappa_q$。所需的对数比较正是
$$
 -3+.0001+(1+\eta)\ln(22/3)-1/4+(2+\ln2)\eta
                     +28(\ln2)/H<-1.255 .
$$
其中 $22/3=4\cdot(4/3)\cdot(11/8)$。在这里若不计 (5825) 的各级分布，(5829) 的分母不能直接按 $\ln X$ 使用。

对固定 $j,q$，同一个 $Q$ 的所有段满足 $W\le Q V^{.24}$。若 $\mathbf X_{am}$ 为该组 $X_i$ 之和，按 $W/Q$ 加权，用 $a\le B$ 得
$$
 \left\|\sum_{a,m}\mathbf X_{am}\right\|^2
 \le \left(\sum_{a,m}\frac WQ\right)
          \sum_{a,m}\frac QW\|\mathbf X_{am}\|^2
 \le 2B V^{.24}V^{-1.255}\sum_{i:\ j,q,\ {\rm 本支}}\frac1D .
$$
二进段的几何和已包含全部 $m$，不再按其个数付费。现对 $q$ 作正交直和，用 (5824) 第二行和 $2B\le V^{.0009}$。由 (5808)，
$$
     \sum_{i:\ j,\ {\rm 本支}} b_i
        \le\left(2B V^{.24-1.255-1+.0001}\right)^{1/2}
        \le V^{-1.007}.                                            \tag{5832}
$$
在 $H\ge H_0=2^{512}$ 的窗上合计，(5832) 右端至多 $\exp(-.007(H_0-1))/(.007\ln2)<2^{-1000}$，(5824) 第一行至多 $1/(3(\ln2)(H_0-1)^3)<2^{-1500}$。两次都将和放大为从第一个 $j$ 的前一整数开始积分。与 (5810) 相加就得到 (5801)。全篇估计的是余下可行点上真实格索引的 $b_i$，没有拿过线后的 $s_i$ 反推 $b_i$。

## 6. 两种仍可能欠费的高指标形状

为了明确尚未解决的格，在 (5803) 的 $H,\alpha$ 范围放开约数存在条件。若零格不在 $\mathcal F\cup\mathcal G$，则必为以下两种之一。设 $\gamma=.4999-1.5\alpha\ge.0244$。

* 存在 $d$ 如 (5803)。此时
$$
 \boxed{\quad
 C=A f e,\quad d=A f,\quad A=C_{\le X^{.001}}\le T_0,\quad
  1\le Af/e\le T_0,\quad
        P^-(ef)>X^\gamma,\quad ef\ {\rm 平方自由}.
 \quad}                                                           \tag{5833}
$$
特别 $e,f$ 各至多六颗素因子，若 $\alpha\le.285$ 则各是一颗素数。还需 $Q<C/V^{.24}$、$q>Z$ 和 (5804) 的 $\mathrm b,\mathrm c$ 都未过线。
* 不存在这样的 $d$。取 $b$ 为 $\ge\sqrt C$ 最小的约数，$a_0=C/b$，则
$$
 \boxed{\quad b>X^{.4999-\alpha},\quad
  P^-(b)\ge b/a_0,\quad
  \Omega(b)<\frac{.4999-\alpha}{.9998-3\alpha},\qquad
                 b\ {\rm 平方自由},\quad (b,a_0)=1 .\quad}         \tag{5834}
$$
故 $b$ 至多三颗素因子，在 $\alpha\le .2999$ 时必为素数。$C$ 自身为素数属于此支，一般的小 $Q$ 仍未付清。

**证明。** [ANGLEMEAN (491)](ANGLEMEAN.md) 已给出取最接近平方根约数的分类。本处用 (5802) 的重复素因子权排除重叠，并记下在 (5659) 中相应的端点。用 $H\ge2^{512}$，$\ln T_0/V<10^{-6}$，$4/H<10^{-6}$。因 (5802) 未过线，$C$ 不可能有约数 $v$ 满足
$$
         \alpha/2+.00001\le\ln v/V\le .49999-\alpha ,
                                                                    \tag{5835}
$$
否则单用 $\chi(v)$ 就够。

第一支已知 (5822)、(5804) 的 $\mathrm a$ 未触发，故 $d,e$ 的指数距 $\alpha/2$ 不到 $10^{-6}$，$A\le T_0$。若 $e$ 有素因子 $s\le X^\gamma$，则 $s>X^{.001}$，$d s$ 违反 (5835)。若 $f$ 有这样的因子则改取 $e s$。若 $e$ 或 $f$ 内部有平方，分别用 $v=e$ 或 $d$，$\chi(v)\ge\alpha-2\cdot10^{-6}$ 且 $T(v)\ge(1-1/H)\gamma$，也违反 (5802) 未过线。若两者共有 $s$，取 $v=d s\mid C$，$s^2\mid v$。此时 $\ln v/V>1/6$，所以
$$
       \chi(v)+T(v)\ge .5-\ln d/V-\ln s/(HV)
                                    >\alpha+4/H .
$$
首个不等式范围由 $\alpha/2+\gamma=.4999-\alpha\ge .1829$ 保证。$\Omega(e),\Omega(f)\le(\alpha/2+10^{-6})/\gamma$，且 $e,f>1$，得到所列个数。

第二支 $b>X^{.16}$，(5835) 给出 $b>X^{.4999-\alpha}$。由 $a_0$ 是不超过 $\sqrt C$ 的最大约数，任一素因子 $s\mid b$ 均有 $a_0s\ge b$。令 $t=\ln b/V$，则 $\ln s/V\ge2t-\alpha$，$\Omega(b)\le t/(2t-\alpha)$，以 $t$ 的下端得 (5834) 严格界。若 $s^2\mid b$，取 $v=b$；若 $s\mid(b,a_0)$，取 $v=a_0s$。两种情形 $b\le v\le C$ 且 $s^2\mid v$，故
$$
         \chi(v)+T(v)\ge .5-\alpha+t-1/H>\alpha+4/H.
$$
全部矛盾只取 (5802) 中已对两族 $(v,v,v)$ 用过 (5807) 的同一个约数支。这里没有对两颗不同的指标素因子假设 GRH 误差独立。即使 (5833) 和 (5834) 都满足这些必要限制，也没有证明相应余项超过或低于 (5660)。

## 7. 合并一族截止点，把上端推到 $1/3-2/\lfloor(\lg H)/4\rfloor$

### 7.1 参数和结论

另取任意整数 $N\ge128$，在本节只用它作截断参数。置
$$
 \begin{gathered}
 H\ge2^{4N},\qquad
 \tfrac14\le\alpha\le\alpha_N=\tfrac13-\tfrac2N,\qquad
 \beta_N=\tfrac16-\frac5{6N},\quad \delta_N=\frac1{16N},\\
 d_N=\max\{d\mid C:d\le X^{\beta_N}\},\qquad
 Y_N=X^{1/N},\quad R_N=2^{3N+16}+\ln H,\\
 T_N=\exp(32R_N),\quad B_N=\lceil32R_N\rceil,\quad
 Z_N=X^{1/B_N},\qquad
 \Delta_{N,t}=48(R_N+\sqrt{(t+1)R_N}).
 \end{gathered}                                                     \tag{5836}
$$
在 (5836) 且 $d_N\ge\sqrt C$ 时，照 (5804) 逐行取零格，记此集合为 $\mathcal G_N$。各处将 $d,Y,R,T_0,B,Z,\Delta_t$ 全部改用 (5836)，$\mathcal L,L_t$ 不变，$\mathrm d$ 仍只要求 $Q\ge C/V^{.24}$。则有
$$
 \boxed{\qquad \mathcal H=\mathcal F\cup\mathcal G\cup
                         \bigcup_{N\ge128}\mathcal G_N,
       \qquad
       \sum_{i\in\mathcal H}s_i\le\sum_{i\in\mathcal H}b_i<2^{-400}.
 \qquad}                                                          \tag{5837}
$$
即 (5801) 的范围可一次换成整个并集。同一可行点上始终只用了 $s_i\le b_i$。因 (5656) 与 (5659) 的可行域相同，包括 (5645) 的 $5\sum_i b_i=1$ 及 $\sum_q x_q=1$，未在省掉价格之后重新归一。§2 的 Cauchy 只需 $\sum_q x_q\le1$。在取最大值之前，(5837) 对相同的任意 $c,J,\mathcal D$ 就已成立，故与这些参数的取小取上确界兼容。

在 $H\ge2^{512}$ 可取 $N=\lfloor(\lg H)/4\rfloor$，也可对同一颗用更小的合格 $N$ 来加大 $Z_N$ 并缩小 $\Delta_{N,t}$。例如 $\alpha\le.33$、$H\ge2^{2400}$ 时可取 $N=600$，用 $\beta_N=119/720$。新增用域恰为 §§3.2、3.3 在这些参数的两族 $(dw,d,d),(dw[i_1,i_2],v,v)$，$d\le X^{\beta_N}$、$w\le Y_N$ 为奇数，$i_1,i_2\le X^{1/(8N)}$ 为奇平方自由数，$v\mid dE,\ E\mid w$，仍用开头的 GRH。以下逐项核对变动。

### 7.2 方向筛在新范围内的全部常数

在 (5813) 中取 $l_0=8N,\ l_\infty=\lfloor H^4\rfloor$，$2^{399}$ 改成 $2^{3N+15}$，其余按 (5836) 换元。对 $N\ge128,H\ge2^{4N}$，用 $(2^{3N+16}+\ln H)/H$ 的单调性，
$$
    R_N/H\le 2^{17-N}\le2^{-111},\qquad
    B_N< H^4,\qquad N\le H,\qquad
    2H< V/(4N).
$$
所以 (5825) 仍可用 $\eta=10^{-4}$。对于 GRH 的误差，两个关键比较为
$$
 \begin{split}
     d^3Y_N&\le X^{.5-1.5/N},\\
     d^3Y_N^2 X^{2/(8N)}V^2
                   &\le X^{.5-1/(4N)}V^2\le\sqrt X.
 \end{split}                                                       \tag{5838}
$$
第一项足以在 SPLIT (3) 吸收 $8\sqrt X$，因 $X^{1.5/N}\ge8V$，$\ln(60d^3Y_N)\le1.21V$。第二项给 (5818)，$dw[i_1,i_2]<X$ 和 $d^2\varphi(dw)\le d^3Y_N$ 均有效。

* 当 $l_*>l_\infty$，§3.2 的例外人数现在至多 $2\mathcal A_d\exp(1-l_\infty/N+30H)\le\mathcal A_d\exp(-H^4/(2N))$。取 $\omega(m)$ 的 $1/N$ 倍向下取整后选最小不同素因子，(5815) 右端改为 $\mathcal A_d\exp(2^{4N+3}H)$，因为该处的 $2^{512}$ 由 $16^N$ 代替。故 Cauchy 后的指数 $2H+2^{4N+2}H-H^4/(4N)<-20R_N$，用 $2^{4N}\le H$ 即足够。
* 在 $8N\le l\le l_\infty$ 用 (5819)，$l>8N$ 时取 $\sigma=3N\ln2/\ln z$，有 $\sigma\le3N H^4/V\le1/8$。两项 $2^{384},2^{390}$ 依次改为 $2^{3N},2^{3N+6}$。于是 (5821) 的第二系数改为 $2^{3N+3-3l}$。所有 $l$ 的常数和至多
$$
              82(8N)4^{8N}+164\cdot 2^{3N+3}\le 2^{17N}.
$$
  从 $l>B_N$ 起的则至多 $82\cdot2^{3N+3}(B_N+2)2^{-B_N}\le 2^{-B_N/2}$。后一个比较例如用 $3N+10\le B_N/4$ 和 $\lg(B_N+2)\le B_N/4$。所以取 $2^{3N+15}$ 和 $e^{-10R_N}$ 足够，连同深度例外得到修改后的 (5813)。

### 7.3 最大约数和真阶投影

$2(\beta_N-\delta_N)-\alpha_N=5/(24N)>4/H$，故 $d_N>X^{\beta_N-\delta_N}$ 由 (5802) 删掉。余下用 $A=C_{\le X^{\delta_N}},\ d_N=A f,\ e=C/d_N$。同 (5822)，$P^-(e),P^-(f)>X^{\delta_N},\ eA\le d_N$。于是 (5823) 右端可取 $N e^{30}$，因为粗糙素因子那笔的对数至多 $\ln(16N)+5+4$。$\omega_{L_t}(m)-\omega_{L_t}(r)\le16N+1$，加 3 后仍小于 $R_N$。这些替换不改变 (5824) 的两个上界，第一式取 $e^{-4R_N}/V$，第二式仍为 $V^{-1+.0001}$。具体地，第一式中 $\mathrm a$ 的指数在 $d$ 合计前为 $2^{3N+15}-16R_N$，$\mathrm b$ 为 $-10R_N$ 和 $2^{3N+15}-8R_N$，$\mathrm c$ 仍至多 $-8R_N$。其和乘 $(40/3)N e^{30}$ 后小于 $e^{-4R_N}$。第二式只需 $2N\exp(30+2^{3N+15})\le V^{.0001}$。

(5827) 两个上端改成 $X^{\delta_N}$、$X^{8\delta_N}$，区间左端仍至少 $X^{.11}$。误差的平方上端 $X^{16\delta_N}=X^{1/N}$ 仍可用，系数取 $2 e^1(16N)^2+1\le 2^{11}N^2$。故 (5826) 要吸收的因子由 $2^{27}N^4 H(3+\ln T_N)^2\le2^{27}H^7\le V^{.0001}$ 控制。(5828)–(5831) 全部原样成立，因 $a\le B_N$、$2B_N\le V^{.0009}$，(5832) 的 $V^{-1.007}$ 也不变。最后每窗至多 $H$ 个 $N$，合计至多
$$
       \sum_{H\ge2^{512}}\left(\frac1{VH^3}+V^{-1.006}\right)
                             < 2^{-1000}.                          \tag{5839}
$$
和过整数 $j$，因 $H\le V^{.001}$，积分上界分别为 $1/(2(\ln2)(2^{512}-1)^2)$ 和 $\exp(-.006(2^{512}-1))/(.006\ln2)$。这笔和 §5.3 的三笔相加仍小于 $2^{-400}$。证得 (5837)。

### 7.4 余下的具体形状

在 (5836) 中，不要求 $d_N\ge\sqrt C$。若零格没有被 (5837) 收取，令
$$
       u_N=1/(256N),\qquad
       \gamma_N=.5-1.5\alpha-4u_N,\qquad
       \gamma_N\ge(3-1/64)/N .
$$
则只有下列两支。若对多个 $N$ 适用，条件对每个这样的 $N$ 都成立。

1. $d_N\ge\sqrt C$。有
$$
 \boxed{\begin{gathered}
   C=A f e,\qquad d_N=A f,\qquad A=C_{\le X^{\delta_N}}\le T_N,\qquad
                1\le Af/e\le T_N,\\
   ef\ {\rm 平方自由},\qquad P^-(ef)> X^{\gamma_N},\qquad
   1\le\Omega(f),\Omega(e)\le(\alpha/2+u_N)/\gamma_N,\\
   Z_N<q,\quad Q<C/V^{.24},\quad D_{\le Z_N}\le Y_N,\quad
   D_{\le Z_N}/\operatorname{rad}(D_{\le Z_N})\le T_N,\qquad
   |\omega_{L_t}(r)-t|\le\Delta_{N,t}\quad(t\in\mathcal L).
 \end{gathered}}                                                   \tag{5840}
$$
2. $d_N<\sqrt C$。仍取最小上约数 $b$ 和 $a_0=C/b$，则
$$
 \boxed{\begin{gathered}
  b>X^{.5-\alpha-4u_N},\quad
  P^-(b)\ge b/a_0>X^{2\gamma_N},\qquad
  \Omega(b)<\frac{.5-\alpha-4u_N}{1-3\alpha-8u_N},\\
                b\ {\rm 平方自由},\qquad (b,a_0)=1 .
 \end{gathered}}                                                   \tag{5841}
$$
在两支中还须满足 (5802) 的严格反向不等式。特别 $\alpha\le.285$ 时第一支的 $f,e$ 各为素数，$\alpha\le.2999$ 时第二支的 $b$ 也必为素数。

**核对。** (5835) 的禁区换成 $[\alpha/2+u_N,.5-\alpha-u_N]$，因 $u_N>4/H$。有 $\beta_N>\alpha/2+u_N$，故第二支 $b$ 的指数大于禁区上端。第一支中 $\ln T_N/V<u_N$，$d_N,e$ 的指数距 $\alpha/2$ 小于 $u_N$，乘入另一边 $(X^{\delta_N},X^{\gamma_N}]$ 内的单个素因子会进入禁区，因 $\delta_N=16u_N$。若 $e$ 或 $f$ 内部有平方，$\chi$ 损失至多 $2u_N$，$T$ 收回至少 $(1-1/H)\gamma_N$。若两边共用 $s$，仍取 $v=d_Ns$，指数 $\ge\alpha/2+\gamma_N=.5-\alpha-4u_N>1/6$，且
$\chi(v)+T(v)\ge .5-\alpha/2-u_N-1/H>\alpha+4/H$。
第二支若有重叠或重复，仍按 §6 取 $v=b$ 或 $a_0s$，得 $\chi(v)+T(v)>.5-\alpha+(.5-\alpha-4u_N)-1/H>\alpha+4/H$。这四项均只用 (5802) 的约数支。剩余因子个数界按 §6，末两例在 $N=128$ 比较上端是否小于 2 即可。至此还没有估出一般的 (5840)、(5841) 内积，也没有给出 (5659) 的全表上界。

## 8. 在两轴的不同指标和真阶中再保留重叠信息

### 8.1 固定真阶时的公因子和同时分裂

以下给出 (5837) 的扩大版。仍在 $H\ge128,\ \alpha\ge1/4$，令
$$
 \begin{gathered}
   b_0=(C,D),\qquad
   T_D(C)=\max\left\{T(C),\
       \frac{\ln b_0-\ln\tau_0(D)}V+T(C/b_0)\right\},\\
   u_m=(m,M/h),\quad v_m=(m,M/g)\qquad(m\mid M),\\
   W_p(m)=T(m)-\frac{2\ln\tau_0(m)}V+
                     \min\left(\frac{\ln(u_mv_m)}V,
                                     \frac12-\frac{\ln m}V\right),\\
   A_p^*=\max\left\{A_p,\ T_D(C)+T(D),\ \max_{m\mid M}W_p(m)\right\},\\
   \boxed{\quad
   \mathcal F^*=\{i:\ A_p^*+[\theta-\alpha+T_D(C)]_+
                                    \ge\alpha+4/H\}\supset\mathcal F .
   \quad}
 \end{gathered}                                                     \tag{5842}
$$
范围外不选入。这里和以下 (5844)–(5845) 的额外 GRH 是两族 $(m,u,v)$，$m\le X$ 为奇数，$u\mid m,\ v\mid m$。同时分裂的基本计数已见 [INDEXSCALE (451)](INDEXSCALE.md)，该文的 (320) 用到一阶 $q$。本处把公因子按**固定真阶的行**计整数，并在同一行保留完整的 $Q$。

**行和总量。** 固定 $1\le D\le X$。如 §2，必要时区间还与 $1\le C\le X$ 相交。从 (5805) 得
$$
       \sum_{W\le C<2W}X^{T_D(C)}\le 4W X^{8/H^2}.                 \tag{5843}
$$
对第二支固定 $b_0\mid D$，放大到全部 $C=b_0 v$，$v<2W/b_0$。乘 $b_0/\tau_0(D)$ 后每支至多 $2W X^{8/H^2}/\tau_0(D)$，所有支合计再加 $T(C)$ 一支即可。这件事即使 $C,D$ 含同一大素数的不同幂也成立。

对任一允许的 $m,u,v$，SPLIT (3) 在上述两族 GRH 下给出
$$
 \#\{p:\ j,\ m\mid M,\ u\mid M/h,\ v\mid M/g\}
       \le \frac{X}{muv}+15\sqrt X
       \le\frac{16X}{\min(muv,\sqrt X)}.                           \tag{5844}
$$
因 $m/\varphi(m)\le32H\le V$，且 $\ln(60muv)\le3V+\ln60$。按 $m$ 的所有约数对取和，(5805) 证明中的 Euler 积给
$$
 \sum_{p:\ j} \max_{m\mid M}X^{W_p(m)}
       \le16X\sum_{m\le X}\frac{X^{T(m)}}m
       \le16X^{1+8/H^2}.                                          \tag{5845}
$$
确实在每个 $(m,u_m,v_m)$ 的位置，最后的最小值取指数后乘 (5844) 恰可用 $16X/m$，还可放大到整除条件而丢掉 gcd 的精确性。$\tau_0(m)^2$ 是所有 $(u,v)$ 的数目。

在 §2 改用 $k=\lfloor VT_D(C)\rfloor$，$A_p^*$ 代 $A_p$。用 (5843) 把 (5806) 的 $N_C$ 加倍。$A_p^*\ge A_*$ 的总数仍用同一 $N$ 上界，因为 $T_D(C)+T(D)$ 一支最多 $4X^{1+16/H^2-A_*}$，连同 $T(M)$、原约数支和 (5845) 的系数为 $1+4+72j+16\le80j$。所以 (5809) 后面的 $2^{15}$ 可改为 $2^{16}$，每组仍小于 $2^{12}jX^{-1/(2H)}$。$T_D(C)<4$，组数至多 $5j^4$，本窗合计 $\le2^{15}j^5X^{-1/(2H)}\le j^{-4}$。得到
$$
                       \sum_{i\in\mathcal F^*} b_i<2^{-500}.       \tag{5846}
$$
这直接替换 (5810)，不需再加一次 (5810)。

例如下列任一条件都足够，前三行取 $H\ge5000$。所有行仍限 $\alpha\ge1/4$。

|$\alpha$ 上端|附加条件|取用的项|
|---:|---|---|
|$.34$|$\theta\ge.44$，$D/h$ 或 $D/g$ 有约数 $m\in[X^{.248},X^{.252}]$|$W_p(m)\ge.248-1.8/H$|
|$.315$|$d\mid C,\ d\in[X^{.099},X^{.101}],\ a\ge3,\ .179\le\theta\le.181$|$W_p(dQ)\ge.198+(1-1/H)\cdot2\theta/3-1.8/H$|
|$.37$|$(C,D)\ge X^{.32},\ \theta\ge.105$|$T_D(C)\ge .32-.9/H$|
|不限|$C/(C,D)\le\sqrt Q/X^{3/H},\ H\ge128$|$T_D(C)\ge\alpha-\theta/2+2.1/H$|

第一行不要求 $m$ 为素数。第二行即使 $h=g$ 也成立，因 $dQ\mid M$，两轴都至少给 $d$，完整的 $q^a$ 给重因子权。后两行用 $2T_D(C)+\theta-\alpha$ 作为 (5842) 左端下界。这里没有改变任何一颗的 $D$ 或 $Q$。

### 8.2 例外对共同指标与真阶的互素要求

在 (5836) 的范围，对 (5840) 第一支再限 $i\notin\mathcal F^*$。令 $k=(D/h)(D/g)=D/(h,g)$，两个因子互素。必有
$$
 \boxed{\quad (ef,D)=1,\qquad (C,D)\mid A,\qquad
       Q<\frac C{(C,D)}X^{4.9/H-T(C/(C,D))}. \quad}               \tag{5847}
$$
最后一项由 $\chi(d_N)\ge\alpha$ 和 (5842)。若 $s$ 是 $ef$ 和 $D$ 的公共素因子，取 $v=e$ 或 $v=d_N$ 使 $s\mid v$。记 $t=\ln v/V,\ \rho=\ln s/V$，$|t-\alpha/2|\le u_N,\ \rho>\gamma_N$。则 $m=vs\mid M$，$s^2\mid m$ 且两轴都至少给 $v$。因此
$$
 W_p(m)\ \ge\ \min(2t+\rho,\ .5-t)-2.8/H>\alpha+4/H.
$$
末步用 $\gamma_N\ge(3-1/64)/N$ 及 $.5-1.5\alpha\ge3/N$。故 (5847) 成立。

对 (5841) 第二支，写 $t=\ln b/V$。若有素数 $s\mid(b,D)$，则
$$
    \theta+\ln s/V< 2\alpha-.5+t+4.9/H .                           \tag{5848}
$$
确实 $\chi(b)=.5-t$，同时 $T_D(C)\ge\ln s/V-.9/H$，再用 (5842)。若 $b$ 为素数，将有 $\theta\ge t$，但 $.5+t-2\alpha>1-3\alpha-4u_N>4.9/H$，矛盾。故第二支的 $b$ 为素数时也有 $(b,D)=1$，特别适用于 $\alpha\le.2999$。此处没有宣称一般的合数 $b$ 也与 $D$ 互素。

### 8.3 留下两轴在小素数幂上的精确重数

在 (5836) 中已满足 (5840) 且 $i\notin\mathcal F^*$ 的格上，令 $d=d_N,\ m=M/d=eD$。在 (5816) 有 $l=l_*\ge8N$，故 $y\le X^{1/(8N)}<X^{\gamma_N}$。由 $P^-(e)>X^{\gamma_N}$，
$$
                  E=m_{\le y}=D_{\le y}=F .
$$
下面对固定 $d$ 且 $l_*\le B_N$ 的**这些位置**再证一条方向矩
$$
 \sum D P_p
   \left(k_{\le Z_N}
           \frac{D_{\le Z_N}}{\operatorname{rad}(D_{\le Z_N})}
   \right)^{1/4}
      \le\mathcal A_d\exp(2^{3N+15}).                               \tag{5849}
$$
这里只用 §7 的两族 $(dw[i_1,i_2],v,v)$，$v\mid dE$ 的 GRH，另取如下子群，未改筛支撑。沿用 (5817) 的指数向量 $\mathbf v$。实际 $b_1=(D/h)_{\le Z_N},\ b_2=(D/g)_{\le Z_N}$ 互素，$b=b_1b_2=k_{\le Z_N}\mid E$，因 $Z_N\le y$。又 $b_i\mid\lambda_i/d$，因平方群的单轴指标 $(\lambda_i,M)$ 分别是 $M/h,M/g$。所以在 (5817) 中固定 $x,x'$ 后，可将向量的子群限制为
$$
 \mathcal B=\{(v_1,v_2)\bmod E:b_1\mid v_1,\ b_2\mid v_2,\
                                      v_1x-v_2x'=0\bmod E\}.
$$

取所有互素 $b_1,b_2$ 且 $b_1b_2\mid E$ 的上界之和，包括真值。由该线性映射的像，
$$
 \begin{split}
 |\mathcal B|&=\frac E b(E,b_1x,b_2x'),\\
 \int(E,b_1x,b_2x')\,d\nu'
       &\le \prod_{s\mid E}(1+2/s)
                            \prod_{s^c\Vert b}(1+2c).
 \end{split}                                                       \tag{5850}
$$
两乘积的 $s$ 只过素数。用 $\varphi$ 的 gcd 展开，对 $t\mid E$，两个乘积共同被 $t$ 整除的概率至多 $2^{\omega(t)}(t,b)/t^2$。这仍是逐块按给定的过去取条件期望，$(t,b_1)(t,b_2)=(t,b)$。在 $s^j\Vert E,\ s^c\Vert b$（允许 $c=0$）的那项，所得上界为
$$
     1+2\sum_{i=1}^j\frac{\varphi(s^i)s^{\min(i,c)}}{s^{2i}}
           \le 1+2c(1-1/s)+2/s \le (1+2/s)(1+2c).
$$

固定一对 $(b_1,b_2)$，在 (5818) 的证明中用 $|\mathcal B|$ 作子群大小，域次数改为 $\varphi(dw[i_1,i_2])(dE)^2/|\mathcal B|$。其余所有筛权和 $16V\sqrt X$ 均不变。乘 $E$ 并对两种测度积分后，主项最多
$$
   \frac{9\mathcal A_d}{\ln y}\frac{B_*(w)}w
                        \cdot \frac1b \prod_{s^c\Vert b}(1+2c),
$$
误差仍可用 $32\sqrt X\,Y_N^2 y^2 B_*(w)/w$。以 $b^{1/4}$ 加权求和，主项的附加因子至多
$$
 \prod_{s^j\Vert E}\left(1+2\sum_{c=1}^j(1+2c)s^{-3c/4}\right)
      \le\prod_{s\mid w}(1+20s^{-3/4}),                            \tag{5851}
$$
用 $s^{-3/4}<1/2$。误差至多多乘 $\tau_0(E)^2Y_N^{1/4}\le X^{1.8/H}Y_N^{1/4}$。这里利用已筛过的 $d$，即 $d^2\le T_N X^{\alpha_N}$，故
$$
 d^3Y_N^{2+1/4} y^2 X^{1.8/H}V^2
       \le X^{.5-.5/N+1.5u_N+1.8/H+2H/V}\le\sqrt X.               \tag{5852}
$$
所以 (5818) 仍给同样的界，只需乘 (5851) 最右一项。

最后 $D_{\le Z_N}\mid w$，照 (5819) 使用 $(w/\operatorname{rad}(w))^{1/4}$。在 (5820) 的证明中将 $1+13s^{-5/8}$ 乘 $1+20s^{-3/4}$，结果至多 $1+293s^{-5/8}$。第三笔常数 52 改为 1172，仍在 §7.2 的 $2^{3N+6}$ 内。这次 $\lambda=0$，只对 $l\le B_N$ 求和，不计更深的例外。由同样的 (5821) 合计得 (5849)。

### 8.4 从 $Z_N$ 接到 $X^{\gamma_N}$

置 $\mathcal H_0=\mathcal F^*\cup\mathcal G\cup\bigcup_N\mathcal G_N$。对于每个 (5836) 中允许的 $N$，只在 $\mathcal H_0$ 以外且 $d_N\ge\sqrt C$ 的格取
$$
  P_N=X^{\gamma_N},\quad
  \mathcal J_N=
    \left\{i:\ k_{\le P_N}
          \frac{D_{\le P_N}}{\operatorname{rad}(D_{\le P_N})}>T_N\right\}.
                                                                    \tag{5853}
$$
$P_N$ 在此随该颗的 $\alpha$ 变化。由 (5840)，$D_{\le Z_N}\le Y_N$，又 $m_{\le Z_N}=D_{\le Z_N}$，因此所有这些位置都有 $l_*\le B_N$。

若 (5853) 在 $P_N$ 换成 $Z_N$ 时已过线，则 (5849) 给出本窗本 $N$ 的总价
$$
       \frac{40}{3V}\, N e^{30}\exp(2^{3N+15}-8R_N)
                         \le \frac{e^{-6R_N}}V.                    \tag{5854}
$$
用的是 (5812)、$C/d_N^2\le1/A$ 以及 §7.3 的 (5823)，在每个所选 $d_N$ 上只付一次。

其余位置至少有一个素数 $Z_N<s\le P_N$，满足 $s^2\mid D$ 或 $s\mid k$。对固定 $d=d_N,s$，分别使用以下两族的 GRH，均为 (5844)：

|实际条件|$(m,u,v)$|$muv$|
|---|---|---|
|$s^2\mid D$|$(ds^2,d,d)$|$d^3s^2$|
|$s\mid D/h$|$(ds,ds,d)$|$d^3s^2$|
|$s\mid D/g$|$(ds,d,ds)$|$d^3s^2$|

三行分别由 $M=CD,\ M/h=C(D/h),\ M/g=C(D/g)$ 得到，均不要求 $s\nmid d$。表中的 $m$ 是域参数。此处改回用 $d$ 计价。因 $d^2\le C T_N$，
$$
            P_N\le\frac{\sqrt X}{d^3 X^{2u_N}}=:S_d ,
$$
即使同一 $d$ 下有不同的 $\alpha$ 也只用这个上端。$dS_d^2\le X$，故表中所有计数均在 (5844) 范围内。本 $d$ 需要收费的人数至多
$$
    \frac{6X}{d^3 Z_N}+45\sqrt X S_d ,
$$
用 $\sum_{n>Z_N}n^{-2}\le2/Z_N$。而 (5825) 给出 $I(r)\le V^{.7}$，于是 (5808) 和 (5822) 在本窗给出
$$
    \sum_{\rm 此类} b_i
    \le 2^{10} N e^{30} V^{.7}\left(Z_N^{-1}+X^{-2u_N}\right)
    \le V^{-4}.                                                    \tag{5855}
$$
这里逐颗 $1/D\le2d^2/(AX)$，且 $\sum_d1/(Ad)\le N e^{30}$。末步用 $B_N\le H,\ 1/(2u_N)=128N\le H,\ V/H\ge 10H$。

### 8.5 合并后的接口和余下的两轴

在 (5659) 的每个可行点上，最终可以取
$$
 \boxed{\qquad
    \mathcal H^*=\mathcal H_0\cup\bigcup_{N\ge128}\mathcal J_N,
     \qquad
    \sum_{i\in\mathcal H^*}s_i\le\sum_{i\in\mathcal H^*} b_i<2^{-400}.
 \qquad}                                                          \tag{5856}
$$
事实上 §7.3 的合计仍成立，只用 (5846) 代 (5810)。对 (5854)–(5855)，每窗 $N$ 的个数至多 $H$，所以另加 $\sum_{H\ge2^{512}}\left(1/(VH^5)+V^{-3}\right)<2^{-1500}$。仍用 §5.3 的积分，这次上界为 $1/(4(\ln2)(2^{512}-1)^4)+\exp(-2(2^{512}-1))/(2\ln2)$。因此总价至多 $2^{-500}+3\cdot2^{-1000}+2\cdot2^{-1500}<2^{-400}$。若用此版本，原 (5801)、(5837) 的 $2^{-400}$ 不再另计。保留全部约束后从 (5659) 的目标中略去 $\mathcal H^*$ 上的 $s_i$，对截点和删格集合的比较完全同 §7.1。

在 (5840) 第一支，余下的零格除 (5847) 外还必须有
$$
       \boxed{\quad k_{\le P_N}\,
          \frac{D_{\le P_N}}{\operatorname{rad}(D_{\le P_N})}
           \le T_N,\qquad P_N=X^{.5-1.5\alpha-1/(64N)} .\quad}      \tag{5857}
$$
故在 $T_N<s\le P_N$ 的任何素数上，只要 $s\mid D$，两轴都恰含一次 $s$。若 $q\le P_N$，则 $D=D_{\le P_N}$，有 $kD/\operatorname{rad}(D)\le T_N$、$h,g\ge D/T_N$，且 $T_N<Z_N<q$ 给 $a=1$。这时 $M$ 的全部 $>P_N$ 的素因子乘积恰为 (5840) 的 $ef$。用 $T_N<Z_N$ 时只需 $32R_N B_N<V$。第二支保留 (5841)、(5848)，不对其声称 (5857)。以上都是实际素数上的必要条件。即使 $h=g$，本篇仍未控制两支中所有的小 $Q$，从而没有得到 (5660) 或 (12) 的全面上界。

## 9. 利用 (5651) 控制真实低位方向的密度增幅

### 9.1 放宽完整 top 的下端

在 §8 最终的零格集合之外，取每个 $N$ 满足 (5836)、$d_N\ge\sqrt C$ 的位置。它们已满足 (5840)、(5847)、(5857)。再令
$$
       \mathcal K_N=\{i\text{ 属于上述余表}:\ Q\ge C/V^{1.40}\}.
                                                                    \tag{5858}
$$
本节证明
$$
 \boxed{\qquad
    \sum_{i\in\mathcal H^*\cup\bigcup_{N\ge128}\mathcal K_N}
                  b_i<2^{-400}.
 \qquad}                                                          \tag{5859}
$$
仍对每个 (5659) 可行点，不限 $J,\mathcal D$。式中也可将 $b_i$ 全换成 $s_i$，不改变常数。特别，(5840) 中的 $Q<C/V^{.24}$ 可收紧为 $Q<C/V^{1.40}$。本节使用 GRH 时只有 (5867) 的方向筛，仍是 §7 的两族 $(dw[i_1,i_2],v,v)$。其它新增步骤仅用共享矩的线性约束、(5651)、整数筛和 Cauchy。

以前的 (5808) 直接对两个低位周期的并集付 $I([r,r'])$。以下只在交给平方价的向量上，把从 $V$ 到 $Z_N$ 的增幅截掉。损失用前面各轮的实际质量偏差和同一份方向筛一起计。

### 9.2 按轨道历史将向量分成两部分

仍令 $H\ge2^{4N}$。对固定可行点，若 $\tau=0$ 已由 §3.1 完成。取该节的轨道分布，**本节用总质量 $\tau$ 的测度 $\rho=\tau\nu$**。设 $s$ 是低位或到期位置的素数，$u$ 是其前缀，$v$ 为该块轨道，$\nu_v$ 为该轨道的 Haar 比例。定义
$$
  g_s(u,v)=
  \begin{cases}
     \min(1,\nu_v\rho_u/\rho_{uv})&\rho_{uv}>0,\\
     1&\rho_{uv}=0 ,
  \end{cases}
  \qquad \delta_s^*=1-g_s,\qquad
  b_s^*=\int\delta_s^*\,d\rho.
                                                                    \tag{5860}
$$
补的 Haar 块取 $g_s=1$。这几个量与轴 $g$、schedule $\delta_s$ 和原来的 $b_i$ 不同。由于各块前缀质量守恒，$b_s^*$ 正好是 [SHAREDCUT (5651)](SHAREDCUT.md) 该层所有 $D_u$ 的和。对 $s>V>5\cdot10^6$，该层 $o_u=0$。用 (5650) 的 $h_u=ef/(5\kappa_s)$，对这一层的局部向量作直和，得到
$$
   b_s^*\le\sum_u h_u\le
             \frac{\sqrt{\tau x_s}}{5\sqrt{\kappa_s}},\qquad
   \sum_{s>V}(b_s^*)^2\le 1/25.                                   \tag{5861}
$$
这里 $\sum_u e^2=\kappa_s\tau,\ \sum_u f^2=x_s$，且全体 $x_s$ 的和为 1。特别若该层无到期格，则没有质量偏差。(5861) 不需要知道一张可行矩阵能否表示真正面板。

对每个到期 $q$，把全部局部矩阵取一份 Gram 实现，在对 $u$ 的正交直和中使用 $X_i=(X_{iu})_u$、$f=(f_u)_u$。由 (5647)–(5649)，公共向量的内积在此实现下和原值一致。记 $E_i$ 为通过 $\xi_i(r_i)$ 的低位事件。在各个局部空间，
$$
 \begin{split}
     0&\le f_uX_{iu}\le
                    \frac{5\kappa_q\rho_u}{Q_i}\mathbf1_{E_i}(u),\\
     0&\le X_{iu}X_{i'u}\le
                    \frac{\kappa_q\rho_u}{Q_iQ_{i'}}
                             \mathbf1_{E_i\cap E_{i'}}(u).
 \end{split}                                                       \tag{5862}
$$
若低位未通过，$Q_iY_i=0$，从 $X_i(Y_i-X_i)\ge0$ 及 PSD 得 $X_i=0$。其它位置用 (5605) 的 $e-f/5,\ e-Q_iY_i,\ Y_i-X_i$ 及其余非负内积。这只对局部内积作比较，没有把局部矩阵的未知量解释为实际指示函数。

对本窗本 $N$ 令
$$
   \mathcal S_i=\{s\mid r_i:s\ {\rm prime},\ V<s\le Z_N\},\qquad
   G_i(u)=\prod_{s\in\mathcal S_i} g_s(u_{<s},u_s),\qquad
   X'_{iu}=G_i(u)X_{iu} .
$$
这些只是用于上界的向量运算，没有改动可行点和它的约束。由 (5862)，
$$
 0\le b_i-f X'_i\le
      \frac{5\kappa_q}{Q_i}\sum_{s\in\mathcal S_i}
                      \int\mathbf1_{E_i}\delta_s^*\,d\rho .         \tag{5863}
$$
在 $X'_i X'_{i'}$ 中，对 $s\in\mathcal S_i\cup\mathcal S_{i'}$，原条件概率乘上 $g_s$ 或 $g_s^2$ 后至多 Haar。其余 $s\mid [r_i,r_{i'}]$ 仍至多两倍 Haar。对每块从后往前取条件期望，忽略未出现的素数块，用两条低位线的 Haar 交点上界 $(r_i,r_{i'})/(r_i r_{i'})$，得到
$$
         0\le X'_i X'_{i'}
           \le \frac{\kappa_q\, 2^{2\eta H}(r_i,r_{i'})}{D_iD_{i'}}
                      \quad(q_i=q_{i'}=q).                         \tag{5864}
$$
确实对任一端，$s\le V$ 的不同素因子数由 (5840) 取 $t=\lceil\ln H\rceil$，至多 $\ln H+1+10^{-5}H$。$s>Z_N$ 的个数至多 $B_N$。两组相加小于 $\eta H$，$\eta=10^{-4}$。上界允许各层条件分布都依赖全部以往的坐标。尤其不需要先假设给定一条未来的低位线后，较早的块仍服从 (5647)。

### 9.3 (5863) 的损失只能在真实方向上产生

固定所选 $d=d_N$，以及 $V<s\le Z_N$ 的素数 $s$。在本窗内只对本节所考虑且 $s\mid r_i$ 的位置求和。下面的上界连 $s$ 的倒数一起保留：
$$
  \boxed{\qquad
     \sum_{i:\ d,\ s\mid r_i} r_i
             \int\mathbf1_{E_i}\delta_s^*\,d\rho
          \le \mathcal A_d\exp(2^{3N+15})\,
                                      \frac{(b_s^*)^{1/3}}s .
  \qquad}                                                         \tag{5865}
$$
若 $b_s^*=0$，由定义已成立。其余情形仍沿用 (5816)，$m=M/d=eD$，$l=l_*\le B_N$，$E=D_{\le y}$，$s\mid E$。$D>Y_N$，所以 $q>y$。权 $\delta_s^*$ 在 $y$ 及以下的全部坐标上已确定，和待计的素数 $p$ 无关。于是按 (5817) 只用第一份测度，左侧每一项至多
$$
      2^l E \int\mathbf1_{\mathbf v\cdot(x,-x')=0\bmod E}
                       \delta_s^*\,d\rho .
$$
即使 $\delta_s^*$ 还读取 $E$ 以外的较小坐标和高位，也可先对这些坐标一并条件化，再对更大素数逐层取上界。

令 $G=(E,x,x')$。用 $G^{3/2}\le\sum_{t\mid G}t^{3/2}$，当 $t\mid E$ 时，$\rho\{t\mid x,\ t\mid x'\}\le2^{\omega(t)}/t^2$。故 Hölder 给
$$
 \begin{split}
   \int G\,\delta_s^*\,d\rho
       &\le \left(\int G^{3/2}\,d\rho\right)^{2/3}
                                  (b_s^*)^{1/3}\\
       &\le (b_s^*)^{1/3}
               \prod_{\ell\mid E}\left(1+\frac5{\sqrt\ell}\right),
 \end{split}                                                       \tag{5866}
$$
因为局部因子至多 $1+2/(\sqrt\ell-1)$，$\ell$ 为奇素数。

在同一个 $l,w$ 和一份共同测度 $\delta_s^*\,d\rho$ 上，按 §3.3 对子群 $\{v\bmod E:v\cdot(x,-x')=0\}$ 使用两族 $(dw[i_1,i_2],v,v)$ 的 GRH，其中 $v\mid dE$。域次数为 $\varphi(dw[i_1,i_2])(dE)^2/(EG)$。这和 (5818) 的 $F=E$ 同一计数。主项用 (5866)，误差项的积分仅需乘 $\int\delta_s^* d\rho=b_s^*\le(b_s^*)^{1/3}$，再用 (5838) 吸收。去掉 $2^l$ 后得到
$$
   \frac{41\mathcal A_d}{\ln y}(b_s^*)^{1/3}\frac{B_{**}(w)}{w},
          \qquad
     B_{**}(w)=\prod_{\ell\mid w}(1+16/\sqrt\ell).                   \tag{5867}
$$
这里 $(1+5/\sqrt\ell)/(1-1/\ell)\le 1+16/\sqrt\ell$。所有积分包括权在内都在数位置以前固定了同一份历史。

在 (5819) 的求和中必须 $s\mid w$。这里只需 $\lambda=0$，也不用 $w/\operatorname{rad}(w)$ 的四次根。取 §7.2 的 $\sigma$。对 $\ell\le z$，
$$
      \frac{1+16/\sqrt\ell}{1-\ell^{\sigma-1}}
                              \le1+\frac{34}{\sqrt\ell}.
$$
因此 (5820) 的第三笔改成至多 $34\sum_{n\ge2}n^{-11/8}<91$。要求 $s\mid w$ 时 Euler 积的 $s$ 因子去掉常数项，所得与完整积之比至多
$$
       \frac{1+16/\sqrt s}{1-s^{\sigma-1}}\,s^{\sigma-1}
                      \le \frac{32\cdot2^{3N}}s,                   \tag{5868}
$$
用 $s\le y\le z$。故按 §7.2 合计 (5821)，所需常数至多 $\exp(2^{3N+6})\cdot 2^{17N}\cdot32\cdot2^{3N}<\exp(2^{3N+15})$，这就证明 (5865)。

现在使用 (5861) 的平方和，
$$
 \sum_{s>V}\frac{(b_s^*)^{1/3}}s
   \le\left(\sum_{s>V}(b_s^*)^2\right)^{1/6}
           \left(\sum_{n>V}n^{-6/5}\right)^{5/6}
   \le 8 V^{-1/6}.                                                 \tag{5869}
$$
因 $1/Q_i=r_i/D_i$，套用 (5863)、(5865) 和 $1/D_i\le2d^2/(AX)$，再按 §7.3 的 (5823) 合计，得到
$$
 \sum_{i\in\mathcal K_N:\ j}(b_i-f X'_i)
    \le\frac{320N e^{30}}3\exp(2^{3N+15})V^{-1-1/6}
    \le V^{-1.16}.                                                 \tag{5870}
$$
最后用 $\ln(107N)+30+2^{3N+15}\le .006H$。$V$ 在这一步固定为本窗的 $\ln X$，没有把 (5861) 在不同窗计算成相互独立的偏差。

### 9.4 重新给平方价配权

在 (5864) 中直接展开 $(r,r')=\sum_{v\mid r,\ v\mid r'}\varphi(v)$。因没有了全部 $I$ 因子，(5828)–(5830) 的计算要相应改变，以下写出数字。固定 $j,q,a,W$，只计 $\mathcal K_N$。取 $t_0=5/8$ 代替 $3/4$，(5829) 变成
$$
         \frac{2^{10} U_v}{\max(1,\ln U_v)^{3/8}}
                            (8/5)^{(1+\eta)H}(5/8)^{\omega(v)} .
$$
因为 $\omega(l)\le(1+\eta)H-\omega(v)$ 未变，(3921) 第一支给 $1-t_0=3/8$。短段中 $700^{3/8}<2^{10}$ 仍够。对投影和有
$$
 \sum_{v\mid r}\frac{\varphi(v)}v\,
           \frac{(5/8)^{\omega(v)}}{\max(1,\ln U_v)^{3/8}}
       \le 20(13/8)^{\omega(r)}
               2^{\Omega(r)-\omega(r)} e^{-3H/8+2\eta H}.          \tag{5871}
$$
去分母后每个 $s^b\Vert r$ 的局部和至多 $1+5b/8\le(13/8)2^{b-1}$，整个幂的概率至多 $1/2$。同 (5830)，有 $\ln U_v\le e^t$ 就必须取全 $L_t$ 以上的素数幂。分母期望用倒序几何比 $e^{3/8}/2<.73$，故常数 20 足够。

原 (5826) 的整数计数仍成立。代入 (5864)，算式中 $2\eta H$ 次方的 2 要保留。得到
$$
             \sum_{i'} X'_i X'_{i'}\le\frac{W}{QD}V^{-2.418},
                                                                    \tag{5872}
$$
由
$$
       -3+.0001+(1+\eta)\ln(13/5)-3/8
                        +(2+3\ln2)\eta+28(\ln2)/H<-2.418 .
$$
照 §5.3，$Q\ge C/V^{1.40}$ 给每轮 $\sum_{a,m}W/Q\le 2B_N V^{1.40}$。以相同的权跨组 Cauchy，(5824) 的 Haar 总量上界和 (5644) 的单位范数给
$$
    \sum_{i\in\mathcal K_N:\ j} f X'_i
       \le\left(2B_N V^{1.40-2.418-1+.0001}\right)^{1/2}
       \le V^{-1.008}.
$$
这里 $X'_i$ 仍在同一局部直和里，Cauchy 用所有 $f$ 一次。连同 (5870)，每窗再按 $N$ 计至多 $H$ 次，原集合之外的总新增为
$$
              \sum_{H\ge 2^{512}} H(V^{-1.16}+V^{-1.008})
                     \le 2\sum_{H\ge2^{512}}V^{-1.007}<2^{-999}.    \tag{5873}
$$
故 (5859) 成立。该证明由 (5651) 限制局部密度，再在同一可行点内估计向量的两部分。它不要求重放一个换掉原目标或删掉旧标号的历史，不能据此把不带 (5651) 的其它模型也改为 (5864)。

## 10. 一个联合投影上的全部方向，用真素数表指定名单

### 10.1 投影范围和名单容量

只取 §9 后 (5840) 第一支的余表。每个固定的 $j,N,d=d_N$ 上，令
$$
    E=D_{\le Z_N},\qquad
    L_d^*=\frac{X^{1/4}}{d^{3/2} Z_N V},\qquad
    \mathcal C_p=\{F:E\mid F,\ F\mid D,\ F\le L_d^*\}.                \tag{5874}
$$
每个这样的 $F$ 都有 $F_{\le Z_N}=E$，$F$ 可以含 top 因子，也可以取完整小素数部分 $E$。由 $d^2\le C T_N$ 和 $\ln T_N/V<u_N$，
$$
       L_d^*\ge X^{1.4/N},\qquad E\le X^{1/N}.
$$
确实 $1.5/N-.75u_N-1/B_N-H/V\ge1.4/N$。所以每个 $v\mid D/E,\ v\le X^{.4/N}$，联合投影 $Ev$ 都可用。

给每个 $(j,N,d,F)$ 任意一份模 $F$ 的原始线名单 $\mathcal W_{j,N,d,F}$。同组各颗共用一份。容量为
$$
   \boxed{\qquad |\mathcal W_{j,N,d,F}|\le F/T_N^{6} .\qquad}     \tag{5875}
$$
模 1 时只取空名单。只要有一个 $N$ 和一个 $F\in\mathcal C_p$ 使 $\xi_p(F)\in\mathcal W_{j,N,d,F}$，就把该零格放入 $\mathcal W$。名单可以从同一个 $J$ 上的全部实际方向和任意给定的非负权选择，**每个键的总容量**仍为 (5875)。没有向已知的分裂估计要求指定名单所含的方向随机独立。

### 10.2 对每条联合方向的素数计数

本节增加的 GRH 只在两族 $(dF[i_1,i_2],v,v)$，$v\mid dF$，奇平方自由 $i_1,i_2\le Z_N$。对每个 $d,F$ 和固定原始线 $\xi$，可用的位置数至多
$$
         \frac{19\mathcal A_d}{\ln Z_N}\frac{J_0(F)}{F^2}.          \tag{5876}
$$
事实上此处 $m=M/d=eD$，$P^-(e)>X^{\gamma_N}>Z_N$，故 $F\mid m$ 且 $m/F$ 没有 $\le Z_N$ 的素因子。给定 $\xi$ 的一个原始生成元 $(x,x')$，若 $\xi_p(F)=\xi$，则 $CF\mid\lambda_1x-\lambda_2x'$，所以 $(\lambda_1/d,\lambda_2/d)\bmod F$ 位于该点积模 $F$ 为零的子群，大小为 $F$。仅用此必要条件。按 §3.3 的同一平方筛，取模数 $dF[i_1,i_2]$ 及根指数 $dF$，次数为 $\varphi(dF[i_1,i_2])(dF)^2/F$。此处不要求 $F$ 本身全由小素数组成，只用到了 $P^-(m/F)>Z_N$。由 ANGLEMEAN (482)–(483) 的证明得
$$
       \frac{2.2 X}{V\ln Z_N\,\varphi(dF)d^2 F}
                           +16\sqrt X Z_N^2 .
$$
用 $\varphi(dF)\ge\varphi(d)\varphi(F)$ 以及 (5874) 的 $d^3 F^2 Z_N^2 V^2\le\sqrt X$，得到 (5876)。该大小条件也保证 $dF[i_1,i_2]\le X$。

### 10.3 在可行域上直接付款

仍按 (5863) 分解。对合格位置，不论有没有再加 $Q$ 的下端，§9.3 的 (5870) 都成立，因为 (5865) 的积分只使用 $s\in\mathcal S_i$，并且该线性上界在整组上成立。现对 $X'_i$ 用 (5862) 第一行和截断。$V<s\le Z_N$ 上 $G_i$ 保证密度至多 Haar。其它需要的块数至多
$$
      B_N+\lceil\ln H\rceil+\Delta_{N,\lceil\ln H\rceil}
          \le130R_N.
$$
用 $\lceil\ln H\rceil+1\le R_N,\ B_N\le33 R_N$。所以
$$
      fX'_i\le (20/3)\,2^{130R_N}/D\le(20/3)T_N^3/D.              \tag{5877}
$$
与 (5875)–(5876) 合并，$1/D\le2d^2/(AX)$，$\sum_{F\le X}J_0(F)/F\le 64HV$。每窗每个 $N$ 的这一笔最多
$$
     \frac{40\cdot19}{3V T_N^3}N e^{30}\cdot64H B_N
                  \le e^{-80R_N}/V .                              \tag{5878}
$$
求和时同一位置可落在多个联合方向上。§7.3 的 $\sum_d1/(A\varphi(d))\le N e^{30}$ 只按 $d$ 的值计，$A$ 由 $d$ 确定。故不必估计每颗上可读的投影个数。

这给出对 (5659) 的最终用法。任取一份满足 (5875) 的表，置
$$
 \boxed{\quad
    \mathcal R=\mathcal H^*\cup\bigcup_{N\ge128}\mathcal K_N
                      \cup\mathcal W,\qquad
    \sum_{i\in\mathcal R}s_i\le\sum_{i\in\mathcal R}b_i<2^{-400}.
 \quad}                                                            \tag{5879}
$$
确实 (5878) 和损失 (5870) 在每窗按 $H$ 次合计，整段至多 $\sum_{H\ge2^{512}}H(e^{-80(2^{400}+\ln H)}/V+V^{-1.16})<2^{-999}$，计算同 (5873)。与 (5856)、(5873) 中的各笔相加仍小于 $2^{-400}$。一次只用 (5879) 的一笔，不对 (5801)、(5837)、(5856)、(5859) 分别加款。

仍用 (5659) 的**整个原可行域**。记 $\mathcal U^{\rm rem}_{c,J}$ 为只在目标和中省略 $\mathcal R$ 上 $s_i$ 后的最大值，则
$$
 \mathcal U_{c,J}(\mathcal D,w)\le
     2^{-400}+\min_{\mathcal W}\mathcal U^{\rm rem}_{c,J}
                                       (\mathcal D,w,\mathcal W).  \tag{5880}
$$
空表也是允许的。该比较逐个 $c,J,\mathcal D$ 成立。若取右端，则 (5660) 的整数预算先按原值，再预留 $2^{-400}$。没有更动 (5642) 中的付款。表可在可行点给定以前选择。由于 (5879) 对每份表和每个可行点都成立，也可在估计一个给定点时用该点的权指定表。后一种用法要在点上选完表后才对点取最大，不把这样的选择偷换为所有点共用的一份静态表。

### 10.4 能够同时指定的三类线

这里给出一份具体的静态表，说明所控的是固定底数在同一联合方向上的重数和方向分布。三项并用，仍符合 (5875)。以下只读至少含一个位置的键且 $F>1$。模 $F$ 的原始线总数为
$$
        L(F)=F\prod_{s\mid F}(1+1/s)\le32 H F .                    \tag{5881}
$$
在素数幂 $s^j$ 上，将一个原始向量的第二坐标化为 1，或在其非单位时把第一坐标化为 1，得到 $s^j+s^{j-1}$ 条。由 CRT，均匀随机选一条线在不同素数幂的投影独立，在任一 $v\mid F$ 上均匀。最后一项可由素数幂上每个原始生成元的等数提升直接得到。这里的均匀选择**只用于数名单大小**。

**第一项，实际权过大的线。** 对同一 $(j,N,d,F)$ 的位置，给任意一份非负静态权，每个位置仅一项。例如全取 1，或取原 (5641) 的 $R_i$。令 $z_\xi$ 为投影到 $\xi$ 的总权，$z=\sum_\xi z_\xi$。选出所有
$$
                           z_\xi> \frac{T_N^7}F\,z                  \tag{5882}
$$
的方向。至多 $F/T_N^7$ 条。当 $z=0$ 时名单空。上式的 $z$ 和 $z_\xi$ 均在最初合格真表上计算，不对同一键反复重排后再领一次容量。

**第二项，实坐标短向量。** 对每个 $F$ 任选至多 $10H$ 个约数 $v$。可以包括 $F,E,F/E$、每颗素数、各素数的完整幂、依大小排序后每个前缀和后缀的整幂之积，因为 $\Omega(F)\le\Omega(D)\le(1+\eta)H+B_N$。取使某个模 $v$ 的投影含有下列非零整数向量的全部线，允许非原始向量：
$$
             \max(|x|,|x'|)\le \sqrt v/T_N^4 .                     \tag{5883}
$$
若存在，令 $t=(v,x,x')$，则 $1\le t\le\sqrt v/T_N^4$。除以 $t$ 后是模 $v/t$ 的原始向量，唯一指定一条线。该模数的候选向量数至多 $9v/(t^2 T_N^8)$，因为每一坐标的绝对值至多 $\sqrt v/(t T_N^4)$。给定 $t$ 时按 (5881) 在模 $F$ 内所占的比例至多 $9/(tT_N^8)$。求和用 $\sum_{t\mid v}1/t\le J_0(v)\le32H$。对所有 $v$ 共得至多 $10H\cdot9\cdot(32H)^2 F/T_N^8\le F/T_N^7$ 条。对 $v=1$ 根本没有这样的非零向量。

**第三项，多个素数上的方向同时偏向某类线。** 在 $F$ 的 $w=\omega(F)$ 个素数幂上定一个次序。给定至多 $H$ 套检验，每套在第 $i$ 个素数幂上给定函数 $f_i$，值在 $[0,1]$ 中，允许读前 $i$ 个素数幂的方向。记 $\bar f_i$ 为固定前 $i-1$ 个方向后对第 $i$ 个方向的均匀平均。选出任一套满足
$$
                  \left|\sum_{i=1}^w(f_i-\bar f_i)\right|
                                  >40\sqrt{wR_N}                   \tag{5884}
$$
的线。若 $w\le1600R_N$ 则没有。否则在 (5881) 的均匀计数中，令 $a=20\sqrt{R_N/w}\le1/2$。对 $|x|\le1/2$，$e^x\le1+x+x^2$。所以每个条件平均 $\mathbf E\exp(\pm a(f_i-\bar f_i))\le e^{a^2}$，依次平均后整和的两侧比例合计至多 $2\exp(-400R_N)$。按 $H$ 套加总，名单至多 $64H^2 F e^{-400R_N}\le F/T_N^7$。例如可预先给每个素数幂指定约一半原始线为一类，用其示性函数检验同时偏向这些线的程度。

三类合计不超过 $3F/T_N^7\le F/T_N^6$。因此应用 (5879) 后，第一支 (5840) 的余表在每个允许的联合投影上可同时要求 (5882)–(5884) 都不发生，另有 (5847)、(5857) 及 $Q<C/V^{1.40}$。这些限制没有控制一般的完整低位方向在同一个真阶上的重数。尤其是 $E v>L_d^*$ 的投影，(5876) 中的误差可能大于主项的上界。第二支 (5841) 仍只有相应的 (5842)、(5848) 等必要条件。

## 11. 数值检验和重放（P-GRH-84 续，FINITE COMPUTATION）

在本目录执行 [程序](code/commonhigh.py)，与[收据](code/receipts/commonhigh.txt) 比较。

~~~sh
TMPDIR="$PWD/.work" python3 -I -B -S code/commonhigh.py | cmp - code/receipts/commonhigh.txt
~~~

计算使用 Python 整数和有理数，从 [COMMONPAIR 的程序](code/commonpair.py) 复用 fibrekit 和已有定义。参数检查用 $e^x$ 的 Taylor 有理上下界。计数的用途如下。

* 核对 §1 的九行、§8.1 的四行与三个起点，(5831)、(5872) 的指数上界乘 $10^5$ 再上整分别为 $-125640,-241839$。在 $128\le N\le4096$ 取十二个整数检验 (5836)–(5841)、(5852) 的参数比较，包括 $N=600$。全体 $N$ 用正文不等式。
* 把素因子对 $\alpha$ 的贡献离散成 $.01$ 的正整数倍，枚举总和 $.25$ 到 $.33$ 的 46,625 个无序分拆。有 11,546 个没有约数使 $\chi>\alpha$。各取等大因子代表不同素数或同一素数的幂两种解释。检验重因子、最大约数和最近上约数的推论时，只保留在此格距上可能未付的情况。两支分别有 293、13,091 个测试例。另对小于 $2^{15}$ 的 16,383 个大于 1 的奇数检验最近约数，24,462 例检验最大约数，6,785 例检验 (5822) 的小素因子移动。
* 对 (5850) 枚举 69 种受限子群参数，在 56,277 个低位点检验核大小，并用随前一轨道改变的密度检验积分界。在 596 组固定阶上用非负整权检验 (5843) 的分组不等式。
* 对由 $7,11,13$ 三块组成的合成轨道树，前两层各取一条线，第三层根据前一轨道选择一条线或空集，按原 schedule C 的更新公式取概率。这里 $\tau=1002001/1055200$，树有 1,079 个正质量末端。验证 (5861)、17,133 次截断损失和 3,072 个截断后的有序对 Haar 上界。另检验 (5881) 的 73 次等数提升、(5883) 的 2,040 次非零向量约简和一个四层条件选线的精确得分直方图。此树只检验概率和内积计算，不是假称实际面板。
* 对 $7\le p<2^{17}$ 的 6,155 个真惰性素数，计算两阶和指标，检验 19,794 次小素数截断，其中 6,875 次在首次未通过后降低筛高。计 12,570 次自适应轨道前缀核验，27,337 个同组有序对的投影，连同额外素数幂共 6,218 份投影权。对实际不等指标的 14,215 组三元参数做模幂检查，另核 (5855) 三行的 4,388 次域参数整除、18,692 次带轴的截断和 23,125 次 (5876) 相应的联合投影模幂。该小区间有 14 颗 $C^4\ge X$，其中 3 颗有 $[\sqrt C,X^{.16}]$ 内约数。数值样本远低于本篇解析起点，不用于替代任何远端素数计数。

本篇没有新增外部文献输入。§§2–10 所用解析计数均以上述已给证明的窗口、子群、平方筛切片为限。没有对 GRH 的真零点或 (5660) 的全表极值作数值判定。
