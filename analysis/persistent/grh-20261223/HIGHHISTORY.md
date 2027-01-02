# 首次越线以前的命中放大倍数有高阶矩

## 1. 从短约数平均到任意固定阶（P-GRH-120 续）

本节及 §§2–3 不用 GRH。取 [MARGINAL §1](MARGINAL.md) 的全部记号和量词，特别是 D-CRIT 原 (12)、schedule C、同一份全体新旧历史、固定 parity、每颗一次指定的目标、$q_p\le q_*$ 和 (933) 的 $\nu\le1$。对每颗有满足 (1037) 的 $F_p>0$，即 $f_p=(M/F_p)\mathbf1_{\rm hit}$ 满足 $\mu f_p\le1,\ \mu f_{p,e}^2\le e$ 对一切 $e\mid r_p$。设
$$
       V_p^*=\frac{M_p}{F_p}P_p .
$$
$P_p$ 是低位按实际历史、本轮按 Haar 的单颗命中概率。放大倍数指相对于 $F_p/M_p$ 归一化。

给 $H>0,\ A_*\ge 2$，整数 $g_*\ge1,w\ge0$，每颗给奇数 $N_p,B_p$，满足
$$
 \begin{gathered}
   1\le N_p\le e^H,\qquad r_p\mid N_p B_p,\qquad
   \ell\mid B_p\Rightarrow\ell>Z_*=e^{H/g_*},\qquad \omega(B_p)\le w,\\
   \sum_{p:a\mid N_p}w_p\le T/\varphi(a)
   \quad(1\le a\le U_*=e^{H/A_*},\ a\ {\rm odd},\ P^+(a)\le Z_*),
 \end{gathered}                                                        \tag{1076}
$$
$B_p$ 也取正，$\ell$ 限素数，$P^+(1)=1$，$w_p\ge0,T>0$。对任意实数 $R\ge2$ 有
$$
 \boxed{\quad
       \left(\frac1T\sum_p w_p(V_p^*)^R\right)^{1/R}
              \le 2^{\,w+g_*+2^{(A_*+2)R+2A_*+5}}.\quad}              \tag{1077}
$$

常数不依赖 $H$ 和窗号。$R=1$ 已有 (1041)，该处的小常数不由这里给出。取 $R>1$ 的好处是可对任意子表按其实际权重再作 Hölder，而无需知道子表本身在每个短模数里的分布。检索过本地 MOMENTS、SPENT、MARGINAL、SMALLK 及基线文献清单，未用外部矩定理。

记 $[u]_a=(\sum_p w_p |u_p|^a/T)^{1/a}$。由 $a=1$ 的约数条件，归一化的测度质量不超过 1，可以向上调矩次数。

## 2. 前段实际历史

### 2.1 取前缀与差分

对每颗用 [MARGINAL §3.1](MARGINAL.md) 的 $b=1$ 截断。按素因子非降顺序，将 $N_p$ 的因子（计重数）依次乘入 $W_p$，不越过 $U_*$，也不取大于 $Z_*$ 的素因子。若在 $Z_*$ 内遇到第一个乘不下的 $\ell_+$，取 $E_p$ 为 $r_p$ 中素底 $<\ell_+$ 的完整幂乘积，$k_p$ 是 $N_p$ 中不同的 $\ge\ell_+$ 的素因子数。否则 $E_p$ 取至 $Z_*$，$k_p$ 数 $N_p$ 中不同的 $>Z_*$ 因子。$E_p\mid W_p$，包括在相同素数的幂中间截断的情形，因为该素数整个退出 $E_p$。置
$$
       u_p=\mathbf E_P f_{p,E_p},\qquad
       V_p^*\le 2^{w+k_p}u_p .                                          \tag{1078}
$$
不读的低位仍用实际历史推进；末式仅从后往前对 $E_p$ 外各个相关块用一次 (4)。

对 $\ell\mid E_p$，$e=E_{p,<\ell}$，记 $x=\mathbf E_P f_{p,e}$，$y$ 是再包含 $\ell$ 的完整幂后同样的期望。由原条件转移（SPENT §2）得
$$
 x\le I(e),\quad y\le 2x,\qquad
       y-x\le 2\mathbf E_P \alpha_\ell f_{p,e}.
