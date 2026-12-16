# 利用单位根的逆幂传递梯度，完整分支过滤的界限

[ANCHOR_SMITH](ANCHOR_SMITH.md) §1 的 $D,q,a,b,f_p,e_p,\mathcal P,W$ 保持，以下无须 $p_0$ 或 $L$，写 $A=(a,b)$。只要 $f_p$ 确为两坐标的共同阶、$e_p=\min(v_p(a^{f_p}-1),v_p(b^{f_p}-1))$，本篇也不要求这些阶只含 3、5。在每个 $p$ 取唯一的 $f_p$ 次单位根对 $\theta_p\equiv A\bmod p^{e_p}$，$\Theta$ 为这些点的完整共轭轨道并集，$I$ 为全表消失的普通整多项式。下文 $\theta^{1/m}$ 在扭点群中取与阶互素的幂的逆，不表示所有 $m^2$ 个根。

## 1. 分支及匹配的范数（P-NTAIL-722 · PROVED）

设 $n$ 为正奇数，$(n,q)=1$，对所有 $p$ 有 $(n,p f_p)=1$。对非零整多项式 $F$，定义
$$
       B_n(F)=n^2\ln\|F\|_1+n q\ln25\,\deg F,
                 \qquad D_i=X_i\partial_{X_i},\quad(X_1,X_2)=(X,Y).
$$
$A^{1/n}$ 取正实根。它的 $n^2$ 个扭转 $\epsilon A^{1/n}$，$\epsilon\in\mu_n^2$，恰为同一组有理共轭。确实在 $\mathbb Q(\mu_n)$ 上用 [ZEROSETS](ZEROSETS.md) §1.1 的初等奇次 Kummer 论证，任一给定开方所得的正实数若在分圆域中，其生成域是实的 Galois 域，全部共轭均为实数。正负实数之中给定非零有理数的奇次根唯一，故此数为有理数。若两轴扭转群是 $(\mathbb Z/n)^2$ 的真子群，取其非平凡消去字符，就有 $(9^{qu}25^{qv})^{1/n}$ 为有理数。取 3、5 赋值给 $n\mid u,v$，矛盾。这只用 P98 的代数部分。

若 $F(A^{1/n})\ne0$，则
$$
 \sum_{p\in\mathcal P}\ln p\sum_{\epsilon\in\mu_n^2}
             v_p F(\epsilon\,\widetilde A_{n,p})\le B_n(F),      \tag{CT1}
$$
$\widetilde A_{n,p}$ 是 $A$ 在 $\mathbb Z_p$ 上约为 $\theta_p^{1/n}$ 的逐轴 $n$ 次根，它与该扭点同余模 $p^{e_p}$。逐位提升可行，因为导数为单位。其它根在代数闭包中取，统一 $v_p(p)=1$。左侧来自同一个非零整数范数，各复嵌入绝对值至多 $\|F\|_1 25^{q\deg F/n}$。特别地
$$
                 P\in I,\quad B_n(P)<W
             \quad\Longrightarrow\quad P(A^{1/n})=0 .             \tag{CT2}
$$
对任意一处写 $\Delta_p=(A-\theta_p)/p^{e_p}$。若 $P$ 满足 (CT2)，还得到
$$
       \sum_i \frac{\Delta_{p,i}}{\theta_{p,i}}
                   D_iP(\theta_p^{1/n})\equiv0\bmod p^{e_p}.       \tag{CT3}
$$
因为 $\widetilde A_{n,p,i}/(\theta_{p,i}^{1/n})$ 模 $p^{2e_p}$ 等于
$1+p^{e_p}\Delta_{p,i}/(n\theta_{p,i})$。用两个已知零点之间的 Taylor 展开，除去 $p^{e_p}/n$ 即得。向量 $\Delta_p$ 至少一项为单位，否则 $e_p$ 不准确。

## 2. 从一个分支传到下一步（P-NTAIL-723 · PROVED）

设 $n=rt$ 如 §1，$t>1$。定义 Cartier 投影
$$
     \mathcal C_t\Big(\sum c_{ij} X^i Y^j\Big)=
                    \sum_{i,j}c_{ti,tj}X^iY^j.
$$
取非零整式 $J$，假设对所有 $\theta\in\Theta$ 及所有非平凡 $\epsilon\in\mu_t^2$，$J$ 在 $\epsilon\theta$ 至少 $u$ 重，$u\ge1$。则对每个 $P\in I$，
$$
 Q=\mathcal C_t(JP)\in I,\qquad
 Q(Z^t)=t^{-2}\sum_{\epsilon\in\mu_t^2}J(\epsilon Z)P(\epsilon Z).
                                                                    \tag{CT4}
