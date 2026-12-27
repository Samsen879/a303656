# 任意整块次序和 schedule 能容纳的最大逐阶包络

本篇只问一种统一估计能做到什么程度。给每个奇 $D>1$ 一个重数上限，彼此独立。对正面，沿 [GROWTH.md (G2)](GROWTH.md) 上界真实 $(9)$，允许 $h,g$ 不等，须把 $D/H$ 也收进重数。对反面，形式格只放 $h=g=D$，甚至 $D$ 无平方因子。反面**不把格中标号说成真实素数**。它比 GROWTH.md §4 多允许依面板任意重排、逐轮自由选取 $\delta$，还允许在两个轴间拆分。这里的临界量会计及**异格**配对、$\delta$ 作为低位价格和本轮价格的双重作用。

## 1. 从支撑之并读出价格（P-NTAIL-163 · PROVED）

取任一有限奇素数集 $P$。每个非空 $A\subseteq P$ 表示 $D=\prod_{\ell\in A}\ell$。给格权 $C_D\ge0$。在每个 $\ell$ 处两轴一次揭示，或将这两个数字分开揭示，次序任意固定。事件只在其所有数字均已揭示的轮处理。每轮一个 $0<\delta\le1/2$。按 [TARGET.md §2](TARGET.md) 计 (9)，即有序对只计同轮，新的轴上未使用的长度取 1，并对实际读取的全部低轮并集逐轮付 inflation。拆轴只定义这个**费用**，不需要假定它对自适应核是最优估计。

按每素数的最后一位排序，令 $\delta_\ell$ 表示该位所在轮的参数。对无平方因子 $U>1$，令 $z$ 为其素因子中排在最后的一个，$I(U)=\prod_{\ell\mid U}(1-\delta_\ell)^{-1}$。整块次序的总价等于
$$
 \boxed{\quad
 \sum_{U\mid\prod_{\ell\in P}\ell,\ U>1}
     \frac{I(U)}{4\delta_z zU}
     \sum_{\substack{[D,E]=U\\z\mid(D,E)}} C_D C_E .
 \quad}                                                         \tag{O1}
$$
拆轴的总价至少为这一数。实权时按二次型延拓，整数重数时包含同一标号的自身对，(O1) 没有去掉重复格内的项。

**证明。** 两个格同轮恰当且仅当 $z$ 同时整除 $D,E$。写 $g=(D,E)$。整块时两个低位公因子均为 $g/z$，若 $z$ 已有一轴揭示则其中一个变成 $g$。于是 (9) 的后两项均为 $g/(zDE)=1/(zU)$，首项不小于此，因为两个公因子的积至少为 $g/z$。自身对也有 $1/(Dz)$。所有 $\ell\mid U/z$ 的最后一位均在支撑并内，拆出的其它位只增加 inflation。乘 $\kappa_z$ 得式。此处若使用任意标号而强制同一 $D$ 有不同的最后轮，或允许单轮同时揭开两个新素因子，就超出了本定义。

### 1.1 两种精确优化

设所有非空格均取 $C_D=\prod_{\ell\mid D}c_\ell$，$c_\ell>0$。置
$$
       w_\ell=(c_\ell^2+2c_\ell)/\ell,\qquad
       b_\ell=c_\ell^2/\ell^2 .
$$
给定各素数的 $\delta_\ell$ 后，最优整块次序是按
$$
                    \ell\delta_\ell(1+2/c_\ell)                   \tag{O2}
$$
非降排列，平局任意。确实，(O1) 中对一个 $U$ 的贡献等于 $I(U)\prod_{\ell\mid U}w_\ell$ 除以 (O2) 在 $z$ 的四倍。其它每个素因子可以两端共有，或仅给一个端点，两种单端都须计。故这个次序对**每个** $U$ 同时最优。即使最初容许拆轴，也可合并到各自最后一轮而不增加价格。

反过来固定整块次序，参数均自由。在倒序递推中初值 $v=0$。走到 $\ell$ 时令 $a=b_\ell/4,\ h=a+w_\ell v$。将
$$
     \delta_\ell=\frac{\sqrt a}{\sqrt a+\sqrt h},\qquad
                 v\ \longleftarrow\ v+(\sqrt a+\sqrt h)^2.       \tag{O3}
$$
最后 $v$ 即这个次序的最小总价。事实上，以 $z$ 为最后一位合计 (O1) 得
$$
     \sum_z\frac{b_z}{4\delta_z(1-\delta_z)}
              \prod_{\ell\prec z}(1+w_\ell/(1-\delta_\ell)).
$$
添入更早一位时更新函数对旧的 $v$ 递增，所求为 $v+\min_{0<d\le1/2}(a/d+h/(1-d))$。由 $h\ge a$ 及配方得 (O3)。没有假定轮流应用 (O2)、(O3) 能给联合最优值。

### 1.2 换最后一位的统一损失

