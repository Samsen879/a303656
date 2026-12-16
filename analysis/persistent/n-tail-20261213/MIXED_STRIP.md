# 混合周期中小 Mahler 量的次数下限

本篇用 [弧并](GROUP_ARCS.md) 估计近临界的混合周期。允许任意重数的消失式。按每份重数的 Mahler 对数不超过 $D^{1/4}-1$ 时，排除周期的算术费用可求和；在其余有大 gcd 的周期上，**所需次数**比 $D^{3/5}/H^{1/5}$ 还大一个显式增长的因子。这里必须同时比较相邻周期的次数和高度。没有假定高度本身随次数增加。

## 1. 选择唯一因子（P-NTAIL-862 · PROVED）

用 [P843](DEGREE_DESCENT.md) 的 $D_p,P_D,z_D$，即 $D_p=[h_p,g_p]$，$P_D$ 是 $p>5,\ p\equiv3\bmod4,\ D_p=D$ 的准确阶素数幂之积，指数为两底数在该阶的最小赋值，
$z_D=\ln P_D/(D\ln25)$。取整数 $K\ge3^{16}$，$b=\log_3 K$，$0\le\eta\le1/1000$，
$$
       3^K\le D<3^{2K},\qquad z_D\ge K^{-3},\qquad
                   R=K^{35}\cdot 3^{2\eta K}.
$$
称这样的 $D$ 有见证，若对 $A=(9,25)$，有正整数 $m$、非零整式 $P$、实数 $\rho,H\ge1$ 满足
$$
 \deg P\le m\rho,\quad \operatorname{ord}_{A^D}P\ge m,\qquad
 1+h_0(P)/m\le H\le D^{1/4},\quad \rho^5 H\le D^{3+\eta}.        \tag{MS1}
$$
有见证时，取 [P849](MAHLER_BRANCH.md) 的唯一因子 $C$。它过 $A^D$ 且在那里光滑，绝对不可约，支撑差秩二。按 (GA1) 记 $e,h,s,T=1+h+\ln(2e)$，则
$$
 \boxed{\begin{split}
     D^{.257}&\le e\le D^{.601},\qquad h\le4H,\qquad
               Q=e^5 T/D^3,\\
     K^{-30}&\le Q\le K^3D^\eta,\qquad
                        s\le K^{30}Q\le R .
 \end{split}}                                                    \tag{MS2}
$$
$Q$ 只在本篇作归一化次数的量，不指揭示的坐标群。

**证明。** 起点给 $K^{1000}<3^{K/1000}$，因 $1000\cdot16<3^{16}/1000$ 且 $b/K$ 递减；$1+\ln D<3K$。有 $\rho\le D^{.6002}$，于是 $D>1000\rho(H+\ln(8\rho))$，可用 P849，得 $e\le4\rho\le D^{.601},h\le4H$。由 [P417 (F39)](FIXED_LOGS.md)，
$$
                D\le 10^{61} e^{32/11}(1+h)
                    \le5\cdot10^{61} e^{32/11}D^{1/4}.
$$
因为 $(3/4-.257\cdot32/11)\ln D > \ln(5\cdot10^{61})$，这给第一次数下界。另有 $T\le K^2 H\le D^{.251}$，故 $e/T\ge D^{.006}$ 和 $Q\le4^5 K^2 D^\eta\le K^3D^\eta$。

用 [P861 (GA2)](GROUP_ARCS.md) 中 $v=K^3$，整个 gcd 的对数至少 $D/v$。第一项不成立，因 $e/T>20000^3 K^9$。由 $1+\ln(e/T)<4K$ 得
$$
       1\le \min(s,\sqrt{e/T})
           \le 10^{57} K^{18}(4K)^3 Q\le K^{30} Q.
$$
右端至多 $K^{33}D^\eta\le R<D^{.003}\le\sqrt{e/T}$。这给完整的 $s$ 界。

## 2. 同一小格内只有一条窄区间（P-NTAIL-863 · PROVED）

取两个有见证的周期 $D_i$，给定的见证可以无关。假设
$$
       D_1\ge D_2,\qquad L=(D_1,D_2),\qquad
                    t_i=D_i/L\le3^{K/100}.
$$
那么
$$
 \boxed{\quad
       D_1/D_2\le K^{90}\sqrt{Q_1 Q_2^5}\le R^3 .
       \quad}                                                    \tag{MS3}
$$
至此不要求 $D_i$ 光滑，也不要求两见证有接近的次数。

**证明。** 按 [P409 (C30)](CURVE_MASS.md)，取 $C_i(X^{t_i},Y^{t_i})$ 经过 $A^L$ 的绝对不可约分量，取本原整式。P849 已验证 (C30) 的前提。两分量相同到符号。事实上 $L\ge3^{.99K}$，$D_i\le L^{100/99}$，所取分量次数 $\le t_i e_i\le L^{.62}$，Mahler 对数 $\le h_i\le L^{.26}$。若不同，由 (MB3) 有
$$
       2 L\ln 9\le 2 L^{.62}\big(\ln(2L^{.62})+4L^{.26}\big)< L
$$
（起点给 $10^3(1+\ln L)< L^{.1}$），矛盾。

