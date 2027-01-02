# 有限段的完整校准模型和两处样本截断

## 1. 哪些是条件数学结论

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本篇 P-GRH-70 续，CONDITIONAL。对**指定的随机表**证明显式上界。只在 [DYADIC (121)](DYADIC.md)、[DAMP (241)](DAMP.md) 及其 [MAIN](MAIN.md) 前置计算使用第一族 $(1,1,1)$ 的 $\zeta_{\mathbb Q}$ 的 RH。[NEARDEGREE §2](NEARDEGREE.md) 的 $J_1$ 界取自 EARLY §1.2 的初等估计。真表的推论另外继承 [ABOVEWINDOW §1.2](ABOVEWINDOW.md) 所列调用点。

### 1.1 表的定义

$M\ge2^{40}$ 遍历全部奇数，$N=2M+1$，不用先筛 $N$。以概率 $L(M)/\log N$ 留下这一行，其中
$$
 L(M)=2\prod_{\ell\ge3,\ \ell\ {\rm prime}}(1-(\ell-1)^{-2})
                \prod_{\ell\mid M,\ \ell\ {\rm prime}}\frac{\ell-1}{\ell-2}.
$$
[CALIBRATION §1](CALIBRATION.md) 有 $L(M)\le2J_1(M)$，$J_1(m)=m/\varphi(m)$。若 $M<2^{255}$，取 $V=256\log 2$；否则取 $V=\lfloor\lg N\rfloor\log2$。均有 $M\le e^V$，故 $2J_1(M)<3.3\log V<\log N$，前一段用 $41\log2>28$、$\log V<6$，后一段用 $V>177$。权的选择由 (195) 的固定模数校准给出。

在留下的行上，从阶 $M$ 的循环群独立均匀取两个元素，记阶为 $h,g$。不同行独立。各行采用 [BARE (1608)](BARE.md) 的记号，另置 $C=M/D,\ Q_p=q^{v_q(D)},\ A=M/h,\ B=M/g$。$Q_p$ 的下标仅区分 $2^{18}$ 这一常数，其定义不要求 $N$ 为素数。把 (1784) 的真分裂和替换为留下的行 $X<N\le 2X$ 上 $m\mid M,u\mid A,v\mid B$ 时的 $1/N$ 之和。记所得 (1788) 左侧第二项为 $R_*$，包含外面的 10 和 $X/(X-1)$。

有限段 $2^{41}<N\le 2^{256}$ 的向量如下。未留行和 $D\le300001$ 的行用零向量，真素数上后者已由 P208 排除。其余行仅在所属的 $q$ 和 $d\mid r$ 有分量
$$
 Y_M(q,d)=\sqrt{\kappa_q J(d)}\,\Gamma I(r)/D,\qquad
 J(d)=\sum_{e\mid d}\mu_{\rm ar}(d/e)e/I(e).
                                                                    \tag{1808}
$$
$J$ 非负，有限段的维数有限。记 $m_M=E Y_M,\ m=\sum m_M,\ \xi=\sum(Y_M-m_M)$。由 BARE §2.1，
$$
     \mathfrak G_*=\|m+\xi\|^2,\qquad
     \|Y_M\|^2=\frac{\kappa_q I(r)}{D Q_p}\Gamma^2
                           \quad\text{对非零行}.                   \tag{1809}
$$
$*$ 表示按此表计算。代入真表时只选惰性素数行并取原两阶，上式左端就是 $\mathfrak G$。真偏差 $\xi^{\rm true}=\sum Y_M^{\rm true}-m$ 仍减相同的确定中心。真阶取样风险、此随机表的波动和固定两底数的算术偏差是三个不同的量。[RANGESQUARE (1807)](RANGESQUARE.md) 已显示第一者有罕见大权重。下面的概率仅关于第二者。用于第三者仅属 HEURISTIC。

## 2. 确定中心与单行矩

### 2.1 从第 41 窗起的中心

固定 $M=CD$。两元素共同生成的子群恰为阶 $D$ 那个的概率是
$C^{-2}G(D)$，其中 $G(D)=\prod_{\ell\mid D}(1-\ell^{-2})$。条件于此共同阶，[CENTERING §2.1](CENTERING.md) 的局部计数给出
$$
 E(k^\theta\mid D)=\prod_{\ell^a\Vert D}
   \left(1+\frac{2(\ell^\theta-1)}{\ell+1}
                        \sum_{i=0}^{a-1}\ell^{i(\theta-1)}\right).    \tag{1810}