$$
恒等式逐单项式求和；每个 $\theta\in\Theta$ 可写成另一表点的 $t$ 次幂，因为 $t$ 与各阶互素。若 $u\ge2$，则
$$
                    D_i Q(\theta^t)=t^{-3} J(\theta) D_i P(\theta).
                                                                    \tag{CT5}
$$
非本支的一阶导数为零，本支上 $P(\theta)=0$。因此若 (CT3) 已对 $Q$ 和 $r$ 成立且 $J(\theta_p^{1/n})$ 为单位，则 (CT3) 对 $P$ 和 $n$ 也成立，即使 $P(A^{1/n})$ 是否为零未知。典型构造为把沿非本支消失的式子平方。若 $u=1$ 只给出 (CT4)，(CT5) 通常有额外项。

## 3. 在同一套次数与系数估计下的障碍（P-NTAIL-724 · NEGATIVE STRUCTURAL）

若 $J$ 在某颗 $p$ 所对应的 $\theta_p^{1/n}$ 处有单位值，则 $J(A^{1/n})\ne0$，否则所有共轭也为零。此时
$$
                   B_n(J)\ge u(t^2-1)W.                          \tag{CT6}
$$
对每个 $p$，(CT1) 中至少 $t^2-1$ 个分支（只取 $\epsilon\in\mu_t^2\setminus\{1\}$）各给 $u e_p$，所以成立。不同 $p$ 所用的本支可以不同。

通常由次数和一范数先估
$$
 B_r(\mathcal C_t(JP))\le
           \frac{B_n(J)+B_n(P)}{t^2}.                             \tag{CT7}
$$
这是非零输出时的式子，零输出可用左侧 $-\infty$。若要以右边 $<W$ 来保证 (CT2) 的上一步，则 $u=1$ 时已经要求 $B_n(P)<W$；$u\ge2$ 时任何有效的 $J$ 都做不到。只读反查指出单独取 $A^{1/t}$ 强迫整轨共轭消失，我将其对任意奇层 $r$ 及任意允许的 $q$ 合并为 (CT6)–(CT7)。特别地，逐次扩散时不能只数每个共轭轨道平均有几处坏分支，起始几层可以恰好全坏。

**适用边界。** 这里只排除用 (CT7) 右边支付的全分支过滤。若只用少数余类、实际投影有额外抵消、用不同的算术量证明 (CT3)，或允许更高阶的输入信息，均须另查。偶次分支和 $n$ 与 $2q$ 不互素时也没有沿用 (CT6)。

## 4. 只用部分余类的价格（P-NTAIL-725 · PROVED）

设 $\varnothing\ne S\subseteq[0,t)^2\cap\mathbb Z^2$，$s=|S|$。以 $Z^\alpha$ 记双变量单项式。定义
$$
 \tau(S)=\max_{0\ne c\in\mathbb C^S}
      \#\{\epsilon\in\mu_t^2:\ \sum_{\alpha\in S}
                               c_\alpha \epsilon^{-\alpha}=0\}.
$$
字符正交给 $\tau<t^2$，线性消元给 $\tau\ge s-1$。若 $S$ 含一个循环等差列 $\alpha_0+jv$，$0\le j<l\le t$，$v$ 的模 $t$ 阶为 $t$，则
$$
                        \tau(S)\ge t(l-1).                         \tag{CT8}
$$
仅沿此列取系数，使之为单变量 $\epsilon^{-v}$ 上有 $l-1$ 个不同指定单位根的首一多项式即可。每个根对应 $t$ 个点。

给每个 $\alpha\in S$ 一个整数多项式 $J_\alpha$，固定 $\beta\in S$。假设在每个 $\theta\in\Theta$ 上
$$
                Z^{-\alpha}J_\alpha(Z^t)-
                Z^{-\beta}J_\beta(Z^t)
             \quad\text{消失到至少 }u\text{ 阶},                  \tag{CT9}
$$
$u\ge1$，并且 $J_\beta(A^{1/r})\ne0$。设所有 $J_\alpha$ 的一范数至多 $e^h$，次数至多 $T$。则
$$
       \boxed{\quad r^2 h+rqT\ln25\ \ge\
       \frac{u\tau(S)}{t^2}W-r^2\ln(s!)-2rq\ln25.\quad}            \tag{CT10}
$$

