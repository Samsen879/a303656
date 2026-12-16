# 分数幂在同一不可约因子上重合的代价

在 [P606](FRACTIONAL_PACKETS.md) 中，权重 $m_i$ 越大，对高度的要求越坏。这里保留所有坏特化的**重数平方**。只读复核建议用 confluent Vandermonde 控制这些权。以下给出对任意实权都齐次的形式，并让不同高度上的超额共用一个上界。

## 1. 无需预先截断分母的分数幂不等式（P-NTAIL-609 · PROVED）

沿用 [P606 §1](FRACTIONAL_PACKETS.md) 的 $Q(u)=9^{u_1}25^{u_2}$、母格 $\Lambda$ 的指数 $d$、子格 $U_i$ 的**奇**相对指数 $n_i$ 及两两互素的整数 $q_i>1$，要求 $(15,q_i)=1$，$Q(u)\equiv1\bmod q_i$ 对所有 $u\in U_i$ 成立。有限非空表。取任意正实数 $m_i$，记
$$
 w_i=\ln q_i,\quad N_0=\sum n_i,\quad
 N=\sum n_i m_i^2,\quad m=\max m_i,\quad \ell_0=\ln(64N_0),
 \quad W=\sum m_i w_i,\quad W_0=\sum w_i .
$$
对 $j\ge t\ge1,\ (j,t)=1,\ (t,2d)=1$，定义最小的实数 $z\ge0$ 使
$$
           \sum_{(n_i,t)=1}(m_i-z)_+ w_i\le 500jt\sqrt{dN},
                  \qquad z=z(j,t).                               \tag{WC1}
$$
则
$$
       \boxed{\displaystyle
          \sum_{j,t} jt\,z(j,t)^2\ \le\ 600m\ell_0\sqrt{N/d}.}     \tag{WC2}
$$
求和只用上述既约分数。如 $t$ 整除某个 $q_i$，不必因此去掉这个 $i$。与 [P606 (FP4)](FRACTIONAL_PACKETS.md) 比较，右边也按放大系数的平方放大。非零左项只在 $jt\le W/(500\sqrt{dN})$。

### 1.1 初始式和最小消失阶

先取 $m_i$ 为正整数。沿用 P606 的基 $v,w$ 和 $x=Q(v),y=Q(w)$，记 $r=\|v\|_\infty\le s=\|w\|_\infty$，$d/2\le rs\le2d$。有 $w_i\le6rn_i$。若 $s/r\ge N_0$，则
$$
             W\le6r\sqrt{N_0 N}\le6\sqrt{2dN},
$$
(WC1) 允许全取零。否则取 P606 的 $A=\lfloor8\sqrt{Ns/r}\rfloor$、$B=\lfloor8\sqrt{Nr/s}\rfloor$、$V=(A+1)(B+1)$。有 $8\le B\le A,\ 8m\le A\le8m N_0,\ V\le81N$。在 P606 §1.1 抽屉中取矩阵元上界
$$
        D=\min(2^{A+B},(e(A+B)/m)^m).
$$
成立是因同一总阶 $u<m$ 的二项式积至多 $\binom{A+B}u$，用 $u!\ge(u/e)^u$ 并取最大值。在全部指定扭点上重数至少 $m_i$ 的非零整式 $P$ 可取
$$
  \|P\|_1\le2V^2D,\qquad
  \ln\|P\|_1\le\min(7m\ell_0,4(A+B)\ln2).
$$
用 $\ln V\le 2m\ell_0,\ A+B\le16mN_0,\ V\le2^{A+B}$ 即足。

把本原有理不可约因子 $C$ 的指数降至 $b_C=\min(m,\operatorname{ord}_C P)$，去掉整数内容，得 $P_0$。每个要求点上若降幂因子在那里消失，则保有至少 $m$ 重，故各条件保留。令 $[2]C=C(X^2,Y^2)$。对 $\alpha^t=x^j,\beta^t=y^j$ 定义
$$
         L=\sum_C b_C\min(\nu_{(\alpha,\beta)} C,
                                  \nu_{(\alpha,\beta)}[2]C).