从现在起即使 $C_D$ 不乘性，也可以用**自然最大素因子** $q=P^+(U)$ 作为求和参数。只考虑 $q$ 同时在两端的分法。对每个这样的有序分法，保留 $U$，若 $z$ 缺席一端就把它添上。新分法在 (O1) 中计费，最多有三个原像，对应 $z$ 在两端的三种非空状态。两端的 $\log D,\log E$ 各至多增加 $\log q$。写
$$
      S_U=\sum_{\ell\mid U}\delta_\ell,\qquad
      J_U=\sum_{\ell\mid U}(\ell/q)\delta_\ell .
$$
则每个新分法在 (O1) 中的系数至少是
$$
                     \frac{e^{S_U}}{4qU J_U}.                     \tag{O4}
$$
这是因为 $-\log(1-d)\ge d$ 且 $qJ_U\ge z\delta_z$。即便更换顺序改变了配对关系，仍能把一个同 $U$ 的原价下界传过去。其应用见 §5。

**检验。** `python3 -I -B -S code/union_top.py` 在 20 组有理输入、各 120 种次序下验排序，直接计 13640 个有序项并在 10000 个局部网格点核 (O3)。`python3 -I -B -S code/endpoint.py` 用 $3,5,7,11,13$ 的非空子集及各排列，三种低位公因子情形共核 40695 个有序项，改最后一位 13565 次。

## 2. 临界函数的定义

以下均用自然对数。令 $x_0=2^{2048}$。对实数 $x\ge x_0$ 设
$$
 \begin{gathered}
 a=\log x,\quad w(y)=e^y+2e^{y/2},\qquad
 b=2\log(\sqrt{x+1}-1),\quad s=b/x,\qquad w(b)=x,\\
 \Lambda(x)=\int_1^x w(sv)\,\frac{dv}{v},\qquad
 T(x)=\frac{x-w(s)}s,\qquad M(x)=x-\Lambda(x),\qquad W(x)=x^{3/2}/a,\\
 f(T(x))=M(x)+s T(x),\qquad
 R_\gamma(x)=\frac{\sqrt a}{x^2(\log a)^\gamma}\qquad(0\le\gamma\le2).
 \end{gathered}                                                  \tag{O5}
$$
这里 $x$ 最终取 $\log q$，$T$ 是实函数，勿与尾部假设 T 混淆。$T$ 严格递增无界。对任意奇整数 $D>1$，$t=\log D$，定义
$$
 \boxed{\quad F_\gamma(D)=
 \begin{cases}
 1 & t<T(x_0),\\
 \sqrt{R_\gamma(y)}\,e^{f(t)/2},\quad y=T^{-1}(t)& t\ge T(x_0).
 \end{cases}\quad}                                               \tag{O6}
$$
变量均是显式实函数，不用素数分布的未知常数。$2 e^{y/2}$ 对应只在一端的两种选择。去掉这个看似次要的项对这里的端点会有影响。

**上侧 P-NTAIL-165 · PROVED。** 对 $1<\gamma\le2$，采用自然升序整块，取
$$
 \delta_q=\begin{cases}
  1/4 & q\le31,\\
  1/2 &31<q\le2\cdot10^9,\\
  (\log\log q)/\log q &q>2\cdot10^9 .
 \end{cases}                                                     \tag{O7}
$$
以下 $\mathcal E$ 是 [GROWTH.md (G2)](GROWTH.md)，用 (O7) 重算 $I,\kappa$。则 $\mathcal E(F_\gamma)<\infty$，对 $X\ge2x_0$，
$$
 \mathcal E(F_\gamma\mathbf1_{D>\exp(X^4)})
 \le e^{-X^3/8}+\frac{e^{100000}}{(\gamma-1)(\log\log X)^{\gamma-1}} .           \tag{O8}
$$
上侧含所有素数幂，无需限制每端相等阶。一个接回实际前段的版本见 §6。

**下侧 P-NTAIL-166 · NEGATIVE STRUCTURAL。** 对 $0\le\gamma\le1$，给定任一 $D_0$ 和任意 $B>0$，有同一个有限形式面板，只取奇无平方因子且 $D>D_0$，各格 $h=g=D$，重数 $\lfloor F_\gamma(D)\rfloor$，使 §1 中**每一个**次序和**每一组**容许参数的费用都超过 $B$。尤其只读逐格上限不能再把该包络推到等号。这里没有要求形式面板满足整除条件或 (Y1)。也未断言 (O7) 对给定的真实面板最优。

### 2.1 曲率及截断

对 $x\ge x_0$，$a>1400$，$a-1\le b\le a$，$s\le1/4$。下文的极小项统一可用
$$                    \sqrt x>10^{40}a^{12}                      \tag{O9} $$
控制。在 $a\ge1024$ 上取 $e^{a/2}\ge2^{a/2}$ 即可，由起点和导数比较。对 $\Lambda$ 在 $x/2$ 断开，分别用 $3\sqrt x\,a$ 和 $2w(sv)/x$ 积分，得
$$
 0<\Lambda\le 3\sqrt x\,a+2(e^b+4e^{b/2})/b\le6x/a<x/10.
