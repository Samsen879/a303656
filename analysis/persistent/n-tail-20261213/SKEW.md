# 斜格上的原生方向均方

## 1. 任意指数子格（P-NTAIL-117 · PROVED）

本篇解决局部问题。若先给定一条模 $d$ 的方向，只收集与它相容的素数，则可以同时计其余方向，**一直计到准确共同阶**。§2 允许剩余的所有素因子，不假设剩余阶为同一素数的幂。代价是该界按给定方向收取，不能对全部方向只付一次。这里使用真实的两底数整除。

对 $v=(a,b)\in\mathbb Z^2$ 记 $Q(v)=9^a25^b$，可以是非整有理数。取 $\mathbb Z^2$ 的任一指数为 $d$ 的子格 $\Lambda$。对 $p>3$ 惰性，记
$$
 K_p=\{v:Q(v)=1\bmod p\},\qquad [\mathbb Z^2:K_p]=D_p=[h_p,g_p].
$$
右式由两个元素在循环群中生成的子群阶得出。取两两不交的非空有限素数组 $i$，组内指定同一 $\Lambda$ 的子格 $U_i$，满足
$$
 U_i\subseteq K_p\cap\Lambda\quad(p\text{ 在组 }i),\qquad
 n_i=[\Lambda:U_i]\ \text{为奇数}.
$$
$P_i$ 为组内不同素数的积，$N=\sum_i n_i\ge1$，$x_i=(\log_3 P_i)/n_i$。给 $E\ge1$ 使 $\max x_i\le E\min x_i$，记 $\ell=\lceil\log_2(16N)\rceil$。则
$$
    \boxed{\quad d\ge2^{20} N E^2\ell^2
    \quad\Longrightarrow\quad
    \sum_i \frac{\log_3^2 P_i}{n_i}\le5000d .\quad}                \tag{L1}
$$
取 $\Lambda=L\mathbb Z^2$ 时 $d=L^2$，与 [RANK_LIFT.md](RANK_LIFT.md) 用同一标量的做法相关。这里允许斜格且不损失两基向量长度比，不能直接把最大向量长度的平方当成 $d$。

### 1.1 基向量和次数

取 $\Lambda$ 的基 $v,w$，使 $1\le r=\|v\|_\infty\le s=\|w\|_\infty$ 且
$$              d/2\le rs\le 2d.                               \tag{L2} $$
确实取一个欧氏最短非零向量，它在任一格基下的两坐标互素，否则可以除小。以 Bézout 恒等式扩成基，再从另一向量减去第一向量的整数倍，使沿第一向量的投影绝对值至多第一向量长度的一半。第二向量不更短，故两个欧氏长度之积至多 $2d/\sqrt3$。按无穷范数重新排序，上界成立，下界由行列式两项得出。这里基行列式的绝对值为指数，可用取最小正第一坐标及最小正竖轴坐标的三角基逐行计陪集验证。

写 $H(a/b)=\max(|a|,|b|)$，取互素整数分子分母。由 3 和 5 的唯一分解，
$$
  2^{2r}\le H(Q(v))\le 3^{5r},\qquad
  2^{2s}\le H(Q(w))\le 3^{5s}.
$$
而 $n_i v\in U_i$，所以 $P_i$ 整除 $Q(v)^{n_i}-1$ 的非零分子，得 $x_i\le5r$。当 $s\ge rN$ 时，
$\sum n_i x_i^2\le25r^2 N\le50d$，已足。

以下 $s<rN$。设
$$
 A=\lfloor8\sqrt{Ns/r}\rfloor,\qquad B=\lfloor8\sqrt{Nr/s}\rfloor,
 \qquad V=(A+1)(B+1).
$$
有 $8\le B\le A\le8N,\ 64N<V\le81N$。记 $U^2=\sum n_i x_i^2$，取
$$
 m_i=\left\lceil\frac{4\sqrt N\,x_i}{U}\right\rceil,\qquad m_*=\max m_i\le4E+1 .
$$
在格基 $v,w$ 下对 $0\le a\le A,0\le b\le B$ 的系数 $c_{ab}$，对每个 $i$、每个 $\Lambda/U_i$ 陪集 $C$ 和 $j+k<m_i$ 要求
$$
       \sum_{av+bw\in C} c_{ab}\binom aj\binom bk=0 .             \tag{L3}
