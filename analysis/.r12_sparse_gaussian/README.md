# Sparse actual Gaussian error with private order factors

**可以用单素数画像和成对条件阶数界认证实际窗口误差，无需建立全模数组。** 在 $X=2^{17}$ 的真实 3/5 窗口上，我测试了 $q=16632$ 和 $q=577864072056362472$。后者的稀疏证书在 $r=11$ 切片给出
$
D_{X,11}(q)\in[1.271913323626,\ 1.271974972306].
$
两状态精确乘积分解独立给出 $[1.271944151133,\ 1.271944151134]$。两条计算使用同一真实 $G_X$，保留有序、有符号的平方表示、零余量和指数标签重数。

### 稀疏误差界

设 $q=m\prod_{p\in P}p$，其中 $P$ 是有限集，由与 $m$ 互素且均不同于 $3,5$ 的惯性素数组成。每个新增素数只取一次幂。令 $\lambda=3^U+5^V$ 表示共同指数在各相关模数上的最终周期标签。记 $\nu_m(t)=m^{-1}\#\{x,y\bmod m:x^2+y^2=t\}$，并设
$
H_0(n)=\mathbb E_\lambda\nu_m(n-\lambda),\qquad
I_p(n)=\mathbb E_\lambda\bigl[\nu_m(n-\lambda)\mathbf1_{\lambda\equiv n\bmod p}\bigr].
$
计算 $I_p$ 只需模 $mp$ 的共同指数法则，或下述条件分解。它也可由 $I_p=(1+1/p)H_0-H_{mp}$ 得到。整模画像及实际误差采用项目中的定义。[#208 固定版本](https://github.com/Samsen879/a303656/blob/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile/README.md) · [#374 实际切片误差](https://github.com/Samsen879/a303656/blob/a0247aca327a327150169d6fefac1d7e8fad4c0a/analysis/.r12_finite_x_transfer/TRANSFER.md)

写 $o_A(b)$ 为底数 $A$ 在模 $b$ 的**最终**周期长度，并定义
$
k(p\mid b)=\max_{A\in\{3,5\}}
\frac{\operatorname{ord}_p(A)}{\gcd(\operatorname{ord}_p(A),o_A(b))}.
$
固定两个指数在模 $b$ 上的完整相位后，自由轨道较长的一轴有 $k(p\mid b)$ 个等概率且不同的值。再固定另一轴，命中目标至多需要其中一个值。由此，若 $I_{ps}$ 是同时命中 $p,s$ 的相同加权量，则逐目标有
$
I_{ps}\le
\min\left\{\frac{I_p}{k(s\mid mp)},\frac{I_s}{k(p\mid ms)}\right\}.
$
证明中先冻结完整的 $mp$ 或 $ms$ 指数相位，所以已发生的命中及核心范数权重都是固定量。

令 $P_+=\prod_{p\in P}(1+1/p)$、$\alpha_p=p/(p+1)$。惯性素数的范数核是 $1+1/p-\mathbf1_{p\mid n-\lambda}$。对同一标签的核乘积使用前两阶 Bonferroni 不等式，然后对标签平均，得到
$
\begin{aligned}
L(n)&=P_+\left(H_0(n)-\sum_p\alpha_p I_p(n)\right),\\
0\le H_q(n)-L(n)&\le
 P_+\sum_{p<s}\alpha_p\alpha_s
 \min\left\{\frac{I_p(n)}{k(s\mid mp)},\frac{I_s(n)}{k(p\mid ms)}\right\}.
\end{aligned}
$
这个包络逐目标成立。由 $I_p\le H_0/k(p\mid m)$ 还可得到统一界 $\delta H_0$。大模数对照中，$\delta<0.000027287377$。

若需要原始分母截断，保留只涉及至多一个新增素数的分量等于 $H_0+\sum_p(H_{mp}-H_0)$。它与 $L$ 的差可由同一个单素数表精确算出，故同一包络也认证这项截断的余量。

### 实际交叉项和大模数核验

在模 $216$ 的固定切片且 $216\mid m$ 时，单素数项沿切片的周期整除 $mp/216$。因此 $G_X I_p$ 用单行余类统计相乘，$I_pI_s$ 用成对余类的**实际出现次数**相乘。例如本次 $m=216$，设 $n=r+216j$、$j_0\le j\le j_1$，则模 $ps$ 地址 $a$ 的权重恰为
$
\left\lfloor\frac{j_1-a}{ps}\right\rfloor-
\left\lfloor\frac{j_0-1-a}{ps}\right\rfloor.
$
也可以直接沿窗口流式评价逐点包络。两种算法都无需全模数组。对 $p=7,s=11,r=11$，实际窗口中 $(I_7-H_0/7)(I_{11}-H_0/11)$ 的均值在 $[1281083,1281084]/10^{12}$ 内，尽管其均匀余类均值为零。代码对照了直接求和与成对余类计数。

大模数核验使用 $P=\{1019,1187,1283,1307,1319\}$。各 $p=2\ell_p+1$ 的 $\ell_p$ 是互异素数，且不整除核心周期 $2,18$。实测 $\operatorname{ord}_p(3)=\operatorname{ord}_p(25)=\ell_p$。冻结两个完整核心相位后，各行的私有指数坐标由 CRT 独立。每个局部表只需要知道 $5$ 指数的奇偶性 $e$，所以完整画像精确为
$
H_q(n)=\sum_{e=0}^1 C_e(n\bmod216)
       \prod_{p\in P}\bigl(1+1/p-h_{p,e}(n\bmod p)\bigr).
$
其中 $C_e$ 已包含该奇偶性的权重，$h_{p,e}$ 是条件标签命中率。一般地，只要冻结的两轴周期分别覆盖核心周期，且各轴剩余的局部阶数在行间两两互素，就能用同样的条件乘积；每轴冻结每个素因子在局部阶数中的第二大幂次已经足够。这给出一条可检查的乘积分解条件。

以下数值区间的分母均为 $10^{12}$。每行使用实际切片的 607 个整数。

| $q$ | $r$ | 稀疏包络认证的 $D_{X,r}(q)$ | 独立完整画像核验 |
|---:|---:|---:|---:|
| 16632 | 11 | $[1187757670148,1286547048699]$ | $[1230487197454,1230487197455]$ |
| 16632 | 2 | $[338915609767,379906457628]$ | $[357327613870,357327613871]$ |
| 577864072056362472 | 11 | $[1271913323626,1271974972306]$ | $[1271944151133,1271944151134]$ |
| 577864072056362472 | 2 | $[370315716790,370339607275]$ | $[370327666251,370327666252]$ |

稀疏包络只处理指定的新增一次幂惯性素数。对包含大量共享阶数的行，条件阶数界可能变宽。这些模数也未覆盖 #380 的全部惯性素数截点，因此表中没有转移后的例外比例、统一衰减率或数值 $X_0$。[#380 固定版本](https://github.com/Samsen879/a303656/commit/f8485e63239610e94efaef24d263f73537dad0f9)


Run `python3 -B sparse_gaussian.py`. The replay is independent of the full large modulus as an array dimension. Neither example meets the full cutoff in #380.
