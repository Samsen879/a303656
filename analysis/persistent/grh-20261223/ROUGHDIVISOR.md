# 共同指标在 $p^{1/4}$ 附近的余量

## 1. 长区间定价（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

仍取 [REPORT §§2–4](REPORT.md) 的原 (12)、schedule C、固定 parity、事先指定全体目标和同一份历史，记号按 [ENVELOPE (2742)](ENVELOPE.md)、[ALLINDICES §§1–2](ALLINDICES.md)。本篇新估计只用第一族 $(d,d,d)$，$d$ 为下式中的奇数，和第一族 $(1,1,1)$ 的 RH。使用 (2765) 或 (2766) 时继承相应的全部零点假设，按 ALLINDICES §1、[USEFIELDS](USEFIELDS.md) 和 [REPORT §4.1](REPORT.md) 的清单。

对惰性素数 $p>2^{4096}$，只考虑 $d\mid C=M/D$，$d\ge p^{.18}$。以 $P^-(d)$ 表示最小素因子，设
$$
 \begin{gathered}
 b=b(d)=\lfloor\lg\lg d\rfloor,\quad B_b=2^b,\qquad
 c=\lfloor\lg b\rfloor,\quad
 \pi_b=\frac{16}{3b(b-1)}+\frac1{bc(c+1)},\\
 w_p(d)=\frac1{16 B_b}+
    \mathbf1_{\{p^{.24}\le d\le p^{.25},\ P^-(d)^4>d\}},\qquad
 Z_p=\frac{\sqrt p}{180000}
       \sum_{\substack{d\mid C\\d\ge p^{.18}}}\frac{\pi_{b(d)}w_p(d)}{d}.
 \end{gathered}                                                     \tag{2796}
$$
其余 $p$ 取 $Z_p=0$。这里的 $Z_p$ 是标量，和桥段的函数 $Z_p(e)$ 无关。两次下整只需二进位长，$b\ge9$。$\pi_b$ 不增，且 $\sum_{b\ge9}\pi_b\le1$，第一项之和为 $2/3$，余下按 $2^c\le b<2^{c+1}$ 求和至多 $\sum_{c\ge3}1/(c(c+1))=1/3$。

**定理。** 有
$$
       \boxed{\qquad 5\sum_{p>2^{256}}Z_p/M\le .00008125.\qquad}    \tag{2797}
$$
而下列任意一条未证的纯算术不等式均足以在上述 GRH 下推出 (12)、(N)、LP，再加 A2、V 推出密度结论。仍用 (2765) 的 $F_p=\bar L_j(C)+\bar U_j(C)+V_p$、(2504)–(2505) 的 $W_p,t_i,\chi$ 及 $(2^{41},2^{256}]$ 的 $\mathfrak G_{\rm ax}$。
$$
 \boxed{\quad\sqrt{\mathfrak G_{\rm ax}}+
       5\sum_{p>2^{256}}\frac{[K(f-F_p)-Z_p]_+}M
                                      \le .101281863641 .\quad}      \tag{2798}
$$
$$
 \boxed{\quad\sqrt{\mathfrak G_{\rm ax}}+
       5\sum_{p>2^{256}}\frac1M
     [K(\max_{i=0,1} f_i\chi(t_i)-F_p)-W_p/16-Z_p]_+
                                      \le .101270331841 .\quad}      \tag{2799}
$$
两个左端都逐项不增，右端各比 (2765)、(2766) 增加 $.000000843455$。确实，换用 [MIXPLAN](MIXPLAN.md) 的 13_cut，$m=0$，同样的前缀上端和同样的远端付款给四列共用的 $.101350033242$，见 [整数比较](code/receipts/mixcheck13_cut.txt)。与 12_cut 的差为 $.000082093455$。按 ALLINDICES §2 末尾两条推理**分别**将原额度增加这笔差额，再用 $[x]_+\le Z_p+[x-Z_p]_+$，由 (2797) 即得。没有从同一额度取两次。

## 2. 每个约数各作两次全段估计