$$
确实 $k=D/(h,g)$，条件化后两元素在 $\ell^a$ 至少一端满阶。$\ell^i\mid k$（$1\le i\le a$）的概率是 $2/(\ell^{i-1}(\ell+1))$，逐步加增量并在各素数独立相乘即可。

置 $K=1$ 或 $4096$，后一情形用于只收 $C>4095$。令 $s_\ell=1+\ell/(\ell^2-\ell-1)$，$S^\dagger(D)=\prod_{\ell\mid D}s_\ell$。按 [CALIBRATION §3](CALIBRATION.md) 的奇 $C$ 和上界，有限段给定 $D$ 的总概率至多
$$
    \frac{1.846 S^\dagger(D)}{\log 2\max(41,1+\lg D)}
               \min(K^{-1},D/2^{40}).                              \tag{1811}
$$
这里以 $x=\max(K,2^{40}/D)$ 代入该节的 $ZQ_D\min(1,1/x)$，因为 $M\ge2^{40}$。对全段 $K=1$，先用
$\Gamma\le1+(41/16)D^{-1/3}k^{2/3}$。给定 $D$ 的均值权上界为
$$
 \frac{1.846}{41\log2}
 \left(S^\dagger(D)U_{41}(D)+\frac{41}{16\cdot10321}R^\dagger(D)\right),
 \qquad U_{41}(D)=\frac{41\min(1,D/2^{40})}{\max(41,1+\lg D)} .       \tag{1812}
$$
用 $10321^3<2^{40}$，$R^\dagger$ 是 MAIN §3 中的乘数乘积，逐项上界 $S^\dagger(D) E(k^{2/3}\mid D)$。计 $C>4095$ 时，第一项中 $U_{41}$ 可换成 $1/4096$，第二项再除以 $256$，因为 $D^{-1/3}\min(K^{-1},D/2^{40})\le K^{-2/3}2^{-40/3}$。

完整模型在 $q\le2^{18}$ 的第一项重算 [MAIN (199)](MAIN.md)，反向网格 $0,\ldots,1200$ 每步 $1/10$，初值将 $38,37$ 分别换成 $41,40$，$a<400$ 处上整 $2^{20+a}$ 的十次方根，校准乘数、检查及位宽同 MAIN §2.1。低位指数为零或正以及两边同时正的递推不变。第二项仍用 MAIN (200)。对 $q>2^{18}$，(1812) 的两个系数都逐点不超过旧 (197)，可用 DAMP (241) 的 .012953644。只计 $q>2^{26}$ 时，在 DAMP 的第三个大段丢掉 $k=24,25$ 对第一项的顶层贡献，仍保留全部低位乘积，第二项的这个段仍用整个 $k=24,\ldots,27$。只计 $C>4095$ 时两项都用无位移的 MAIN (200)，第一项用 $u=v=s_\ell$。在每组内将两项的范数相加，不同组再作平方和。

### 2.2 一维递推

对 $h'=1,2$ 分别计算单行平方范数的一、二次矩。以下用 $b$ 代 $h'$。取 $\eta_q=\sum_M E\|Y_{M,q}\|^4$，$\tau_q=\sum_M E\|Y_{M,q}\|^2$，其中 $Y_{M,q}$ 为 $q$ 块投影。需要相同的量时，可以预先令不满足 $C>4095$ 或 $q>2^{26}$ 的行等于零，这两种限制分开使用。由 (1608) 及 $(16\cdot 2.73-41)^3>16$，
$$
         \Gamma^{2b}\le 1+(2.73)^{2b}D^{-2b/3}k^{4b/3}.
$$
所以把 (1809) 的 $b$ 次方和 (1811) 相乘时只需四列 $(b,\theta)=(1,0),(1,4/3),(2,0),(2,8/3)$。统一省去 $1.846/(41K\log2)$，正 $\theta$ 列再省去 $(2.73)^{2b}$。把 $D$ 扩到所有大于 1 的奇数，剩下
$$
 \sum_{P^+(D)=q} S^\dagger(D) \min(1,KD/2^{40})
       \left(\frac{\kappa_q I(r)}{D Q_p}\right)^b
                    D^{-\theta/2} E(k^\theta\mid D).                 \tag{1813}
$$

初值 $A_i=2^{-i/8}$，$0\le i\le 8(40-\lg K)$。对当前 $\ell$，以 $w=\lceil 8\lg\ell\rceil$，定义
$H_x A_i=\sum_{a\ge1}x^a A_{\max(0,i-aw)}$。取 $t=0$ 用于低位、$t=b$ 用于顶层。设
$$
 x=\ell^{-b-t-\theta/2},\quad y=x\ell^{\theta-1},\quad
 B_\ell=\frac{2(\ell^\theta-1)}{\ell+1}.