$$
给整数 $t\ge4$。若 $y>x$，凸函数在 $[x,2x]$ 上不超过弦，故 $y^t-x^t\le(2^t-1)x^{t-1}(y-x)$。若 $y\le x$ 直接用 0 作上界。逐轮相加，得
$$
 u_p^t\le1+2(2^t-1)\sum_{\ell\mid E_p}
        I(e)^{t-1}\mathbf E_P\alpha_\ell f_{p,e}.                      \tag{1079}
$$
关键是这里仅对早于当前 $\ell$ 的素数收取 $I^{t-1}$。

### 2.2 与素数范围无关的 Euler 和

在同一 $\ell$ 轮合并 (1079) 的各颗后，再对 $\ell$ 和历史作 Cauchy。用 (933) 及 [MARGINAL §1.1](MARGINAL.md) 的共同投影公式，即在 $e,e'$ 的内积中有上界 $I(e)I(e')\sum_{d\mid(e,e')}J(d)$。此处
$J(d)=\sum_{a\mid d}\mu_{\rm ar}(a)(d/a)/I(d/a)$。对某个 $d\mid e$ 的和，展开 $I(e)^t$ 中素底不除 $d$ 的因子，只引入 $\ell d v\mid E_p\mid W_p$。故 (1076) 给
$$
 \sum_{p:\ell\mid E_p,\ d\mid e} w_p I(e)^t\le
 \frac{T I(d)^t}{(\ell-1)\varphi(d)}
      \prod_{3\le b<\ell}\left(1+\frac{I(b)^t-1}{b-1}\right).
$$
此处 $b$ 限素数。允许 $d$ 的素因子也出现在右边乘积。用 (1039) 的 $J$ 局部几何和，有
$$
 \begin{split}
 [u]_t^t &\le 1+2(2^t-1)\sqrt{\mathcal S_t},\\
 \mathcal S_t&=\sum_{\ell\ge3\ {\rm prime}}\frac1{(\ell-1)^2}
    \prod_{3\le b<\ell}
      \left(1+\frac{I(b)^t-1}{b-1}\right)^2
      \left(1+ I(b)^{2t-1}\frac{b+1-I(b)}{(b-1)^2}\right).
 \end{split}                                                          \tag{1080}
$$
取 $D_0=4\cdot 4^t$。局部因子的对数至多 $(3\cdot 2^t+(9/4)4^t)/b\le D_0/b$。对 $\ell\ge3$，奇素数 Mertens 积至多 $8\log\ell$。这是 EARLY (66) 后在 1009 处及以后的 $1.19\log z$ 上界，并用 $1.19\log 1009<8\log 3$。在每个 $[m,m+1]$ 上以 $\log m$ 下估 $\log x$，再把积分延到 $[1,\infty)$，得
$$
    \mathcal S_t\le6\cdot 8^{D_0}D_0!,\qquad
         [u]_t\le 2^{2D_0}.
$$
末步用 $D_0!\le D_0^{D_0}$ 及 $(2t+5)D_0/2+t+4\le2tD_0$。所以对实数 $t\ge4$，向上取整得
$$
       [u]_t\le 2^{2^{2t+5}}.                                         \tag{1081}
$$

## 3. 后段不同因子数

取实数 $s\ge2$，设
$$
   B=2^{(A_*-1)(s+1)},\qquad
   h_0=\max\{g_*,\lceil3\cdot2^{A_*(s+2)}\rceil\}.
$$
只对 $k_p\ge h>h_0$、$h$ 为整数的非空子表计。此时一定有 $\ell_+$。因 $W_p\ell_+>U_*$、$W_p\ell_+^h\le N_p$，有
$$
   P^+(W_p)\le\ell_+< z=\exp\left(\frac{(1-1/A_*)H}{h-1}\right),
   \qquad W_p>U_*/z.
$$
即使 $z>Z_*$，展开时仍只用整除 $W_p$ 的模数。又 $N_p$ 至少有 $h$ 个不同素因子，所以 $H\ge\log(h!)\ge h(\log h-1)$。特别地 $\log z>(A_*-1)(s+2)\log2$。取 $\xi=\log B/\log z\le(s+1)/(s+2)$，先乘入 $(W_p z/U_*)^\xi$，对 $W_p^\xi$ 作非负约数展开，用 (1076) 后放宽乘积，得
$$
 \frac1T\sum_{k_p\ge h}w_p
 \le B\,2^{-(s+1)(h-1)}
        \prod_{\ell\le z,\ \ell\ {\rm odd\ prime}}
        \left(1+\frac{\ell^\xi-1}{(\ell-1)(1-\ell^{\xi-1})}\right)
 \le B\,2^{-(s+1)(h-1)}\exp(6(s+2)B).                                  \tag{1082}
$$
确实，$\ell^\xi-1\le(B-1)\log\ell/\log z$，$1/(1-\ell^{\xi-1})\le 1+(s+2)/\log3\le2(s+2)$。基线 EXCESS §3 在阶乘两面夹逼处给 $\sum_{\ell\le z}(\log\ell)/\ell\le\log z+1.6\le2\log z$。再用 $\ell/(\ell-1)\le3/2$ 得末式。

用 $2^{s k_p}\le2^{s h_0}+\sum_{h>h_0}2^{sh}\mathbf1_{k_p\ge h}$，按 (1082) 求等比和，得到
$$
 \begin{split}
    [2^k]_s^s&\le 2^{s h_0}+2^{s+1} B\exp(6(s+2)B),\\
    [2^k]_s&\le 2^{\,g_*+2^{A_*(s+2)+4}} .
 \end{split}                                                         \tag{1083}
$$
例如右端第二项取以 2 为底的对数再除以 $s$，至多 $1.5+1.5(A_*-1)+18B$，而 $B=2^{A_*(s+2)}2^{-A_*-s-1}$，$A_*\le2^{A_*(s+2)}/4$。加第一项及舍入足够。最后令
$$
 s=(A_*+2)R/A_*,\quad t=(A_*+2)R/2,\qquad 1/s+1/t=1/R .
$$
由 (1078)、Hölder、(1081)、(1083) 得到 (1077)。这里没有假设 $u_p$ 与 $k_p$ 独立。

## 4. 数值与重放

    python3 -I -B -S code/highhistory.py | cmp - code/receipts/highhistory.txt

[程序](code/highhistory.py) 以精确有理数核对前 1997 个整阶的局部指数、4 至 7 阶的阶乘式、490 对 Hölder 参数，并在 4 个整数上界、4 种截点与 5 种不同素因子数的可行样例中核查在一个幂中途截断时的 (1082) 前提。历史计算用 SPENT §5 的 6 个真实旧素数和 19 个测试素数，四种 parity 及每颗至多三个固定目标。对每个测试量按全部投影二阶矩向上开方来选择 $F_p/M_p$，所以这里只需直接验证 (1037)。186 个非空标签中共 402 步，210 步上升，2 至 7 阶有 2412 次弦线界检查。另组成逐颗单一目标的 48 个面板，计 288 次高矩，直接比较 (1080) 之前的精确平方、截在 7 的 Euler 和及望远镜之和。本检验包含真实转移两支，不检验极远素数表的分布。

## 5. 两种剩余配置所需的常数

本节仍不用 GRH。取 (1076) 的
$$
 H\ge2^{250},\qquad A_*=16/5,\qquad g_*=4,\qquad
       R\in\mathbb Z,\quad 2\le R\le(\log_2 H-64)/20.
$$
可以把 (1077) 换成
$$
 \boxed{\quad\sum_p w_p(V_p^*)^R\le T 2^{wR+k_R}.\quad}                 \tag{1084}
$$

|$R$|$B$|$D_R$|$\log_2\mathcal S_R$ 上整界|$\log_2 T_R$ 上整界|$k_R$|
|---:|---:|---:|---:|---:|---:|
|2|23|14|25|15|41|
|3|101|46|135|72|129|
|4|457|158|682|346|500|
|5|2100|574|3343|1678|2171|

若 $R\ge6$，取 $B=2^{11(R+1)/5},\ k_R=8R\,4^R+2^{2+\lceil11(R+1)/5\rceil}$。表中及以下
$$
 D_R=2(2^R-1)+2^{2R-1},\qquad T_R=1+2(2^R-1)\sqrt{\mathcal S_R},
 \qquad \chi=2^R B^{-5/11}.
$$
$\mathcal S_R$ 取 (1080)，其证明对 $R=2,3$ 原样成立，只有 §2.2 阶乘后的简化才用到 $t\ge4$。有 $\chi\le.99$，$B\le2^{11(R+1)/5}$。

### 5.1 保留截断和素数的共同条件

用 (1078)，直接估计 $\sum w_p 2^{R k_p}u_p^R$。以下只对 $h\ge5$ 且有 $k_p\ge h$ 成员的子表。置
$$
 z=\exp(11H/(16(h-1)))< Z_*,\quad
 \xi=\log B/\log z,\qquad
 \rho=(z/U_*)^\xi=B^{1-5(h-1)/11}.
$$
有 $\log z\ge(\log H)/2$。若 $h\le H^{3/4}$ 直接代入；否则用 $\log(h!)\le H$ 及 $\log h>(3/4)\log H$。故 $\xi\le.22$，$4^R B^2\le 2^{-16}H^{.32}$，$4^R\le H^{.1}$。对 $\ell\le z$（所有下标素数均取奇数）定义
$$
 \begin{split}
 c_t&=I(t)^R\quad(t<\ell),\qquad c_t=1\quad(t\ge\ell),\\
 Z(\xi,\ell)&=\prod_{t\le z}
       \left(1+c_t\frac{t^{\xi-1}}{1-t^{\xi-1}}-\frac1{t-1}\right),\\
 G(\xi,\ell)&=\prod_{t<\ell}
    \left(1+ I(t)^{2R}\sum_{a\ge1}\frac{J(t^a)t^{2a\xi}}{\varphi(t^a)^2}\right),\\
 \mathcal S(\xi,z)&=\sum_{\ell\le z}
        \frac{\ell^{2\xi}Z(\xi,\ell)^2G(\xi,\ell)}{(\ell-1)^2}.
 \end{split}
$$
在 $Z(\xi,1)$ 中全部取 $c_t=1$。将 (1079) 限于该子表，(1080) 之前的和另乘 $\rho W_p^\xi\ge1$。对 $W_p/(\ell d)$ 的幂和其在 $\ell$ 以下的 $I^R$ 之积按约数差分展开，即 [MARGINAL (1043)](MARGINAL.md) 中将 $I$ 换成 $I^R$，因各差分非负仍只须 (1076)。在两投影内积中仍用原 $J$。得
$$
       \frac1T\sum_{k_p\ge h}w_p u_p^R
              \le\rho\big(Z(\xi,1)+2(2^R-1)\sqrt{\mathcal S(\xi,z)}\big).       \tag{1085}
$$

### 5.2 Euler 和估计

从 $\xi=0$ 起，$Z,G$ 的各个局部对数增量分别不超过
$$
     4\cdot2^R(t^\xi-1)/t,\qquad
     8\cdot4^R(t^{2\xi}-1)/t .
$$
前者用 $1/((1-1/t)(1-t^{\xi-1}))<4$，后者用 $J(t^a)\le t^a$ 和 $1/((1-1/t)^3(1-t^{2\xi-1}))<8$。同 (1082)，对 $a=\xi,2\xi$ 有 $\sum_{t\le y}(t^a-1)/t\le2(y^a-1)$（$y\ge3$，用 (65)）。所以包括 $\ell^{2\xi}$ 后每个平方和项的比值和 $Z(\xi,1)$，各不超过
$$
                   \exp(40\cdot 4^R B^2).                                    \tag{1086}
$$
对 $Z(\xi,1)$ 单独可用 $\exp(8B)$。

若 $\log z\ge H^{.59}$，则更有
$$
        Z(\xi,1)\le e^{E(\log B)+.001},\qquad
        \sqrt{\mathcal S(\xi,z)}\le 2 e^{E(\log B)}\sqrt{\mathcal S_R},
      \qquad E(b)=\sum_{i\ge1}\frac{b^i}{i\,i!}.                             \tag{1087}
$$
第一式用 MARGINAL §4.1 由 (65) 分部求和的 $E(\log B)+3.11(B-1)/\log z$。局部因子内的额外分母至多 $1+7t^{\xi-1}$，故额外至多 $7\xi\sum_{n\ge2}(\log n)n^{-3/2}\le35\xi$，这里可分开 $n=2$ 和从 2 起的积分。两误差合计小于 $.001$，用 $B\le H^{.11},\xi\le.11(\log H)H^{-.59}$。

对 $\log\ell\le H^{.39}$，在 $t\ge\ell$ 的 $Z$ 因子用第一式。在 $t<\ell$ 的两乘积及外部 $\ell^{2\xi}$ 上按本节起首的增量求和，对数增加小于 $.001$。具体地，$2\xi\log\ell\le.22(\log H)H^{-.20}$，$e^u-1\le2u$ 对 $0\le u\le1$，再用 $H^{-.10}\log H<.000006$。此段的和不超过 $e^{2E(\log B)+.003}\mathcal S_R$。

余段由 (1086) 提出 $\exp(40\cdot4^RB^2-H^{.39}/2)$。对 $\mathcal S_R$ 每项乘 $\sqrt\ell$ 后的和，仿 §2.2 用 $D_0=4\cdot4^R$ 得上界 $16\cdot16^{D_0}D_0!$。这是用 $\int_1^\infty x^{-3/2}(\log x)^{D_0}\,dx=2^{D_0+1}D_0!$，每个整数到下一个整数上 $x^{-3/2}\ge(3/4)^{3/2}m^{-3/2}$（$m\ge3$）。该上界的对数小于 $H^{.39}/1024$，由 $D_0\le4H^{.1}$，在 $H=2^{250}$ 比较 $3+4 H^{.1}(\log64+.1\log H)$，再用除以 $H^{.39}$ 后递减。因此余段小于 $1/4\le\mathcal S_R$，得到 (1087)。

若 $\log z<H^{.59}$，则 $h-1>(11/16)H^{.41}$。在 (1085) 乘 $2^{Rh}$，用 $2^{Rh}\rho=2^R B\chi^{h-1}$，由 (1086) 的平方根得到该项至多
$$
       T_R\,2^R B\chi^{(h-1)/2}\exp(-.002H^{.41}).
$$
因为 $.99\le e^{-.01}$，$20\cdot4^R B^2<.001H^{.32}$。对此范围求和小于 $T_R$，用 $(1-\sqrt{.99})^{-1}<200$ 及 $2^R B\le H^{.16}$。

### 5.3 合并和定点收据

初项 $k_p\le4$ 直接按全表 (1080) 计。其余项按 $h\ge5$ 各用一次 (1085)，不需要不相交。由 (1087) 与小 $z$ 估计，(1084) 中 $2^{k_R}$ 只需上控
$$
      T_R\left(2^{4R}+2^{R+1} B\, e^{E(\log B)}
                              \frac{\chi^4}{1-\chi}+1\right).                 \tag{1088}
$$
$R\ge6$ 用 $T_R\le2^{8R4^R}$（§2.2 的阶乘估计也上控 $T_R$），$E(\log B)\le B$ 和 $\chi=1/2$，括号小于 $2^{4B}$。

对 $2\le R\le5$，在 (1080) 每个局部因子至多 $(1-1/t)^{-D_R}$。因为 $I^{2R-1}(t+1-I)$ 在 $1\le I\le 2$ 上不减，以 2 代入，对第一因子及第二因子分别用 $(1+u)^n\ge1+nu$。算到 $Q=2^{18}$，令 $Z_Q$ 是所有已算局部因子的积，$W_Q=\prod_{3\le t\le Q}(1-1/t)$。用 EARLY (66) 后的界和 $\log Q<13$，尾和至多
$$
    4 Z_Q (1.19 W_Q)^{D_R}
        Q^{-1}\sum_{i=0}^{D_R}\frac{D_R!}{i!}13^i .
$$
对应积分从 $Q$ 起，整数和的比较同 §2.2。[程序](code/higheuler.py) 将 $W_Q,Z_Q$ 及 $\mathcal S_R$ 分别逐步向上取到 $2^{-128}$ 格，22999 个奇素数处核局部比较。用 $10^{-9}$ 格按整数幂上整 $\chi$，$\log B,E$ 与 $\exp(E/16)$ 的有理包络各向上取 $10^{-14}$，再取 16 次方。用 $2^k$ 与 (1088) 比较得到表内四个整数，程序也核验 §5.2 的初始不等式。重放如下。

    python3 -I -B -S code/higheuler.py | cmp - code/receipts/higheuler.txt

## 6. 在两种配置上逐颗选次数（P-GRH-85、120 续 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

取 [OUTERSHAPE §1 (950)](OUTERSHAPE.md) 的两种配置和全部记号。仍在同一历史中作 (933) 检验，四个 parity 分别使用。$j\ge 2^{262},\ X=2^j,\ V=\log X,\ L=\lfloor\log_2 j\rfloor$。取 $x=\log_X Y$，只在 $.2<x\le.201$ 讨论。按 (950) 将八个大素数从大到小两两配成四组；或将 $\ell_0^2,\ell_1,\ell_2,\ell_3$ 各作为一组。取最大组的积为 $b_p$，**不附加**小因子 $s$。记 $m$ 为所取组的不同素因子的积。前置 GRH 同 OUTERSHAPE §1 及 (1053)，下文新增只用 (940) 的两域 $(ma,u,v)$，$u,v$ 按 $9,25$ 两轴的实际分配，$uv=b_p,\ [u,v]=m$。

令
$$
 \begin{gathered}
   a_L=\lceil\log_2(L+2)\rceil,\qquad R_0=\lfloor5(L-24-a_L)/16\rfloor,\\
   h_R=16R+(L+2)2^{\lceil16R/5\rceil}\quad(2\le R\le R_0).
 \end{gathered}
$$
若 $20R+67\le L$，另将 $h_R$ 与 $8R+k_R$ 取小，$k_R$ 见 (1084)。只取整数 $R$。对每颗设
$$
 \mathcal T_p=\min_{2\le R\le R_0}
       \left(\frac{Y_p}{b_p}\,2^{h_R+R+110+2a_L}\right)^{1/(R-1)}.
                                                                         \tag{1089}
$$
可在 (336) 另付掉**任意一批** (950) 的非零型，只要每个这样的窗中该批满足
$$
       \boxed{\qquad\sum_{\rm 该批}Y_p\,\mathcal T_p\le
                    \frac{2^{-100}X}{j(L+1)^2}.\qquad}                    \tag{1090}
$$
合计检验内积 $<2^{-103}$，在 FRONT §3.2 末笔内。对一个固定 parity 和一窗只取一次，可在此前作其它已付删除。

### 6.1 简易特例

以下任一项都足以通过 (1090)，逐窗可变。

* 总人数不超过 $X^{.798988}$。
* $\sum Y_p\le 2^{-100}X^{1-.00318/L}/(j(L+1)^2)$。
* 若 $L\ge 2^{48}$，且逐颗 $Y_p/b_p\le j^{10}$，只须
$$
              \sum Y_p\le
                 \frac{2^{-100}X}{(L+1)^2 j^{\,1+55/\log_2 L}} .             \tag{1091}
$$

这些是对无权人数或算术和的**条件**，没有断言在 (950) 的两类上通过。特别地，不能把第一条与 (990) 的组内人数下界直接冲突，因为二者统计的集合不同。

### 6.2 在一次分裂以后取矩

给定 $(u,v)$，把选同一 $(u,v)$ 的成员合在一起。以 $A_*=16/5,\ g_*=4,\ H=.302V,\ w=8$ 用 (1076)，取 $w_p=1$。令 $B_p$ 为四组中全部不同大素数之积，$N_p=M/B_p$，于是 $mN_p\mid M$，$r_p\mid N_pB_p$。在第一种配置有
$$
 \log_X N_p<1-.799999+.00084<.201,
$$
第二种需再加 $\log_X\ell_0<.101$，仍 $<.302$。$B_p$ 中每颗 $>X^{.097}>e^{H/4}$。由 (950)，$uv\le X^{.2022}$。对 $a\mid N_p$ 有 $ma\mid M$，且
$$
  muv\,e^{H/A_*}\le X^{.4044+.302/3.2}<X^{.499}
                        <\sqrt X/(60V).
$$
由 [SPENT (940)](SPENT.md) 的两域 $(ma,u,v)$，$1\le a\le e^{H/A_*}$ 为奇数，得到 (1076) 的 $T=X/(Vuv\varphi(m))$。

取 $F_p=21Y_p/8$，由 (1037) 可用。若 $20R+67\le L$，有 $20R+64\le\log_2 H$，所以用 (1084)。任意 $R$ 另有如下直接版本。设 $c$ 为 $N_p$ 中不同的 $\le Z_*$ 的素数个数。取其中最小的 $\lfloor5c/16\rfloor$ 颗之积为 $a$，由其对数均值不超过全部均值，$a\le e^{H/A_*}$。$c=0$ 取 $a=1$。不同的 $>Z_*$ 的素数至多 3 颗。因 $I(r_p)\le 2^{8+3+c}$，
$$
  (V_p^*)^R\le I(r_p)^R
       \le 2^{16R}\left(2^{16R/5}\right)^{\omega(a)} .
$$
把所选 $a$ 按全部许可平方自由约数放宽后用 (1076)。$K=2^{\lceil16R/5\rceil}$，则
$$
    \sum_p(V_p^*)^R\le
        2^{16R} T \prod_{3\le\ell\le X}
                    (1+K/(\ell-1))
        \le 2^{16R} T (2\log X)^K .
$$
此处积取素数；末步用 EARLY (66) 后的界。由 $2\log X<2^{L+2}$，同组取两种上界的小者即 $T2^{h_R}$。

把上式乘 $b_p=uv$。由 (65)，$\sum_{X^{.097}<\ell\le X^{.2022}}1/(\ell-1)\le(3/2)(.2022 V+.61)/(.097V)<4$。单素数允许三种根次（含共同的一颗），两素数允许四种轴分配，于是所有组的 $1/\varphi(m)$ 总和小于 $3\cdot4+4\cdot16<128$。故
$$
         \sum_p b_p(V_p^*)^R\le 128\cdot2^{h_R}\frac X V.                    \tag{1092}
$$
这里的和可取整批可选者，独立于 (1090) 的选择。每颗所选分裂固定，但临界次数可以不同。

### 6.3 按实际放大倍数分开两段

$V_p^*\le\mathcal T_p$ 的直接用 (1090)；否则在达到 (1089) 最小值的一个 $R$ 上
$$
           Y_p V_p^*\le b_p (V_p^*)^R 2^{-h_R-R-110-2a_L}.
$$
合并各 $R$ 用 (1092)，$\sum_{R\ge2}2^{-R}=1/2$。每颗 $5\kappa_q P_p\le(35/2)Y_p V_p^*/M_p\le35Y_p V_p^*/X$。全部价格至多
$$
   35\left(2^{-100}+\frac{64\cdot2^{-110}}{.69}\right)
             \sum_{L\ge262}\frac{1}{(L+1)^2}.
$$
这里每个二进窗号段用 $\sum1/j\le1$。按此粗计小于 $2^{-102}$。再用
$\sum_{j=2^L}^{2^{L+1}-1}1/j\le\log 2+2^{-L}<.70$，得 $<2^{-103}$，如所称。

### 6.4 简易特例的常数

由最大组不小于四组的几何平均及 $s<X^{.00084}$，
$$
 \log_X(Y/b_p)\le x-\frac{3x+\log_X M}{8}+\frac{.00084}{4}
      \le\frac58(x-.2)+\frac{.00084}4+\frac1{8j}<.000836.
$$
在所有 $L\ge262$ 有 $a_L\le9L/262$，因为下一个跳点在 511，之后每次增 1 而跳点至少加倍。代入得 $R_0\ge71,\ R_0-1\ge5L/19$。用 $\lceil16R_0/5\rceil\le L-24-a_L$，
$$
 h_{R_0}+R_0+110+2a_L\le (L+2)2^{L-24-a_L}+17R_0+110+2a_L<j/2^{23}.
$$
所以 $\log_X\mathcal T_p<(.000836+2^{-23})/(R_0-1)$，既小于 $.00001195$ 又小于 $.00318/L$。第一条有 $X^{-.00000005}$ 的余量，小于 $2^{-100}/(j(L+1)^2)$，直接从 $L=262$ 用 $j\ge2^L$。第二条也足够。

若 $z=\log_2 L\ge48$，取 $R=\lfloor z/4\rfloor$，有 $R-1\ge z/5$。$20R+67\le L$，且
$$
       h_R+R+110+2a_L
       \le9R+8R4^R+2^{3+11(R+1)/5}+110+2(z+2)<L/2 .
$$
将 $R$ 换成 $z/4$ 后各项除以 $2^z$ 在 $z\ge48$ 递减。在 (1089) 代入即得 (1091) 的充分性。固定 $Y_p/b_p\le j^{10}$ 这一假设十分重要；它不能从 $.2<x\le.201$ 单独推出。

### 6.5 数值

    python3 -I -B -S code/highapply.py | cmp - code/receipts/highapply.txt

逐个核验 $262\le L\le20000$、3952 个迭代对数区间、36 个平方自由选择及 30468 次 $ma\mid M$ 与 Euler 函数的检验。对 $L=262$，若 $\log_2(Y_p/b_p)$ 依次为 $0,100,1000,10000$，按 (1089) 的最佳整阶分别为 $3,3,4,5$，$\log_2\mathcal T_p$ 的上整分别为 $142,192,555,3086$。同一程序复核 $L=512,2048$。这些是价格检验，未称实测极远段存在相应配置。
