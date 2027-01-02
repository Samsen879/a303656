# 在分裂素数和里先排除更大的共同指标

## 1. 条件与用途（P-GRH-03、91 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

以下改进 [THIRDS (1436)](THIRDS.md) 中两列 $x_3,y_*$，先于任何未认证输入。在 $X=2^j,\ V=\log X,\ 224\le j<384$，按 [COUNTMEAN §§1、5](COUNTMEAN.md) 和 THIRDS §§1–3 取适用的带或其六个子带。$2^l<C\le2^h$ 为奇数，$U\le j/2-\lg(.693148j)-3h$，$d$ 为任意正奇数，$z\ge\lg d,\ z\le U+48$。$M=(p-1)/2$，$D=[\operatorname{ord}_p9,\operatorname{ord}_p25]$，$C_p=M/D$。固定原 schedule C、一个 parity、各颗固定的目标和同一份新旧历史。令
$$
 Z_d=\frac{VC^2\varphi(C)}{.3691}
          \sum_{X<p\le2X,\ p\equiv3\bmod4,\ C_p=C,\ d\mid D}
                           \frac{\rho_p}{p-1},\qquad
             A_d=\frac{\varphi(Cd)}{\varphi(C)}Z_d.                 \tag{1561}
$$
其中 $0\le\rho_p\le1$；允许只取任意一部分标签，可要求 $P^+(D)\le2^B$。给出以下四种列。$b=3,5,15$ 分别代表 10、01、11 的必要符号 $b^M=-1\bmod p$，00 的零型为空，按 (1315) 在需要时可借用 10 的符号。无符号列不要求任何 $b$。各行同时给出 $s_i,\eta_i,\alpha_i$。

|$i$|条件|$s_i$|$\eta_i$|$\alpha_i$|
|---:|---|---:|---:|---:|
|0|$3\mid C,\ 3\nmid d$，无符号|$.95$|$2/3$|$1/27$|
|1|$3\nmid Cd$，要求所选的 $b$ 的符号|$.475$|1|$1/18$|
|2|$3\mid d$，无符号|$.95$|$2/3$|$1/9$|
|3|$3\nmid Cd$，要求 $b=3$ 的符号|$.475$|1|$1/9$|

对列 1 取素数序列 $(3,7,11,13,17)$，其余取 $(3,5,7,11,13)$。令 $R_g$ 为前 $g$ 颗的乘积，$0\le g\le5$，空积为 1。$L_g=\lceil\lg R_g\rceil$，$\gamma_{i,0}=1$，
$$
             \gamma_{i,g}=(1-\alpha_i)
                  \prod_{\ell\mid R_g,\ \ell>3}(1-\ell^{-3})
                     \qquad(g\ge1).                                 \tag{1562}
$$
当 $z\le U$，有
$$
 \boxed{\quad
 A_d\le \min_{0\le g\le5}
  \big[s_i\gamma_{i,g}+\eta_i 2^{z-U+g}(3.15+.041 L_g)\big].
 \quad}                                                              \tag{1563}
$$
任意 $z\le U+48$ 也可用
$$
          A_d\le s_i+\eta_i(3.15+.027(z-U)_+)\,2^{z-U}.             \tag{1564}
$$
容斥排除的是 $C_p/C$ 的素因子，$d$ 可有重因子，也可不与 $C$ 或 $R_g$ 互素。与普通的 (1144) 主项相比，符号 10 在含 3 的筛上先省去 $1/9$，其它因子再按 (1562) 计算。新式的误差随 $g$ 增长，所以实际需同时保留 $g=0$。

**GRH 调用。** 对每个 $a\mid R_g$ 用
$$
       m_a=C[d,a],\quad u_a=v_a=Ca,\quad
       K_a=\mathbb Q(\zeta_{m_a},9^{1/(Ca)},25^{1/(Ca)}),\qquad
       D_a=(Ca)^2\varphi(m_a).