$$
由 (1810)，正次幂的贡献为
$$
       s_\ell\big\{H_x A+B_\ell(1+H_y)H_x A\big\}
             \begin{cases} I(\ell)^b&t=0,\\ \kappa_\ell^b&t=b.\end{cases}       \tag{1814}
$$
因为指数为 $a$ 时，后一项内分解为一段正长、后一段长度 $0,\ldots,a-1$。每个 $\ell$ 先收顶层在最大下标的值，再把低位项加到 $A$。位移向上取整，将初值移动到饱和格最多为 1，逐项给出 (1813) 上界。几何位移在 $i\le w$ 等于 $xA_0/(1-x)$，在 $i>w$ 为 $x(A_{i-w}+(H_x A)_{i-w})$。分母 $2^{112}$，逐步向上取整，三次、八次根均以整数比较。每个组保存各列总和与单个顶层的最大值，最后分别恢复系数并相加。

### 2.3 大素数

$\ell>Q_0=2^{18}$ 时对非负序列直接舍去所有位移造成的下降，亦即用低位乘积的总质量 $A_0$。四列的低位正项系数分别都至多 $2.01/\ell$，顶层至多
$$
       d/\ell^{b+1},\qquad d=1.001,\ .032,\ 1.001,\ .0005
$$
按 (1813) 的列序。验证时取 (1814) 相应的几何和，乘 $\ell^{1+t}$，在 $s_\ell/(1-x)$ 外剩下
$\ell^{1-b-\theta/2}$，若 $\theta>0$ 再加至多 $2\ell^{-b+\theta/2}/(1-y)$，最后乘 $2^b$ 或 1。均在 $\ell=Q_0$ 处达到上界。

由 (121)，每个窗 $2^l<\ell\le2^{l+1}$，$l\ge18$，低位乘积增长不超过 $\exp(2.3/l)$，因为 $2.01(1+1.62/16)<2.3$。本窗顶层系数和至多 $d/(l2^{lb})$，单项至多 $d/2^{l(b+1)}$。都乘上**包括本窗**的低位乘积上界。第一项以 $l=18$ 或 $26$ 起步，后一种从 $18$ 到 $26$ 先把全部低位乘子算入。此后和上界之比小于 $\exp(2.3/18)/2<.57$，单项上界也递减。指数函数按 [code/complement.py](code/complement.py) 作有理上整。

## 3. 从矩到概率

令 $T=\sum_q\tau_q,\ E_4=\sum_q\eta_q,\ D_2=\sum_q\tau_q^2$。组 $b$ 中以 $t_b$ 记 $\max_{q\in b}\tau_q$ 的上界，$m_b$ 记该组确定中心的范数上界。下述计算只用
$$
 D_2\le\sum_b t_b\sum_{q\in b}\tau_q,\qquad
 \sum_q\|m_q\|^2\tau_q\le\sum_b m_b^2 t_b,
$$
每个小组及合并后的 $q>2^{18}$ 分别入账。$m_q$ 在这两式中指 $m$ 的第 $q$ 块。

### 3.1 方差的两个界

$Z_i=Y_i-m_i$，$i$ 在有限段的所有 $M$ 上取值。置 $\Sigma_i=E Z_i Z_i^t$，$\Sigma=\sum_i\Sigma_i$。独立性与 $E Z_i=0$ 给出
$$
 E\|\xi\|^2\le T,\qquad
 \operatorname{Var}\|\xi\|^2
 =\sum_i\operatorname{Var}\|Z_i\|^2
                      +4\sum_{i<l}\operatorname{tr}(\Sigma_i\Sigma_l).
$$
含只出现一次的独立中心化因子的项为零，故亦只需四行独立。对第一项，在去掉常数 $\|m_i\|^2$ 后，因分量非负，
$$
 -\|m_i\|^2\le\|Y_i\|^2-2\langle Y_i,m_i\rangle\le\|Y_i\|^2 .
$$
故方差至多 $E\|Y_i\|^4+\|m_i\|^4\le2 E\|Y_i\|^4$。第二项不超过 $2\operatorname{tr}(\Sigma^2)$。令 $B=\sum_i E Y_iY_i^t$，则 $B-\Sigma=\sum_i m_i m_i^t$ 半正定。展开 $B^2$ 后新增项迹非负，因为 $\operatorname{tr}(\Sigma m_i m_i^t)=m_i^t\Sigma m_i\ge0$。每行仅落在一个 $q$，故 $B$ 分块对角，各块迹为 $\tau_q$。块矩阵半正定，每个非对角元的平方不超过两个对角元的积，故 $\operatorname{tr}(B^2)\le D_2$。