$$
因 $\partial_s\int_1^x w(sv)\,dv/v=T(x)$，上端的偏导为 $w(b)/x=1$，故 $f'(T)=s$。直接求导
$$
 s'=(1+1/\sqrt{x+1}-b)/x^2,\qquad
 T'=1/s-(T+w'(s))s'/s .
$$
代入 $(a-1)/x\le s\le a/x$、$w(s)<4,w'(s)<3$ 得
$$
 \frac{x^2}{2a}<T(x)<\frac{2x^2}a,\quad
 \frac xa<T'(x)<\frac{4x}a,\quad
 \frac{a^2}{8x^3}\le -f''(T(x))\le\frac{a^2}{x^3}.
$$
最后一式用 $-f''=-s'/T'$。特别地 $x\ge2x_0$ 且 $t\in[T(x/2),T(2x)]$ 时，按中值形式的 Taylor 展开，
$$
 \frac{(t-T(x))^2}{256W(x)^2}
 \le M(x)+st-f(t)
 \le16\frac{(t-T(x))^2}{W(x)^2}.                                  \tag{O10}
$$
在这个区间，$R_\gamma(T^{-1}(t))/R_\gamma(x)\in[1/16,16]$。两个端点距 $T(x)$ 至少 $x^2/(8a)$，这个下界由积分 $T'$ 得到。故区间以外且 $t\ge T(x_0)$ 时，凹性使损失至少为 $x/16384$，用 $R_\gamma\le1$ 和 $1/R_\gamma(x)\le x^3$ 即可吸收。$t<T(x_0)$ 时用 $M>0.9x$。综合得到全域
$$
 F_\gamma(D)^2 e^{-st}
 \le 16 R_\gamma(x)e^{M(x)}
 \left(\exp(-(t-T(x))^2/(256W^2))+\exp(-x/32768)\right).          \tag{O11}
$$
下侧只要 $|t-T(x)|\le 3W$。此时 $t$ 在中央区间，$F_\gamma\ge1$，且
$$
 \lfloor F_\gamma(D)\rfloor\ e^{-st/2}
           \ge e^{-80}\sqrt{R_\gamma(x)}e^{M(x)/2}.              \tag{O12}
$$
这里的整数部不依赖于任何取整后仍须保留的阶区间。

## 3. 倾斜后的窄区间（P-NTAIL-164 · PROVED）

令 $q$ 为奇素数，$x=\log q\ge2x_0$，固定 (O5)。每个奇素数 $\ell<q$，写 $v_\ell=\log\ell$，本节的 $v$ 为 $v_\ell$，不是赋值。置
$$
      A=e^{sv}/\ell,\quad B=e^{sv/2}/\ell,\quad H=A+2B .
$$
考虑以下两个独立乘积概率，表中局部权都要除以所在局部权和；记这些和的乘积为 $Z_-,Z_+$。

* 负号表（只用无平方因子）在 $(i,j)=(0,0),(1,1),(1,0),(0,1)$ 上分别用 $1,A,B,B$。
* 正号表在 $\mathbb Z_{\ge0}^2$ 上，$(0,0)$ 权为 1，其余权为 $I(\ell)A^{\min(i,j)}B^{|i-j|}$，用 (O7)。

记 $Y=x+\sum_\ell v_\ell i_\ell,\ Y'=x+\sum_\ell v_\ell j_\ell$。两表均有
$$
 \begin{gathered}
        |\log Z_\pm-\Lambda|\le 2000,\\
     \sup_{t\in\mathbb R}\Pr(t\le Y\le t+W)\le 20/\sqrt a.       \tag{O13}
 \end{gathered}