$$
方程数 $R\le15N$，因置 $z_i=4\sqrt N x_i/U$ 后，
$2R\le\sum_i n_i(z_i^2+3z_i+2)\le(16+12+2)N$。
矩阵元至多 $A^{m_*}$。令 $T=2VA^{m_*}$。输入 $\{0,\ldots,T\}^V$ 的像数至多 $(1+TVA^{m_*})^R<(1+T)^{2R}$，故有非零整数多项式 $P$ 满足 (L3)，双次数至多 $A,B$，且
$$
    H=\|P\|_1\le2V^2 A^{m_*},\qquad \log_2 H\le 10 E\ell.
$$
末步由 $V\le(16N)^2$，$1+4\ell+(4E+1)\ell\le10E\ell$。

### 1.2 只对短轴次数消元

在 [RANK_LIFT.md (R5)](RANK_LIFT.md) 中改用 $X$ 作为待消去变量。$P(X,Y)P(X^2,Y^2)$ 的 $X$ 次数至多 $3A$。与 $X$ 导数的 Sylvester 矩阵任一子式的一范数至多 $(18A^2 H^2)^{6A}$，其二进对数至多 $144AE\ell$，因为 $5+2\ell+20E\ell\le24E\ell$。由 (L1)、(L2)，
$$
   rs\ge2^{19}NE^2\ell^2>576^2NE^2\ell^2,\qquad
   144AE\ell\le1152\sqrt{Ns/r}\,E\ell<2s .
$$
非零的整系数一元多项式一范数严格小于 $H(Q(w))$，就不能在 $Q(w)$ 为零。去掉最低幂，由互素性，分子须整除非零常数项，分母须整除非零首项。故首项及最大秩子式特化后仍非零。若 $X$ 次数为零，直接对 $P$ 应用该论证即可。

于是 [P-NTAIL-83](RANK_LIFT.md) §1 的相异根数论证和因子替换仍成立。具体地，不同的不可约因子特化后无公共 $X$ 根。同一因子 $F$ 若在 $Q=(Q(v),Q(w))$ 处消失，就不整除 $F(X^2,Y^2)$，否则迭代可在无限增大的二次幂上保持零值，与正有理基数各单项式取值互异矛盾。互异因 $v,w$ 线性无关。故此因子平方代入后在 $Q$ 非零。只对这些因子平方代入得到 $P_*$，有
$$
 P_*(Q)\ne0,\qquad
 (\deg_X,\deg_Y)P_*\le(2A,2B),\qquad \|P_*\|_1\le2^{A+2B}H .
$$
高度用 [SQUARE.md (S1)](SQUARE.md)。$\Lambda/U_i$ 阶奇，全部扭点为奇阶，平方置换共轭点且保持重数。由该文 §3 的有限正交性，(L3) 对替换后的系数仍全部成立。适用正交性时可通过 $n_i\Lambda\subset U_i$ 下推到 $(\mathbb Z/n_i)^2$。

### 1.3 整除和去分母

对每个 $p$，$Q$ 的两个坐标都是模 $p$ 单位。将它们同时提升到 $p^{m_i-1}$ 次幂，所得点模 $p$ 仍为 $Q$。任何给定 $U_i$ 关系原本为 $1\bmod p$，此时为 $1\bmod p^{m_i}$。因此在提升点的 Hasse 系数上乘回相应的坐标幂，按陪集分组用 (L3)，低于 $m_i$ 的全部项都是 $0\bmod p^{m_i}$。再由二项式展开，$P_*(Q)=0\bmod p^{m_i}$。负指数只需对单位取逆。

把 $P_*(Q)$ 中的 9、25 指数分别减去所有项中的最小指数，得到一个非零整数 $Z$，上述整除全部保留。每种指数的变化范围至多 $2(rA+sB)$，因此
$$
 \begin{aligned}
 4\sqrt N\,U &\le \sum_i m_i\log_3 P_i\le \log_3|Z|\\
 &\le 10(rA+sB)+A+2B+10E\ell
       \le 185\sqrt{Nrs}.
 \end{aligned}
$$
用 $9\cdot25<3^5$，$rA,sB\le8\sqrt{Nrs}$，$10E\ell<\sqrt{Nrs}$。由 $2\cdot185^2<16\cdot5000$ 和 (L2) 得 (L1)。

## 2. 在同一个低位方向下取所有深部方向（P-NTAIL-118 · PROVED）

对奇正整数 $D$，用 [PRECISION.md §1](PRECISION.md) 的方向
$\theta_p(t)=\{(a,b)\bmod t:9^{a D/t}=25^{bD/t}\bmod p\}$，$t\mid D=D_p$。写 $P(D,\theta)$ 为所有 $p$ 满足 $D_p=D,\theta_p(D)=\theta$ 的乘积，$c(D,\theta)$ 为个数。$D$ 固定时只有有限个，因为都整除 $9^D-1$。可先限定任意子面板。任意 $t$ 上的方向集合 $\Omega_t$ 由原始向量（与 $t$ 的整体 gcd 为 1）生成的循环直线组成。写 $\theta|_d$ 表示投影，$d\mid t$。