记 $V_0=2(E_4+D_2)$。由 $E\xi=0$ 及 $\Sigma\le B$ 有
$$
 \begin{split}
 \operatorname{Var}\|\xi\|^2 &\le V_0,\qquad
 E\mathfrak G_*\le T+\|m\|^2,\\
 \operatorname{Var}\mathfrak G_* &\le
       \left(\sqrt{V_0}+2\sqrt{\sum_b m_b^2 t_b}\right)^2 .           \tag{1815}
 \end{split}
$$
末式因 $\mathfrak G_*=\|\xi\|^2+2\langle m,\xi\rangle+\|m\|^2$，用平方均值三角不等式及每个 $B_q$ 的算子范数不超过其迹。

设 $E Z\le a$，方差 $\le b$。在 $Z>a+c$ 上用 $(Z-E Z+b/c)^2>(c+b/c)^2$，取期望即给 $b/(b+c^2)$ 的上界，$c>0$。下文的概率上界都用此式或对非负量直接以期望除以阈值。

### 3.2 无穷段

在 $j\ge256$，$(m,u,v)$ 为 (1784) 的指标。给定 $m\mid M$，两轴指标分别被 $u,v$ 整除的概率为 $1/(uv)$。因 $J_1(md)\le J_1(m)J_1(d)$ 及奇数上的
$$
 \sum_{d\le x}J_1(d)\le x\sum_{a\ {\rm odd}}\frac{\mu_{\rm ar}^2(a)}{a\varphi(a)}
                               <1.296x
$$
（把 $J_1(d)=\sum_{a\mid d}\mu_{\rm ar}^2(a)/\varphi(a)$ 展开，常数见 [HIGHDEGREE (1708)](HIGHDEGREE.md)），可得
$$
 E S_j^*(m;u,v)\le\frac{2.592}{uv\varphi(m)\log X}
          <\frac{7.5}{2j\,uv\varphi(m)},\qquad
 E R_*<7.5\cdot.0000000345=.00000025875.                           \tag{1816}
$$
第一式用了 $N>X$ 及 $M<X$，第二式对 [ABOVEWINDOW (1803)](ABOVEWINDOW.md) 的正权逐项使用。对任何截断均成立，取递增极限即可。若仅问 $R_*>c$，事件是递增有限截断超出 $c$ 的并，直接用统一上界。未将任何概率判断用于真实的高次数分裂差。

### 3.3 全表概率与真表的新充分输入

[bridgebound.txt](code/receipts/bridgebound.txt) 与 [bridgetrunc.txt](code/receipts/bridgetrunc.txt) 给出
$$
 \begin{gathered}
 \|m\|\le.066852305,\quad T\le .000083090377,\quad
 E_4\le1.17255366\cdot10^{-10},\quad D_2\le9.909471\cdot10^{-12},\\
 V_0\le2.54329673\cdot10^{-10},\qquad
 E\mathfrak G_*\le .004552321,\qquad
 \operatorname{Var}\mathfrak G_*\le3.176615\cdot10^{-9}.
 \end{gathered}
$$
组界与概率均由上整前的有理数计算。取半径 .09，得
$$
 \Pr(\mathfrak G_*>.0081)<.000252329,\qquad
 \boxed{\quad \Pr(\sqrt{\mathfrak G_*}+R_*>.094195)<.000315 .\quad} \tag{1817}
$$
第二式另加 $.00000025875/.004195$。只估中心化范数时，取 $a=.025925695,\ b=.001417$，由 (1815) 第一式与 (1816)，
$$
   \Pr(\|\xi\|>a\ \text{或}\ R_*>b)<.000915046 .
$$
因此给**真表**的另一项确定充分假设是
$$
 \boxed{\quad \|\xi^{\rm true}\|
       +10\sum_{j\ge256}\frac{X}{X-1}(\mathcal U_j^++\mathcal V_j^+)
                   \le .027342695.\quad}                            \tag{1818}
$$
确实 $.066852305+.027342695=.094195$，由三角不等式和 (1788) 即得 (12)。这里的中心是按 (1808) **精确定义的期望**，用上界 .066852305 时只替换范数。真表的 $\|\xi^{\rm true}\|$ 可按 [CALIBRATION (194)](CALIBRATION.md) 和 [CENTERING (190)](CENTERING.md) 展成有符号的加权分裂偏差。此处没有证明 (1818)，(1817) 也不给出关于真表的频率或置信度。

## 4. 原 importance sampling 漏掉的两段