$$
无符号项只用 $(m_a,Ca,Ca)$ 的两族。带符号项若符号自动成立，仍用这两族；若该项为空，不用零点假设；其余用第一族 $([60,m_a],Ca,Ca)$，经 [PARITYEDGE (1220)](PARITYEDGE.md) 传给下述两个中间域。特别地 $Ca\mid m_a$。§4 的每次转移也逐个用这个列表，只将 $d$ 换为递推到的奇数。高次幂尾和素数虚质量按 COUNTMEAN §5，额外只用第一族 $(1,1,1)$，即 Riemann zeta 的 RH。对旧价格保留原来的调用范围。文献核查范围同 [SPLIT §1](SPLIT.md)，这里以该文的自证公式和基线 (Z1) 为依据，不引用外部未核实的估计。

## 2. 一份核上的容斥

### 2.1 先选域，再取差

无符号取 $\lambda_a=1,\ F_a=K_a$。有符号时，令 $\lambda_a$ 如下：
$$
 \begin{array}{c|ccc}
 b&0\text{ 的条件}&1\text{ 的条件}&\text{其余}\\\hline
 3&\text{无}&3\mid m_a&1/2\\
 5&5\mid m_a&\text{无}&1/2\\
 15&\text{无}&15\mid m_a&1/2.
 \end{array}                                                       \tag{1565}
$$
$\lambda_a=0$ 时本项恒为零。$\lambda_a=1$ 仍取 $F_a=K_a$。$\lambda_a=1/2$ 时取 $F_a=K_a(\sqrt{-b})$。均令 $F'_a=F_a(i)$。此时 $[F_a:\mathbb Q]=D_a/\lambda_a,\ [F'_a:F_a]=2$。确实 (1218) 的 4、3、5 分量在 $\mathbb Q(\zeta_{m_a})$ 上按 CRT 独立变号（已包含的分量不能再变号）。若 $3\mid m_a,\ 5\nmid m_a$，则 $b=15$ 的 $\sqrt{-b}$ 相当于添 $\sqrt5$，$b=5$ 相当于添 $i\sqrt5$。各自均与添 $i$ 独立。其余情形直接同 PARITYEDGE §2.2，添奇次根后平方次数不变。符号检验来自 $(b/p)=-1$ 等价于 $(-b/p)=1$。在添根情形 $F_a$ 全虚，(1220) 的两次应用仍然合法，包括 $3\mid m_a$。根判别式上界仍为 $2D_a\cdot15\sqrt{20}$。

令 $c_F$ 是 $-\zeta'_F/\zeta_F$ 的 Dirichlet 系数。对每个整数 $N$ 考虑
$$
   T_a(N)=\frac{c_{F_a}(N)}{[F_a:\mathbb Q]}
                  -\frac{c_{F'_a}(N)}{[F'_a:\mathbb Q]},\qquad
   T(N)=\sum_{a\mid R_g}\mu(a)T_a(N).
$$
零列取 $T_a=0$。所有 $T_a$ 均非负且仅支撑在素数幂，$T_a(\ell^\nu)\le\log\ell$，这由 SPLIT §2.2、PARITYEDGE §3 的 Euler 因子和素理想剩余次数之和至多域次数得到。$T$ 的非负性只需在好素数幂上证明。

### 2.2 不直接相减两个上界

设 $N=t^v$ 满足 $t$ 为素数，$t\nmid30CdR_g$。用基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 [P-NTAIL-98 (Z1)](../n-tail-20261213/ZEROSETS.md) 的有限域判别，$T_a(N)/\log t$ 是以下条件的指示：
$$
 \begin{gathered}
 N\equiv3\bmod4,\quad m_a\mid N-1,\quad
              (Ca)\operatorname{ord}_t 9,\ (Ca)\operatorname{ord}_t25\mid N-1,\\
        \text{有符号时还需 }-b\text{ 为 }\mathbb F_N\text{ 内的平方}.
 \end{gathered}                                                     \tag{1566}
$$
确实，(Z1) 给全部剩余次数相同，归一化对数导数系数等于其剩余次数整除 $v$ 时的 $\log t$，其余为 0。添的二次式在好素数上可分，根存在时两根全在该有限域中，故对 $F_a,F'_a$ 只是多检验相应的二次根。若 $N\equiv3\bmod4$，$i$ 不存在，(1565) 的空列和自动列也恰如 (1566)。

