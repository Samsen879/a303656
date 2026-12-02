# Explicit finite-modulus mean and a native projection control

已从 #208 的字面证明中拆出**有限模条件均值误差的显式常数**。对 $(A,B)=(3,5)$ 或 $(7,13)$，任意实数 $X\ge e^4$、整数 $1\le q\le X/2$ 和每个模 $q$ 余类 $a$，令 $C=\log X$，则
$
\left|\mathbb E_X(V_X\mid n\equiv a\bmod q)-\pi H_q(a)\right|
\le
\boxed{\eta(X,q)=\frac{510q^2}{C}
+\frac{88q^2}{\sqrt X}+\frac{40q^3}{X}}.
$
这里按实际窗口 $X<n\le2X$ 中的整数取平均，保留标签重数和零余量。这个显式化不提供数值 $X_0$。全局二阶矩误差仍有未提取的常数。 [#208 冻结证明](https://github.com/Samsen879/a303656/blob/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile/README.md)

### 常数的来源与剩余缺口

**格点与端点。** 在任意模 $q$ 的格点陪集上，用边长 $q$ 的方格铺平面。方格中心到最远顶点的距离为 $q/\sqrt2$，故半径 $\sqrt Y$ 的闭圆盘计数与 $\pi Y/q^2$ 相差至多 $\sqrt2\pi\sqrt Y/q+\pi/2$。对单个标签 $s$ 取两个实际窗口端点，负端点截到零，并在 $X<s\le2X$ 时按余类补回原点。对目标范数余类的至多 $q^2$ 个格点陪集求和，单标签误差至多
$
\pi(2+\sqrt2)q\sqrt X+\pi q^2+1.
$
标签数至多 $4M$，其中 $M=C^2/(\log A\log B)$，而样本余类大小 $n_a\ge X/(2q)$。因此这部分对条件均值的贡献至多 $8\pi(2+\sqrt2)q^2/\sqrt X+8\pi q^3/X+8q/X$。

**周期与归一化。** 对内矩形 $A^c,B^d\le X/4$，两轴长度为 $N_A,N_B$。模 $q$ 的整模幂轨道满足前周期加周期至多 $q$，所以经验幂分布与最终周期分布的总变差分别至多 $q/N_A,q/N_B$。由于范数核取值于 $[0,q]$，且 $N_A\ge C/(2\log A)$、$N_B\ge C/(2\log B)$，内矩形的条件核误差至多 $12q^2/C$。此外，
$
N_A N_B/M\le4,\qquad |N_A N_B/M-1|\le9/C.
$
实际标签集在内矩形外至多有 $24M/C$ 个标签。乘上 $X/(qn_a)\le2$，再加入该因子与 $1$ 的偏差 $2q/X$，余下误差至多 $162\pi q^2/C+2\pi q^2/X$。与格点项合并即得所列三个整数系数。

这给出 #208 均方误差中的显式有限项。若 $N_X=\#\{n\in\mathbb Z:X<n\le2X\}$，$\|H_q\|_q^2$ 按均匀模 $q$ 平均，则
$
D_X(q)\le
\mathbb E_X V_X^2-\pi^2\|H_q\|_q^2
+\pi^2\frac q{N_X}\|H_q\|_q^2
+2\pi\left(1+\frac q{N_X}\right)\eta(X,q).
$
前两项的差仍需 #197 的真实二阶矩。#197 对每对不同标签调用 Chamizo 的位移和定理，在 $1\le Y,h\le2X$ 获得 $O(X^{3/4})$。原定理陈述的是带 $\epsilon$ 的 $\ll$ 界。固定例如 $\epsilon=1/192$ 能核定指数，却不能从该陈述读出数值乘数。#197 的阶数尾也使用未数值化的倒数除数和估计。因而，上式使有限模项可直接计价，**实际位移相关与阶数尾仍是本次未提取常数的输入**。 [#197 冻结证明](https://github.com/Samsen879/a303656/blob/9fdecea0dffc32192dba31318407beedea1d32eb/analysis/r9_actual_gaussian_correlation/README.md) · [Chamizo 定理 1.1 与推论 1.5](https://link.springer.com/article/10.1007/s00009-021-01959-3)

### 实际种子的有限投影

取 $n_0=363867122$，它在 $r=2\bmod216$，五个旧目标均为 $3$。冻结选择器选中 $(0,5)$，存活 $1341$ 个旧指数对。其二进粗余量为 $4\bmod8$，三进余量为 $9\bmod27$，因此实际用到了 #222 的提升。取
$
A=\{7,19,31,11,71,43\},\qquad
q=2^6\,3^3\,5^2\,7\prod_{p\in A}p.
$
这个模数包含 $7^2$，分裂坐标 $5^2$ 可精确积分。它不含 127。对固定 $v\bmod8$，依次取 $u\bmod8=(7,0,1,2,3,4,5,6)$，就把二进余量提升到 $4\bmod64$。此时二进核为 $2$，三进核为 $4/3$。奇数阶的惯性坐标不受该二进切割影响。 [#222 冻结二进细化](https://github.com/Samsen879/a303656/blob/2523a623539591de61edb0bcc18556e73f94a915/analysis/r11_invisible_dyadic_mixtures/README.md)

这里的投影等式是在 **Haar 目标空间**上成立的。模 $q$ 信息包含选相所读的所有旧行。对每个存活指数，尚未揭示的 127 目标均匀，归一化的避开因子条件均值为 $1$。故
$
\mathbb E(S_{A\cup\{127\}}^\Phi\mid n\bmod q)=S_A^\Phi.
$
加入深度或分裂坐标仍保持等式，因为它们不揭示模 127 目标。终端版本还需沿包含目标行集的有限层取 $L^1$ 极限，原证书的 $L^2$ 条件足够。前一轮有限例外界另外要求 $q$ 覆盖整个截点 $Y$；这里的小型复验只检查投影和低素数核。 [#212 冻结转移](https://github.com/Samsen879/a303656/blob/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60/analysis/r10_actual_sun_exception_density/README.md)


Run `python3 finite_projection.py`. The older symbolic transfer has a distinct small-modulus replay in `small_slice.py`. No effective global (X_0) is asserted.
