# 共同指标和共同阶可以共享哪些素因子

## 1. 结论（P-GRH-120 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

保持 [BLEND §§1–2](BLEND.md) 的原 (12)、原 schedule C、同一份新旧全体历史、固定任一种 parity、每颗固定一个目标。$j$ 为整数，只计惰性素数。取
$$
 \begin{gathered}
 j\ge2^{262},\quad L=\lfloor\lg j\rfloor,\quad X=2^j<p\le 2X,\quad
 M=(p-1)/2,\quad h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,\\
 D=[h,g]>300001,\qquad C=M/D,\qquad q=P^+(D),\qquad Q=q^a\Vert D,\quad r=D/Q,\\
 b=L-9-\lceil\lg(L+1)\rceil,\quad
 \delta=\frac{1/3+1/512}{b}+\frac1{L^2},\quad
 \lambda=\log_X,\quad c=\lambda C,\quad f=\lambda Q,\\
 P=(c+\delta)/3,\qquad R=1/2-c-\delta,\qquad
 B=\prod_{\ell\mid D,\ \ell\ {\rm prime}}\ell^{v_\ell(C)} .
 \end{gathered}                                                       \tag{1964}
$$
本篇 $P,R,B$ 只取上述含义。$\lg$ 为二进对数。$B$ 保留 $C$ 中的**全部**重数，即使 $D$ 只含一次该素数。

按 §2 可在 (336) 删去一些零型和非零型，所有窗、两型合计检验内积 $<2^{-1000}$，用 [FRONT §3.2](FRONT.md) 的末笔，连同 [BALANCEDWINDOW](BALANCEDWINDOW.md) 仍有余。下列为删除后对零型的推论。只要求 $C$ 大小，**不**要求 [BALANCEDWINDOW (1951)](BALANCEDWINDOW.md) 的见证。新增 GRH 仅用两族 $(st\,\operatorname{rad}(s),st,st)$，含 $s=1$ 或 $t=1$，$st\mid C,\ \operatorname{rad}(s)\mid D$，详见 §3。

### 1.1 共享因子的两种可能

若 $c+\delta\le 1/3$，则任一剩余零型都满足
$$
 \boxed{\begin{gathered}
     \ell\mid B,\ \ell\text{ 素}\quad\Longrightarrow\quad \lambda\ell<P,\\
     s\mid B\quad\Longrightarrow\quad
             \lambda s<P\quad\text{或}\quad \lambda\operatorname{rad}(s)>R.
 \end{gathered}}                                                       \tag{1965}
$$
而且只有以下两种情形。

* $\lambda B<P$。
* 有两个素数 $\ell_1>\ell_2$，$x_i=\lambda\ell_i$，满足
$$
  \boxed{\begin{gathered}
    B=\ell_1\ell_2 B_0,\quad R-P<x_2<x_1<P,\quad x_1+x_2>R,\\
    \lambda B_0<P-x_1,\qquad (\ell_1\ell_2,B_0)=1,\qquad
       \lambda B<2P,\\
    a=1,\quad R/2<x_1\le f< 2c+\delta-1/2 .
  \end{gathered}}                                                       \tag{1966}
$$
  特别是 $C$ 中两素数各只出现一次。第二种要求 $c+\delta>3/10$。

这把 [ZEROCELLS (1003)](ZEROCELLS.md) 中只排除一个大素因子的限制扩展到乘积。以 $L$ 的下限代入，第二、三列分别是适用 (1965) 和只留第一种情形的 $c$ 上界，都是安全的向下舍入。

|$L\ge$|适用 (1965)|只留 $\lambda B<P$|
|---:|---:|---:|
|262|.33194|.29861|
|512|.33264|.29931|
|1024|.33299|.29966|
|4096|.33325|.29991|

### 1.2 不共享因子时的限制

