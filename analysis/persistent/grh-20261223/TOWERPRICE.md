# 在同一批真阶上先按方向求和再合并轮

## 1. 删除一族没有共同指标限制的行（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [REPORT §§2–4](REPORT.md)、[HEIGHTFOUR §2](HEIGHTFOUR.md) 的同一个 (12)、原 schedule C、逐列 parity、预先给定目标、新旧共用的实际历史、(3014) 与 (3015)。零点调用逐项见 [USEFIELDS](USEFIELDS.md)、[MIXPLAN §1](MIXPLAN.md)、[TOPCUT §1](TOPCUT.md) 和上述报告。以下另在 §3 对素数求和用第一族 $(1,1,1)$ 即 $\zeta_{\mathbb Q}$ 的 RH，调用 [ROUGHORDER (3047)](ROUGHORDER.md) 第一式。§2 直接用基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 [P-NTAIL-50 (B4)](../n-tail-20261213/BOX.md) 与 [P-NTAIL-26 (L1)–(L2)](../n-tail-20261213/PROJECTIVE.md)，不用替换表。

对真惰性素数 $p>2^{256}$，写
$$
 \begin{gathered}
 D=[h,g],\quad q=P^+(D),\quad t=\ln D,\quad L=\ln t,\quad
 n=\lfloor\lg t\rfloor,\quad T=2^n,\quad n\ge10,\\
 \ell^a\Vert D,\quad w=D/\ell^a,\quad
 w\le e^{T/8},\qquad \ell w\le e^{3T/16} .                         \tag{3147}
 \end{gathered}
$$
$\ell$ 为奇素数。至多一颗 $\ell$ 满足条件，因为 $\ell^a\ge D e^{-T/8}>\sqrt D$。仍用 $K=\kappa_q I(r),\ r=D/q^{v_q(D)}$。下文的 $w$ 仅在 $\ell=q$ 时等于 $r$。

**结论。** (3015) 允许在 (3147) 上将非零型一律置零，并将满足
$$
 \boxed{\qquad \ell^{1+\mathbf1_{\ell<q}}w\le
                 \frac{t}{2^{120}(1+L)^6}\qquad}                    \tag{3148}
$$
的零型也置零。仍取 $.101430127144$，可与 [OMEGAC (3061)](OMEGAC.md) 的全部删除和减款同时用。两项都去掉就直接删除该颗。此处 $C=(p-1)/(2D)$ 没有上限，也不限制 $\omega(C)$、$\ln p/\ln D$ 或阶比。例如 $L\ge128$ 时包括下列范围：

|$L$ 的下限|$\ell^{1+\mathbf1_{\ell<q}}w$ 可取至|
|---:|---:|
|128|$t^{.12}$|
|256|$t^{.54}$|
|512|$t^{.76}$|
|1024|$t^{.87}$|
|4096|$t^{.967}$|

特别，[THREECHAIN (3064)–(3066)](THREECHAIN.md) 以 $D=3^a$ 改表检验迹误差。**同样大小的真实阶** $D=3^a$ 现在已全部付清，既不用假设那些改动处仍然有真阶，也不用把逐域误差当作精确等式。这不处理 $D$ 不含这样大的素数幂的一般行，亦不处理全部较低的幂次。

## 2. 从联合方向到实际价格

### 2.1 同一底层幂的所有余因子

固定 $n,\ell$，每个 (3147) 的 $D$ 可取任意子表。令 $\theta_p(d)$ 是模 $d\mid w$ 的真方向，即 $9^{(D/d)A}=25^{(D/d)B}\bmod p$ 的核，坐标 $A=2x+c_1,\ B=2y+c_2$。令
$$
 V_D=\max_{d\mid w}\ d\sum_\theta
     \left(\sum_{p:D_p=D,\ \theta_p(d)=\theta}\frac{\ln p}{D}\right)^2 .
$$
所有方向都计，$d=1$ 也计，故标量和不超过 $\sqrt{V_D}$。有
$$
                       \sum_{D:\,n,\ell} V_D < 32^2.                 \tag{3149}