$$
负号表中还令
$$
        G=\{|Y-T|\le W,\quad |Y'-T|\le2W\}.
$$
有
$$
                1/(1000\sqrt a)\le \Pr(G)\le40/\sqrt a.         \tag{O14}
$$
负号表的概率结论还允许任意一个 $\ell$ 的四种状态中预先固定任意一种。这个一致性对任意 $\delta$ 的下界会用到。

### 3.1 素数和、局部余项

由 [GROWTH.md §2](GROWTH.md) 的初等阶乘估计，$L(u)=\sum_{3\le\ell\le e^u}v_\ell/\ell$ 满足 $|L(u)-u|\le6$（$u\ge1$，端点任选）。对非负可微权 $k$，区间内用 $du$ 替换 $dL$ 的误差至多是 6 乘两端值和总变差之和。用 $k(v)=w(sv)/v$，每个指数项除以 $v$ 是凸函数，端点至多 4 和 1。故
$$
       |\sum H-\Lambda|\le60,\qquad
       \sum A^2\le\sum_{n\ge2} n^{-3/2}\le2.
$$
正号表另有 $\sum\delta_\ell H\le 200$。具体地，在 $v\le32$ 用 $4\sum_{n\le e^{32}}1/n\le132$。在 $32<v\le x/a$ 用 $w(sv)\le7$，对 $k(v)=(\log v)/v^2$ 应用上述分部求和，积分为至多 $(1+\log32)/32$，误差至多 $12(\log32)/32^2$。在 $x/a<v\le x/2$ 用 $\delta_\ell\le a^2/x,\ w(sv)\le3\sqrt x,\ \sum1/\ell\le a+12$，贡献小于 1。余下 $v>x/2$ 用 $2a/x$ 乘 $6x/a+60$。

记局部权和为 $Z_\ell$。因 $B\le A<1/2$，两表均有
$$
    1+H\le Z_\ell\le1+I(\ell)H+36A^2\le1+24A .
$$
对正号表，令 $n=\max(i,j)$，有 $2n+1$ 对，权至多 $2A^n$。$n\ge2$ 部分可用 $2\sum_{n\ge2}(2n+1)2^{2-n}=28$ 乘 $A^2$（放宽到 36）。用 $\log(1+H)\ge H-H^2/2$ 和 $I(\ell)-1\le2\delta_\ell$ 就得 (O13) 的第一式。

### 3.2 矩

在两种表中对 $r=1,2,3$ 都有
$$
 \left|\mathbb E i_\ell^r-(A+B)\right|
     \le 10^4 A^2+2\delta_\ell H,                                \tag{O15}
$$
负号表右端可略 $\delta$ 项。归一化分母对首层的下界损失至多 $48A^2$，而 $n\ge2$ 项至多
$20 A^2\sum_{n\ge2}n^4/2^n<4096 A^2$。完整和从 1 起是 150，对几何级数迭代 $z\,d/dz$ 四次后代入 $1/2$ 即得。还可直接用 $2\sum_{n\ge1}(2n+1)n2^{1-n}<100$ 得 $\mathbb E i_\ell\le100A$。

设 $\mu=\mathbb EY$，$\sigma^2=\operatorname{Var}Y$。则
$$
 \begin{split}
 |\mu-T|&\le 10^9 x,\qquad
    \frac{x^3}{16a}\le\sigma^2\le100 x^3/a ,\\
 \sum_\ell \mathbb E|v_\ell(i_\ell-\mathbb Ei_\ell)|^3
     &\le 10^4 x^4/a.                                            \tag{O16}
 \end{split}
$$
确实，(O15) 乘 $v^r$ 以后求和总误差至多 $21000 x^r$。首层用 $k(v)=v^{r-1}(e^{sv}+e^{sv/2})$，误差至多 $12x^r$。$r=1$ 时积分正是 $T$。$r=2,3$ 时至多 $x^{r-1}T$，$r=2$ 时在后半区间已至少为
$$     (x/2)(e^b-e^{b/2})/s\ge x^3/(4a). $$
方差减去的平方项合计至多 $2\cdot10^4 x^2$。对三阶中心矩用 $|u-v|^3\le4(|u|^3+|v|^3)$ 和均值立方不超过三阶原点矩。固定负号表一处，均值至多变 $x$，方差至多变 $x^2$，其余矩不增加。上述误差比较均有 (O9) 的余量。

### 3.3 双侧概率

用 $\phi(y)=((1-y^2)_+)^3$。它二阶连续可微，二阶导的 Lipschitz 常数至多 120，因内部三阶导为 $72y-120y^3$。对 $\mathbb E\phi((Y-t)/W)$，逐个把中心化独立项换成同方差的独立中心正态变量。给定其它项后，Taylor 的前两阶期望不变，单次余项不超过 $20/W^3$ 乘两项三阶绝对矩之和。正态的三阶绝对矩至多为两倍标准差立方（积分 $|y|^3e^{-y^2/2}/\sqrt{2\pi}$），而标准差立方不超过原项的三阶绝对矩。所有替换后为均值 $\mu$、方差 $\sigma^2$ 的正态，密度由平方配方卷积可得。故误差
$$
               \le 6\cdot10^5 a^2/\sqrt x
                       <1/(10^5\sqrt a).                          \tag{O17}
$$
若区间长 $W$，以中点为 $t$，区间内 $\phi\ge27/64$。正态在长 $2W$ 上概率至多 $2W/(\sqrt{2\pi}\sigma)$，给 (O13)。对 $t=T$，在 $[T-W/2,T+W/2]$ 上 (O16) 给密度至少 $1/(100W\sqrt a)$，故 $\Pr(|Y-T|\le W)>1/(300\sqrt a)$。

最后，负号表在未固定处 $Y-Y'$ 的各项中心为 0，方差和至多 $2\sum v^2 B\le20 x^{5/2}$。这是对 $v e^{sv/2}$ 作积分及端点误差估计得到的，也可用 $2x\sqrt x L(x)$。固定一处只另加至多 $x$ 的平移。因此 $\Pr(|Y-Y'|>W)\le80a^2/\sqrt x<1/(10^4\sqrt a)$。两项之差给 (O14) 下界，上界用两个长度 $W$ 的区间。这没有把两个端点当成互相独立。

