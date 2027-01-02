# 用较宽的零点区间预测整段的分裂计数

## 1. 从四次根以内的系数到远段（P-GRH-110 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

每次只从下列两种输入选一种。

* [PASTTRACE (3075)](PASTTRACE.md) 的单个域 $E$，奇数 $m\ge3,\ u,v\mid m$，零点假设只用第一族或第二族中所选 $E$ 的 Dedekind zeta 的 GRH。取该文的次数 $d$、判别式、$c(j)$、$\sigma$，写 $B=\ln(15d)$。
* [RAYGAUSS (3122)–(3125)](RAYGAUSS.md) 的单个角色，奇数 $1<t\mid m$，零点假设只用第二族 $(m,t,t)$。$d=\varphi(t)$，取该文的导子、实系数 $c_\chi(j)$ 及测度，简记为 $c(j),\sigma$，写 $B=2\ln(30mt)$。

给整数 $W\ge4096$ 与实数 $\lambda$，置
$$
 \begin{gathered}
 U=d\big(12+B+\ln(3+8W)\big),\qquad
    \lambda\ge8192U,\qquad X=e^\lambda,\quad V=W\lambda,\\
 k=\lfloor V/64\rfloor,\quad S=8k/W,\qquad
 N=\lfloor 8WU\rfloor,\quad M=8N,\quad
 h(y)=\left(\frac{\sin(4y/W)}{4y/W}\right)^{2k},\\
 f(x)=\frac1{2\pi}\int_{\mathbb R}h(y)e^{-ixy}\,dy,\qquad h(0)=1 .
 \end{gathered}                                                     \tag{3421}
$$
$f$ 是 $2k$ 个 $[-4/W,4/W]$ 上均匀密度的卷积，支撑在 $[-S,S]$，$\lambda/9\le S\le\lambda/8$。对 $\lambda-S\le\alpha\le\lambda,\ |\xi|\le 2W$ 令
$$
  T(\alpha,\xi)=\sum_{j\ge2}\frac{c(j)}{\sqrt j}
                      f(\ln j-\alpha)e^{i\xi(\ln j-\alpha)} .
$$
由 **$2\le j\le X^{1/4}$ 的系数**与上述非算术项，§2 的 $N$ 阶系统给出 $P(\alpha,\xi)$ 满足
$$
             \boxed{\quad |T(\alpha,\xi)-P(\alpha,\xi)|
                                           \le e^{-V/32} .\quad}    \tag{3422}
$$
对于比较表也成立，只要求低段系数相同，非算术项不变，且在 $[-\lambda-S,\lambda+S]$ 的支撑内有一个非负实测度实现同一个 (3075) 或 (3124)。比较测度无需离散。没有比较表时，(3422) 直接是一条真系数的显式估计。

较 [PASTMOMENT (3111)](PASTMOMENT.md) 改了两个环节。先把用于放根的零点区间从半长 1 换成半长 $W$，再用最小二乘多项式的**平方**做除法。特别固定 $m$ 及角色时，若 $\lambda\ge16384 d(12+B+\ln 11)$，可取
$$
                  W=\left\lfloor X^{1/(16384d)}\right\rfloor        \tag{3423}
$$
（此时 $W\ge4096$）。这样误差在任何固定负幂以下，(3422) 是实际用的显式值。所需实数运算精度和输入规模可能很大。没有把这个上界当成对 $P$ 本身的估计。

## 2. 推出 (3422)

### 2.1 数零点与计算已知矩

在 §1 所选域的 GRH 下，对 $|\beta|\le8W$，由 [NEARSPLIT §2.1](NEARSPLIT.md) 在 $3/2-i\beta$ 的实部估计，或由 (3125)，有
$$
          \int (1+(y+\beta)^2)^{-1} d\sigma(y)\le U .
$$
每个支撑点的质量至少 $1/2$。把 $|y+\xi|\le W$ 划成 $W$ 个长 2 的区间，每个至多有 $4U$ 个不同点，合计不超过 $N$。以后只对真表使用这个离散性估计。设
$$
       a=\alpha/M,\quad z=e^{iay},\quad
       d\mu(y)=h(y+\xi)d\sigma(y),\qquad m_j=\int z^j d\mu(y).
$$
对 $|j|\le N$，取 $g(x)=f(x-ja)e^{i\xi(x-ja)}$，则 $\widehat g(y)=z^jh(y+\xi)$。用 (3075) 或 (3124) 得 $m_j$，因 $|ja|+S\le\lambda/4$，只读 (3422) 所列低段。这些测试均有至少四阶连续导数。对 $j=M$，仅正对数项非零，故
$T(\alpha,\xi)=\mathcal A(g)-m_M$，其中 $\mathcal A$ 是所用公式的全部非算术项。