$$
这里 $\nu$ 是点上的消失总阶。$t^2$ 个点是一个共轭轨道，见 P606 §1.3，故 $L$ 与所取根无关。给每个因子选重数较小的那一版相乘，得 $P_*$。在所选轨道上有总阶恰为 $L$。在全部要求扭点上保有需要的重数，因为这些点阶为奇数，且平方在非零点局部可逆。

取一个总阶 $L$ 的 Hasse 偏导 $P'$ 在该幂点不为零，即在整轨上非零。它的分轴次数至多 $2A,2B$，且由 [P48 (S1)](SQUARE.md) 和前述第二个高度上界，
$$
      \|P'\|_1\le2^{2(A+B)}\prod_C\|C\|_1^{b_C}
                    \le 2^{8(A+B)} .
$$
取导在要求点上仍有 $(m_i-L)_+$ 重。按 P606 §1.3，$P'$ 在 $t^2$ 个幂点上的值乘起来，取原文所给分母，即得一个非零整数。其对数绝对值至多
$$
       8t^2(A+B)+12jt(rA+sB)\le20jt\cdot16\sqrt{2dN}<500jt\sqrt{dN}.
$$
而对 $(n_i,t)=1$ 其整除至少包含 $q_i^{(m_i-L)_+}$。这里用 [P273 §1.1](POWER_CHORD.md) 的整理想包含，和 P606 取全部分支的截断和证明，不对 $q_i$ 的素因子相对于 $t$ 或 $n_i$ 另作限制。由此 $L\ge z(j,t)$。

### 1.2 一个非零的消元式

只保留 $P_0$ 中对两变量都真正有依赖的因子，得 $P_1$。这样计算 $L$ 不变。例如只依赖 $Y$ 的有理不可约因子如同时在 $\beta,\beta^2$ 消失，则二者共轭。但 $\beta$ 的共轭都有同一绝对值 $y^{j/t}\ne1$，不可能。对于有贡献的每个 $C$ 有 $C\nmid [2]C$，由 P606 §1.2 反复平方即知。

令 $F=P_1[2]P_1$。它在 $X$ 上没有非平凡的 $Y$ 内容因子。若某复数 $\gamma$ 使 $C(X^2,\gamma^2)$ 恒零，则 $C(X,\gamma^2)$ 也恒零，与本原性矛盾。每个 $[2]C$ 在 $\mathbb Q(Y)$ 上无重根，因为 $C$ 的首项、常数项和判别式代入 $Y^2$ 后仍非零，再对相异非零根取两支平方根。不同 $C$ 的拉回两两互素，由相同的根描述知。因此 $F$ 的泛相异 $X$ 根重数至多 $2m$。若 $F=1$ 则全部 $L=0$，下设 $a=\deg_X F>0$。

在 $\overline{\mathbb Q(Y)}$ 上写 $F=f\prod(X-u_i)^{e_i}$，相异根只列一次。置
$$
          Z=f^{2a}\prod_{i<j}(u_i-u_j)^{2e_i e_j}.
$$
$Z$ 是非零一元整数式。事实上对各不同本原有理不可约因子 $D(X,Y)$，记其重数为 $b_D^*$。$Z$ 等于
$$
 \prod_D(\mathrm{lc}_X(D)^2\,\mathrm{disc}_X D)^{(b_D^*)^2}
   \prod_{D<E}\mathrm{Res}_X(D,E)^{2b_D^* b_E^*}                  \tag{WC3}
$$
乘以 $F$ 的整数内容的 $2a$ 次幂，符号无关。代入根积可见，$X$ 次数为一者判别式取 1。

记 $\mathfrak h$ 为对数 Mahler 量。则
$$
      \mathfrak h(Z)\le 2a\mathfrak h(F)+
       a\ln a+4a m\ln(3eA/(2m))\le100A m\ell_0 .                 \tag{WC4}