**数值自检。** `python3 -I -B -S code/endpoint.py` 在 5184 个无平方分法上用有理权直接算一端的一二阶矩及两端差的二阶矩，另验正号表的局部常数（指数至 11，完整余项仍用上面的几何和证明）。对 $x=2^k,\ k=2048,4096,8192,16384$，用 70 位十进制数将 $w$ 的幂级数逐项积分，诊断值 $\Lambda a/x$ 分别约 $1.000705436,1.000352469,1.000176172,1.000088070$。在 $x/2,0.9x,1.1x,2x$ 核 (O10)；在 $a=1024,2048,10000,100000$ 用整数核 (O9) 的更弱底数 2 版本。没有枚举 $q$ 大到 $e^{2x_0}$ 的面板，以上样本不替代 (O9)–(O17)。

## 4. 上侧的证明（P-NTAIL-165）

记 $\mathcal E_q$ 为 (O7) 下 (G2) 的一轮。先取 $x=\log q\ge2x_0$。把每端乘 $D^{s/2}$ 后的核归一化，总质量为
$$
                 \frac{\kappa_q Z_+}{(q^{1-s/2}-1)^2}.           \tag{O18}
$$
除 top 幂外正是 §3 的正号表。两端在 $q$ 的指数各独立取 $1,2,\ldots$，每次增加一位的相对权为 $q^{-1+s/2}$。条件于首端的 top 指数后，$\log D$ 是 $Y$ 加一个常量，所以 (O13) 的区间上界仍成立。

对 $F_\gamma(D)e^{-s(\log D)/2}$ 和另一端的相应量用两平方平均，因表对称，按 (O11) 只需估计一个首端。以 $T$ 为起点向左右各分长 $W$ 的区间，有
$$
 \mathbb E\exp\big(-(\log D-T)^2/(256W^2)\big)
 \le \frac{40}{\sqrt a}\sum_{i\ge0}e^{-i^2/256}<1000/\sqrt a ,
$$
末步用积分。于是 (O18) 乘上的平均值至多是 $20000 R_\gamma e^M/\sqrt a$。又
$(q^{1-s/2}-1)^{-2}\le4e^b/q^2\le 4x/q^2$，$\kappa_q\le x/a$。因 $\Lambda+M=x$，得到
$$
            \mathcal E_q(F_\gamma)
      \le \frac{e^{3000}}{q\,\log\log q\,(\log\log\log q)^\gamma} .       \tag{O19}
$$
对 $q>e^X$ 用 §3.1 的 $L$，取递减权 $1/[v\log v(\log\log v)^\gamma]$。积分为 $(\log\log X)^{1-\gamma}/(\gamma-1)$，误差至多是端点权乘 12。因此 (O19) 之和小于 (O8) 的第二项。

余下 $q\le e^X$，用 $s_0=1/(2X)$ 作新的倾斜。若 $t=\log D>X^4$，记 $y=T^{-1}(t)$，则 $y\le t$ 且 $y\le\sqrt{2t\log t}$，故
$$
             \log F_\gamma(D)^2\le2y\le t/(4X).
$$
前一步用 $s(y)t=y-w(s(y))$，后一步只需比较 $t=X^4$。于是在 $t>X^4$ 时，$F_\gamma(D)^2\le D^{s_0}\exp(-X^3/4)$。新倾斜的局部乘积满足 $\log Z_+\le100 X^2$，因为 $\sum_{\ell<q}\ell^{-1+s_0}\le e^{1/2}(1+X)$，用 §3.1 的二次余项即可。所有这些 $q$ 都有 $\kappa_q\le2X$，(O18) 的分母大于 1。按至多 $e^X$ 轮相加得到 $2X e^{X+100X^2-X^3/4}<e^{-X^3/8}$。这证明 (O8)，有限前段只有有限多个 $D$。每一步先对非负有限子和使用也成立。

## 5. 下侧的证明（P-NTAIL-166）

### 5.1 用自然最大素因子求和，但最后揭示者自由