对任意 $a\mid R_g$，(1566) 是 $a=1$ 的条件和 $a$ 的每个素因子单独条件的交。因为所需除数各取 lcm 正好还原 $m_a,Ca$。所以 $T(N)\ge0$。在 (1561) 的实际目标素数 $N=p$ 上，$p>30CdR_g$（用 $h\ge\lg C,\ U\le j/2-7-3h,\ \lg R_g\le16$），且 $T(p)=\log p$。事实上 $a=1$ 成立，奇数 $Ca$ 在惰性素数上整除两半指标等价于 (1566) 对两阶的条件，$a>1$ 违背 $C_p=C$。

对 $t\mid30CdR_g$，只需 $T(t^v)\ge-2^g\log t$。沿用 LOGSPLIT §§1–2 的同一权 $W_*(x)=w(x)/x$，其支撑在 $[1/1.008,2.016]$，在 $[1,2]$ 上等于 $1/x$ 且全局至多 $1.008$。每个 $t$ 最多两种幂出现，所以
$$
 \sum_{\text{(1561) 的素数}}\rho_p\frac{X\log p}{p}
   \le \sum_N W_*(N/X)T(N)+2.016\cdot 2^g\log(30CdR_g).
                                                                    \tag{1567}
$$
特别处理了 2 和所有可能分歧的素数。容斥在同一平滑权内进行，负列不需要另作窗口下界，更没有假设负列通过原集合的 smooth 条件。

## 3. 常数、主项和误差

### 3.1 主项中剔除的比例

把 [SPLIT (7)](SPLIT.md) 按 LOGSPLIT §2 的第二种权分别代入 (1567)。记
$$
     \Delta_a=\frac{D_a}{D_1}
        =a^2\frac{\varphi(C[d,a])}{\varphi(Cd)}
        =\prod_{\ell\mid a}\begin{cases}
              \ell^2&\ell\mid d,\\
              \ell^3&\ell\nmid d,\ \ell\mid C,\\
              \ell^2(\ell-1)&\ell\nmid Cd .
                              \end{cases}
$$
则 (7) 的极点主项合计为
$$
       \frac{X\log(2\cdot1.008)}{2D_1}\ \mathcal M,
         \qquad
       \mathcal M=\sum_{a\mid R_g}\frac{\mu(a)\lambda_a}{\Delta_a},
        \qquad 0\le\mathcal M\le (s_i/.95)\gamma_{i,g}.              \tag{1568}
$$
逐列核验。当 $g=0$ 就是 (1565) 的初值或空列。列 0、2 都无符号，故恰为各个 $1-1/\Delta_\ell$ 的积，3 所给的因子正好是 $1-\alpha_i$。列 3 的 $\lambda_a$ 在 $3\mid a$ 时是 1，其余是 $1/2$。合并 3 的两项给 $(1-2/18)/2$，其它素数不影响符号。列 1 特意不选 5，故若 $b=5,\ 5\mid Cd$ 则全空，其余对 $3\nmid a$ 都有 $\lambda_a=1/2$，对 $3\mid a$ 都是相同的 $1/2$ 或 1。合并 3 后这一项至多 $(1-1/18)/2$。所有 $\ell>3$ 都用 $1-1/\Delta_\ell\le1-\ell^{-3}$。这里没有把两平方根相交造成的符号条件视为独立。

### 3.2 在同一组域上控制其余项

按 §1 逐项指定的 GRH 与 LOGSPLIT (1146)–(1149)，(7) 各 $J$ 项绝对值至多 $1/(2D_a)$，零点项的模至多
$$
       2.221\sqrt X\,\log(64\cdot15\sqrt{20}\,D_a).
$$
具体地，$\lambda_a=1$ 用 SPLIT §2.3 中 $K_a$ 的零点为 $K_a(i)$ 零点的子多重集；$\lambda_a=1/2$ 用 (1220) 对 $F_a\subset F'_a\subset K_a(\zeta_{60})$ 作同一比较。这里只按不同 $a$ 用三角不等式，不对不同域的零点假定独立或抵消。$J$ 项对 $K_a=\mathbb Q$ 依 LOGSPLIT §2 的积分界也适用。