$$
每个 $D$ 只选一次取到最大值的 $d$。按 $m=\lfloor16a\ln\ell/T\rfloor$ 分，$14\le m\le31$。在非空组取 $L_0=\ell^{\min a}$，写 $D=L_0 d b$。有 $L_0\ge e^{7T/8},\ db\le e^{3T/16}$。在 (B4) 的证明，每个方向需 $db^2$ 个类，至多有 $d^2$ 个方向。每个 $D$ 所需至多 $d(db)^2\le e^{T/2}$。不同 $a$ 至多 $2T/\ln\ell$ 个，不同 $w$ 至多 $e^{T/8}$ 个。若 $Z$ 是总类数的平方根向上取整，则
$$
   Z^2\le8T e^{5T/8},\qquad
            1200(42Z)^2\le L_0 .
$$
末式只需 $1200\cdot42^2\cdot8T<e^{T/4}$。这是 [BOX §2.1](../n-tail-20261213/BOX.md) 中 (B4) 实际所需的阈值。只在同一组内共用一个 $L_0$；没有在一个 $D$ 上重复算不同投影。故每组的和至多 $(167\ln3/32)^2$，共 18 组即得 (3149)。

### 2.2 分开 top 与非 top

给 (3147) 的每个 $D$ 选 $u_D\ge0$。只删除满足 $u_D\ln p\ge1$ 的零型。设 $\tau$ 为约数个数。该批对 [REPORT §4.1](REPORT.md) 反证中的单位见证内积至多
$$
 \begin{split}
 \mathcal P(u)=32\sum_{n\ge10}\bigg(&
   \sum_\ell\left(\sum_{D:\,n,\ell,\ q>\ell}25 K^2u_D^2\right)^{1/2}
   +\left(\sum_{D:\,n,\ q=\ell}K\tau(w)u_D^2\right)^{1/2}
                                  \bigg).                           \tag{3150}
 \end{split}
$$
第二个平方根内包括该 $n$ 的所有 $\ell=q$。用非负有限部分和即可。

当 $q>\ell$ 时，按 [DUALORDER (2539)–(2541)](DUALORDER.md) 的单位见证 $0\le F\le5$，每颗零型的内积至多 $5K/D$。总和按固定 $n,\ell$ 使用 (3149) 和 Cauchy，得第一项。这里没有使用 $\ell$ 是实际揭示轮。

当 $q=\ell$ 时，$r=w$。固定 $D$ 先取这些零型的本轮比例之和。实际并集的比例至多此和，由 (L1)–(L2)，它的平方在真实历史下取期望再乘 $\kappa_q$，上界是
$$
 \begin{split}
 \frac{K}{D^2}\sum_{p,p'} e_{pp'}
 &=\frac K{D^2}\sum_{d\mid w}\varphi(d)\sum_\theta
                       \#\{p:\theta_p(d)=\theta\}^2\\
 &\le K u_D^2 V_D \sum_{d\mid w}\frac{\varphi(d)}d
 \le K u_D^2 V_D\,\tau(w).                                         \tag{3151}
 \end{split}