### 2.2 外推

按 PASTMOMENT §2.1 取首一 $N$ 次 $q$ 使 $\int|q(z)|^2d\mu$ 最小，沿用该节对奇异情形的规则。它只用上述已知矩，根全在闭单位盘。另作一个试验多项式，在 $|y+\xi|\le W$ 的支撑点对应的 $z$ 各放一根，不足补 0。其余处模至多 $2^N$，而 $|s|>W$ 时
$(1+s^2)h(s)\le2W^2 16^{-k}$。由此
$$
            \int |q(z)|^2d\mu\le 2W^2U\,4^N16^{-k}.                  \tag{3424}
$$
积分只用已知矩，因此比较表也有此界。

在多项式环中作
$$
         z^{M+N}=q(z)^2 H(z)+R(z),\qquad \deg R<2N,\qquad
         P(\alpha,\xi)=\mathcal A(g_{\alpha,\xi})-
                             \sum_{j<2N}R_j m_{j-N}.                \tag{3425}
$$
$g_{\alpha,\xi}(x)=f(x-\alpha)e^{i\xi(x-\alpha)}$。由于 $z^{-N}$ 模为 1，余项的所有指数均已知，误差至多 $\|H\|_1$ 乘 (3424) 的右端，无需对此项开根。把每个根写两次，按 (3115) 的等比级数展开逆多项式，$\|H\|_1\le\binom{9N}{2N}\le2^{9N}$。合计
$$
   2W^2U\, 2^{11N}16^{-k}
   \le 32W^2U\exp\left[-V\left(\frac{\ln16}{64}
                                  -\frac{88\ln2}{8192}\right)\right]
   \le e^{-V/32}.                                                    \tag{3426}
$$
最后用 $\ln(32W^2U)\le V/1024$ 和 $\ln 2>.69$。这里 $U\ge1,\ \lambda\ge8192U,\ W\ge4096$ 足够。故两类输入均有 (3422)。查了仓库的矩外推、Toeplitz、Prony 及显式公式资料，未核到可直接引用这一参数和误差的外部定理，外部版本一律 UNVERIFIED。

## 3. 从加权点值到不带对数的累计数（P-GRH-110 续，CONDITIONAL）

仍逐次只用 §1 所选的域。实系数列满足 $c(j)=0$ 除非 $j$ 是素数幂，且 $|c(j)|\le d\ln j$。这是 (3123) 或 Dedekind zeta 的 Euler 因子给出的系数上界。令
$$
 \begin{split}
    x_j&=\ln(j/X),\qquad A_c(y)=\sum_{0\le x_j\le y}c(j)/\ln j,\\
    F(y)&=\pm\prod_{i=1}^r\sin((y-b_i)/\lambda),\quad
       0\le r\le W/512,\quad 0\le b_i\le S,\\
    J_c(F)&=X^{-1/2}\int_0^S A_c(y)e^{-y/2}f(y) F(y)\,dy .
 \end{split}                                                        \tag{3427}
$$
空积允许两个符号。这里取 $c(p)/\ln p$ 而不是只去掉开方。对单个完全分裂域，在一次素数上这正是 $d$ 倍完全分裂的指标（本区间不分歧）。另有一个只用 §1 输入和 $X^{1/4}<j<X$ 的已知系数的实数 $P_c^*(F)$ 满足
$$
         \boxed{\qquad |J_c(F)-P_c^*(F)|\le e^{-V/128} .\qquad}     \tag{3428}
$$
同一预测数也适用于 (3422) 的比较表，这里还要求 $j<X$ 全部相同及 $|\tilde c(j)|\le d\ln j$。低段扩到 $j<X$ 只为去掉该段已知项，不为新的矩计算。

**证明。** 先用一个频率很低的多项式除去对数。设
$$
 b(z)=\frac1{1-i\log(1+z)},\qquad n=\lfloor V/128\rfloor,\qquad
 B_n(x)=\frac1\lambda\sum_{\ell=0}^n [z^\ell] b(z)
                                            (e^{ix/\lambda}-1)^\ell .