**证明。** 在给出 $\tau(S)$ 个零的 Fourier 行中选独立的极大子集。取其秩加一列（使列秩不降），用带符号最大子式作非零核向量，其余列补零。得到的 $c_\alpha$ 是 $\mathbb Q(\mu_t)$ 的代数整数，所有复嵌入下 $\sum|c_\alpha|\le s!$。秩为零时取一个单位向量。所有共轭系数各自仍至少给 $\tau(S)$ 个零，因为 Galois 仅置换 $\epsilon$。

置 $\gamma=(t-1,t-1)$，在 $\mathbb Q(\mu_n)$ 上取
$$
                  H(Z)=\sum_{\alpha\in S}c_\alpha
                                 Z^{\gamma-\alpha}J_\alpha(Z^t) .
$$
若某个 $J_\alpha(A^{1/r})=0$，在各 $p$ 的 $\widetilde A_{n,p}$ 代入 (CT9)，给 $v_pJ_\beta(\widetilde A_{r,p})\ge ue_p$，所以 (CT1) 已给更强的 $B_r(J_\beta)\ge uW$。否则 $H(A^{1/n})\ne0$，因为在 $\mathbb Q(\mu_n,A^{1/r})$ 上，$t^2$ 个余类单项式线性无关。确实 §1 的全体扭转群中仍保留 $\mu_t^2$ 固定这个域，可用字符和逐项抽出。

对每个系数嵌入以及每颗 $p$，在 $Z=\epsilon\theta_p^{1/n}$ 处，(CT9) 使 $H$ 在那 $\tau(S)$ 个分支上至少 $u$ 重。具体地令 $Z=\epsilon Z'$，$\epsilon^t=1$，提出 $Z^\gamma$ 后把每个 $Z'^{-\alpha}J_\alpha(Z'^t)$ 换成 $\beta$ 的同类式；误差至少 $u$ 重，主项乘数按定义为零。因而在 $\epsilon\widetilde A_{n,p}$ 上赋值至少 $u e_p$。在 $\mathbb Q(\mu_n,A^{1/n})$ 上对 $H(A^{1/n})$ 用范数，按 $\mathbb Q(\mu_n)$ 的次数除回，得到
$$
           u\tau(S) W\le n^2(h+\ln(s!))+nq(2t+tT)\ln25 .
$$
次数除以 $t^2$ 后正是 (CT10)。计算范数时在每个系数嵌入下同时使用 $n^2$ 个根；在模 $p$ 处用包含这些代数整数的非分歧扩张或代数闭包即可，不需 $p$ 在整个系数域分裂。

对支持于这些余类的
$P(Z)=\sum_{\alpha\in S}Z^\alpha P_\alpha(Z^t)$，
用 $Q=\sum J_\alpha P_\alpha$，则 $Q(Z^t)$ 与 $Z^{-\beta} J_\beta(Z^t)P(Z)$ 在每个 $\theta$ 有相同的 $u$ 阶截断（总次 $<u$）。因此 $P\in I$ 时 $Q\in I$，$u\ge2$ 时可以按 (CT5) 同样传递梯度，只须乘子非零模 $p$。通常对非零输出有
$$
        B_r(Q)\le r^2h+rqT\ln25+B_n(P)/t^2 .
$$
若用这个右端 $<W$ 且欲处理 $B_n(P)\ge W$，则必须
$$
        (u\tau(S)-t^2+1)W/t^2 < r^2\ln(s!)+2rq\ln25 .            \tag{CT11}
$$
例如 $u=2$，$l\ge(t+3)/2$ 时，(CT8) 使左端至少 $W/t$。这要求看实际参数中的余项，不能一律当作矛盾。对 $s=2$ 和大的 $t$，(CT11) 仍可有很宽的空间。

## 5. 数值及限制

本目录 `python3 -I -B -S code/cartier_cover.py`，用 fibrekit 的阶。在压缩前后的素数幂群取
$J=(\sum_{i<t} X^{fi}\sum_{j<t}Y^{fj})^2$，
81 个模素数梯度检验（含偶次投影，单验 (CT4)–(CT5)），88 个奇次实际范数检验，44 次两余类检查。108 次价格边界检查。168 组线性字符上核 (CT8)，其中 84 个长列。另用 237 次模真根和低次乘积检查，检验不把模意义下的乘幂当作有理恒等式。

全部结论都是原生公共阶的算术，(CT1) 中每颗的提升先于任何目标的选择。没有改变 P-z0、P-proj 或给任何先前历史添加随机性。
