# 所有代数点的匹配均值与两种梯度上界

用 [RATIONAL_HITS](RATIONAL_HITS.md) 开头的 $D,K=\ln D\ge10^8,\mathcal P,A,d_p,\theta_p,e_p,W$。此处对一般 Galois 稳定的有限环面点集 $\mathcal Z$ 作估计，**不要求**任何一个点有先验的幂关系。绝对对数高度用射影平面最大模。令
$$
 \begin{split}
  X&=\sum_{Z\in\mathcal Z}(1+h(Z)),\qquad X\le D^{1.02},\\
  \lambda_{p,j}(Z)&=\max\left(0,\min(e_p,v_p(Z_1-\theta_{p,1}^j),
                                       v_p(Z_2-\theta_{p,2}^j))\right),\\
  R(\mathcal Z)&=\sum_p\frac{\ln p}{d_p}
                       \sum_{j\bmod d_p}\sum_{Z\in\mathcal Z}\lambda_{p,j}(Z).
 \end{split}
$$
每个点在同一处至多有一个正项。先证明
$$
 \boxed{\quad R(\mathcal Z)\le
        2^{30}K^{20}\big(X^{4/5}+D^{1/8}X^{5/8}\big).\quad}       \tag{MH1}
$$
空表平凡。下文 $X$ 始终可取整张表的上界，而分开的两部分各自仍共轭稳定。

## 1. 两部分的真行合计（P-NTAIL-765 · PROVED）

### 1.1 有理幂乘扭点

这里需把 [RATIONAL_HITS](RATIONAL_HITS.md) 的标签数改成真行的精度。保留该文 §1 的 $a,b,f,f_0$ 记号。只要有命中，$b^2/16\le X\le D^{1.02}$，故 $b<p$。先看 $p\nmid f$。同一个 $a/b$ 的不同点若均满足 $p\nmid f$，则点之比为素于 $p$ 阶的扭点，所以不可能约化到同一位置。小参数部分对固定 $a,b,f_0$ 仍只付至多 $f_0$ 行，大参数部分每个轨道也只付至多 $f_0$ 行。各行每处精度最多 $e_p$。因此 (RH2) 原证取 $L=X^{1/3}$，再乘 $2/D$，这一部分在 $R$ 中至多
$$
               (48K^3+384K)X^{2/3}.
$$

若 $p\mid f$，该轨道至多在这一个素数上以这种方式命中，因为 $f_0$ 只含 3 和 5。命中时 $\xi=Z^b A^{-a}$ 的去 $p$ 部已等于 $\theta_p^{bj-a}$，而某轴的 $p$ 部是非平凡的 $p$ 幂根，与 1 之差赋值至多 $1/(p-1)$，见 P525 §1.2。因 $A$ 与 $\theta_p$ 一致至 $e_p\ge1$ 位，必有 $\lambda_{p,j}(Z)\le1/(p-1)$，否则逐坐标取整数幂和逆仍保持更高精度，矛盾。故总额至多 $2X/D$。这一步处理了许多不同代数点因分歧在同一标签重合的情形。

### 1.2 余下部分

设余下行数为 $n$，$Y(x)$ 如 [SHIFTED_HITS](SHIFTED_HITS.md) (SH3)，允许 $x>D$ 时仍用原积分定义。该部分对 $R$ 的贡献至多
$$
                           \frac2D\int_0^n Y(x)\,dx.
$$
这来自对每个 $t$ 把行数写成 $x$ 门槛的积分。置 $a=X^{4/5}\in[1,D]$。到 $a$ 用 $W\le3KD$，贡献至多 $6KX^{4/5}$。从 $a$ 到 $\min(n,D)$（空区间取零），依次用 (SH3) 的三项，贡献至多
$$
 2^{27}K^{20}X^2 a^{-3/2}
       +2^{20}K^5 D^{1/8}X^{5/8}
       +6K^2 X/\sqrt D .
$$
第一项用 $\int_a^\infty x^{-5/2}dx=(2/3)a^{-3/2}$，第二项用 $\int_0^n x^{-3/8}dx=(8/5)n^{5/8}$。若 $n>D$，尾段至多 $(2X/D)Y(D)$，依次至多
$$
           2^{27} K^{20}X^3/D^{5/2}
           +2^{19}K^5 X/D^{1/4}
           +6K^2 X/\sqrt D .
$$
因 $X^{11/5}\le D^{5/2}$ 且 $X^{1/5}\le D^{1/4}$，这些余项可按 $X^{4/5}$ 付费。合并即得 (MH1)。

## 2. 去掉最小的正精度，另计重数（P-NTAIL-766 · PROVED）

对每个 $p,j$，有
$$
                      \sum_{Z\in\mathcal Z}\lambda_{p,j}(Z)
                                 \in\mathbb Z_{\ge0}.             \tag{MH2}
$$
命中可以只到分数位，此处先对点求和。只读研究指出同一当地共轭轨道可付掉分数精度，下面直接用多项式证明。记 $\theta_p^j=(\zeta,\eta)$，二者均在 $\mathbb Q_p$ 内，取
$$
                P(T,V)=\prod_{Z\in\mathcal Z}
                         \big(T+(Z_1-\zeta)+V(Z_2-\eta)\big).
$$
先把 $\zeta,\eta$ 当作不定元，系数有理，代回后 $P\in\mathbb Q_p[T,V]$。令 $v(P)$ 为所有系数的最小赋值。由 Gauss 乘法性，
$$
               v(P(p^{e_p}T,V))-v(P(T,V))
                         =\sum_Z\lambda_{p,j}(Z).