$$
这里 $\log(1+z)$ 是在 0 为零的支。$|z|\le1/2$ 时由幂级数 $|\log(1+z)|\le\ln 2$，所以 $|b(z)|\le4$。由 Cauchy 积分公式，系数至多 $4\cdot2^\ell$。当 $0\le x\le S$，$|e^{ix/\lambda}-1|\le1/8$，故有
$$
 \left|B_n(x)-\frac1{\lambda+x}\right|\le 8\lambda^{-1}4^{-n},
 \qquad
 \sum_j\left|[e^{ijx/\lambda}]B_n(x)\right|\le 8\lambda^{-1}4^n .    \tag{3429}
$$
第二式指展开在 $0\le j\le n$ 的系数。$F$ 的频率在 $[-r/\lambda,r/\lambda]$，系数绝对和至多 1。

对 (3427) 逐项积分，换 $y=x_j+z$，由于 $x_j\ge0$ 和 $f$ 的支撑，可将 $z$ 取 $[0,S]$。精确地，
$$
 J_c(F)=\int_0^S e^{-z/2}
  \sum_{x_j\ge0}
      \frac{c(j)}{\sqrt j}\frac{f(x_j+z)F(x_j+z)}{\lambda+x_j}\,dz .
$$
在右边做以下两步。

1. 用 $B_n(x_j)$ 换去分母的倒数。只在 $0\le x_j\le S$ 有贡献，$f\le W/8$，$\ln j\le 9\lambda/8$，且 $\sum_{j\le Xe^S}j^{-1/2}\le2e^{9\lambda/16}$，所以由 (3429) 误差至多 $6dW e^{9\lambda/16}4^{-n}$。
2. 展开 $B_n(x)F(x+z)=\sum_\xi a_\xi(z)e^{i\xi(x+z)}$。其系数绝对和不超过 (3429) 第二式，$|\xi|\le(n+r)/\lambda\le2W$。用
$$
   P(\lambda-z,\xi)-\sum_{2\le j<X}
             \frac{c(j)}{\sqrt j} f(x_j+z)e^{i\xi(x_j+z)}
$$
   代替每个频率的带 $f$ 的和。由 (3422) 和 $\int_0^S e^{-z/2}dz\le2$，误差至多 $16\lambda^{-1}4^n e^{-V/32}$。最后取实部即为 $P_c^*(F)$。

两项误差和小于 $e^{-V/128}$。例如把 $n$ 的下整损失 4 倍放入第一项，用 $\ln(48dW)\le V/2048$、$9\lambda/16\le9V/65536$、$1.38<\ln4<1.4$，每项均不超过一半。积分按有界可测函数的积分理解。正规方程按首个奇异主块分成有限种秩，矩连续，给出的函数分片为可测的矩有理式，(3422) 保证有界。也可在第 2 步对真有限和的积分先作 Riemann 和再逐点用 (3422)，误差一致。这里不把额外的高精度输入当成已核实的数字。

## 4. 交换时累计数必须多次越过零（P-GRH-110 续，CONDITIONAL）

### 4.1 符号计数

假定 (3421)，对 §1 的一列 $c$ 有另一列 $\tilde c$，在 $j<X$ 完全一样，差在 $[X,Xe^S]$ 只出现在素数处，并且
$$
                 a_p=(\tilde c(p)-c(p))/\ln p\in\mathbb Z.
$$
两列都通过 (3428) 对所有 (3427) 的预测，使用同一个 $P_c^*(F)$。不再要求比较表有谱。例子是 (3075) 的真域和保持所有 $p<X$ 处数据的一列，按 Frobenius 计算幂次，且通过上面的检验。因为 $X^2>Xe^S$，所述素数幂条件自动成立。

**结论。** 若 $[X,4X]$ 内至少有一次 $a_p\ne0$，则把
$$
         A(y)=\sum_{X\le p\le Xe^y}a_p,\qquad 0\le y<S               \tag{3430}
$$
从左到右的取值去掉零以后，正负号改变的次数严格大于 $W/512$。这是对于**累计**数的约束。例如按任意次数把一份同号指示从较大的位置搬到较小的位置，累计数永远非负，就算原子之间每次都能极近地配对也不可能通过。

**证明。** 否则取每次新符号首次出现的对数位置为 $b_i$，取 (3427) 的前号使 $A(y)F(y)$ 始终非负。因为 $S/\lambda<\pi$，除所列位置外每个因子没有其它零点。取第一处非零的 $p\le4X$。在
$$
                   x_p+\frac1{16X}\le y\le x_p+\frac1{8X}
$$
没有其它整数的对数位置，且离任何 $b_i$ 都有至少 $1/(16X)$ 的距离。这用到 $\ln(1+1/p)\ge1/(p+1)\ge1/(5X)$。故 $|A(y)|\ge1,\ |F(y)|\ge(32\lambda X)^{-r}$，因 $|\sin u|\ge |u|/2$ 对 $|u|\le1$ 成立。