由 $p/(p-1)\le \xi=1+2^{-220}$、$\log p\ge V$，从 (1567) 右边到 $A_d$ 至多乘 $\xi D_1/(.3691 X)$。$\xi\cdot.35056/.3691<.95$，故主项得到 (1563) 第一项。其余用
$$
 \frac{D_1}{\sqrt X}\le\eta_i\frac{2^{z-U}}{.693148j},\qquad
 D_a\le D_1 a^3,\qquad
 \log_2(64\cdot15\sqrt{20})<12.1 .
$$
第一式用 $\varphi(Cd)/(Cd)\le\eta_i$，这是 (1561) 的归一化额外省下的系数。$\lg(.693148j)>7$，每个 $a$ 的零点项在提出 $\eta_i2^{z-U}$ 后至多
$$
      6.02\left(\tfrac12+\frac{5.1+(z-U)_++3\lg a}{j}\right).
$$
此处 $6.02>2.221\xi/.3691$。由 $30CdR_g<X$，每个 $a$ 分担的坏素数项及其 $J$ 项在同一归一化下小于 $10^{-12}$，用 $\xi\cdot4j/(.3691\cdot2^{j/2})<10^{-12}$ 即足够。最后
$$
   6.02(.5+5.1/224)+10^{-12}<3.15,\quad
   6.02/224<.027,\quad 6.02\cdot1.5/224<.041.
$$
$\lg a$ 在全部 $2^g$ 个约数上的平均值由 $a,R_g/a$ 配对恰为 $(\lg R_g)/2$。这就得到 (1563) 和 (1564)。

## 4. 代入整个条带时不能混用的列

在 [COUNTMEAN §5](COUNTMEAN.md) 的 (1426)–(1430) 及 [THIRDS §3](THIRDS.md) 的子带上，以 (1561) 为归一化，用 (1563)、(1564) 替换直接上界。具体地对 $d\le2^{U-y}$，$-B\le y\le124$，$8y$ 为整数，以 $z=U-y$ 取界，(1564) 中的 $(-y)_+$ 可上整到整数。负 $y$ 处仅用 (1564)。每列 $F_i(y)$ 还可与前一格的上界取小。对非负 $y\ge B-12$ 保留 (1427) 的常数尾和 $e(y)$，求和中 $\ell\ne3$ 时使用同列，$\ell=3$ 时改用
$$
       \frac{\lg3}{\varphi(3^v)}
       \begin{cases}
             \frac23 F_2(y-k(3^v)) & i=0,2,\\
                     F_2(y-k(3^v)) & i=1,3 .
       \end{cases}                                                  \tag{1569}
$$
这是因为 $3\mid Cd$ 时 $\varphi(Cd)/\varphi(3^vCd)=3^{-v}$；当 $3\nmid Cd$，则比值为 $1/\varphi(3^v)$。乘上 3 后 $3\mid d'$，可以去掉符号。乘上其它素数后，原列所需的条件不变。对已上整的小幂及第 3 列都用相同的非负转移。遗漏高次幂仍用原 (1428) 无符号直接界，不在其误差里取 3 的折扣。因为 (1432) 对所有奇数 $d$ 和后继都可用，所以 (1427) 的证明保持，包括高次幂误差用的 $H+y$。每一步对的是同一份固定子集，容斥本身只在末端直接上界进入。

在 $z=k^+/32$ 的直接格上采用最小上界与 (1430)，连续六段的移位及 $H$ 向下移一格仍按 (1435)。具体取 $a,b,c,f$ 为 0、1、2、3 列的格值。用 $s=0,\ldots,5$ 的 $b_s,c_s$ 及 $v_s=\max(0,z-s/8),\ v_s'=\max(0,v_s-50/32)$，原 (1436) 中预先带倒数权的两列，计算每个 $d$ 对应乘子时可取

