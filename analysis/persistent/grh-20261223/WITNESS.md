# 用一条可直接核验的正权证明分裂位

## 1. 范围和结论（P-GRH-60 续，CONDITIONAL）

> 对每个正奇数 $M$，令 $t=1$ 或 $t$ 为整除 $M$ 的素数正次幂。对 $(u,v)=(t,1),(1,t)$，取 $\zeta_M=\exp(2\pi i/M)$ 和正实根。数域 $\mathbb Q(\zeta_M,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

这里只有 P212 的第一族，**没有加 $i$ 的域**。和 [ANGULAR §1](ANGULAR.md) 比，这里允许读取两种模 4 剩余类的素数，还要读它们的幂次条件和各域判别式。所得是有明确误差检验的单份证书。选权可以依赖算术数据，可以只用很短的移位，核验时不要求找到任何矩阵的最小特征值。第一个移位中心由 $Y^{768}$ 改成 $256Y^2$，负侧子带中心低至 $256Y^2/N$。在所有条带中，**不输入任何 $p\le Y$ 的素数或素数幂的分裂位**。这包括远处的大幂 $p^j$。§3 单独估计这些省略项。

设整数 $b\ge64$，$Y=2^b$，$10^7<N=2M+1\le Y$，$M$ 为奇数，$N$ 不是完全幂。全部这样的 $N$ 都列入，不筛素数。用 $A=9,25$ 和篇首的 $t$，置
$$
 E=E_{M,A,t}=\mathbb Q(\zeta_M,A^{1/t}),\qquad d=\varphi(M)t,\qquad
 Z=16Y,\quad H=2\log Z,\qquad
 h=\frac{N}{2^{13}bY},\quad s=3b.                                      \tag{2689}
$$
$t=1$ 不重复。$h$ 只在本篇表示支撑的半宽。欲确定的 $I_E$ 表示 $N$ 为素数且在 $E$ 中完全分裂。因 $M\mid N-1$，素数时等于 $t\mid M/\operatorname{ord}_N A$ 的指示，见 [SPLIT §§2、4](SPLIT.md)。这里 $t$ 为奇数。

**定理。** 对任一 §2 允许的有理权 $Q$，只须在欲检查的域上有
$$
 \boxed{\qquad V_E(Q)\le 1/32\qquad}                                   \tag{2690}
$$
就能无条件于选权方式地断定 $I_E=\mathbf1_{U_E(Q)>1/2}$。对所有 $E$ 总存在**同一份**通过 (2690) 的权，可从 §4 一张有限表中取出。表中只需指定一个整数。判别时用两个有理数 $V_E,U_E$，无须判定一个不明实数是否恰等于有理端点。这里及下文的断定都在开头逐字 GRH 下。

令 $\mathcal W_b(Q)$ 是把通过检验的位代入 [ANGULAR (2683)](ANGULAR.md) 得到的价格，用真 0 或 1 代入该文的 $\widehat I_t$，包括 $t=1$。即逐个素因子相邻层相减取精确指标，随后保留全部自项与有序异对，再乘 $250/11$。于是 T 等价于下面的单一算术命题
$$
 \boxed{\begin{gathered}
  \mathbf S_{\rm GRH}^{\rm wit}\colon\quad\text{无穷多个 }b\ge64
       \text{ 各有一份允许的 }Q,\\
   \max_E V_E(Q)\le1/32,\qquad \mathcal W_b(Q)\le1 .
 \end{gathered}}                                                     \tag{2691}
$$
可将无穷多个改为所有，也可只准用 §4 的有限表。**未证明**价格不等式。GRH 保证只要证书通过，所有允许的选择得到同一个真价。不能通过变换角度压低价钱。若证得 (2691)，后续链按 [报告 §§3–4](REPORT.md) 及 ANGULAR §1。

## 2. 检验的两个输入

### 2.1 为什么把相差半圈的角合并

用有理实偶 Laurent 多项式
$$
 Q(x)=\sum_{|j|\le L}q_j\mathrm e(jx),\quad
  \mathrm e(x)=\exp(2\pi i x),\qquad q_0=1,\quad Q(x)\ge0
                  \quad(x\in\mathbb R).
$$
$L$ 可任取正整数。还须把 Laurent 变量分别代为 $Z,-Z$ 时都为零，故 $Z^{-1},-Z^{-1}$ 也为零。非负性可由构造给出，§4 的表不需另验。取
$$
 Q_+(x)=\tfrac12\{Q(x)+Q(x+1/2)\}
         =\sum_{\substack{|j|\le L\\2\mid j}}q_j\mathrm e(jx).
$$
两个多项式都满足消极点条件，且 $|q_j|\le1$ 由 Fourier 积分得。关键是 $0\le Q\le 2Q_+$。这使校准和可以跳过**所有奇数移位**，包括最难估的 $j=1$。

将 $2s$ 份 $[-h/(2s),h/(2s)]$ 上的均匀概率密度作卷积，除以其在 0 的值 $c_h$ 得 $\sigma$。有 $0\le\sigma\le1$，$\sigma(0)=1$，支撑在 $[-h,h]$，$1/(2h)\le c_h\le s/h$。卷积保持偶且在正轴非增，因为对区间滑动积分可比较两端。用 $\widehat f(y)=\int f(x)e^{iyx}dx$，有
$$
 \widehat\sigma(y)=c_h^{-1}\operatorname{sinc}(yh/(2s))^{2s}\ge0,
 \quad G(x)=\tfrac12\{\sigma(x-\log N)+\sigma(x+\log N)\},\quad
 \widehat G(y)=\widehat\sigma(y)\cos(y\log N).
$$
$\operatorname{sinc}x=\sin(x)/x$，在零点延拓。若 $D(x)=\sum d_j\mathrm e(jx)$ 是 $Q$ 或 $Q_+$，记 $f[D](x)=\sum_j d_j f(x-jH)$。两次只取 $f[D]=G[Q],\sigma[Q_+]$，均为偶函数。

### 2.2 算术侧

用 $w_N=\sqrt N/\log N$，$\Delta_E=|\operatorname{disc}E|$，$\Psi=\Gamma'/\Gamma$。给定上述两个函数之一 $F$，定义
$$
 \begin{split}
 J_E(F)=w_N\bigg\{&
   \frac1{2\pi}\int_{\mathbb R}\widehat F(y)
         \left(\frac{\log\Delta_E}{d}
                  +\Re\Psi(1/2+iy)-\log(2\pi)\right)dy\\
 &-2\sum_{\substack{p>Y,\ a\ge1,\ M\mid p^a-1\\
                     A^{(p^a-1)/t}\equiv1\bmod p}}
                     \frac{\log p}{\sqrt{p^a}}F(\log(p^a))\bigg\}.
 \end{split}                                                        \tag{2692}
$$
和只用素数 $p$ 和 $p^a<2NZ^{2L}$，由支撑自动成立。$p>Y$ 不分歧，归一化的 $c_E(p^a)/d$ 正是式中两个条件的指示乘 $\log p$。事实上 Frobenius 的 $a$ 次幂平凡当且仅当 $\mathbb F_{p^a}$ 有全部 $M$ 次单位根及一个 $A$ 的 $t$ 次根。这里读任意高的幂只需素数模 $p$ 的分裂位。更精确地，若 $M\mid p^a-1$，令 $e=(p^a-1)/(p-1)$ 和 $w=t/(e,t)$，则 $w\mid p-1$ 且
$$
        A^{(p^a-1)/t}\equiv1\bmod p
           \quad\Longleftrightarrow\quad A^{(p-1)/w}\equiv1\bmod p .
$$
因为 $e/(e,t)$ 与 $w$ 互素，右边的幂至多有阶 $w$。这只要第一族在小模数 $w$ 的一次分裂位，$w=1$ 时条件自动满足。算术读数仍含 $p^a$ 所对应的副带。

取有理数
$$
        |U_E(Q)-J_E(G[Q])|\le1/4096,\qquad
        |V_E(Q)-J_E(\sigma[Q_+])|\le1/4096.                          \tag{2693}
$$
容许在此误差内任取。§5 说明为何包括积分在内可按此精度取得有理数。

## 3. 为什么一份证书足够

### 3.1 真零点上的正性

对 $E=E_{M,A,t}$ 仅用该域的 Dedekind zeta 的 GRH。在 [TRACEFIT (355)、§1.1](TRACEFIT.md) 取 $F$，记 $1/2+iy$ 的重数为 $m_E(y)$。$E$ 全虚，$F\in C_c^4$。极点因 $\sum d_j Z^{\pm j}=0$ 精确消失，Gamma 项与判别式项均已放在 (2692)。于是
$$
 J_E(f[D])=
 \frac{w_N}d\sum_y m_E(y)\widehat f(y)D(Hy/(2\pi))
       +2w_N\sum_{\substack{p\le Y\\a\ge1}}
           \frac{c_E(p^a)}{d\sqrt{p^a}} f[D](\log(p^a)).
                                                                        \tag{2694}
$$
第二和不能因位置在远处就删掉。记第一和在 $G[Q]$ 时为 $B_E$，在 $\sigma[Q_+]$ 时为 $C_E$。$y$ 为实且 $m_E(y)\ge0$，故
$$
                   |B_E|\le 2 C_E,\qquad C_E\ge0.                   \tag{2695}
$$

### 3.2 零移位

$\sigma$ 的中心没有算术项。$G$ 的中心给 $I_E+\xi_E$，其中 $0\le\xi_E<.32$。具体地，若 $p\nmid M$ 且 $c_E(p^a)>0$，由 $M$ 次单位根约化仍互异，须 $M\mid p^a-1$。在 $(3N/4,4N/3)$ 中只可能 $p^a=N$，排除完全幂即只余一次素数。若 $p\mid M$，则
$$
       \frac{c_E(p^a)}d\le\frac{\log p}{p-1},\qquad
       \sum_{p\mid M}\frac{\log p}{p-1}
                   \le\frac{\log M+\log3}{4}<.27\log N.             \tag{2696}
$$
这是 [SHIFTTOLERANCE (2630)](SHIFTTOLERANCE.md) 中第一个域的估计。$p=\prod_{j=1}^{p-1}(1-\zeta_p^j)$ 给每个分歧指数至少 $p-1$，其余只需 $M$ 奇、$\log N>15,\log3<1.2$。每个 $p$ 至多有一个幂落入这段，乘 $\sqrt{4/3}$ 即足。$p=2,3,5$ 都已涵盖。

### 3.3 非零移位的省略量

以下 $j\ge1$，负移位在 $\log(p^a)>0$ 无贡献。以 $W$ 为对应子带的中心，指 $|\log(p^a/W)|\le h$。每个 $p$ 至多有一个幂在该子带，因为 $2h<\log2$。用
$$
  e^{h/2}<1.01,\quad e^h-e^{-h}<3h,\quad
    c_E(p^a)/d\le\log p,\quad \sum_{p\le Y}\log p<2Y .
$$
最后一项在二进端点由 $\prod_{u<p\le2u}p\mid{2u\choose u}\le 2^{2u}$ 逐段相加。这里 $e^h$ 可用 $1/(1-h)$ 放大，$1-e^{-h}\le h$。

* 对 $\sigma[Q_+]$ 只有偶数 $j$，$W=Z^{2j}$，故非零移位的总误差绝对值
$$
  \le\frac{4.04\sqrt N\,Y}{\log N\,(Z^2-1)}<1/4096 .                \tag{2697}
$$
* 对 $G[Q]$，算术侧的 2 与 $G$ 中的 $1/2$ 抵消。$W=NZ^{2j}$ 的全部 $j\ge1$ 以及 $W=Z^{2j}/N$ 的 $j\ge2$ 分别付
$$
   \frac{2.02Y}{(\log N)(Z-1)}<.009,\qquad
   \frac{2.02NY}{(\log N)Z(Z-1)}<.001 .                             \tag{2698}
$$
* 最后看负侧 $j=1$，$W=Z^2/N$。若 $p\nmid M$，落在该带而可能有贡献的整数至多
$$
    1+\frac{3h Z^2}{NM}\le1+\frac{9Y}{32bN}
$$
个，因为都在 $1\bmod M$，且 $M\ge N/3$。即使在大幂次，也可按互异的整数 $p^a$ 计。对 $p\mid M$ 用 (2696)。因此这一带的误差至多
$$
 \frac{1.01N}{Z}
 \left(\frac{\log Y}{\log N}\left(1+\frac{9Y}{32bN}\right)+.27\right)
 \le\frac{1.01}{16}\left(1+\frac{9}{32\cdot15}+.27\right)
 <\frac1{12}.                                                       \tag{2699}
$$
用了 $x/\log x$ 在 $x\ge10^7$ 递增，且 $\log Y<b$。此处是带宽 $h$ 随 $N$ 减小的理由。若把 (2699) 改为不检查同余的逐颗上界，会在 $N$ 接近 $Y$ 时损失近一个 $Y$ 因子。

合起来，任一允许权、不限移位个数，都满足
$$
 |V_E-C_E|\le2/4096,\qquad
 |U_E-I_E-\xi_E-B_E|<1/10+1/4096 .                                  \tag{2700}
$$
特别是 (2690) 推出
$$
 |U_E-I_E|<.32+2(1/32+2/4096)+1/10+1/4096 <.484 .
$$
这证明了核验的可靠性。没有用角度在某个未知好集合内的假设。

## 4. 证书总能取得

选整数
$$
 r=2^{25} b^4Y^2,\quad n=32r,\quad m=16b,\quad
 L=m(n-1)+2\le Y^3,\quad T_N=64s/h .                               \tag{2701}
$$
因为 $2^{34}b^5\le2^b$ 在 $64$ 取等号，之后用相邻比。每域只对篇首第一族相应 $E$ 使用 GRH。沿 [SPLIT (8)](SPLIT.md) 和 [REMOTE (2341)](REMOTE.md)，$s_0=1/2+T_N<Y^2,\ d\le Y^2$，所以
$$
 \sum_y m_E(y)\min(1,T_N^2/y^2)
  \ \le T_N\sum_y m_E(y)\frac{2T_N}{T_N^2+y^2}
  <5d T_N\log Y .                                                    \tag{2702}
$$
$y=0$ 取 1。右侧最后一步按次数除后用 $\log(15d)+\log(s_0/(2\pi))+2/s_0+2/(s_0-1)<5\log Y$。这里容许 $T_N>Y$。

### 4.1 同时避开的相位数

每个 $M$ 先纳入 $t=1$ 的纵坐标。对 $t=\ell^a$ 只需另收
$$
               m_{E_{M,A,t}}(y)-m_{E_{M,A,t/\ell}}(y)\ne0
$$
的位置。按层相加可恢复所有原重数，因此低段的原零点都收到了。由 [MULTIPLICITY (869)](MULTIPLICITY.md) 应用于单轴循环群，该差是 $\varphi(t)$ 的整倍数。取绝对值用两域 (2702) 相加，每测试在 $|y|\le T_N$ 收到的不同纵坐标数小于
$$
           5\varphi(M)\frac{t+t/\ell}{\varphi(t)}T_N\log Y
                  \le10\varphi(M) T_N\log Y.
$$
$t=1$ 同界。不要求该差为正。每 $M$ 的测试数 $\le2b$，$T_N=3\cdot2^{19}b^2Y/N$，故所有测试合计小于 $60\cdot2^{19}b^4Y^2<r$。大幂次处若不除掉这一重数因子，会多出至多一个 $Y$。

### 4.2 角度表

取 [ANGULAR §2.2](ANGULAR.md) 的 $D$，用 (2701) 的 $n,m$，次数 $m(n-1)$。取
$$
 \begin{split}
   B_\theta(x)&=\tfrac12\{D(x+\theta)+D(x-\theta)\},\\
   R_\theta(x)&=\left(1-\frac{2\cos(4\pi x)}{Z^2+Z^{-2}}\right)B_\theta(x),\\
   Q_\theta(x)&=R_\theta(x)\Big/\int_0^1 R_\theta(t)\,dt,
    \qquad \cos(2\pi\theta)=a/n^2,\quad a\in[-n^2,n^2]\cap\mathbb Z .
 \end{split}                                                         \tag{2703}
$$
积分在 $.99$ 和 $1.01$ 间，非负性和代入 $\pm Z$ 消极点都成立。用 $\cos(2\pi j\theta)$ 的二阶递推，所有系数有理。只用 $a$ 指定权。

对 §4.1 收到的每个 $y$，以 $\pm Hy/(2\pi)$ 及各自加半圈处为中心，舍去半径 $2/n$ 的圆弧。总长至多 $16r/n=1/2$。取保留角，可用对称性取在 $[0,1/2]$，将其余弦四舍五入到 (2703) 的格点。在 $u,v\in[0,1/2]$ 上，
$$
       |\cos(2\pi u)-\cos(2\pi v)|
       =2|\sin(\pi(u+v))\sin(\pi(u-v))|\ge8|u-v|^2 .
$$
因此角本身移动至多 $1/(4n)$。所选 $\theta$ 距每个禁中心仍至少 $1/n$，所选权及其半圈平移在这些低段纵坐标对应的相位上都至多 $2L\,Y^{-32}$，在任意相位都至多 $2L$，见 [ANGULAR (2684)](ANGULAR.md) 的几何和估计。

对 $|y|>T_N$，$\widehat\sigma(y)\le Y^{-30}(T_N/|y|)^2$，因 $\operatorname{sinc}$ 每因子至多 $2s/(h|y|)$ 且 $c_h\ge1$。故对所有 $E$ 用 (2702) 得
$$
     C_E\le Y\cdot5T_N\log Y\cdot 2 L(Y^{-32}+Y^{-30})
                        <Y^{-22}.
$$
从而 (2700) 给出 (2690)。这证明同一权的存在性，检验不读零点。按 §3.3 每个通过的权都给出真价。真价随 $b$ 非减，有限截断取遍全部有限面板，若需严格号则对每个有限面板另添一颗更大的惰性素数，用 [TOEPLITZ §4](TOEPLITZ.md) 的正自项论证。这就证明了 (2691) 的双向蕴涵。

## 5. 有限算术与实际规模

### 5.1 不输入未核实的判别式值

取 [SPLIT §2.1](SPLIT.md) 的整数张量基所生成的阶 $\mathcal O_0$，次数 $d$，迹矩阵行列式绝对值 $D_0$。矩阵可用有理乘法表得到。对任一代数整数，其与基元素乘积的迹都是整数，乘迹矩阵的伴随矩阵即得 $\mathcal O_E\subset D_0^{-1}\mathcal O_0$。在 $D_0^{-1}\mathcal O_0/\mathcal O_0$ 枚举代表元，检查乘法的特征多项式是否为整系数。这正好判定整性，因为代数整数的全部共轭均整，反向用该首一多项式。通过的个数 $a$ 即指数，$\Delta_E=D_0/a^2$，由基变换得。不需要假定整数张量基本身是极大阶的整基。

### 5.2 Gamma 项

由 [TRACEFIT §1.1](TRACEFIT.md) 的 $\Psi$ 级数，(2692) 积分除以 $2\pi$ 后为
$$
 \begin{split}
 F(0)\{\log(\Delta_E)/d-\log(2\pi)-\gamma_{\rm E}\}
    +\sum_{k=0}^\infty
       \left\{\frac{F(0)}{k+1}
                  -\int_0^\infty e^{-(k+1/2)x} F(x)dx\right\}.         \tag{2704}
 \end{split}
$$
对单项在 $1/(k+1/2+iy)$ 先作 Laplace 积分后用 Fourier 反演，$F$ 偶。$\Psi$ 的部分和按该处与极限同一个 $1+\log(2+|y|)$ 的倍数控制，而 $\widehat F$ 四次衰减，故可取极限。可直接以 $\gamma_{\rm E}=\lim(H_n-\log n)$ 计算，差在 0 和 $1/n$ 间，由尾段逐项与两端积分比较。

有 $\|F\|_\infty\le2L+1$，Lipschitz 常数可取 $B=(2L+1)(s/h)^2$，这是对最后一次平均在两端取差、用前次密度上界 $s/h$ 和 $c_h\ge1$ 得到。故从 $k=K\ge1$ 起的绝对尾至多
$$
       \{(2L+1)/2+B\}/(K-1/2).
$$
事实上单项至多 $\{|F(0)|/2+B\}/(k+1/2)^2$。剩下的实积分用支撑 $0\le x\le(2L+2)(b+5)$ 和 Lipschitz 常数 $B+(k+1/2)(2L+1)$ 作网格包围即可。卷积密度按 [TOEPLITZ §2](TOEPLITZ.md) 的正部公式把 $1/4$ 换成 $h$，步长换成 $h/s$。平方根、对数用 [DUALORDER §3.1](DUALORDER.md)，$\pi$ 可用 $4\int_0^1(1+x^2)^{-1}dx$，非正实数的指数在零点展开到 $k$ 次误差不超过 $|x|^{k+1}/(k+1)!$。所有有限项均可任意收紧，(2693) 因此可行。若使用任意自选的 $Q$，足以交出有理平方和表示或单独证明其在实轴非负。有限表中没有这个开销。

即使首移位已缩短，(2701) 在 $b=64$ 仍有 $n=2^{182}$、$L=2^{192}-1022$，只存一字节一项就超出本机一半内存。§5.1 枚举也不提供可行的基算法。没有运行这个规模的真实证书，尚不属 B 档。

### 5.3 数值检查

从本目录执行

~~~sh
python3 -I -B -S code/witness.py | cmp - code/receipts/witness.txt
~~~

逐项核 $b=64,\ldots,1024$ 的整常数。用 189 份有理权（含端点）查 $\pm Z,\pm Z^{-1}$、偶部正性及归一化，945 次逐点评价。对 $3\le M\le173$ 奇、$353\le p<640$ 素、$1\le a\le8$ 的全部两轴测试，直接在 $\mathbb F_p[X]/(X^t-A)$ 迭代 $X\mapsto X^p$，与 (2692) 和小模数 $w$ 的一次式逐个比较。169200 项中 12891 项真，全部一致。另取 $(10^7,10^7+10004]$ 的 332 颗惰性素数，2088 个非平凡幂层恢复的两阶与 fibrekit 都相同。未在大域计算 (2704) 的数值积分。
