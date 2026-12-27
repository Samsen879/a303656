# 不同窗口的初阶能否一起收费

## 1. 有一轴真实、另一轴保留大幂的模型（P-NTAIL-454 · NEGATIVE STRUCTURAL）

取 [RECT_SPECTRUM §1](RECT_SPECTRUM.md) 的
$\ell=\ln L\ge10^6,\ h=L^{.499},\ d=\lceil L^{.746}\rceil$。对正整数 $(a,b)$ 及整数 $D\ge2$，沿用该文定义
$$
 m(D)=\min\{\operatorname{ord}_{(1,1)}F:
    0\ne F\in\mathbb Z[X,Y],\ \deg_X F<d,\ \deg_Y F<D,\
                  F(a,b)=0,\ \ln\|F\|_1\le h\}.
$$
给 $2\le v\le L^{.0005}$ 的整数，$v\mid L,\ L/v$ 为奇数。只读复核建议用一轴的实际大幂构造大 gcd。以下再对第二轴加入大量固定的 5 因子，把它在实处的位置压近 $25^L$。存在两个互素的正整数 $a,b$ 满足
$$
 \begin{split}
  a&=9^L,\qquad b\equiv1\bmod6,\qquad 25^{L-L/v}\mid b,\\
  25^L&<b<25^L\exp(12L^{.76}),\qquad
                     9^{L/v}-1\mid\gcd(a-1,b-1).
 \end{split}                                                       \tag{M1}
$$
它们满足 (S2)，且对**同一对** $(a,b)$ 及每个 $L^{.248}\le t=\ln D\le L^{.498}$，
$$
      \boxed{\qquad
           10^{-6}v^{-3}\sqrt{L/t}\le m(D)\le5\sqrt{L/t}.
             \qquad}                                               \tag{M2}
$$
特别是对 $D_j=2^{2^j}$，在上述范围内求和有
$$
                  \sum_j m(D_j)^2\ln D_j
                         \ge10^{-13} v^{-6} L\ln L.              \tag{M3}
$$
固定 $v$ 令 $L$ 沿其奇数倍趋于无穷，即排除了在 (M1)、(S2) 和通用双平移结构下得到与 $L$ 无关的常数倍 $L$ 的设想。它不排除真实 $b=25^L$ 时的积分改进，更不是针对真实 T 的反例。

### 1.1 保持对数间隔

取 $M$ 为不小于 $L^{.24}$ 的最小 2 幂，$\theta_0=\ln25/\ln9$，取最小奇数 $p>M\theta_0+1$（只是整数）。取 $1\le n<M,\ pn-Mz=1$，置
$$
       \theta=\frac{p\sqrt2+z}{M\sqrt2+n}
                  =\frac pM-\frac1{M(M\sqrt2+n)}.
$$
则 $\theta_0<\theta<\theta_0+3/M$。令 $q=9^{L/v}-1$。因 $L/v$ 奇，$5\nmid q$。取不小于 $a^\theta$ 的最小整数 $b$ 满足
$$
           b\equiv1\bmod[6,q],\quad b\equiv0\bmod 25^{L-L/v}.
$$
间距至多 $6q\cdot25^{L-L/v}<6\cdot25^L e^{-L/v}$。因此
$0\le\ln b-\theta\ln a\le6e^{-L/v}$，得 (M1)，且 $3L<\ln b<3.5L$。

对任意 $M\le k\le L$ 的整数，以及不全零、绝对值至多 $k$ 的整数 $u,w$，均有
$$
           |w\theta-u|>1/(20k),\qquad
           |w\ln b-u\ln a|>L/(20k).                              \tag{M4}
$$
若第一式不成立，令 $A=pw-Mu,\ B=zw-nu$，则
$$
  |A\sqrt2+B|\le 3M/(20k),\qquad
  |B-A\sqrt2|\le 2\sqrt2 |w|/(M\sqrt2+n)+3M/(20k)<4k/M.
$$
第二个界由 $A=w/(M\sqrt2+n)+M(w\theta-u)$ 和 $B=-\sqrt2 w/(M\sqrt2+n)+n(w\theta-u)$ 得到。乘积为非零整数的绝对值却小于 1。第二式再用 $\ln9>2$ 及 $6Le^{-L/v}<1/20$。