记同一分量为 $C_*$，次数、Mahler 对数为 $e_*,h_*$，$u_i$ 为其稳定子中两轴都是 $t_i$ 次单位根的元素数。由 [P844 (DD6)](DEGREE_DESCENT.md) 的分量和旋转证明，
$$
             e_i=t_i e_*/u_i,\qquad
             h_i=t_i^2 h_*/u_i,\qquad u_1\le s_2.
$$
末式因为按 $t_2$ 次幂把第一个稳定子单射到 $C_2$ 的稳定子，$(t_1,t_2)=1$。这里只用该代数步骤，前面的判别式已单独证明元相同，不另需 (DD3)。

现在 $e_2\le u_1 e_1$，$h_2\le u_1 h_1$。无论 $h_*$ 多小都有 $T_2\le u_1 T_1$，因为 $\ln u_1\le u_1-1$。所以
$$
         \frac{Q_1}{Q_2}=
        \left(\frac{t_1}{t_2}\right)^2
            \left(\frac{u_2}{u_1}\right)^5\frac{T_1}{T_2}
               \ \ge\ \frac{(D_1/D_2)^2}{u_1^6}.
$$
用 $u_1\le K^{30}Q_2$ 得 (MS3)。该式中 $Q_1 Q_2^5$ 的不对称性来自 $D_1$ 较大，不能凭直觉认为 $e_1$ 一定较大。

## 3. 可求和的例外（P-NTAIL-864 · PROVED）

令 $\mathcal M_{K,\eta}$ 为 §1 有见证且 $D=3^a5^c$ 的周期，$a,c\ge0$ 为整数。则
$$
 \boxed{\begin{split}
  \#\mathcal M_{K,\eta}&\le10^9 K(b+\eta K),\\
  \sum_{\substack{p>5,\ p\equiv3\bmod4\\D_p\in\mathcal M_{K,\eta}}}
       \frac1{D_p}&\le2\cdot10^9 \sqrt{b/K+\eta}.
 \end{split}}                                                    \tag{MS4}
$$
令 $K=2^j,\ b_j=\log_3(2^j)$，对每个 $J\ge26$，
$$
      \sum_{j\ge J}\ \
      \sum_{\substack{p>5,\ p\equiv3\bmod4\\
                       D_p\in\mathcal M_{2^j,b_j^{-4}}}}
                        \frac1{D_p}\le \frac{2\cdot10^{10}}{J-1}. \tag{MS5}
$$
换言之，除去这份可求和费用，若 $z_D\ge K^{-3}$，则对全部 $\rho,H,m,P$ 如 (MS1) 最后一项之前，必须有
$$
                        \rho>D^{(3+1/b^4)/5}H^{-1/5}.
$$
这里 $b=b_j$，所得增长不以未知起点为条件。小质量 $z_D<K^{-3}$ 的所有光滑周期在单段也只付至多 $27/K^2$ 的 $\sum_p1/D_p$，用 $(2K+1)^2$ 个指数对和 $\ln p>\ln D$ 即可。

**证明。** 按 $(a,c)$ 将 $[0,2K]^2$ 划成边长 $K/300$ 的半开方格，至多 $601^2$ 个。同一格有 $t_i\le3^{K/100}$，因为 $1+\log_3 5<3$。故在每一格的入选集合内，$\log_3 D$ 只占长度至多 $3\log_3 R$ 的区间。固定 $a$ 时至多 $1+3\log_3 R$ 个 $c$。于是
$$
    \#\mathcal M_{K,\eta}\le601^2(2K+1)(1+105b+6\eta K)
                            \le10^9 K(b+\eta K).
$$
[P457 (U6)](ANGULAR_RANK.md) 取 $m=s=2$ 和方向模 1，允许这些素数幂，给 $\sum_D z_D^2<13000^2$，同 [P846](DEGREE_DESCENT.md) 的计价。因 $p>D_p$，乘 $3/K$ 再用 Cauchy 得第二式。$j\ge26$ 时 $j/2<b_j<j,\ b_j>16,\ b_j^5<2^j$，最后一式由 $26^5<2^{26}$ 后按相邻比值即可。故 $\eta=b_j^{-4}<1/1000$，每段费用 $\le2\cdot10^9\sqrt2/b_j^2$。这里若只用 $b_j>j/2$ 会给 $8\sqrt2\cdot10^9/j^2$，也已小于 $2\cdot10^{10}/j^2$，积分即得 (MS5)。

## 4. 检验及界线

在本目录运行
```sh
OPENBLAS_NUM_THREADS=1 python3 -I -B code/mixed_strip.py
```
按真幂点生成 72 个像，168 对互素幂拉回，其中 18 对较大周期对应**较小次数**。另核 672 次高度与次数比的代数测试，含 $h_*=0$ 的人为输入。4652 个小格核实按一侧固定计数，5 个起点作常数检查，675 个倍增段查求和。程序的近似对数用有理外向区间，证明不依赖抽样。

条件只用真实周期和底数，对所有 parity、任意固定 targets 和全部先前 targets 均不改变。P-z0 不删线，P-proj 未涉及历史投影。§3 只支付 $\sum_p1/D_p$，没有把它当作 T 的二阶费用，也没有得到**缺少这种曲线**时的一阶质量界。