给定奇整数 $d\ge1$、$\lambda\in\Omega_d$ 和有限非空奇正整数集 $\mathcal E$。记
$$
 R=\max\mathcal E,\quad
 N_0=\sum_{e\in\mathcal E}e^2\prod_{\substack{l\mid e,\ l\nmid d\\l\ {\rm prime}}}(1+1/l),
 \qquad \ell_0=\lceil\log_2(16N_0)\rceil .
$$
若 $E>1$ 且 $d\ge2^{20}N_0 E^2\ell_0^2$，则
$$
 \boxed{\quad
 \sum_{e\in\mathcal E}\ \sum_{\substack{\theta\in\Omega_{de}\\\theta|_d=\lambda}}
       \frac{\log_3^2 P(de,\theta)}{de}
 \le 5000\left(1+\left\lfloor\log_E(10dR)\right\rfloor\right).\quad} \tag{L4}
$$

**证明。** 取 $\Lambda$ 为 $\lambda$ 在第二坐标改符号后于 $\mathbb Z^2$ 中的原像，指数 $d$。各完整方向组中 $K_p$ 正是 $\theta$ 以同样方式得到的格，指数 $de$。确实以 $\langle9,25\rangle$ 的生成元写出两个离散对数 $u,v$，它们与 $de$ 共同互素，核为 $ua+vb=0\bmod de$。投影到 $d$ 就是模 $d$ 的核，两者都由 $(v,-u)$ 生成。因而可取 $U_i=K_p$，有 $n_i=e$。不要求 $e,d$ 互素。

模 $l^a$ 的方向数为 $l^a(1+1/l)$，以原始向量数除以单位数得到。模 $l^{a+b}$ 投到模 $l^a$（$a>0$）每个方向有 $l^b$ 个 lift，把一个单位坐标归一即可。故模 $de$ 投到一条指定模 $d$ 方向的 lift 数为 $e\prod_{l\mid e,l\nmid d}(1+1/l)$，所以 $\sum_i n_i\le N_0$。非空组有 $1/R\le x_i\le5r\le10d$。按 $\lfloor\log_E(R x_i)\rfloor$ 分组，每组用 (L1)，除以 $d$ 后相加即得 (L4)。

**显式范围。** 令 $m\ge2$ 为整数，$d\ge 2^{128m^2}$。在以下两种情形下，(L4) 右侧均可用 $5000(8m+1)$。
* 只取一个 $e\le d^{(1-1/m)/2}$，收齐该 $D=de$ 的所有 lift。
* 同时取**所有**奇 $e\le d^{(1-1/m)/3}$，不限制这些 $e$ 的素因子。

取 $E=d^{1/(4m)}$，$h=\log_2 d$。第一种情形用
$\prod_{l\mid e}(1+1/l)\le\sum_{j\le e}1/j\le1+\log e$。
第二种用
$$
  \sum_{e\le R} e^2\prod_{l\mid e}(1+1/l)
    \le R^2\sum_{j\le R}\frac{\lfloor R/j\rfloor}{j}\le 2R^3.
$$
故均有 $N_0\le 2h\,d^{1-1/m}$，$\ell_0\le2h$。$2^{h/(2m)}>2^{23} h^3$ 在 $h=128m^2$ 成立，因 $64m>44+6\log_2 m$，此后右边对数导数较小。故 (L4) 条件满足。另 $10dR\le d^2$，得到常数。单个 $D$ 的版本可让 $d$ 小到 $D^{2m/(3m-1)}$，这时 (L4) 收的是直到 $D$ 的完整方向，限于与指定 $\lambda$ 相容者。

## 3. 在任意一条共同方向附近同时取到完整精度（P-NTAIL-119 · PROVED）

令 $S$ 为任意 $s\ge1$ 个奇素数组成的集合。$\omega$ 是其上相容的方向，即对所有只含 $S$ 中素因子的 $t$，有 $\omega_t\in\Omega_t$，且在约数间投影相容。只用有限位时可补任意 lift。对每个奇 $D>1$ 收集以下方向：
$$
  \mathcal A_D(\omega)=\{\theta\in\Omega_D:
    \exists\,t\mid D,\ \operatorname{supp}(t)\subseteq S,\
       (D/t)^{16}\le D,\quad \theta|_t=\omega_t\}.