|列|$3\nmid d$|$3\mid d$|
|---|---|---|
|$3\mid C$|$\sum_s b_s a(v_s)$|$\frac23\sum_s b_s c(v_s)$|
|$3\nmid C$，任意所选符号|$\sum_s c_s b(v_s)$|$\sum_s c_s\min(c(v_s),2b(v_s'))$|
|$3\nmid C$，只限 10 或借用 10|$\sum_s c_s f(v_s)$|$\sum_s c_s\min(c(v_s),2f(v_s'))$|

第一行用 (1433)，后两行右格用 (1434)，这里的 $d$ 限于 (1422) 的平方自由数。右格把 $d$ 换成 $d/3$ 后才重新用符号限制，原子集仍须有该必要符号。第二行与第三行按 parity 选其一。仍按母带的两份 (1421) 收费，不用 (1423) 的两列比例去估算新的四列。对每个子问题，$x_3,y_*$ 分别与这里的同一列取小，(1436) 的 $L$ 保持原价。$00$ 的借用只改变 (1315) 所加的非负上界，不宣称 $00$ 出现了零型。

## 5. 算术检查和小表

~~~sh
python3 -I -B -S code/exactsieve.py | cmp - code/receipts/exactsieve.txt
python3 -I -B -S code/exacttap.py test | cmp - code/receipts/exacttap.txt
~~~

exactsieve 独立枚举模 60 的允许分量，再对 $C,d$ 的 2700 组滤法参数、28350 项次数直接核 (1565)、(1568) 及误差常数。对 $7\le t\le1024$ 惰性素数、$v=1,2,3,5,7$ 及各组小模数，在好素数幂上把 (1566) 的幂剩余检验和按 fibrekit 两阶作 gcd 的检验比较。26775 项通过，910 个保留，分裂贡献 3118 个，$v=1$ 的 5355 项中共同指标恰好等于 $C$ 且符合相应条件者 291 个。此处有意用很小的 $t$ 检验每个因子的含义，不检验零点假设本身。

exacttap 用 $S=2^{120}$，先分别上整主项及 $2^{z-U}$ 乘子的误差项。转移 (1569) 只在计入 3 的总分子上对 $2/3$ 上整一次。八个原 (1421) 样本重计 $x_3+y_*$，相对 (1436) 取小前的同一两列，通用下降范围为 57628 至 79530 百万分位，专用 10 下降 70787 至 96619 百万分位，均按各自的比率下整。全部仍按同一 $\rho_p$，不能用这些样本下降率去折算整表。

## 6. 两个区间的整表替换（P-GRH-03、91 续，CONDITIONAL）

沿用 [THIRDS §§9–9.3](THIRDS.md) 的全部范围、原 schedule C、同一份历史和每颗预先给定的目标。前缀用 [FRONT §6.10](FRONT.md) 至 $3\cdot2^{41}$，第 2 至 10 片已重算。用 §1 的 GRH 原文与该处逐项列出的域做 §§2–4 的替换，其余不变，保留 THIRDS §9、WEIGHTEDSIEVE §§1、6、7 和 SHORTEDGE §§1、3 的调用。具体地，真指标容斥只用两族 $(m_a,Ca,Ca)$ 或第一族 $([60,m_a],Ca,Ca)$，递推的高次幂与素数虚质量只加第一族 $(1,1,1)$。不把下表同另一套前缀或有限端删除混用。

对于两批 $j$（226 至 255、256 至 283）和每批的 80 对 $(L_0,B)$，用 §4 替换已核的同一整格的两列，不改变线性组合的可行性。在 $3\mid C$ 的列取新旧较小者，在 $3\nmid C$ 的列也取新旧较小者。仍以 (1436) 的比例补回无符号原价。对 $00,10$ 可用专用列，对 $01,11$ 用通用列。以 $b=48$，按 $k>8b_0$ 的同一格支付 (1446) 一次，按 THIRDS §6 勘误的平移匹配后再选界。对每个有限端 (1438)，若 (1406) 取 $G_0=1000$，四列可取

|$J$|$b_0$ 依列顺序|00|01|10|11|
|---|---|---:|---:|---:|---:|
|226|22,20,22,20|.02099734|.05278918|.01047153|.02145010|
|236|22,20,22,22|.05441397|.07756918|.04305264|.05299985|
|246|22,20,22,22|.07934269|.09511982|.06652141|.07501371|
|256|22,20,22,22|.09716279|.10784733|.08351475|.09118416|

若把 (1406) 换成 (1532)，各行整行加 $10^{-8}$ 单位的 $16793,-48743,-56451,-47458$，由 [PLAINPOWER §7](PLAINPOWER.md) 各项只改变无穷端的固定付款得到。再由 [WINDOWCLIP §4](WINDOWCLIP.md) 另扣 (1546)、(1547)，换成 (1539) 的两行可用
$$
 \begin{array}{c|rrrr}
    J&00&01&10&11\\\hline
    226&.02097427&.05276611&.01044846&.02142703\\
    236&.05374145&.07689666&.04238012&.05232733
 \end{array}                                                        \tag{1592}
$$
原来 (1558) 的选项仍适用。各行都须验证所选算术命题及 $3\cdot2^{41}<p\le2^J$ 上相应的 (1438)。没有在上述有限区间上假定阶随机。

### 6.1 上整和重放

共 4640 个不同三元组。相对 THIRDS §9.3，专用列 4408 格、通用列 4390 格有严格下降。另算每个区间的首末点，共计 960 行、287245231 个非零权位置（项数按每个支撑位置计，含权在折点降至零者）。exactcheck.direct 不对相邻的线性片段作并，逐位置单算全部斜坡，反向在内部枚举六段。它和 exacttap 用同一份上整递推表；检验的是聚合、换列和移位。$3\mid d$ 且 $3\mid C$ 的列另把分母 3 保留至末端，此时精确合计再上整得到的分子不大于主程序，主程序与它相差至多将该类每一格的上整误差估成 1 所给的界。其余两列逐项相等。所有行再用两笔费用的凸组合重建最终分子。按各支 $0,1,2,4$ 依次有 896、448、448、1792 个严格比较，余量按 $10^{-16}$ 下整至少为 7164、285221、711525、89891。第 4 支是三种情况统一取最大时的对照，不混入逐列最优值。

下面在本目录运行。每份原始整数证书见 THIRDS §§7–9。按组运行，循环中的每个 Python 进程为一个独立计算。前两组参数的上下端点都是半开区间。

~~~sh
set -euo pipefail
mkdir -p .work
for l in 226 256; do
  if ((l==226)); then h=256; else h=284; fi
  for i in {0..19}; do
    p="code/receipts/anchor_${i}_${l}_$h"
    python3 -I -B -S code/exacttap.py price "$p.txt" | cmp - "$p.exact"
  done
  for u in {0..4}; do
    x=()
    for ((i=4*u;i<4*u+4;i++)); do
      x+=("code/receipts/anchor_${i}_${l}_$h.exact")
    done
    z="exact${l}_${u}_"
    python3 -I -B -S code/exactcheck.py both ".work/$z" "${x[@]}"
    for r in 0 4; do cmp ".work/$z$r.txt" "code/receipts/$z$r.txt"; done
  done
done
audit () {
  id=$1; l=$2; h=$3; shift 3
  x=()
  for i in "$@"; do x+=("code/receipts/anchor_${i}_${l}_$h.exact"); done
  python3 -I -B -S code/exactcheck.py audit "${x[@]}" | cmp - "code/receipts/extcheck$id.txt"
}
audit 0 226 256 0 1
audit 1 226 256 2 3 5 6 7
audit 2 226 256 4 8 9 10 11 12
audit 3 226 256 {13..19}
for i in {4..7}; do
  ids=()
  for ((v=5*i-20;v<5*i-15;v++)); do ids+=("$v"); done
  audit "$i" 256 284 "${ids[@]}"
done
J=(256 246 236 226)
for c in 0 1 2 4; do
  t=exactcap$c
  if ((c==0)); then r=0; else r=4; fi
  L=()
  for l in 226 256; do for u in {0..4}; do L+=("exact${l}_${u}_$r"); done; done
  add=()
  if ((c<4)); then add=(--parity "$c"); fi
  python3 -I -B -S code/matchcap.py 3072 11 "${J[@]}" -- "${L[@]}" "${add[@]}" |
    cmp - "code/receipts/$t.txt"
  python3 -I -B -S code/matchaudit.py "$t" "${J[@]}" -- "${L[@]}" |
    cmp - "code/receipts/${t}_check.txt"
done
python3 -I -B -S code/exactsum.py | cmp - code/receipts/exactsum.txt
~~~
