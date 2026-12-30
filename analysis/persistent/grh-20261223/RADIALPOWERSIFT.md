# 按原始方向所读的素数个数筛平方价

## 1. 统一按不同素数计次数（P-GRH-98 续，PROVED）

§1 不用 GRH。取 [RADIALPOWER (3373)](RADIALPOWER.md) 的核心表，$B^+$ 和 $m_{q,e}$ 同 [RADIALLEAD (3282)](RADIALLEAD.md)，只用 $97<q\le Q$。若 $m$ 取比核心更大的候选表，下述界仍成立。用 $r$ 表示次数，$j_h$ 保留局部权的含义。令
$$
 \begin{split}
    w^0_r(e)&=[z^r]\prod_{\ell^h\Vert e}
               \big(\beta(\ell^h)+l_h z\big),\qquad
                      l_h=j(\ell^h)-\beta(\ell^h),\\
    W^0_r&=\sum_{97<q\le Q}\sum_{e>1}w^0_r(e)\,m_{q,e}^2 .
 \end{split}                                                         \tag{3382}
$$
第一行的 $l_h$ 各在 $\ell$ 处取值。$w^0_r(e)\ge0$，$\sum_r w^0_r(e)=j(e)$。令 $\mathcal A_r$ 为 (3373) 中 $|T|=r$ 的总值，$\mathcal A_r^{\rm read}$ 为在同样行上实施 [RADIALPOWER §4](RADIALPOWER.md) 两项截断之后的总值。则
$$
  0\le\mathcal A_r,\ \mathcal A_r^{\rm read}\le W^0_r\quad(r\ge1),
         \qquad \sum_{r\ge0}W^0_r=W_0(B^+) .                         \tag{3383}
$$
最后一式 $W_0$ 按 (3283) 记，同样范围的 $q$，也不含 $e=1$。**不另付第 0 次。**

**证明。** 固定 $q,T,\mathbf h$。在 (3373) 每个未选素数处将 $N^0$ 展开为常数及各正幂对应的秩一项，先不作 $C^0+R^0$。选中的幂与未选出的正幂合并为 $e$。端点的真权为 $I(u)/M$ 乘方向张量，端点要求 $e\mid u$。每个张量范数至多一，截掉端点后也成立。于是对这个 $e,T$，平方范数至多 $m_{q,e}^2$ 乘所选处的 $l_h$ 和其余正幂处的 $\beta_h$ 的乘积。遍历 $T$ 即给出 (3382) 的系数。从而两种平方和各自有界；这里没有互相比大小。若 (3373) 先截掉整组 $|T|$，其余组的方向平方没有因而放大，因为这些是直和中的不同块。最后一式来自 $z=1$。

## 2. 双端筛的局部递推（P-GRH-116 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

同 [RADIALFILTER §2](RADIALFILTER.md)，只在大素数组 (370) 调用第一族 $(1,1,1)$ 的 Riemann zeta 零点假设。按 (3370) 对 (3382) 作双端筛，尾阈值、额外素数扣款、共同约数的 $G(e)^2$ 和外层 $q$ 分组不变。次数截到 16，代数上即 $z^{17}=z^{16}$。以下只写变化的共同约数部分。

**逐个加入的小素数。** 记当前奇素数为 $p\le251$，$i=I(p)=n/d$，其中 $p\le31$ 取 $(4,3)$，否则 $(2,1)$。令 $S_p$ 将长度上移 $\lceil u_0\lg p\rceil$，超过 $N$ 时合并到 $N$，余类乘以 $p$。在固定旧次数上令 $X$ 为旧的非负表，记
$$
 H_a=\sum_{m\ge1}a^{-m} S_p^m X,\qquad a=p,p^2,\qquad
 D=d^2p^2(p+1).
$$
以下“同次”与“加一次”均为增量，不含旧 $X$。取 $g_p=(p-1)/(p-2)$ 若 $p\in\mathcal L$，否则为 1。写
$$
 \begin{split}
  r_0&=nd(p-1),\\
  a_0&=n\max(0,2pd-n(p+1)),\qquad a_1=n(pd-n)(p+1)-a_0,\\
 \text{同次}&=\frac{g_p^2}D S_p\big(a_0X+r_0H_{p^2}\big),\\
 \text{加一次}&=\frac{g_p^2}D S_p\big(a_1X+r_0((p+1)H_p-H_{p^2})\big).
 \end{split}                                                         \tag{3384}
