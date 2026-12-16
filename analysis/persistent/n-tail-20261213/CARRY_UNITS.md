# 同一个短式在所有单位幂下的指数截断

[Cartier](CARTIER.md) 投影用小素数次逆幂。另一个做法是给定 $d$，用任意单位 $w$ 作幂，把各指数改成模 $d$ 的非负最小代表，保持点值。第一阶微分会多出进位。这一篇确定若要求**同一件**式子对每个单位都没有该误差，还能保留哪些斜率。只读研究提出用奇字符分开不同导数；下文只对一轴加进位条件，不另要求拆块。

## 1. 一维秩（P-NTAIL-726 · PROVED）

给奇整数 $d>1$，$R=d/\operatorname{rad}(d)$，整数 $T\ge1$ 满足 $2T<R$。$[x]_d$ 表示 $[0,d)$ 中的余数。记 $U_d=(\mathbb Z/d)^\times$，代表取 $1\le w<d$。若复数 $c_i$ 满足
$$
            \sum_{i=0}^T([wi]_d-wi)c_i=0\quad(w\in U_d),             \tag{CU1}
$$
则所有 $i\ge2$ 的 $c_i$ 都等于零。这也精确给出核，因为 $i=0,1$ 从不进位。

### 1.1 所需的非零性

下面自证若 $f$ 为奇数且不平方自由、$\chi$ 为 $U_f$ 上本原奇字符，则
$$
                       \sum_{v\in U_f}v\chi(v)\ne0 .               \tag{CU2}
$$
本原指不通过任何真约数上的单位群，奇指 $\chi(-1)=-1$。实字符必通过 $\operatorname{rad}(f)$，因为约化核有奇数阶。故 $\chi$ 与 $\bar\chi$ 互异。

用到的有限群事实可以直接由平移算子看出。有限交换群上复函数的平移算子两两交换，有限阶，逐次在公共特征空间对角化便有字符基；共同特征函数由其单位元取值确定。元素阶为 $m$ 时，平移由等长的 $m$ 圈组成，故其特征值含所有 $m$ 次根，各重 $|U_f|/m$。

将字符在非单位处延为零。实 $s>1$ 时 $L(s,\chi)=\sum_{n\ge1}\chi(n)n^{-s}$。非主字符周期和零，部分和有界，分部求和给连续延拓到 $[1,2]$ 且导数有界，因为用 $\sum_{n\le x}\chi(n)$ 乘 $s x^{-s-1}$ 的积分表示后，导数可由常数倍 $(1+\ln x)x^{-2}$ 控制。主字符的级数至多 $1+1/(s-1)$。由唯一分解和绝对收敛，
$$
       \prod_{\psi\ \text{模 }f}L(s,\psi)=
         \prod_{p\nmid f}(1-p^{-m_p s})^{-\varphi(f)/m_p}\ge1 ,
          \qquad m_p=\operatorname{ord}_{f}p .
$$
若 $L(1,\chi)=0$，与共轭两项均为 $O(s-1)$，其余非主项有界，整个乘积趋零，矛盾。这里只证明精确非零性，无未知常数进入任何数值门槛。

令 $\zeta$ 是本原根 $\exp(2\pi\mathrm i/f)$。和 $G(n)=\sum_{v\in U_f}\chi(v)\zeta^{nv}$ 在单位 $n$ 等于 $\bar\chi(n)G(1)$。若 $p\mid(n,f)$，则乘以 $U_f\to U_{f/p}$ 核中字符不为 1 的元不改指数，故 $G(n)=0$。该约化满射由 CRT 可知。由有限 Fourier 逆公式 $G(1)\ne0$。现在对每个 $v$ 取
$$
   \lim_{z\uparrow1}\sum_{n\ge1}z^n\sin(2\pi n v/f)/n=\pi(1/2-v/f),
$$
直接用 $-\log(1-z\zeta^v)$ 的虚部。乘 $\chi(v)$ 后求和，奇性使左侧为 $G(1)L(1,\bar\chi)/\mathrm i$（收敛级数的 Abel 极限即其和，由部分和乘 $(1-z)z^j$ 得到）。右侧为 $-\pi/f$ 乘 (CU2) 左侧，证明完毕。

### 1.2 分开不同导子

取 $b_i=c_i-\mathbf1_{i=1}\sum_{j=1}^T j c_j$，$1\le i\le T$。则 $\sum_i[wi]_d b_i=0$。若有非零项，取所有这些项的 $f=d/(d,i)$ 中最大的一个，置 $g=d/f$。有 $f\ge d/T>2\operatorname{rad}(d)$，故 $f$ 非平方自由。$f$ 层的指标形如 $i=g v$，$v\in U_f$，$1\le v\le T/g$，记 $B(v)=b_{gv}$，范围外置零。

