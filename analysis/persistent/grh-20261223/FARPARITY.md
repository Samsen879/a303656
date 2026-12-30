# 远段先付清小指标乘积的非零目标

## 1. 逐字假设与费用（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [REPORT §§3–4](REPORT.md) 的原 schedule C、全部真实历史、每颗一次指定的目标和非负单位检验 $F\le5$。本篇新增的分裂估计只用上面两族 $(C,C,C)$ 的 Dedekind zeta。这里 $C=M/D$ 为真共同指标，$P=(M/h)(M/g)=C^2k$ 为两指标之积。以下 $K=\kappa_q I(r)$，$X=2^j,\ V=\ln X,\ j\ge256$。对惰性素数取
$$
     \mathcal T_j=\{X<p\le2X:\ C^6>X,\quad 10000P^2\le M\}.
$$
对各颗任取一个非零目标，整周期均匀命中率记为 $\mu_p$。则
$$
       \boxed{\quad 5\sum_{j\ge256}\sum_{p\in\mathcal T_j}K\mu_p
                                      <175\cdot10^{-12}.\quad}         \tag{4450}
$$
这是实际内积的上界，按 D-CRIT (4) 给低位付 $I(r)$ 后直接按全周期平均即可。不以 $1/D$ 上界这类非零目标。

**证明。** 据 [FIRSTCAP §2.1](FIRSTCAP.md)，$M\mu_p\le .515$。直接核对，$n=(h,g)=MC/P$，故 [CENTER (104)](CENTER.md) 的 $D\mu_p\le1/(2C)+\sqrt p/n$ 乘 $C$ 后给 $.5+P\sqrt p/M\le.515$。又
$$
 X^{1/6}<C<X^{1/4}/10,\qquad
     K\le9 D^{2/15},\qquad \varphi(C)\ge C^{9/10}/3 .                  \tag{4451}
$$
第一界用 $M<X$ 和 $P\ge C^2$。对第二界，记
$H_\ell=\max(1,I(\ell)^{15}/\ell^2)$。只在奇素数上算，$\ell>181$ 时 $H_\ell=1$。直接整数乘积给
$$
 \prod_{\ell\le31}H_\ell<39<9^{15},\qquad
 \prod_{\ell\le181}H_\ell<4999686015247418234<18^{15}.
$$
$q\le31$ 时 $K=I(D)$，否则 $K=I(D)/2$，两种恰好分别适用。第三界由 $7^9<6^{10}$、$\ell^9/(\ell-1)^{10}$ 递减，另用 $(3/2)(5/4)<3$。

对每个允许的奇数 $C$，固定 $m=u=v=C$。真指标等于 $C$ 蕴涵分裂条件，$d=C^2\varphi(C)$，$c_*=15^{1-1/C}$。用 [TRIANGLE47 (3641)](TRIANGLE47.md) 的第二式，不加符号，不缩放。因 $12dc_*\le180 C^3<X^{3/4}$ 且 $V>175$，得到
$$
  \sum_{p\in\mathcal T_j:\ C_p=C}\frac1p
     \le\frac{.355}{V C^2\varphi(C)}+
              2.243\cdot\frac34 X^{-1/2}.                            \tag{4452}
$$
这里已把 $1/(2X)$ 并在 $.355$ 内。对 $A=X^{1/6},\ B=X^{1/4}/10$，
$$
 \begin{split}
 \sum_{m>A}m^{-91/30}&\le (1/A+30/61)A^{-61/30}\le A^{-61/30},\\
 \sum_{m\le B,\ m\ {\rm odd}}m^{-2/15}
     &\le \tfrac12\int_0^{B+1} t^{-2/15}\,dt
       \le .079 X^{13/60}.
 \end{split}                                                         \tag{4453}
$$
第二行以每个奇数为中心取长 2 的区间，对凸函数用中点值，$B+1\le.1001 X^{1/4}$。把 $5\mu_p\le5.16/p$ 及 $K\le9 X^{2/15} C^{-2/15}$ 代入 (4452)，用 (4451)、(4453)，单窗费用至多
$$
   .29 X^{-37/180}+6.172 X^{-3/20}.                                  \tag{4454}