$$
特别地 $D$ 本身若支撑在 $S$，一定包括 $\omega_D$。对整数 $K\ge2048$，
$$
 \begin{split}
 \sum_{3^K\le D<3^{2K}}\ \sum_{\theta\in\mathcal A_D(\omega)}
       \frac{\log_3^2 P(D,\theta)}{D}
   &\le 165000\binom{33s}{s},\\
 \sum_{D\ge3^K}\ \sum_{\theta\in\mathcal A_D(\omega)}
       \frac{c(D,\theta)^2}{D}
   &\le \frac{220000}{K^2}\binom{33s}{s}.                       \tag{L5}
 \end{split}
$$
这是每条 $\omega$ **同时覆盖所有满足条件的 $(D,\theta)$** 的上界。允许事后挑 $\omega$，不要求先声明 $\mathcal A_D$ 的见证 $t$。两个求和均只取奇 $D$。

**证明。** 在首行的块内给每格任取一个见证 $t$。以
$$
        z_l=\left\lfloor \frac{16s}K\log_3(l^{v_l(t)})\right\rfloor
                        \quad(l\in S)
$$
分组。$\sum z_l<32s$，用非负整数隔板计数至多有 $\binom{33s}s$ 组。组内取 $d$ 为所有 $t$ 的 gcd。每个素因子对 $t/d$ 的对数贡献不足 $K/(16s)$。因此
$$
 d\ge3^{14K/16},\qquad D/d=(D/t)(t/d)\le3^{3K/16}\le d^{1/4}.
$$
所有相应方向都投到 $\omega_d$。因 $3^{14K/16}\ge2^{2048}$（用 $3^2>2^3$），§2 的第二种情形可取 $m=4$。每组上界为 $5000\cdot33$，故得首行。$p>D$ 给出 $\log_3 P(D,\theta)\ge K c(D,\theta)$。在 $2^j K$ 的各块累加得第二行。

**在原问题中的含义。** 给定任一 parity 和一组固定 targets。取在每个 $l\in S$ 上都原始的同一个中心坐标 $(2a+c_1,2b+c_2)$，它给出 $\omega$。$D$ 只含 $S$ 素因子时，设 $Z_D$ 为此点命中的零目标中共同阶为 $D$ 的素数数目。由 [PROJECTIVE.md (L1)](PROJECTIVE.md)，每次命中都要求所属方向就是 $\omega_D$，因此
$$
        \sum_{\substack{D\ge3^K\\\operatorname{supp}(D)\subseteq S}}
                 Z_D^2/D\le 220000\binom{33s}{s}/K^2 .
$$
这是点态陈述，任意先前 targets 若使分布支持在这些原始向量上，仍可对该分布平均。并未将任意历史当作原始分布，也没有把命中一条线改成命中一个点。(L5) 比单个 $D$ 的短关系估计多了对不同 $D$ 及更深方向的平方求和。**局限**是权重 $1/D$。即使每个 $Z_D$ 只等于 0 或 1，右边很小也不能推出全部 $Z_D=0$，且一般向量可能在两轴同时被某个 $l$ 整除。对所有互异低位方向分别付 (L4) 也不产生统一的全局常数。

## 4. 数值检验

`python3 -I -B code/skew.py`。

* 核对 32 组进入双次数计算的参数，另核对短关系分支。对 $D\le151$ 的全部奇数、每个 $d\mid D$ 及每条方向，共 26223 组，枚举新基、指数和 lift 数。在 $p\le60000$ 中取 $D\le151$ 的 37 个真实惰性素数，核对其 134 个投影上的方向、约化阶、两条分母清除后的整除，含 3 个有多条 lift 的实际分组。小阶例子没有达到 (L1) 的充分起点。
* 另取真实 $(p,d,u)=(720004399,120000733,40516690),(720010987,120001831,99328358)$。两颗均有 $h=g=3d$，$9^{3u}=25^3\bmod p$，故 $\Lambda$ 取 $a+ub=0\bmod d$。$N=3,E=1$ 满足 (L1)。前者基为 $(3488,4105),(16597,-14871)$，走短关系。后者基为 $(-10225,2258),(-4307,-10785)$，有 $A=14,B=13$，$P=(X^3-1)^4$ 在该例已满足方程且求值非零。代码直接验证清分母后含 $p^4$。
* 检查不同 $m$ 的显式阈值，并以 $S=\{3,5,7\}, K=6144$ 在准确范围里抽取 48 个 $(t,D)$ 检查 §3 分组，含 $S$ 外的 11、13。首次试取的最小 $(t,D)$ 在区间下端之外，已调整为区间内的样本，保留断言。