本节的 $G_{\rm cut}^*$ 与 (1809) 同表，只取 $C\le4095,\ q\le99999989$。用以下方法估算真值与截断值在**随机表内部**的差，仍不涉及抽样次数。$q>99999989$ 的部分只与同组内的行配对，因此按 (1815) 对 $q>2^{26}$ 整组作上界。该组均值向量范数 $\le.001908804$，平方费用期望 $\le.000003661277$，方差 $\le1.3424\cdot10^{-17}$。以 .003 为半径，超过的概率小于 .000000471。

### 4.1 大 $C$ 要收两边交叉

在全范围内置 $U_i=Y_i\mathbf1_{C_i>4095}$、$Z_i'=Y_i-U_i$，零行两者都置零。$s_q=\sum_i E\|U_{i,q}\|^2$，$u=E\sum U_i$。用 $U$ 的组内最大 $s_q$ 上界 $s_b^+$，以及 $\|u\|$ 在该组的上界 $u_b$。全部 $C$ 超界引起的对角至多按期望 $\sum_q s_q$ 作 Markov。相应的异对为
$$
 O=2\sum_{i<l}H_{il},\qquad
 H_{il}=\langle U_i,Y_l\rangle+\langle Z_i',U_l\rangle .
$$
有
$$
 \begin{split}
 E O&\le2\langle u,m\rangle\le2\sum_b u_b m_b,\\
 \operatorname{Var} O&\le4\left(\sum_b(m_b^2s_b^++u_b^2t_b)
                                       +\sum_q s_q\tau_q\right).   \tag{1819}
 \end{split}
$$

为证方差，将 $H_{il}$ 依次减去给定 $i$、给定 $l$ 的两个条件均值并加回总均值，余项对任一单行条件均值为零。独立性使不同无序对的余项互相正交，且与所有单行项正交。每对余项的二次矩至多 $E H_{il}^2$。因同一行 $U_i$ 与 $Z_i'$ 不同时非零，$H_{il}^2$ 中两项不相乘，唯一可能配对的块要同 $q$。用块内 Cauchy，不同两行独立，所有 $i<l$ 的和至多 $\sum_q s_q\tau_q$。第 $i$ 行的一次项在减均值前为
$$
 2\big(\langle U_i,\sum_{l\ne i}m_l\rangle+
           \langle Z_i',\sum_{l\ne i}E U_l\rangle\big).
$$
同样利用不同时非零及各坐标非负，二次矩求和即给第一部分。交乘和 $\sum s_q\tau_q$ 在每组先用两种最大值乘另一列的总和，取小。

### 4.2 数值

$C>4095$ 各行的均值向量范数 $\le.000060004$，对角期望 $\le.000000136399$。异对期望 $\le.000005334207$，方差 $\le3.540819\cdot10^{-12}$。取对角阈值 .000109、异对阈值 .000091，合计超过 .0002 的概率小于 .001733616。再并入 $q$ 的尾项：
$$
   \boxed{\quad
       \Pr(\mathfrak G_*-G_{\rm cut}^*>.000209)<.001735 .
       \quad}                                                       \tag{1820}
$$
允许重复支付两个截断同时漏掉的同一对。这里不使用原批间 SE。若真实权重在少数共同阶聚集，(1817)、(1820) 都不能排除。

## 5. 核验及重放

从本目录使用 g++、GMP 和 Python 3 标准库。沿用 [DAMP §1.4](DAMP.md) 的两份大表及 [MAIN §4](MAIN.md) 的常数检查。bridgecenter 的 1201 阶格共 22999 行，CPU 445.84 秒，墙钟 1710.878 秒含编译及小表。小表 411 阶，用两个独立单轴位移核 30 个素数的输出。bridgevar 的两次定点递推 CPU 38.692、23.478 秒。对 32 种局部组合分别以有理区间逐次列出未饱和的幂，再对饱和段显式求和，检查每种的 19 个格。bridgetoy 将 $M$ 分别取四组四个小奇数，将留行概率改成 $1/3$，$D>1$，截断条件改成 $C>1$。枚举循环群中的全部有序元素对，合并相同向量后枚举 2749 种联合情形，直接核 (1815)、(1819) 的矩及不等式。

~~~sh
set -euo pipefail
bash code/bridgecenter.sh
for f in bridgecenter-small.csv bridgecenter.csv; do cmp ".work/$f" "code/receipts/$f"; done
python3 -I -B -S code/bridgevar.py | cmp - code/receipts/bridgevar.txt
python3 -I -B -S code/bridgevar.py 12 | cmp - code/receipts/bridgevar12.txt
for f in bridgetoy bridgebound bridgetrunc; do
  python3 -I -B -S "code/$f.py" | cmp - "code/receipts/$f.txt"
done
~~~