$$
其中两系数分别由 $5.16\cdot9\cdot.355\cdot3/175$、$5.16\cdot9\cdot2.243\cdot.75\cdot.079$ 上整。两级数首窗的幂次因子分别小于 $2\cdot10^{-16},276\cdot10^{-14}$，公比分别小于 $.88,.902$。于是两总和分别小于 $484\cdot10^{-18},173823674\cdot10^{-18}$，得 (4450)。

## 2. 在全质量版本中的用法

现仅对 [FULLMASS §6](FULLMASS.md) 的 16 片 cut、$m=0$ 方案作以下改动，沿用其原假设、全部零点使用和 [COMMONPAIR](COMMONPAIR.md)、[COMMONPRIME](COMMONPRIME.md) 的分项使用。由 [FULLMASS §2.3](FULLMASS.md) 对 NEWBANDS 原表的逐项恢复，(3840) 第一项 $.000369633$ 可保留到 (1155) 作最后上整**之前**。据 [NEWBANDS §§1、4–5](NEWBANDS.md) 和 [整数收据](code/receipts/newbands.txt)，原价的三个上界相加为
$$
    .000216343+.000121213991+.000032075136=.000369632127 .           \tag{4455}
$$
不必回收其余项的上整误差。在原 $D_c^{\rm full}$ 内换入 (4455)，再加 (4450) 作为实际内积付款，得到
$$
     D_c^{\rm new}\le D_c^{\rm full}-698\cdot10^{-12} .              \tag{4456}
$$
对平方项、其它一次项，以及桥段删项的原价格均不作缩放。这里的净额只用一次。设
$$
    \varepsilon_{p,c}=\mathbf1_{(3^{c_1}5^{c_2})^M=-1\bmod p}.         \tag{4457}
$$
零目标有解当且仅当 $\varepsilon_{p,c}=1$。事实上 $-3^{c_1}5^{-c_2}$ 的平方在 $9,25$ 生成的群内，而平方群除以该群的阶 $C$ 为奇数。故该元素在所生成的群中，当且仅当它是平方，即 (4457) 的条件。

在 [REPORT (4100)](REPORT.md) 的 $\mathcal I$ 外，若 $b=\lfloor\lg D\rfloor\ge256$，也对所有零型用 (3748) 取代 $u_{p,0}$，所得第一项记为 $F_0^\flat$。其余 $F_0^\flat=F_0^\#$。可把 (4503) 和 $\mathcal I$ 外两种写法合并，均以
$$
   \varepsilon_{p,c}\mathbf1_{p\notin\mathcal E_{10}\cup E'_0}F_0^\flat
                                                                    \tag{4458}
$$
作最大值中的第一项，$E'_0$ 是 (4503) 的零型集合。最大值中的第二项保留 (4503) 的非零型项，$\mathcal I$ 外仍用原 $F_1$。$\mathcal I$ 外取新增删集为空，$J_{9,p}=0$。

**证明。** $10000P^2\le M$ 的实际非零目标在 $C^6\le X$ 时已付，见 [SCALEDCHAIN §4](SCALEDCHAIN.md) 与 FULLMASS §2.3。其它全由 (4450) 覆盖，不再有非零型借用第一项。在 $10000P^2>M$ 保留原分类。因而在 [COMMONHEIGHT §6](COMMONHEIGHT.md) 的 (3748) 中可用全部零型。该文只为投影的实际使用者分配份额，(3731)、(3733) 对真正使用该份额的所有素数同时成立，(3733) 的 $\lambda\ge T_4$ 不变。总和仍用同一份 $2^{-51}$，理由与 [COMMONPAIR §8](COMMONPAIR.md) 对 $\mathcal I$ 内的扩展相同。已由 (4450) 支付的任何目标不再需要另计 (3954)，可保持该式作为其余标签的上界。在 $c=00$ 第一项恒为零，这一列完全不需要远段的零目标估计。

## 3. 重放

程序以 41 个奇素数的整数积检验 (4451)，其余幂次比较均升到整数次幂。对 6155 颗 $p<2^{17}$ 的真实阶检验 (4451) 的 $K$ 界、(4457) 与阶 $D$ 子群判别相等。2956 颗符合小 $P$ 的整除关系，另对整个小素数范围 $7\le p\le912$ 的 320 个 parity 例实际枚举全周期交集，122 个非空。小窗不检验 GRH 或其大参数分裂估计。

~~~sh
set -euo pipefail
for s in newbands newcheck farparity; do
    python3 -I -B -S code/$s.py | cmp - "code/receipts/$s.txt"
done
~~~