有 $f(0)\ge1/(2S)$，因为均匀密度反复卷积仍为偶函数且在非负半轴不增（每次积分为滑动区间的面积）。把构成卷积的 $2k$ 个坐标同时做仿射变换 $v_i\mapsto(1-y/S)v_i+(y/S)4/W$，从和为 0 的截面送入和为 $y$ 的截面。用前 $2k-1$ 个坐标积分，即得
$$
       f(y)\ge (1-y/S)^{2k-1} f(0)\ge e^{-W}/(2S)
                                  \qquad (0\le y\le2).
$$
最后用 $\ln(1-y/S)\ge-2y/S$ 和 $8k=SW$。所用小段在 $[0,2]$ 内。因此两积分之差的绝对值至少为
$$
       \frac{e^{-W-1}}{32 S X^{3/2}}(32\lambda X)^{-r}
                        > 2e^{-V/128}.                              \tag{3431}
$$
确实 $\ln(32\lambda X)\le2\lambda$，$W+1+\ln(64S)+3\lambda/2<V/512$。与 (3428) 冲突。

### 4.2 用于 (3141)

在 [CLOSESWAP §§1–3](CLOSESWAP.md) 对 (3141) 所有对都取第一族 $(R,R,1)$ 的域 $E$，此处只用该域的 GRH。$R$ 是 (3064) 的给定奇素数，$d=R(R-1)$，取 $W=4096$，$X$ 为首层的 $X_A$。由 (3064) 得 $\lambda=\ln X\ge\ln D=A\ln3$，$\ln\lambda\ge(1024\ln(2BK_0))^2$（本句 $B$ 为 (3064) 的常数）。故 $\lambda>8192R^2(12+\ln(15R^2)+\ln(3+8W))$。例如取对数，后一个下限的对数小于 $32+4\ln R$，而 $B\ge R$。

对每一对的较小位置，由 (3068) 在模 $R$ 原来的 3 指数为单位，改为 0，完全分裂由否变是。较大位置由 (3145) 正好相反。它们全部 $\equiv1\bmod R$，故 $a_p=d,\ a_{p'}=-d$。各对即使交错，(3430) 仍非负，计到 $Xe^S$ 时若只收了较小位置也一样。首层非空，含有小于 $4X$ 的改动。因此这张通过 (3142) 以及 (3130)–(3135) 指定精度检验的表，**不能通过 (3428)**。只用 $F=1$ 即可。这没有给补偿位置任意调换次序时作同样的断言。若准许无向调换，则 (3430) 必须有至少 9 次变号；用 (3423) 时改成 $\lfloor W/512\rfloor+1$ 次。

(3411)–(3420) 的总能量扩大表和本篇的比较表是两类不同对象。本篇没有改动真实的系数，未声称改表保持函数方程。旧障碍针对有限精度的估计，并不排除本篇加强后的检验。

## 5. 核验与重放

~~~bash
python3 -I -B -S code/widemoment.py | cmp - code/receipts/widemoment.txt
~~~

* 在 $\lambda\ge8192d$ 的下限和 $W=4096$ 检验 (3426)、(3428)、(3431) 的常数，实数对数用有理区间。上面是对全范围的证明。
* 用圆上的至多六种有理余弦和两种均匀噪声及无噪声数据，核对 84 次 (3425) 的首一平方除法，正规矩阵 71 次满秩、13 次奇异，67 次有非零误差。逐次比较二进幂取余、直接代入及 $\|H\|_1\int|q|^2$。用截面多项式精算 288 个卷积下界。
* 由 fibrekit 取 $10001<p\le40004$ 中 $p\equiv3\bmod4,\ 5\mid p-1$ 的 377 颗，分裂位与两阶相符。76 颗第一轴分裂，16 颗双轴分裂。随步长和起点翻转若干项，对 253 条累计路径的 4928 个符号区间核验取根规则。另重放 CLOSESWAP 的 144 对位置和 17136 个相容性比较。没有把这些小位置当成满足 (3421) 的真谱样本。

**限度。** (3422) 可以取 $W$ 随 $X$ 的幂增大，(3428) 用的整个前段却到 $X$ 为止。移走 (3141) 那一种补偿，不等于控制了 (2873) 的真重数。需另估预测值，或利用共同阶条件限制可容许的变号，在真实配对上还没有获得 (3337) 所需的总额。