$$
确实，$h=1$ 的两个系数为 $(i/p)^2$ 乘 $\beta_1$ 和 $p/i-1-\beta_1$。$h\ge2$ 时 $\beta_h=(p-1)/(i(p+1)),\ j_h=p^{h-1}(p-1)/i$，乘以 $i^2/p^{2h}$ 后，正好分别给出 (3384) 中 $S_p^h$ 的系数（未乘 $g_p^2$）。这是对同一素数的全部幂一次更新，重幂不会增加方向素数的个数。

**单侧舍入。** 先将 $X$ 换成其逐格上界 $\widehat X$。因上述真系数非负，这是单调的。对于这个**相同的** $\widehat X$，分别作 $H_p$ 的上界和 $H_{p^2}$ 的上下界，(3384) 负号处用下界。各解
$aH_a=S_p(\widehat X+H_a)$，未饱和行按长度递增逐行求值，饱和行以上界 $\lceil\sum\widehat X/(a-1)\rceil$ 或下界零在每个余类起步，迭代 40 轮，全程上整或下整。因 $S_p$ 保持总质量，每一格真值均不超过这个起始上界，单调性给每轮单侧性。对不同来源的饱和行必须相加，即使余类乘法多对一也一样。最终 (3384) 在每个源格上整，再转入目标格。按次数从高至低、源长度从大至小做，用拷贝保留原饱和行，所以第 16 次同一处同时收两份增量也不会产生重复输入。

**大素数组。** 在 [RADIALCOUNT (3364)](RADIALCOUNT.md) 中对每个 $p>251$，有
$$
 \frac{\beta_h}{j_h}=\begin{cases}0,&h=1,\\
                  1/(p^{h-1}(p+1)),&h\ge2 .
                      \end{cases}
$$
若组参数 $L=1+2^{\lfloor(b-1)/u_0\rfloor}$，所有 $p+1\ge L$。故把 (3364) 的 $1/L$ 换为 $1/(L(L-1))$，即用
$$
  \frac{\sigma((L(L-1))^{-1}+z)S_b}
       {1-(\rho+\tfrac12\sigma((L(L-1))^{-1}+z))S_b}                 \tag{3385}
$$
即可。逐指数、不同素数先选一次的系数比较与 (3364) 相同，几何级数的收敛由原判据直接继承。次数 16 仍吸收更高项，取该次数时分母右端同步合并。以这样的 (3384)–(3385) 代入 (3370)、(369) 输出的上界记作 $w_r$。

## 3. 数值自检（P-GRH-84 续，FINITE COMPUTATION）

[radialpowersift.hpp](code/radialpowersift.hpp) 以 (3384) 在 $2^{-44}$ 格上同时计算两个增量。乘加的分母、合并系数先查小于 $2^{40}$，中间乘法以 128 位计算，窄化与累加都有检查。大组用 [radialcount.cpp](code/radialcount.cpp) 的大整数层。

[radialshift.cpp](code/radialshift.cpp) 取 $R=105,15015$ 与 $p=3,5,7,11,13,17,19,23,29,31,37,137,251$ 交叉，每组给 70 个非零来源，含饱和行和非单位余类。分别求两个增量，另把两者都写回第 16 次时，逐格检查合计相等。[radialpowersift.py](code/radialpowersift.py) 对同一输入逐个走有限轨道，第一步单列，此后走到首次重复，周期 $m$ 中的各点用 $1/(1-p^{-m})$ 和 $1/(1-p^{-2m})$ **精确**合计（常数与一次项之和、常数项各用一种）。检查所有真非零目标均输出，逐格核对两个 $H$、两份增量的单侧性。26 组共 40006 个轨道项、137389 个输出格。还直接核对了 10875 个子集权、1020 个组系数和 [RADIALFILTER §3](RADIALFILTER.md) 的 135602 个端点与约数组合。对 01、10、11 的 17 行，短表直接下界全部为正并不超过上界。

重放时先按 RADIALFILTER §3 生成三份额外筛，短表已包含在下列命令内
~~~sh
set -euo pipefail
bash code/radialshift.sh
for s in 1 2 3; do bash code/radialpowersift.sh "$s"; done
python3 -I -B -S code/radialpowersift.py check | cmp - code/receipts/radialpowersift_check.txt
~~~