固定 $d$，$L=\log d\ge510$，$s=\log p/L$。下式是**全区间**的和，不按 $j$ 重复计价。
$$
 \begin{split}
  \sum_{\substack{p>2^{4096},\ d\mid C_p\\1\le s\le 50/9}}
                        \frac{\sqrt p}{M}&\le 7.34,\\
  \sum_{\substack{p>2^{4096},\ d\mid C_p\\4\le s\le25/6}}
                        \frac{\sqrt p}{M}&\le 1.58 .
 \end{split}                                                        \tag{2800}
$$
这两条各用一次第一族 $E=K_{d,d,d}$ 的 GRH。次数 $e=d^2\varphi(d)$，$p\nmid30d$，$d\mid C_p$ 保证完全分裂。第一条用 [BANDMASS (2779)](BANDMASS.md) 的 $H=6L$，写 $\Delta_H(x)=(1-|x|/H)_+$。第二条在同一证明中改用
$$
 \ell=23L/12,\qquad v=49L/12,\qquad
 g(x)=\Delta_\ell(x)+\tfrac12\Delta_\ell(x-v)+\tfrac12\Delta_\ell(x+v).
$$
其 Fourier 变换是 $\widehat{\Delta_\ell}(y)(1+\cos(vy))\ge0$，$g(0)=1$，Gamma 项至多 $3+4/\ell$，因为常数项的积分仍为 3，$\log^+$ 部分至多原来的两倍。平滑及取限照 (2779)。点态 $g\le(36/23)\Delta_H$，中间三角支撑与两边互不相交，外侧下降边斜率之比为 $H/(2\ell)$。由 [RESIDUALPRICE §2](RESIDUALPRICE.md) 的 $d/\varphi(d)\le1.36(1+L/2)<.72L$，$\Delta_H$ 的极点项至多 $8d^3/(He)\le.96$。两次右端都不超过
$$
       3L+\log15+3+4/\ell+.96\cdot36/23<3L+7.3 .
$$
第一条中 $2s(1-s/6)\ge200/243$，只需比两端。第二条中 $|sL-v|\le L/12$，故 $2s g(sL)\ge4\cdot22/23$。将右端除以 $L$ 和各自的下界，乘 $p/M<2.001$ 的共同上界，即得 (2800)。高幂与其他一次项都非负，余下舍去即可。

## 3. 只有临界段需要大权

固定 $b\ge9$，$Y=2^{B_b}$。奇数倒数和除以 $B_b$ 至多 $1/(Y B_b)+(\log2)/2<.347$，范围为 $Y\le d<Y^2$。关键是
$$
      \sum_{\substack{Y\le d<Y^2\\P^-(d)^4>d}}\frac1d<1.75 .          \tag{2801}
$$
$P^-(d)^4>d$ 使得 $d$ 至多有三个素因子（含重数）。重素因子的贡献单独上界为
$$
  \sum_{t>Y^{1/4}}t^{-2}\sum_{r<Y^2}r^{-1}
       \le \frac{2+2\log Y}{Y^{1/4}-1}<10^{-30},
$$
这里两和都放至正整数，最后一式在 $Y=2^{512}$ 处已成立，之后单调递减。

对无平方因子部分，枚举有序的 $k=1,2,3$ 个素因子后除以 $k!$。把素数 $l$ 放在
$Y^{i/16}<l<Y^{(i+1)/16}$，其中 $4\le i<32$。分界均为大于 2 的 2 幂。设 $S=\sum i$，$a=\min i$，必有
$$
             16-k<S<32,\qquad S-a<3(a+1) .                         \tag{2802}
$$
后者用其余因子的乘积小于最小因子的立方。单格倒数和至多
$$
                 \log((i+1)/i)+10^{-9}.
$$
确实在第一族 $(1,1,1)$ 的 RH 下按 [DYADIC (121)](DYADIC.md)、[RESIDUALPRICE (2509)](RESIDUALPRICE.md) 分部积分，下端 $T\ge2^{128}$，误差至多 $.45 T^{-1/4}(6+4/\log T)/\log T$。令
$$
 u_i=\left\lceil10^{12}\log((i+1)/i)\right\rceil+1000.
$$
以下对 (2802) 求 $\sum\prod u_i/(10^{12k}k!)$，计算时把对数换成严格上界再上整，允许放回相同素数。