在 $U_d$ 上乘任一本原奇的模 $f$ 字符再求和。每个较小层 $f'$ 的函数通过 $U_{f'}$，而该字符不通过 $U_{f'}$。否则它同时通过两者，按 CRT 在各素数幂上取较小指数，就通过 $(f,f')<f$。余下 $f$ 层利用 $[w g v]_d=g[wv]_f$ 和 (CU2)，得到
$$
                        \sum_{v\in U_f}B(v)\bar\chi(v)=0 .
$$
对每个 $p\mid f$ 以 $E_p$ 表示沿 $U_f\to U_{f/p}$ 的核平均。则
$\prod_{p\mid f}(1-E_p)$ 是投影到本原字符部分，因一个非本原字符至少通过一个 $f/p$。故它杀掉奇部 $B(v)-B(-v)$。

然而该奇部支撑在 $\pm[1,T/g]$ 内，且 $2T/g<f/\operatorname{rad}(f)$。在同一模 $f/\operatorname{rad}(f)$ 类里至多有一个这样的整数。各核的乘积保留该模数，且各核在不同 CRT 坐标，故在任一支撑点上，投影后值恰为原值乘
$\prod_{p\mid f}(1-1/|\ker(U_f\to U_{f/p})|)>0$。因此奇部原来已为零。正负支撑不交，迫 $B=0$，矛盾。于是所有 $b_i=0$，得到 (CU1) 的结论。

## 2. 剩下的斜率（P-NTAIL-727 · PROVED）

给一件非零 $P=\sum_{i,j=0}^T c_{ij} X^iY^j\in\mathbb Q[X,Y]$ 和扭点 $(\xi,\eta)$，$\eta$ 的阶恰为 $d$，$\xi=\eta^s$。保留 $2T<R$。假设 $P(\xi,\eta)=0$，且
$$
                 \sum_{i,j}([wi]_d-wi)c_{ij}\xi^i\eta^j=0
                                    \quad(w\in U_d).              \tag{CU3}
$$
比如先作 $w$ 次幂再把指数约化到 $[0,d)$，若在 $(\xi,\eta)$ 的所有共轭上要求第一轴对数导数与约化前一致，取原点的 $w^{-1}$ 次幂即得 (CU3)。反之对每个 $w$ 从 (CU3) 作共轭也恢复各点等式。

于是存在唯一整数 $s_0\in[-T,T]$，使得
$$
     s_0\equiv s\bmod d,\qquad
               P=C(Y)(X-Y^{s_0}),\qquad
            C\ne0,\quad C,Y^{s_0}C\in\mathbb Q[Y] .               \tag{CU4}
$$
确实 (CU1) 使 $i\ge2$ 的行在 $\eta$ 为零。$\varphi(d)=R\varphi(\operatorname{rad}d)>T$，所以这些行全为零。写 $P=C_0(Y)+X C_1(Y)$，在 $\eta$ 只剩两段长度至多 $T+1$ 的指数。按模 $R$ 分组，因 $[\mathbb Q(\eta):\mathbb Q(\eta^R)]=R$，不同组分别消失。每组每段至多一项，若有两项非零则它们的根之比为有理数。奇数阶的有理单位根只能为 1，故指数同余模 $d$。两段必须恰好整体抵消，所有有非零项的配对给同一个差 $s_0$。反向 (CU4) 自动满足两条件。这里用到的分圆次数见 [SHIFT_SPACE](SHIFT_SPACE.md) §2.1。

所以对任意多颗不同真素数 $p>5$，若 $\operatorname{ord}_p25=d_p$ 且 $\operatorname{ord}_p9\mid d_p$，把 $(9,25)$ 的模 $p$ 提升作相应扭点，允许各 $d_p$ 不同而都满足 $2T<d_p/\operatorname{rad}(d_p)$，若同一件 $P$ 均能通过此测试，则 $s_0$ 也共同，因为 $-C_0/C_1$ 固定。取 $e_p=v_p\gcd(9^{d_p}-1,25^{d_p}-1)$，有
$$
           \sum_p e_p\ln p\le \ln9+T\ln25 .                        \tag{CU5}
$$
命中使 $9\equiv25^{s_0}\bmod p^{e_p}$，清分母后非零，由唯一分解知之，大小至多 $9\cdot25^T$。这描述了成功构造的范围，未说一般斜率可以找到这件 $P$。

## 3. 只用一个齐次层的余数表示也不足（P-NTAIL-728 · NEGATIVE STRUCTURAL）