$$
左侧为整数，得证。因此至少有一个真点命中的不同标签数按 $\ln p/d_p$ 求和也至多 (MH1)。

若每点有在共轭下不变的正整数长度 $l_Z$，此段改用 $X=\sum l_Z(1+h(Z))\le D^{1.02}$。则
$$
 \boxed{\quad
   \sum_p\frac{\ln p}{d_p}\sum_j
    \min\left(e_p,\sum_Z l_Z\lambda_{p,j}(Z)\right)
       \le 2^{34}K^{20}\big(X^{5/6}+D^{1/8}X^{11/16}\big).
       \quad}                                                      \tag{MH3}
$$
取 $L=\lfloor X^{1/6}\rfloor$。长度大于 $L$ 的点至多 $X^{5/6}$ 个，逐点按一个标签付足 $e_p$ 也至多 $6K X^{5/6}$。短点拆为 $l_Z\ge i$ 的各层，$1\le i\le L$，每层用 (MH1)，参数至多 $X/i$。由
$\sum_{i\le L}i^{-4/5}\le5 L^{1/5}$ 和 $\sum_{i\le L}i^{-5/8}\le3L^{3/8}$ 得 (MH3)。有重合点时可先加长度，或为放宽上界让长层在短层中再付一份。这里不将总精度的截断和积分擅自交换。

## 3. 梯度的两个改进（P-NTAIL-767 · PROVED）

恢复 [GRADIENT_AVERAGE](GRADIENT_AVERAGE.md) (GA0) 的记号及 $K\ge10^{60}$，$\tau_{p,j}$ 在表内为短式最小方向读数赋值对单位方向的上确界，表外用短式求值，均截到 $e_p$，再对 $\mathcal U$ 的扭转取最大值。则
$$
 \boxed{\begin{split}
   \sum_p\frac{\ln p}{d_p}\sum_{j\bmod d_p}\mathbf1_{\tau_{p,j}>0}
                                             &\le D^{.809},\\
   \sum_p\frac{\ln p}{d_p}\sum_{j\bmod d_p}\tau_{p,j}
                                             &\le D^{.843}.
 \end{split}}                                                      \tag{MH4}
$$

先按 [LOCAL_LEVELS](LOCAL_LEVELS.md) §3 剔除某本原角色长度乘阶小于 $D^{1/4}$ 的素数，费用至多 $216 K^2D^{.75}$。对 (GA2) 的附加方案用 (LB1)，$M=T$，度数 $b\le D^{.002}$。逐个扭转付约化曲线损失，由 (LL3) 证明的比例界，费用至多
$$
                  10 D^{.009}D^{.002}D^{-1/4}W
                        \le30K D^{.761}.
$$
用附加方案中的所有环面点，逐个 $\epsilon\in\mathcal U$ 作逆扭转，取并得新表 $\mathcal Z'$，重合点的长度相加。它 Galois 稳定，含重数参数
$$
 X\le D^{.009}(2D^{1.001}+DK^{1/3})\le D^{1.011}.
$$
若某个扭转同处的总长度大于 $T$，直接删掉这个标签。每个 $p$ 至多有 $X/T$ 个这样的标签，费用至多 $6K X/T$。

余下的位置，在 (GA4) 的证明中同处长度上限可用 $T$ 代替 $D^{.018}$，因为 (LB2) 的次数至多 $3T$，再乘 (LL3) 后的 $3T$ 次探针足够。于是
$$
 \tau_{p,j}
   \le \max_{\epsilon\in\mathcal U}m_{\epsilon\theta_p^j}
         +\min\Big(e_p,\sum_{Z\in\mathcal Z'}l_Z\lambda_{p,j}(Z)\Big).
$$
第一个量是非负整数，按 [LOCAL_LEVELS](LOCAL_LEVELS.md) (LL5) 合计至多 $960K^{1/3}D^{.509}$。第二个量由 (MH3) 支付。只问是否为正时，第二项只须有一个点命中，改用 (MH2) 和无重数的 (MH1)。所有剔除步骤仍用完整的 $e_p$ 支付。两种主项的指数分别至多
$$
 \max(.8\cdot1.011,\ .125+.625\cdot1.011)=.8088,\qquad
 \max(5\cdot1.011/6,\ .125+11\cdot1.011/16)=.8425 .
$$
用 $.0002K>40\ln K+100$ 同时吸收全部系数，得 (MH4)。

**所需的传播。** 例如若 $W\ge D/K^{1/20}$，而对每个 $p$ 有至少 $D^{.85}$ 个不同标签达到 $e_p$，则第二式给 $W\le D^{.993}$，矛盾。若直接估 $\sum_p\ln p$，每处至少 $D^{.82}$ 个不同标签有正损失即可推出 $\sum_p\ln p\le D^{.989}$。后一说法不能直接用于任意高重的 $W$。仍只对很短的幂段知道下界，见 (GA1) 后的证明。

## 4. 核查

本目录 `python3 -I -B -S code/mean_hits.py`。检查 192 个有分母和分数赋值的 Gauss 范数乘积（366 个分数贡献），315 个真实同余、9 个分歧指数的比较、780 个总精度先截后分层的不等式与 18 个指数余量。行数尾界的数值见 P753 和 P764。未使用 parity 或固定、先前 targets 的特殊选择；没有改变 P-z0、P-proj。此文仍是 D-ARITH 子结果，未得到 T。