固定 $x=\log q\ge2x_0$，$T(x)-W(x)>\log\max(2,D_0)$。取 §3 的负号表。$q$ 放在两端，$i,j$ 分别说明 $\ell<q$ 是否出现在各端，$Y=\log D,Y'=\log E,\ U=[D,E]$。只收满足 $G$ 的分法。除 $q$ 外每个奇素数的四种状态独立，因而一个分法的概率是
$$
               \frac{q}{U Z_-}\ \exp\big(s(Y+Y'-2x)/2\big).
$$
给定整个有限面板上的任何次序和参数，执行 §1.2 的换位。两端都仍是 $D_0$ 之后的格子，且都落在 $T\pm3W$ 中。故按 (O12)，新的重数乘积至少是
$$
 e^{-160}R_\gamma(x)e^{M(x)}\exp\big(s(Y+Y')/2\big).
$$
这里只用了 $s>0$，不要求取整后的函数严格递增。用三原像上限和 (O4)，$P^+(U)=q$ 的该部分在总价中至少给出
$$
 \frac{e^{-160}R_\gamma e^M Z_- e^b}{12q^2}
             \mathbb E[\mathbf1_G e^{S_U}/J_U].                  \tag{O20}
$$
按 $U$ 的自然最大素因子分组不会在不同 $q$ 间重复。

置 $A_q=\mathbb E S_U,\ B_q=\mathbb E J_U$。由 (O14) 及其固定单个状态版本，
$$
  \mathbb E[\mathbf1_G S_U]\ge A_q/(1000\sqrt a),\qquad
  \mathbb E[\mathbf1_G J_U]\le40 B_q/\sqrt a .
$$
包括确定出现的 $q$。先对 $\mathbf1_G e^{S_U/2}$ 分拆乘除 $\sqrt{J_U}$ 用 Cauchy，再在 $G$ 内用指数函数凸性，得到
$$
 \mathbb E[\mathbf1_G e^{S_U}/J_U]
   \ge \frac{\Pr(G)^2\exp(\mathbb E[S_U\mid G])}{\mathbb E[\mathbf1_G J_U]}
   \ge \frac{\exp(A_q/40000)}{4\cdot10^7\sqrt a B_q}.
$$
将 $Z_-\ge e^{\Lambda-2000}$、$e^b\ge x/3$ 代入 (O20)，得到下界
$$
         \frac{e^{-3000}}{q x(\log a)^\gamma}
                     \frac{\exp(A_q/40000)}{B_q}.                \tag{O21}
$$
如果只用了同格平方，(O20) 中的 $Z_-$ 将缺失单端权，不能得到 (O21)。

### 5.2 在一个带中消去任意 $\delta$

取 $X\ge2x_0$，$A=\log X$，带为 $X\le\log q<X+X/A$。令
$$
  u_q=X/q,\qquad H_q=\sum_{\substack{\ell\text{ 在带内}\\\ell\le q}}u_\ell\delta_\ell .
$$
若 $\ell<q$ 在同一带，则 $s(x)\log\ell\ge(A-1)/(1+1/A)\ge A-2$。因负号表中入选概率是 $H/(1+H)$，这里 $H=w(sv)/\ell<2$，故入选概率至少为 $X/(32\ell)$。对确定入选的 $q$ 亦然。对所有 $\ell<q$ 则有概率上界 $w(b)/\ell=x/\ell\le 2X/\ell$。故
$$
    A_q\ge H_q/32,\qquad
    B_q\le\delta_q+\frac{2X}{q}\sum_{\ell<q}\delta_\ell.         \tag{O22}
$$
这些公式也可将未使用的素数补任意参数后计算。构造正式面板时可直接把所有 $D>D_0$ 的相关无平方格加齐。

令 $\epsilon=1/1280000$。有
$$
       \sum_{q\text{ 在带内}}u_q B_q e^{-\epsilon H_q}<10^{10}. \tag{O23}
$$
第一项的和至多 $1/\epsilon$，因为 $\Delta H_q=u_q\delta_q$，这是递减函数在 $H_q$ 上取右端点的和。用同一 $L$ 的误差界可得对 $r\ge e^X$
$$
             \sum_{q>r}1/q^2\le 13/(r\log r).
$$
确实对 $e^{-v}/v$ 从 $\log r$ 积分并加上 12 倍端点。若首端取等也成立。又由 [EXCESS.md §3](EXCESS.md) 的 $\theta(y)\le8y/5$，奇素数 $\ell<e^X$ 至多有 $4e^X/X$ 个（在 $e^{X/2}$ 分开）。故 (O22) 第二项中带前的部分至多给 $2X^2(4e^X/X)\,13/(e^X X)=104$。带内先固定 $\ell$，后续 $H_q\ge H_\ell$，故只再给
$$
  2X^2\sum_{\ell\text{ 在带内}}\delta_\ell e^{-\epsilon H_\ell}\frac{13}{\ell X}
                 \le 26/\epsilon .
$$
合即 (O23)。这里没有对各带内的参数假设单调性或均匀下界。

最后，用 $L$ 在整个带内的差得到
$\sum u_q\ge(X/A-12)/(1+1/A)>X/(2A)$。Cauchy 给
$$
      \sum u_q\frac{e^{\epsilon H_q}}{B_q}
                  \ge \frac{X^2}{4\cdot10^{10} A^2}.
$$
因 $X\le x\le2X,\ \log a\le2\log A$，全部 (O21) 的带内和至少是
$$
                         \frac{e^{-4000}}{A^2(\log A)^\gamma}.   \tag{O24}
$$
这一步把本轮 $\delta$ 太小的损失和前轮 $\delta$ 太大的损失同时计入，允许对整份面板联合选参。

### 5.3 有效的有限反例尺度

从 $X_1=2x_0+10\max(2,D_0)$ 起，$A_i=\log X_i$，置 $X_{i+1}=X_i(1+1/A_i)$。由 (O9) 和 $T(x)>x^2/(2a)$，所有带都满足 §5.1 的起点。$A_i$ 无界，因为 $A_{i+1}-A_i\ge1/(2A_i)$。又 $A_{i+1}-A_i\le1/A_i$，所以 (O24) 的前 $n$ 带之和至少是
$$
                   e^{-4000}\int_{A_1}^{A_{n+1}}
                                 \frac{dv}{v(\log v)^\gamma} .    \tag{O25}
$$
当 $\gamma\le1$ 时积分无界，等号时为 $\log\log A_{n+1}-\log\log A_1$。取右侧严格大于 $B$ 的任一 $n$，把奇素数 $<e^{X_{n+1}}$ 组成的全部无平方格中 $D>D_0$ 者纳入，给 (O6) 的整数重数。即为所需**共同**有限面板。也可只取 $G$ 中原分法的两端及所有可能的换位结果。式 (O12) 保证所需重数正。这里上界巨大而有效，没有使用未知的最后例外。

**检验。** `python3 -I -B -S code/edge_band.py` 在四组素数上枚举 12440 个满足测试窗的有序分法，核条件 Cauchy 与 Jensen 的数值方向；用五带 $X=5,\ldots,9$ 内的实际素数和六种参数表核 (O23) 的两种求和及最后的 Cauchy。末带等以 40000 截断。小带测试采用分母上界和真实局部概率，仅检查推导中的代数步骤，没有向此处的解析起点以下外推 (O24)。

## 6. 比较原 schedule 的常数，接回二十亿前缀

### 6.1 比较同一个显式族（P-NTAIL-168 · PROVED）

为免混同，写 [GROWTH.md (G3)](GROWTH.md) 的函数为
$$
   F^{\rm old}_c(D)=\exp\sqrt{t(\log t+\log\log t+c)_+/2},
                     \qquad t=\log D .
$$
在本篇的次序和参数类上，对于这个**同一族**，可保证大核收敛的最佳常数是
$$
                         c_0=-2-\log 2 .                         \tag{O26}
$$
等号收敛。原 schedule C 上的常数为 $-2-3\log2$。正面指存在一个 schedule 对全部 $D$ 的上限有效，反面指允许面板依赖也不能统一控制形式重数。

**证明。** 当 $t=T(x),\ x\ge x_0$ 时，有更精细的双边比较
$$
 \left|\frac{(2\log F_\gamma(D))^2}{2t}-\log t-\log\log t
       -c_0-\frac{\log a}{2a}\right|<3/a .                        \tag{O27}
$$
确实，$0<a-b=\log(1+2e^{-b/2})\le4/\sqrt x$，所以
$|ta/x^2-1|\le10/\sqrt x$。首个指数项在 $\Lambda$ 中的贡献至少是 $(e^b-e^s)/b$，故
$$
   \frac xa(1-4/\sqrt x)
   \le\Lambda
   \le 3\sqrt x\,a+\frac{e^b}b(1+1/b+4/b^2)+4e^{b/2}/b
   \le\frac xa(1+1.1/a).
$$
中间不等式用 $v\in[x/2,x]$ 上 $z=1-v/x$、$1/(1-z)\le1+z+2z^2$，并把非负积分延到无穷；最后代入 $a-b\le4/\sqrt x$ 及 (O9)。写 $\Delta=(\Lambda+w(s)-\log R_\gamma(x))/x$，则
$$
   \frac1a-\frac4{a\sqrt x}\le\Delta\le\frac1a+\frac{1.2}{a^2}
$$
因为 $0<w(s)-\log R_\gamma(x)\le4a$。将 $2\log F_\gamma=x(2-\Delta)$ 平方后除以 $2t$，落在 $[2a-2-2.6/a,\,2a-2+1/a]$。另一方面，$\log t=2a-\log a+\epsilon$，$|\epsilon|\le20/\sqrt x$。用 $-h-h^2\le\log(1-h)\le-h$（$0\le h\le1/2$）得
$$
 |\log t+\log\log t-2a-\log2+(\log a)/(2a)|
   \le (\log a)^2/(2a^2)+30/\sqrt x <0.1/a .
$$
这就给出 (O27)。

因 $\log a>7$，对 $t\ge T(x_0)$ 有 $F^{\rm old}_{c_0}\le F_2$，可直接用 (O8)。反之，给定 $c>c_0$，从 $a\ge\max(1500,(4/(c-c_0))^2)$ 起，$(\log a/2+3)/a\le2/\sqrt a<c-c_0$。故该段上 $F^{\rm old}_c\ge F_1$，用 §5.3 的任意远起点即得。这里 $F_\gamma$ 在远段还有实质余量，单用 (O26) 会损失 (O27) 中的正修正。

`python3 -I -B -S code/endpoint.py` 在四个 $x$ 和 $\gamma=0,1,2$ 直接计算 (O27) 两边。以上阈值用于证明可控性；需要按整数实现时，§6.2 只在远大于 $T(x_0)$ 后使用 $F_2$，无需判定 $\log D=T(x_0)$。

### 6.2 一个用新参数的充分输入（P-NTAIL-169 · CONDITIONAL）

取 (O7)。不是原 T 的断言。取 [SHAPES.md §4](SHAPES.md) 的 $a_*,v_M$，即 $A_*$ 的真实阶重数和仅 $p>2\cdot10^9,\ 300001<D\le M$ 的 [HEIGHT.md (H1)–(H3)](HEIGHT.md) 上界。也可把 $v_M$ 换成这个范围的准确计数。两种情形以下分别作为假设。记 $\mathcal Y^\circ$ 为 (Y3) 的非负二次式，将 $I,\kappa,J,\Gamma$ 等全部按 (O7) 重算。因 $\delta_q\le1/2$，正展开及 (E4) 的有序计费均适用。

给 $D$ 取 $q=P^+(D)$，$x=\log q$。设 $s_q=\min(1/4,(\log x)/x)>0$。按 [GROWTH.md (G5)](GROWTH.md) 计算 $P(q,s_q)$，改用 (O7)。令
$$
 \begin{gathered}
  X_*=2^{2^{2^{200000}}},\qquad D_*=2^{2X_*^4},\\
  U(D)=
    \frac{(q^{1-s_q/2}-1)D^{s_q/2}}{128 x\sqrt{\kappa_q qP(q,s_q)}}
             +\mathbf1_{D\ge D_*} F_2(D).
 \end{gathered}                                                   \tag{O28}
$$
第一项对**每个** $D$ 有定义。第二项使 (O26) 端点自给定起点以后可以全额扣除，不要求算到这个起点。确实，第一项按 (G5) 给总平方范数 $\sum_q 1/(128^2 q\log^2q)<1/128^2$（按 (G13) 的奇整数积分）。因 $\log D_*>X_*^4,\ \log\log X_*>e^{100020}$，第二项按 (O8) 也小于 $1/128^2$。由 (G2) 的正定性得 $\sqrt{\mathcal E(U)}<1/64$。$D_*$ 这个巨大整数只为了给一个不用判别实数相等的完全显式起点。

定义
$$
 A_D(M)=\sum_{[h,g]=D}\frac D{\max(h,g)}v_M(h,g),\qquad
 \rho_D(M)=\begin{cases}
           (1-U(D)/A_D(M))_+&A_D(M)>0,\\
           0&A_D(M)=0 .
           \end{cases}
$$
写 $(\rho v_M)(h,g)=\rho_{[h,g]}(M)v_M(h,g)$。

**唯一新增假设 $S_{\rm edge}$**　对每个整数 $M\ge1$，有
$$
                  \mathcal Y^\circ(a_*+\rho v_M)\le471/12500.     \tag{O29}
$$
**结论 $S_{\rm edge}\Rightarrow$ (N)**。仅以真实计数替换 $v_M$ 的同一式也足够。完整面板的状态、全部 targets、parity class 都不出现在假设内。这里先扣实权再计有序项，必须保留剩余与整个 $A_*$ 的双向项。

**证明。** 给定有限面板，补齐 $O$ 和 $A_*$，缺失处任意指定目标。用 (O7) 及所有目标的实际共同历史 $P_{q^-}$。取 $M$ 足够大覆盖全部 $p>2\cdot10^9,\ D>300001$ 者。对新集实际并集比例，先以各端 $\tau_p$ 的和上界，再在 $A_*$ 以外逐个拆成 $\rho_D\tau_p$ 与 $(1-\rho_D)\tau_p$。在
$$
          \|u\|^2=\sum_q\kappa_q\,\mathbb E_{P_{q^-}} u_q^2
$$
中用三角不等式。保留 $A_*$ 的部分按原投影和 (9)，逐对乘两端的实权，平方范数由 (O29) 控制。另一部分在每个 $D$ 的加权重数至多 $U(D)$，由 (G2) 控制。这些比较先在每个固定目标下成立，(9) 用完整条件比例，包括零线。没有对原价二次型使用 Cauchy，也不把分摊系数放进最小值内。

新集的实际平方范数小于
$$
           (0.19412+1/64)^2=0.043992965025<0.044 .
$$
此处 $0.19412^2>471/12500$。所有旧轮及其先前 inflation 未更改，所以可用 [RESERVE.md §2](RESERVE.md) 的 $K_O(0.78)<0.798137$。按 R01/S1 §10 (13)–(14)，总坏质量 $<0.798137+0.044/0.22<1$。取共同避点即可。即使某些 $q$ 只出现在补齐的面板，(O7) 仍以素数值定义，没有因为轮序号变化而更改参数。

**有限部分。** $A_*$ 内每个 top 均小于 $2\cdot10^9$。以 (Y6) 计算
$\mathcal Y^\circ(a_*)\le0.004451445479720493<471/12500$，故也无条件处理了 $O\cup A_*$ 加上所有满足 $A_D(M)\le U(D)$ 的实际子面板（此推论按子面板真实计数理解）。重放按 RESERVE.md §2、SHAPES.md §§3.2–3.3 完整命令，另用 `python3 -I -B -S code/edge_band.py` 核对最后有理数。该脚本还校验一个较强的数值测试 $B(A_*)+2(0.079)(0.119+1/64)+(0.119+1/64)^2<0.044$，没有用它代替上述实际范数证明。未核实一般的 (O29)。