每个零型可以先任取一个 $\ell\mid C$、$\ell\ge X^{1/6}$ 的素数（若存在），无需满足 $c+\delta\le1/3$。结束时若该颗仍在表中，有**同一个** $d\mid r$，使终表中与它同一 $D$、模 $d$ 同一原始方向、且选出了同一二进区间的素数这一组里，所选素数的不同值数目满足
$$
                \boxed{\quad \#\{\ell'\}> X^{\,f+1/2-2c-\delta}.\quad}           \tag{1967}
$$
可选在同一 $D$ 内先合并模整个 $D$ 的相同方向，则人数还对应不同的完整方向。见 §2.2 的约定。数值上 (1967) 的下界可以小于 1。与无条件的每阶计数上界相比，这里限于零型未付部分，且使用了上述 GRH。

对每个 $(D,d,\theta(d))$ 还可预先列一张含 $n\ge1$ 个正整数的表，各表由初始数据任取，组内共用。对 (1967) 同一 $d$，上述这颗的 $\ell$ 若在相应表中，必有
$$
                         n>X^{\,f+1/2-2c-\delta}.                               \tag{1968}
$$
例如可把所有接近所给 $D$ 的某些因子的素数都列入。可用任意一套表，不可对同一个位置事后反复单选。§2 的精确规则还允许逐项权重与有理数比较。

## 2. 给定阶和低位方向后的分配

### 2.1 两层权

对每颗取
$$
 \begin{split}
 V_p&=\max_{\substack{st\mid C\\ \operatorname{rad}(s)\mid D}}
       \min\{s^3t^2,\ \sqrt X/(\operatorname{rad}(s)t),\ X^{1/3}\},\\
 Z&=2^{4\lceil\sqrt{j(L+1)}\rceil},\qquad K=2^{\lceil4.3\sqrt{j/L}\rceil},\\
 F_p&=V_p^{\,1-1/b} j^{-2^b/b}/Z,\qquad
 \Lambda_D=QD/(K X j^{24}).
 \end{split}                                                                \tag{1969}
$$
有 $s=t=1$ 可用。对 $s$ 只需知道出现过哪些素因子，$t$ 可与 $s$ 有公因子。

每窗两型各取尚未支付的任一子集。仍用 [PRUNE (976)](PRUNE.md) 的 $z_p=I(r)/D$ 和局部系数。零型限可解者，$\theta_p(d)$ 是 [BALANCEDWINDOW §1](BALANCEDWINDOW.md) 的原始直线，$g_p(d)=1$。非零型不分方向，$g_p(d)$ 可取 [UNIFORM (173)](UNIFORM.md) 的 $\Gamma_p$，也可用 (976) 允许的任一 $b_{p,d}$。令 $b_p=1$ 或 $\Gamma_p$ 分别用于两型的第一次删除。

### 2.2 一次付款和同阶内的两步

令
$$
                     C b_p\le F_p/j^{20}                                    \tag{1970}
$$
的类型直接删除。若对零型使用完整方向合并，先在本窗同一 $D,\theta_p(D)$ 的每个类取一颗代表，对代表做本篇全部步骤。两颗可解时对应相同坏事件，由 [ORDERLOAD §1.1](ORDERLOAD.md) 即得。只有代表被删时才把该类全删；余下的陈述和计数都指代表。也可完全不合并，直接以原表为准。其余收费项可在本篇之前执行，或只处理本篇没有删除的原标签。

在剩下的每型表中，对于每个 $D,d\mid r,\theta$，固定任意
$\pi_{D,d,\theta}(u)\ge0$，$1\le u\le X$，和至多 1。允许依赖整张初始表。对每颗每个 $d\mid r$，若
$$
     j^{26} K C^2 g_p(d)^2
       \ \le\ Q F_p\,\max_{u\mid C}\{u\pi_{D,d,\theta_p(d)}(u)\},               \tag{1971}
$$
称此 $d$ 的第一条通过。也可以预先指定任意通过者，只需在每个相同 $D,d,\theta$ 内满足
$$
            \sum_{\text{指定者}}\frac{g_p(d)^2}{F_p}\le\Lambda_D .              \tag{1972}
$$
(1971) 是 (1972) 的充分规则，见 §3。

每颗每个 $d$ 还可加至多 $j^4$ 种标记，在逐颗删除前固定。取当前表中同一 $D,d,\theta_p(d)$ 且标记相同的所有成员 $t$，包含自己。若
$$
            \sum_{t\text{ 在该组}}\frac{g_t(d)^2}{F_t}\le\Lambda_D ,            \tag{1973}
$$
称此 $d$ 的第二条通过。**若每个 $d\mid r$ 至少有一条通过，可删除该颗**，重算 (1973)，直到不能继续。两个规则可以对不同的 $d$ 交替生效。这里不要求不同阶之间的有序对消失。

### 2.3 §1 的具体选择

在零型取一半质量均分给由 $D$ 的至多三个不同素因子组成的所有无平方因子乘积（含 1），每个至少 $1/(2j^3)$，因为 $\omega(D)\le j-1$。另一半在 §1.2 的表上均分。重复出现时相加。标记取所选 $\ell$ 的二进区间或空标记。只做 §1.1 时可以不选 $\ell$。非零型的 (1970)–(1973) 单独使用，不要求作相同选择。

## 3. 新付款的证明

### 3.1 先对分裂条件求和

记 $h_s=\operatorname{rad}(s)$。固定 $s,t$，候选满足 $m=st h_s\mid M$，$st$ 同时整除 $M/h,M/g$。若 $m\le X$，只对两族 $(st h_s,st,st)$ 用 [SPLIT (3)](SPLIT.md)，由 [BALANCEDWINDOW (1958)](BALANCEDWINDOW.md)，第一域次数 $\varphi(m)(st)^2$，人数至多
$$
                 jX/(s^3t^3 h_s)+15\sqrt X .
$$
若 $m>X$ 无候选。乘 (1969) 极大值内的该项，分别用第一、二支，结果至多 $(j+15)X/(h_s t)$。这里不要求 $s\mid D$，故必须对具有同一根基的所有指数求和。

取 $\alpha=\sqrt{(L+1)/j}$，有
$$
 \sum_{s\le X}\frac1{h_s}
 \le X^\alpha\!\!\prod_{\ell\le X,\ \ell\text{ 素}}
             \left(1+\frac1{\ell(\ell^\alpha-1)}\right)
 \le 2^{3\sqrt{j(L+1)}}\le Z.                                                 \tag{1974}
$$
第二步用 $\ell^\alpha-1\ge\alpha\log\ell$ 及
$\sum_{2\le i\le X}1/(i\log i)\le1/(2\log2)+\log\log X-\log\log 2\le L+1$。
故 $\sum_p V_p\le2X j^2 Z$。由 [ZEROCELLS (999)](ZEROCELLS.md) 证明中的整数约数矩
$\sum_p\tau(M)^b\le X j^{2^b}$，Hölder 给
$$
                   \sum_p I(r) F_p\le2 X j^2 .                               \tag{1975}
$$
这个和按全体真实素数计，不是按某种方向均匀性假定取平均。(1970) 的检验内积由 [BLEND §2](BLEND.md) 每颗至多 $5\kappa_q b_p I(r)/D\le14 C b_p I(r)/X$ 得到，每窗每型合计至多 $28j^{-18}$。

### 3.2 同阶分配与跨阶相关

同一个 $D$ 中各 $C$ 互不相同。对 (1971) 的通过者，先按 $u$ 再按 $C$ 求和，用 $C\ge X/(2D)$，
$$
   \sum \frac{g_p(d)^2}{F_p}
    \le \frac{Q}{K j^{26}}\sum_u\pi_{D,d,\theta}(u)
                   \sum_{\substack{C\ge X/(2D)\\ C\le X,\ u\mid C}}
                      \frac{u}{C^2}
    \le \frac{Q}{K j^{26}}\frac{2D j}{X}\le\Lambda_D .
$$
用到 $\sum_{n\le X}1/n\le j$，故 (1972) 成立。

在逐颗删除的部分，固定 $D,d,\theta$。所有靠 (1973) 删除且同一标记的成员都在其中最早一次删除的表上，所以这些成员的 $g_p(d)^2/F_p$ 总和至多 $\Lambda_D$。连同 (1972)，放开标记，总和至多 $2j^4\Lambda_D$。Cauchy 后再对方向求和，
$$
   \sum_\theta\left(\sum_{p\text{ 已删}:D,d,\theta}g_p(d)\right)^2
       \le 2 j^4\Lambda_D\sum_{p\text{ 已删}:D}F_p=:A_D^2.                     \tag{1976}
$$
右边**不再含 $d$**。由 [PRUNE (976)、(978) 后](PRUNE.md)，用 (1976) 代该文的 $B_D^2$。具体地，对两个同 top 阶 $D,D'$，在每个 $d\mid d_0=(r,r')$ 上按方向 Cauchy 得 $A_D A_{D'}$，零型的权和为 $d_0/I(d_0)$，非零型上界为 $j^2 d_0/I(d_0)$。故全部实际删除项的单颗比例和的平方范数至多
$$
 \begin{split}
    j^2\mathcal E(A)
      &\le j^2 K\sum_D \frac{\kappa_q I(r)a(a+1)}{D Q} A_D^2\\
      &\le \frac{16}{3X j^{16}}\sum_p I(r) F_p
       \le (32/3)j^{-14}.
 \end{split}                                                                 \tag{1977}
$$
第一步是 [LOWKERNEL (967)](LOWKERNEL.md)，指数换算同 [PRUNE (979)](PRUNE.md)。用 $\kappa_q\le4/3,\ a(a+1)\le2j^2$。跨阶项都在 $\mathcal E$ 以内，原历史未变。以范数控制首次检验向量的内积，两个类型全部窗合计
$2\sum_{j\ge2^{262}}(28j^{-18}+4j^{-7})<2^{-1000}$。这证明 §2 的付款。

## 4. 由未付条件读出因子和人数

### 4.1 统一损失

令 $w=\lambda V_p$。$1\le V_p\le X^{1/3}$，且 $2^b\lg j/j\le1/512$，故
$$
       F_p\ \ge\ V_p X^{-(1/3+1/512)/b}/Z,\qquad
                  32j^{30} K Z < X^{1/L^2}.                                 \tag{1978}
$$
末式取二进对数，左边至多 $10\sqrt{j(L+1)}+30(L+1)+11$；除 $j$ 用 $j\ge2^L$，再乘 $L^2$，两项自 262 递减，首项和第二项分别小于 $1/4$。

对 §2.3 的终表，(1970) 失败。每颗有同一个 $d\mid r$ 使 (1971)、(1973) 都失败。由 (1978) 得
$$
 \boxed{\quad
 w<c+\delta,\qquad f+\lambda u+w<2c+\delta
      \quad (u\mid C,\ u\mid D,\ u\text{ 为至多三个不同素数的乘积}).\quad}      \tag{1979}
$$
对于 §1.2 的任意表，若 $\ell$ 在其中，则在第二条右侧加 $\lambda n$ 即可取 $u=\ell$，不再要求 $\ell\mid D$。

### 4.2 一个、两个及三个大因子

在 $c+\delta\le1/3$ 时，(1979) 第一条保证 $w<1/3$。取 $s\mid B,\ t=1$，得到 (1965) 第二行。若其中 $s$ 是素数且 $x=\lambda s>R$，有 $x>R\ge1/6$，故 $w\ge1/2-x$。在 (1979) 取 $u=s$ 得 $x\le f<2c+\delta-1/2<R$，最后一步用 $3c+2\delta<1$。矛盾。由此 (1965) 两行全得。

若 $\lambda B\ge P$，将带重数的素因子按从大到小依次相乘。最短达到 $P$ 的乘积的对数指数严格大于 $R$。它不可能只含一颗，也不可能含至少三颗，因为去掉最小的一颗仍超过 $2R/3\ge P$。所以是两颗，且由根基条件这两颗不同。写 $x_1>x_2$，则 $x_1+x_2>R$，$x_2>R-P\ge P/2$。两者都不能重复，否则其平方在 (1965) 违反第二行。对这两颗取 (1969) 的 $s=\ell_1\ell_2,\ t=1$，得 $w\ge1/2-x_1-x_2$，在 (1979) 取 $u=\ell_1\ell_2$ 即得 $f$ 的上界。若 $a\ge2$，则 $f\ge2x_1>R$，不可能。

若还有第三颗 $x_3>R-P$，它与第一颗构成的乘积指数 $>P$，所以 $x_1+x_3>R$。在 (1979) 用**三颗的乘积**作 $u$，对 $w$ 仍用**前两颗**的下界，得
$$
                         2c+\delta>f+x_3+1/2>R+1/2 ,
$$
矛盾。因而其余因子都至多为 $X^{R-P}$。从 $\ell_1$ 开始只乘其余因子（跳过 $\ell_2$），若到达 $P$，第一次到达时指数至多 $R$，又与 (1965) 矛盾。这就得到 (1966) 的 $B_0$ 限制。由 $2P>R$ 得 $c+\delta>3/10$。

### 4.3 任意大素因子

对任意所选 $\ell\ge X^{1/6}$，在 (1969) 用 $s=1,t=\ell$ 得 $V_p\ge\sqrt X/\ell$。若它在给定的表上，则由 (1979) 后的补充立即得 (1968)。对同一 $d$，(1973) 的组内每个 $t$ 有所选 $\ell_t<2\ell$，故
$$
  F_t\ge \frac{\sqrt X}{2\ell Z}X^{-(1/3+1/512)/b}.
$$
人数严格大于上式右侧乘以 $\Lambda_D$。每个不同的 $\ell_t$ 至多对应 $X/(D\ell_t)\le4C/\ell$ 个 $C_t$，故 (1967) 左侧严格大于
$$
                  \frac{Q\sqrt X}{16 K j^{24} Z C^2} X^{-(1/3+1/512)/b}.
$$
用 (1978) 得证。若 $f\le 2c-1/2+\delta$，此下界不强迫多于一种值。这个限制尚未排除同阶有大量不同大素因子的可能。

## 5. 验算及实测

### 5.1 局部验证

~~~sh
python3 -I -B -S code/sharedfactors.py | cmp - code/receipts/sharedfactors.txt
~~~

以整数及分数核 $L=262,\ldots,8192$ 的 7931 个端点、(1978) 的两项与表中四行取整。把对数指数放在 $1/96$ 格上，所有正整数分拆的总量不超过 32，相等的部分代表同一个素因子重复。放宽 $2c+\delta$ 为 $2(c+\delta)$，遍历 $Q$ 的四种幂次，4231 个留下的组合中 7 个走 (1966)，均通过 (1965)–(1966)。另用 2400 个有不同标记的分组验 (1976) 前的权和界。

以 fibrekit 取 $7\le p<250000$ 中 $C>1$ 的 756 颗惰性素数，211 颗有 $B>1$，其中三颗的 $B$ 不整除 $D$。验 1781 个 $(s,t)$ 的模幂，包括 3 个 $s,t$ 不互素的情形。小样本没有同窗同阶的两颗，另做 §5.2。

### 5.2 在已算前缀上看共享和同阶（P-GRH-84 续，FINITE COMPUTATION）

用 [RARE §§1、3](RARE.md) 在 $(10^7,2^{39}]$ 提取的所有 $C>32$ 的标签，按**同一个二进窗**和 $D$ 分组。输入 SHA-256 及生成命令见 RARE §3。

~~~sh
sha256sum -c code/receipts/rare0_256.sha256
python3 -I -B -S code/sharedsample.py .work/rare0_256.pack | cmp - code/receipts/sharedsample.txt
~~~

共 3242249 颗，$B>1$ 有 782772 颗，$B\nmid D$ 有 100249 颗，$B^3\ge C$ 有 445016 颗。至少有两个不同共享素因子的有 60468 颗。至少一个 $\ell\mid C,\ \ell\ge X^{1/6}$ 的有 225827 颗，其中存在这样的 $\ell$ 还整除 $D$ 的有 2478 颗。收据 pole 列仅计其中有大素因子且 $q\sqrt X>C^2$ 的颗数，按 $q$ 比较，不含 $K$ 等损失。这里 $X$ 是本窗的完整二次幂。

同窗同阶重复的组有 712 个，均恰两颗。两端都有 $B>1$ 的有 75 对。两端都能选到 $\ell\ge X^{1/6}$ 的有 11 对，若各取最大的一个，11 对全部不同。例为 $j=28,\ D=3801201,\ C=43,61$。对全部重复组，以 fibrekit 逐颗重验素数、阶和 top，给所有出现的约数一组非均匀分配，复核 §3.2 的调和和不等式。这里未限 parity 和方向，未采取 (1970)–(1973) 的删除。故该表没有检验 §1 的远端量词，也没有假设每阶仅两颗。

## 6. 用 $M$ 中的重复部分减少损失（P-GRH-120 续）

本节可与 §2 先后各执行一次，或只用本节。GRH 仍只在 §3.1 的两个 $(st\operatorname{rad}(s),st,st)$ 域用 (3)。本次额外内积另小于 $2^{-1000}$，仍在 FRONT §3.2 末笔内。沿用 $C,D,B,L,c,f$，**不再要求 $c+\delta\le1/3$**。

### 6.1 结论

置
$$
 \begin{gathered}
    b'=L-8-2\lceil\lg(L+1)\rceil,\qquad \xi=1/(4(L+1)),\quad
    \epsilon=\xi+1/L^2,\\
    z_0=\frac{b' c+\epsilon}{b'-2/3},\qquad
    z_2=\frac{b' c-1/2+\epsilon}{b'-2}.
 \end{gathered}                                                             \tag{1980}
$$
以下三列是 $c$ 的充分上限，用下方的精确式逐一向下取整。$L$ 只需取首列的下限。

|$L\ge$|只余小的 $B$|额外只许一颗|额外至多两颗|
|---:|---:|---:|---:|
|262|.299572|.332388|.332623|
|512|.299792|.332873|.332987|
|1024|.299899|.333109|.333165|
|4096|.299975|.333278|.333292|
$$
  c_{\rm small}=\frac3{10}-\frac{1/10+\epsilon}{b'},\qquad
  c_{\rm one}=\frac{b'-4\epsilon}{3b'+2},\qquad
  c_{\rm two}=\frac13-\frac{1/6+\epsilon}{b'}.                                 \tag{1981}
$$

对剩余零型：

* 若 $c\le c_{\rm small}$，必有 $\lambda B<z_0/3$。
* 若 $c\le c_{\rm two}$ 且 $\lambda B\ge z_0/3$，(1965)–(1966) 仍成立，此时将各处的 $c+\delta$ 改为 $z_2$，故 $P=z_2/3,\ R=1/2-z_2,\ f<c+z_2-1/2$。
* 在第二种情形中，除 $\ell_1,\ell_2$ 之外，$C$ 中还有**一或两颗**素因子大于 $X^{R-x_1}$，均不除 $D$，按重数计。令它们的乘积为 $U$，有
$$
      C=\ell_1\ell_2 U a_0,\qquad
           \lambda a_0<(z_2-3x_1)/2 .                                      \tag{1982}
$$
  若 $c\le c_{\rm one}$，则 $U$ 一定是素数。此时 $\lambda U>R-x_2$ 也成立的充分条件是 $x_2\ge z_2-1/4$，见 §6.4。

### 6.2 权的选择

取 $V'_p$ 为 (1969) 的 $V_p$ **去掉** $X^{1/3}$ 截断。对每个 $D$ 可另给一组非负权 $\gamma_D(C)$，在所有可能的 $C$ 上和至多 1。先固定，再取
$$
 \begin{split}
   T_p&=\max\{M/\operatorname{rad}(M),\ X\gamma_D(C)/D\},\quad \rho=\lambda T_p,\\
   F'_p&=\frac{T_p+(V'_p)^{1-1/b'} T_p^{1/b'} X^{-\xi/b'}}{4 Z}.
 \end{split}                                                                 \tag{1983}
$$
$\gamma$ 可以全取 0，这时只从 $M$ 的重复部分受益。若在初始同阶的 $n_D$ 人中均分一份，则 $T_p\ge C/n_D$，这也不要求猜测一个真表以外的分布。用 $F'_p$ 替换 §2、§3.2 的 $F_p$，其余规则及 §2.3 的选择不变。

要证仍有 (1975)，对任意 $t\ge1,\ \alpha>0$ 先计算
$$
 \begin{split}
  \sum_{M\le X}2^{t\omega(M)}\,M/\operatorname{rad}(M)
    &\le X^{1+\alpha}\prod_\ell\left(1+
                       \frac{2^t}{\ell(\ell^\alpha-1)}\right)\\
    &\le X^{1+\alpha}\exp(2.5\cdot 2^t/\alpha).                         \tag{1984}
 \end{split}
$$
第一行在每个素幂上直接求几何级数。为核第二行，
$\sum_\ell1/(\ell\log\ell)=\int_1^\infty\sum_\ell\ell^{-s}\,ds$。在 $[1,2]$ 上用 $\log\zeta(s)\le\log(1+1/(s-1))$ 积分给 $2\log2$，这是绝对收敛半平面的实数 Euler 积，没有用零点假设。在 $[2,\infty)$ 上放大至所有 $n\ge2$，得 $(1/4+\int_2^\infty x^{-2}\,dx)/\log2=3/(4\log2)$。两项合计 $<2.5$。另一部分直接按 $D$ 求和，
$$
            \sum_p I(r)^t\frac{X\gamma_D(C)}D\le X j^{2^t}
               \qquad(t=1,b').
$$
这里 $I(r)\le2^{\omega(D)}$，对整数 $2^t$ 用有序乘积分解及其调和和。

在 (1984) 取 $t=b'$，$\alpha=1/(8(L+1))$。因 $2^{b'}/j\le1/(256(L+1)^2)$ 且 $1/8+20/(256\log2)<1/4$，有 $\sum_p I(r)^{b'} T_p\le 2X^{1+\xi}$。在 $t=1$ 时取 $\alpha=1/\sqrt j$，得 $\sum_p I(r) T_p\le2 X Z$。按 §3.1，去掉截断仍有 $\sum_p V'_p\le2Xj^2 Z$。代入 (1983)，以 $b'$ 和 $b'/(b'-1)$ 作 Hölder，得 $\sum I(r)F'_p\le 2 X j^2$。这正是 (1975)，故付款相同。

### 6.3 共享部分的改进界

写 $w=\lambda V'_p$，并取逐颗的
$$
                 z=c+\frac{c-\rho+\epsilon}{b'-1}.
$$
(1978) 第二个比较右端即使换成 $X^{1/L^3}$ 也成立，证明中再乘 $L$ 即可。由 (1970) 失败得 $\rho<c+1/L^3$，故 $z>c$。再把 (1983) 第二项代入 (1970)、(1971) 的严格反面，在 §2.3 的乘积 $u$ 上有
$$
               w<z,\qquad f+\lambda u+w<c+z .                                \tag{1985}
$$
具体地，两式中 $w$ 起先都应换为 $(1-1/b')w+(\rho-\xi)/b'$，右端分别用 $c+1/L^3,2c+1/L^3$。而 $b'/L^3\le1/L^2$，故第一式成立。由 $w<z$ 有 $(w-\rho+\xi)/b'+1/L^3\le z-c$，得第二式。

因 $B\operatorname{rad}(B)\mid M$ 且 $B\mid M/\operatorname{rad}(M)$，有 $\rho\ge\lambda B=:x$。在 $V'_p$ 取 $s=B,t=1$。若 $3x<z$，移项给 $(3b'-2)x<b'c+\epsilon$，即 $x<z_0/3$。所以在 $x\ge z_0/3$ 时，一定是 $\rho\ge\lambda\operatorname{rad}(B)>1/2-z$。再移项就得到 $z<z_2$。特别地 $z_2>c$，且
$$
       z_2-z>0,\quad \lambda\operatorname{rad}(B)>1/2-z_2,\qquad
                       w<z_2,\quad f+\lambda u+w<c+z_2 .
$$
若 $c\le c_{\rm two}$，则 $z_2\le1/3$。§4.2 的推导全部适用，且 $\lambda\operatorname{rad}(B)>R\ge P$ 已排除小的一支。必有 (1966) 和 $z_2>3/10$。这在 $c\le c_{\rm small}$ 时不可能。三条界中的 $b'$ 在 $L$ 跨二次幂时有一个小回落，表中列出的每个下限都是二次幂或 262，所有后续值都不小于相应首值，$\epsilon$ 则递减。

### 6.4 其余因子不能都小

记 $Z_*=z_2,\ H_i=(Z_*-3x_i)/2,\ J_i=R-x_i$，$i=1,2$。对 $t\mid C/(\ell_1\ell_2)$，在 $V'_p$ 中取 $s=\ell_i$，所以
$$
                  \lambda t<H_i\qquad\text{或}\qquad \lambda t>J_i .           \tag{1986}
$$
因 $x_1>R/2\ge Z_*-1/4$，有 $2H_1\le J_1$。所以小于 $X^{H_1}$ 的这些素因子的乘积 $a_0$ 也小于 $X^{H_1}$，否则第一次达到时违反 (1986)。其余的素数全大于 $X^{J_1}$。由 (1966) 有 $\lambda B_0<P-x_1<J_1$，它们都不除 $D$。

若没有其余素数，就要 $c-2P<H_1$。但
$0<Z_*-c=(2c-1/2+\epsilon)/(b'-2)<.001$，故 $c-2P>P-.001>.099$，而 $H_1<(Z_*-3R/2)/2\le1/24$。另一方面，$c-x_1-x_2<c-R\le3(R-P)<3J_1$，故只有一颗或两颗。由此得 (1982)。若 $x_2\ge Z_*-1/4$，则 $2H_2\le J_2$。在只有一颗的情况下，若它不超过 $X^{J_2}$，前述第一次到达的论证把整个 $\lambda(C/(\ell_1\ell_2))$ 限在 $H_2$ 以下。但 $H_2<3P/4$ 仍小于 $c-2P$。

若有两颗，记其指数为 $y_1\ge y_2>J_1$。对 $i=1,2$，有
$$
       y_i+\lambda a_0<c-x_1-x_2-J_1=c-R-x_2\le J_2 ,
$$
因为 $c\le2R$。代入 (1986) 第二个约数禁区可知两者都小于 $H_2$。相加得
$$
 c-x_1-x_2+\lambda a_0< Z_*-3x_2,\qquad
 1-3Z_*=2R-3P<2x_2-x_1< Z_*-c .
$$
所以 $4Z_*-c>1$。解此不等式给 $c>c_{\rm one}$，完成 (1981) 的证明。

### 6.5 两颗额外因子时的短区间

若 (1982) 中 $U$ 有两颗素因子，仍写 $y_1\ge y_2$ 为其指数。则二者不同，在 $M$ 中各一次，并且
$$
 \begin{gathered}
    .1101<x_1<1/9,\quad 1/18<x_2<.056056,\qquad
        .08233<y_2<y_1<1/12,\\
    \lambda a_0<.0015,\qquad
       \rho-x_1-x_2< .042 .                                                     \tag{1987}
 \end{gathered}
$$
特别是 $\ell_1,\ell_2$ 在 $M$ 中都**恰好两次**，其余所有重复素因子去掉首幂后的乘积小于 $X^{.042}$。

为证这点，§6.4 的推导也可用 $Z_*=z$ 重做。确实 $x\ge z_0/3$ 已推出 $\lambda\operatorname{rad}(B)>1/2-z$，并且 $c<z<z_2\le1/3$，故 §4.2 对实际 $z$ 已给同一对最大的素数。其余两颗仍是同一对，因为用 $z$ 时 $J_1$ 更大，而 $H_1$ 更小，且 $H_1(z)<J_1(z_2)$。所以 $4z-c>1$。由 $z$ 的定义和 $c_{\rm two}$ 得
$$
   \rho < ((3b'+1)c-b'+1)/4+\epsilon
      < 5/24+\epsilon/4 .
$$
于是 $\rho-x_1-x_2<1/24+\epsilon/4<.042$。而
$M/\operatorname{rad}(M)$ 一定含 $\ell_1\ell_2$，故任一大于 $X^{.042}$ 的因子为素数时，除去这两颗之外不能再贡献一次。

以下仍用 $Z_*=z$，$P=z/3,\ R=1/2-z$。先有 $x_2>R-P\ge1/18$，再由 $2x_2-x_1<z-c<.001$ 得 $x_1>1/9-.001$ 及 $x_2<(1/9+.001)/2$。所以 $H_1<.0015$，$H_2<1/12$。两颗都满足 $y_i+\lambda a_0<H_2$，余下
$$
        y_2>c-x_1-x_2-H_2
             =c-z/2-x_1+x_2/2> c-1/4>.08233,
$$
末步用 $c>c_{\rm one}\ge .332388$。

### 6.6 检验边界

~~~sh
python3 -I -B -S code/sharedloss.py | cmp - code/receipts/sharedloss.txt
~~~

另核 7931 个端点、四个 $t$ 的 (1984) 有限 Euler 积（$\alpha=1$，$M\le9000$）及 1086640 个有理格点。两颗额外因子时有 2163 点通过 $3x_1<z,\ x_1+x_2>1/2-z,\ 2x_2-x_1<z-c$，都满足 $4z-c>1$ 及 §6.5 的相应端点限制。格点只验证代数比较。

仅 (1985) 尚不足以再缩减两种分解。下表用 $L=262$，将四个或三个指数当作互异素因子的形式标签，前两个共享，$f=x_1,\ \rho=x_1+x_2$。按 (1969) 去掉截断后遍历所有 $s,t$ 求 $w$，其余素因子不允许出现在 $s$ 内。下表各数乘 $10^6$，末列向下取整。

|$c$|$x_1$|$x_2$|其余指数|$w$|$z$|
|---:|---:|---:|---:|---:|---:|
|310000|102000|100000|108000|306000|310463|
|332550|111000|55800|82885、82865|333200|333259|

两行均通过 (1985) 的**所有** $u$，因为 $f+x_1+x_2+w<c+z$。没有给出真实的素数、同阶人数或方向。