$$
证明时在 $|Y|=1$ 去掉有限退化点。用 $u_i$ 上的 $0\le k<e_i$ 次 Hasse 行，列取 $X^h,\ 0\le h<a$。行列式是上述差积未平方的形式，可依次把同一点的列基块换为 $\prod_{j<i}(X-u_j)^{e_j}(X-u_i)^k$。这些整组基元首一、次数逐个递增，矩阵块三角，对角项给所述积。各行 Euclidean 范数至多
$$
          \sqrt a\max(1,|u_i|)^a \exp\{2m\ln(3eA/(2m))\}.
$$
用 $\binom hk\le(ea/k)^k$，$k\le2m\le3A$，零阶单列也成立。对行列式取平方乘 $|f|^{2a}$，取对数再对 $Y$ 做圆平均，按 [P402 §5.1](FIXED_LOGS.md) 得第一式。第二式用 $\mathfrak h(F)=2\mathfrak h(P_1)\le2\ln\|P\|_1$、$\ln a\le m\ell_0,\ 3e A/(2m)\le64 N_0$。

### 1.3 每个交点的乘积

固定 $\beta$。在 (WC3) 取两种不同的 $D,E$，则
$$
     \operatorname{ord}_\beta\mathrm{Res}_X(D,E)
               \ge\sum_{\alpha}\nu_{(\alpha,\beta)}D\,
                                   \nu_{(\alpha,\beta)}E .         \tag{WC5}
$$
这里对任意有限组相异 $\alpha$ 可用，不假设保次。为核对这一点，令 $T=Y-\beta$，$R=\mathbb C[[T]]$。只取两阶 $u,v$ 均正的 $\alpha$。在 $\mathbb C[U,T]$ 内模去
$$
             (U,T)^{u+v},\ D(\alpha+U,\beta+T),\ E(\alpha+U,\beta+T).
$$
所得空间维数至少 $\binom{u+v+1}2-\binom{v+1}2-\binom{u+1}2=uv$，只须数能用来乘两式的项。把这些空间直接相加。$R[X]_{<\deg_X D+\deg_X E}$ 用 $X=\alpha+U$ 映到其中是满射。模 $T$ 时各分量所需幂长至多 $\operatorname{ord}_\alpha D(X,\beta)$，总数不超过 $\deg_X D$，因为特化没有恒零。由一元互素余式定理即得模 $T$ 满射。再逐阶补 $T$ 系数，有限次即止。另一方面 Sylvester 映射的像全映至零。此 Sylvester 映射的 cokernel 的复维数恰为行列式的 $T$ 赋值，按最低赋值元作主元逐步消去即可，故有 (WC5)。

在每个 $(\alpha,\beta)$，对 $P_1$ 中的每份 $C$，把本份对 $L$ 的贡献分别分给 $C$ 和 $[2]C$ 的因子。后一侧可以按各不同因子的点重数分配，因乘积上阶可加。两侧所用因子不相交。故每个 $D$ 的总分配量 $l_D$ 至多为 $L$，也至多为 $b_D^*\nu_{(\alpha,\beta)}D$，且 $\sum l_D=2L$。于是
$$
         2\sum_{D<E} l_D l_E=(2L)^2-\sum l_D^2\ge2 L^2.
$$
这一步容许 $[2]C$ 和另一份不同的 $C'$ 有公因子。由 (WC3)、(WC5)，每个 $\beta$ 至少给 $2tL^2$ 次整除。所有不同既约分数的 $\beta$ 组因绝对值不同而互不交。清分母取 $Y^t-y^j$ 的本原形式，其对数 Mahler 量为 $j\ln H(y)\ge2js\ln2$，故 (WC4) 给出
$$
     4s\ln2\sum jt\,z(j,t)^2\le 100 A m\ell_0 .
$$
用 $A/s\le8\sqrt{2N/d}$ 得 (WC2)。

同乘权重后 (WC2) 的两侧同阶二次，故对正有理权也成立。对正实权逼近，各固定 $j,t$ 的 (WC1) 截点连续，因为折线上正高度处严格递减，空表时恒为零。先任取有限和再取上确界，证明结束。

## 2. 只用平均权与最大权（P-NTAIL-610 · PROVED）

