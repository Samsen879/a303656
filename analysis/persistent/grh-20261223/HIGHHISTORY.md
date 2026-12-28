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