|$k$|有序格数|倒数和上界|
|---:|---:|---:|
|1|16|.693147197|
|2|216|.876553882|
|3|510|.180033397|

合计并加重因子得 (2801)。把 (2800) 的两条分别用于 (2796) 的两项，再按 $b$ 累加，每颗的不同 $d$ 都允许计入。于是
$$
     5\sum Z_p/M
         \le\frac5{180000}\left(\frac{7.34\cdot.347}{16}
                                   +1.58\cdot1.75\right)
         <\frac{5\cdot2.925}{180000}=.00008125 .
$$

## 4. 零型的推论

对整数 $j\ge4096$，令
$$
    b_*=\lfloor\lg((j+1)/4)\rfloor,\qquad
    R_j=\sqrt{180000/\pi_{b_*}} .
$$
若
$$
          K\le j^2,\qquad C\le \frac{p^{1/4}}{R_j\sqrt K},            \tag{2803}
$$
则 (2798)、(2799) 中的**零型**没有剩余正费。$K\ge1$，故 $C\le p^{.25}$。若 $C<p^{.18}$，因 $p^{.18}\le X^{.2211}$，用 (2742)、(2755) 中 $d=C$ 处的 $L_j$ 即可。否则选 $d\mid C$ 中最小的 $d\ge p^{.18}$。有 $b(d)\le b_*$，又 $d/P^-(d)<p^{.18}$，故
$$
 d\ge p^{.24}\ \Longrightarrow\ P^-(d)>d/p^{.18}\ge d^{1/4}.
$$
于是
$$
        Z_p\ge\frac{\sqrt p}{R_j^2}
        \min\left(\frac1C,\frac1{16\cdot2^{b_*}p^{.24}}\right).      \tag{2804}
$$
第一项给 $Z_p\ge KC$ 所需的比较正是 (2803)。第二项只需
$16\cdot2^{b_*}R_j\sqrt K\le p^{.01}$。因 $2^{b_*}\le j/3$，$\pi_{b_*}\ge1/b_*^2$，$b_*\le\lg j\le j/256$，左边至多 $16\cdot425 j^3/(3\cdot256)$，从 $j=4096$ 起小于 $2^{j/100}$，只需在左端核算后比较对数导数。故两项均够。更精确地，只要后一个含 $K$ 的比较成立，(2803) 中 $K\le j^2$ 即可省去。对非零型仍须独立检查，例如 $9.261 P^2\le M(F_p+Z_p/K)^3$ 时它也无剩余正费，取大后只扣一次。

和 [RESIDUALPRICE (2514)](RESIDUALPRICE.md) 的第一条相比，单用 $W_p$ 的 $C$ 截点为 $X^{1/4}/(\sqrt{117}\,j^{3/2}\sqrt K)$。这里 $R_j\le\sqrt{180000 b_* c_*(c_*+1)}$，$c_*=\lfloor\lg b_*\rfloor$。下表给 $R_j$ 的逐行上整。两次比较的付款和充分条件不同，不能合计两笔 $W_p$。本节不假设所有真素数满足 $K\le j^2$，也没有控制 $C$ 无合格约数时的非零型。

|$\lg j$|12|13|14|16|20|32|64|128|256|1024|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|$b_*$|10|11|12|14|18|30|62|126|254|1022|
|$\lceil R_j\rceil$|1632|1792|1950|2260|2985|4805|9614|18471|34267|106123|

## 5. 检索和检查

查过 (121)、(2514)、(2742)–(2744)、(2755)、(2764)–(2766)、(2779)，以及 [TRACEFIT (355)](TRACEFIT.md) 的 Fourier 约定。这里的界逐项从这些已有结果给出，无未核外部常数。

~~~sh
set -euo pipefail
python3 -I -B -S code/roughdivisor.py | cmp - code/receipts/roughdivisor.txt
~~~

除了有理数和位长的检验，还用 fibrekit 枚举 $7\le p\le10^6$ 的 39321 颗惰性素数，在其中 107 颗找到最小 $d$，逐颗核两个幂剩余。10 颗取了真因子，25 颗达到 $p^{.24}$，其中 5 颗有重素因子。这只检验选取 $d$ 的代数，不把小素数当作 $j\ge4096$ 的样本。