保持 §1 的记号，置
$$
  \mu=W/W_0,\quad
  B_4=\max_{i_1,i_2,i_3,i_4}
    \prod_{p\mid 2d n_{i_1}n_{i_2}n_{i_3}n_{i_4}}(1+1/p)
$$
其中索引可重复，积只取素数。则
$$
 \boxed{\quad M\ge256,\qquad
       M^2\ln M>4\cdot10^5 B_4\ell_0
                       \frac{m}{\mu^2}\sqrt{N/d}
        \quad\Longrightarrow\quad W\le1000M\sqrt{dN}.\quad}       \tag{WC6}
$$
若全部权均在 $[1/E,1]$ 且 $\mu\ge1/2$，无论 $E$ 多大，(WC6) 右边参数中的 $m/\mu^2$ 至多 4，$\ell_0$ 也不依赖清分母的代价。

反设 $W>1000M\sqrt{dN}$，置 $\sigma_t=W^{-1}\sum_{(n_i,t)=1} m_i w_i$。取 $t\le M^{1/4},\ (t,2d)=1,\ \sigma_t\ge4/\sqrt M$。仿 [P606 (FP6)](FRACTIONAL_PACKETS.md)，有
$$
     \sum_t \sigma_t^4\varphi(t)/t^2\ge(\ln M)/(16 B_4).
$$
确实去掉最后的门槛，展开四次幂按四个标签的有放回抽样求加权平均。对每个四元组，用 $\sum_{a\mid t}\varphi(a)=t$ 和 $\sum a^{-2}\le2$，禁用素数之前总和至少为 $(\ln M)/8$。把禁用的素数幂部分独立加回，总代价至多 $B_4$。最后丢去的项至多 $256(1+\ln M/4)/M^2<1/2$，而 $t=1$ 留下了 1。

给每个保留的 $t$ 取 $J=M\sigma_t/t\ge4t$。在 $J/2\le j\le J$ 取 $(j,t)=1$ 时，(WC1) 右端小于 $\sigma_t W/2$，故 $z(j,t)\ge\sigma_t\mu/2$，因为从 $z=0$ 增大 $z$ 后降幅至多 $zW_0$。这样的整数有至少 $J\varphi(t)/(4t)$ 个，按整块计。因此
$$
        \sum_{j,t}jt\,z(j,t)^2\ge
          \frac{M^2\mu^2}{32}\sum_t \sigma_t^4\varphi(t)/t^2
           \ge \frac{M^2\mu^2\ln M}{512 B_4}.
$$
与 (WC2) 矛盾。

### 2.1 反查和用途

本目录 `python3 -I -B code/weighted_contacts.py`，需要 SymPy。363 个 confluent Vandermonde 整行列式中 348 个有不同重数。72 个局部 resultant 中有 36 个在特化后 $X$ 降次。用过 $(9^j,25^j)$ 和 $(9^{2j},25^{2j})$ 的直线，取 $t$ 次幂拉回 $C$，令 $P=C^u([2]C)^v$，计算三个因子的判别式和全部 resultant，208 组有中间因子重合，128 组分母 $>1$。另以 fibrekit 周期对在幂点有指定阶、在要求扭点有更高阶的式子作导数范数测试，2208 次中有 144 次 $p\mid t$。25 组四次权筛核了 1931 个活跃分母，22 个小区间另逐个 $j$ 核下界。程序中的测试按共轭满集来算，未把这些数据当成 (WC6) 触发后的全局枚举。

反查时特意没有从 $P$ 与 $[2]P$ 的普通 resultant 提取非零式。上述 $u,v>0$ 的整组测试使它恒零。单个混合不可约因子平方代入后可以变可约，即使出现多份重合，(WC3) 中的乘积仍要计各个**不同**因子。$N_0$ 是相对指数和，不可换成表长。(WC6) 在等权时仍有 $(N_0/d)^{1/4}$ 量级损失，尚不足以收尽混合阶。未对任何固定 targets 或先前历史施加限制，整线与实际投影仍须照各自判据处理。