### 1.2 短轴假设和上界

若 (S2) 失败，有本原有理不可约式 $C$ 在 $(a,b)$ 消失，$r=\deg C\le1001L/h,\ h_0(C)\le60L/d$。由 [GRAM_MULTIPLE (G1)](GRAM_MULTIPLE.md) 取非零整数倍式，次数至多 $3r$ 且一范数对数至多 $110(60L/d+\ln(2r))$。以 $k=\max(M,3r)$ 用 (M4)，该高度上界至多 $10^4 L^{.254}$，而 $L/(20k)\ge10^{-5}L^{.499}$。最大单项式不可能被其余项抵消，矛盾。

现在 [RECT_SPECTRUM §§1–3](RECT_SPECTRUM.md) 从 (S2) 出发的证明可直接用。各步只用到两数整性、(S2) 和尺寸。具体地 §1.1 的取值对数界用 $\ln b<3.5L$ 代替 $L\ln25$ 仍严格小于 $4mL$；(S5) 用 $\ln a<3L$，(S6) 用 $3L<\ln b<4L$。剥离真幂根由该文的整倍式单根检验，不须固定 $b$ 的底数；(S13) 的分母以 $\ln(b+1)\le4L$ 支付。参数范围在 (S1) 内，因为 $10^{12}(d/h)\ell^6\le L^{.248}$ 和 $L^{.498}\le h/100$。故短行非空且 (M2) 上界成立。

### 1.3 所有窗口同时达到同一数量级

取
$$
    k=\left\lfloor10^{-4}v^{-2}\sqrt{L/t}\right\rfloor,\qquad
    s=4vk,\qquad n_k=k(k+1)/2 .
$$
有 $M\le k\le L,\ k\ge128v$，因为取整前至少是 $10^{-4}L^{.25}$。若有合格 $F$ 在 $(1,1)$ 的初阶 $m\le k/(16v)$，记 $E=F(1+U,1+V)$ 截至总次 $<s$。则 $\ln\|E\|_1\le h+s(t+1)$。确实每个单项式的第 $j$ 次齐次部一范数至多 $\binom{d+D}j$，用 $d\le D,\ s\le D$，或直接用 $\sum_{j<s}(2D)^j\le(2D)^s$。

在 [INVERSE_JETS §1.1 (I24)](INVERSE_JETS.md) 把左侧换成 $P(1+U,1+V)$，右侧用 $E B_0$。$P,B_0$ 次数分别小于 $k,s-m$。未知数超额
$$
   R=n_k+n_{s-m}-n_s\ge k^2/4,\qquad n_s/R\le36v^2 .
$$
每行一范数至多 $n_k 2^k+\|E\|_1$，故按 (I24) 的同像差有 $P\ne0$ 使
$$
  \ln\|P\|_1\le40v^2(h+s(t+1)+3\ln k)<L/(100k).
$$
末步用 $k(h+3\ln k)v^2/L\le10^{-6}$ 和 $v^2 ks(t+1)/L\le8\cdot10^{-8}/v$，均由 $k$ 的上界。将 $U=a-1,\ V=b-1$ 代入，则 $q^s\mid P(a,b)$，因为 $F(a,b)=0$ 且两个增量均被 $q$ 整除。(M4) 保证 $P(a,b)\ne0$，但
$$
       s\ln q>8kL>\ln\|P\|_1+k\ln b,
$$
不可能。故 $m(D)>k/(16v)$，取整损失至多二倍即得 (M2)。$t_j=(\ln2)2^j$ 在所述范围至少有 $(.25/\ln2)\ln L-1$ 个，得到 (M3)。

## 2. 数值反查和边界

`python3 -I -B -S code/multiwindow_limit.py`。用 $M=32,64,128,256$ 验 14400 个二次域间隔。用小参数单独测试 CRT 取点，Decimal 定位后以有理对数外向核实 48 个最小解。含 $F(a,b)=0$ 的 108 个截断系统有 972 个独立整数关系，逐个核 $q^s$ 整除，168 个非零值。另核 702 组超额和取整。小例不满足 (S1)，故没有将小矩阵的最小初阶当成 (M2) 的验证。纯模型不依赖 targets、先前 targets 或投影，也没有改变真实面板。