$$
$p,p'$ 取本组被删除的素数，含对角。$e_{pp'}$ 是模 $w$ 内的最大相合约数，$e=\sum_{d\mid e}\varphi(d)$。固定 $d$，两个方向相合等价于该约数整除 $e_{pp'}$，这一步**没有**把两个坐标限于本原对。每个交集只用一次 $I(w)$ 的历史增幅。对同一 $q$ 的各 $D$ 先作范数三角，再用 (3149) 和 Cauchy。不同 $q$ 在共同空间内按轮正交，因而平方相加后开根，最后对 $n$ 用三角即得 (3150)。不能把 (3151) 用到 $\ell<q$ 时的 $w$ 上。

### 2.3 非零型

在 (3147) 全范围，按 [OMEGAC (3060) 后](OMEGAC.md) 每个 $D$ 的非零型总价至多
$$
 \frac{34 K\,\tau(D^2)}{t(\ell^a)^{1/3}}\le
             340 I(w)\tau(w^2)e^{-7T/24}.
$$
因为 $K\le2I(w)$ 且 $2a+1\le5T$。有 $I(w)\tau(w^2)\le\tau_6(w)$，在 $\ell'^i$ 处用 $2(2i+1)\le\binom{5+i}5$，$i\ge1$，$\tau_b$ 为有序 $b$ 因子计数。按 $a$ 至多 $2T$ 种，把 $\ell w$ 放宽为七因子乘积，六次调和和给整个 $n$ 上的费用
$$
   \le680T(1+3T/16)^6 e^{-5T/48}
       \le 2^{-80}2^{10-n}.                                        \tag{3152}
$$
最后只查 $T=1024$，再乘 $T$ 后仍递减。总和至多 $2^{-79}$。

## 3. 一套同时可用的常数

在 (3148) 内取 $u_D=1/T$，余处取零。设 $H=1+\ln T,\ R=2T/(2^{120}H^6)$，有 $w\le R/\ell^\nu$，其中 $\nu=1+\mathbf1_{\ell<q}$。当右端小于 1 时无贡献。两种 $q$ 条件下分别用
$$
      25K^2\le100 I(w)^2\le100\tau_4(w),\qquad
      K\tau(w)\le 2\tau_4(w)\quad(q=\ell).
$$
对 $w\le W$ 且 $W\le T$，四因子计数至多 $W H^3$。在 (3150) 以 $2T/\ln\ell$ 界每个 $w$ 的层数。每个 $n$ 的两个量（暂不乘 32）至多
$$
 \frac{20}{2^{60}H^{3/2}}\sum_{\ell\ge3}\frac1{\ell\sqrt{\ln\ell}},
 \qquad
 \frac1{2^{60}H^{3/2}}\left(8\sum_{\ell\ge3}\frac1{\ell\ln\ell}\right)^{1/2}.
                                                                    \tag{3153}
$$
两和只过素数。用第一族 $(1,1,1)$ 的 (3047) 和分部求和，第一和不超过
$\int_{\ln3}^\infty(2v^{-3/2}+v^{-5/2})\,dv<5$，第二个根内的素数和小于 4，见 (3062)。因此
$$
 \sum_{n\ge10} H^{-3/2}\le 2/(\ln2\sqrt{1+9\ln2})<1.1,\qquad
 \mathcal P(u)\le32(100+6)\cdot1.1/2^{60}<2^{-48}.                    \tag{3154}
$$
与 (3061)、(3152) 同用，
$$
        6\cdot2^{-44}+2^{-55}+2^{-79}+2^{-48}
                         <.000000000000650.                          \tag{3155}
$$
具体地，先按指定的见证标签分走本篇删除的实际类型，(3150) 或 (3152) 直接付掉这一部分。余下每颗仍至多原 (3014) 中置零后的最大值所给的原价。对这些再用 REPORT 的 $L_j(C)$ 和 (3015) 允许的减款，逐颗取正部。已经删除的颗并不再次提供可转给其它颗的 $L_j(C)$。和 (3061) 的证明一样，这样可用 (2998) 向下取整前的余量，没有叠加两套不同的前缀。§1 表用 $120\ln2+6\ln(1+L)\le(1-\gamma)L$，左边除以 $L$ 递减。各列都满足 (3147)，因 $t\ge1024$ 时 $\ln t\le T/8$。

也可在 (3147) 上用别的行选择取代 (3148)，条件为 (3150) 至多 $2^{-48}$。这可按 $u_D\ln p$ 分开同一阶内不同高度的素数。这里按方向付款后给的是同一 $F$ 上的 (12)，没有声称 (2998) 原式左边的标量总和因此减少。

## 4. 数值自检

查过基线 BOX、SQUARE 与 PROJECTIVE，方向和的局部化只用 (B4) 证明中的原常数，未用未核的外部 gcd 估计。

~~~sh
python3 -I -B -S code/towerprice.py | cmp - code/receipts/towerprice.txt
~~~

[收据](code/receipts/towerprice.txt) 逐项核查两处指数阈值、表中五行、共同余量。以非均匀整数权对 146797 个有序方向对（含对角）用集合交、行列式、各约数的投影分组互核 (3151)。在 $7\le p\le 2^{18}$ 且 $w=D/q^{v_q(D)}\le133$ 的 8138 个真实惰性素数上，从两底数幂逐点列出方向，再直接在每个约数处求核，与约化比较。8043 个阶中 95 个有多颗，8328 对全部通过。测试的是方向恒等式，实际样本没有达到 $t\ge1024$，没有据此断定桥段的真费用。