另一端是允许全部表示分别选择。在 [FULL_LIFT](FULL_LIFT.md) 的 $\mathfrak b=\mathfrak m^s$ 情形，若把同余除去浅轴的 $s$ 次幂，最初一层可看成次数不超过 $s$ 的多项式在斜率 $\lambda_p$ 处的值。这个模型**删除**了 $\lambda_p$ 与真实位移的联系。下面说明，即使对所有余数同时提供短表示并保留乘法表，也可处在 $s c\le\ln G\le(s+1)c$ 的临界区间。

取任意偶整数 $B\ge2$，$s\ge1$，置
$$
      G=B^{s+1}-1,\quad c=\ln B,\quad
         \lambda_p=B\bmod p^e\quad(p^e\Vert G).
$$
对每个 $z\bmod G$ 用普通的 $s+1$ 位 $B$ 进制表示 $P_z$，则 $\deg P_z\le s$，每一系数在 $[0,B)$，$P_z(\lambda_p)\equiv z\bmod p^e$。所以 $P_xP_y$ 与 $P_{xy}$ 的余数也同时相同。再在 $\mathbb Z[T]/(T^{s+1}-1)$ 中取乘 $P_z$ 的循环矩阵，所有矩阵两两交换，条目也是原有数字，列同时给 $B^j z\bmod G$ 的表示。这里没有说矩阵在整数上满足乘法表。

## 4. 同一个平方自由模数同时覆盖许多次数（P-NTAIL-729 · NEGATIVE STRUCTURAL）

取任意平方自由 $G>1$，正整数 $S$，$w=\omega(G)$，$B_G=\prod_{p\mid G}(1+1/p)$。**同一**组 $\lambda_p\in\mathbb F_p$ 可以同时实现以下性质。对每个 $1\le s\le S$ 令
$$
 n=s+1,\quad
 b_s=\tfrac13\left(\frac{G}{2S B_G s^w}\right)^{1/n},
 \qquad
 T_s=\left\lceil\frac{(4\sqrt n)^{n-1}G}{b_s^{n-1}}\right\rceil .
$$
则

* 非零 $\deg P\le s$ 整式在全部 $\lambda_p$ 处同时为零模 $p$，必有 $\|P\|_\infty\ge b_s$（系数最大值）。
* 每个余数 $z\bmod G$ 均有 $\deg P_z\le s$ 的整数表示，$\|P_z\|_\infty\le n T_s/2$。任意这些表示的和与积都给出相应的余数，即使各因子用不同的 $s$。

证明。独立均匀选 $\lambda_p$，一个给定非零系数列 $v$ 的齐次同余概率至多
$s^w\gcd(v_0,\ldots,v_s,G)/G$，因为模 $p$ 非零多项式至多有 $s$ 个根。对每个 $d\mid G$，若 $d>b_s$ 则没有非零的全 $d$ 倍数短列；否则至多 $(3b_s/d)^n$ 列。用 $\gcd\le\sum_{d\mid\gcd}d$，得失败概率至多
$$
     \frac{s^w}{G}(3b_s)^n\sum_{d\mid G}d^{-s}\le\frac1{2S}.
$$
对 $s$ 求和，固定一组成功选择。其整核为满格，指数 $G$，因为常数项即可达到全部余数。

取 $[0,T_s]^n$ 内整点最多的一个同余类，点数大于 $T_s^n/G$。点间欧氏距离至少 $b_s$。若仿射维数不超过 $n-1$，在其仿射包里以各点为心作半径 $b_s/2$ 的开球，以其中一个点为心的大球作体积比较，点数至多
$$
         (1+2\sqrt n T_s/b_s)^{n-1}
             \le (3\sqrt n T_s/b_s)^{n-1}<T_s^n/G.
$$
这里 $T_s\ge b_s$。矛盾，故有 $n$ 个独立的同类差列，每个系数绝对值至多 $T_s$。将任意余数的整代表在这组实基下的坐标逐个舍入并扣去对应的整组合，得所需上界。

因此在允许抽象斜率的模型中，$\ln G$ 和 $(s+1)\ln\|P\|_\infty$ 的尺度可以同时接近，差的具体上限由 $T_s$ 给出。尤其固定 $S$、$G$ 沿素数趋于无穷时，两个高度门槛的对数均为 $(\ln G)/(s+1)+O_S(1)$。这不允许把真实的 Teichmüller 斜率当成随机。两个构造由只读研究提出，在此补出跨次数的显式覆盖半径和全部量词。

## 5. 核查

本目录 `python3 -I -B -S code/carry_units.py`。38 个奇阶按 $T=(R-1)/2$ 计算 (CU1) 的后 563 列，以模 1000003 满列秩检查，16758 个斜率核对分组和同指数个数。1680 个数字例子验乘法及所有循环位，117 个多项式逐余数枚举根数；另在 5 个小模数上同时要求 3 层较强的短关系排除并实算覆盖，15 个覆盖上界均过。没有改变或限制任何 targets、历史、P-z0 或 P-proj。
