# 只读共同阶计数的一个有理输入

## 1. 声明（P-GRH-71 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本条归约实际只用第一族 $(m,u,v)=(1,1,1)$ 即 $\zeta_{\mathbb Q}$ 的 RH，位置是 [DYADIC (121)](DYADIC.md) 在 (198)、(241) 的大素数加权和。这里的输入不要求任何分裂计数的估计。代价是保留了所有短轴素数，不再扣去 (215) 的多块。§1.2 的数值是**需要证明**的正偏差上界。

### 1.1 一个不含模型极限的算术命题

固定 $Q=30001$ 或 $100001$。前缀 $P_Q$ 为 $10^7<p\le2^{38},\ q_p<Q$ 的所有惰性素数。对每个 $p>10^7$ 的惰性素数，计算 $h,g,D,H$ 如 [GRH §2](GRH.md)，$k=D/(h,g)$。定义有理数
$$
  w(p)=\begin{cases}
    D/H,&D\le300001,\\
    1,&D>300001,\ 16k^2\le D,\\
    \min(D/H,\lceil(41^3 k^2/D)^{1/3}\rceil/16),&\text{其余}.
  \end{cases}
$$
所有对 $D$ 的求和均取奇数 $D>1$，$q=P^+(D),\,r=D/q^{v_q(D)}$。对整数 $n\ge38$，记
$$
 \begin{split}
 a_n(D)&=\sum_{\substack{p\le2^n,\ p>10^7,\ p\equiv3\bmod4\ {\rm prime}\\
                D_p=D,\ p\notin P_Q}}w(p),\\
 b(D)&=\frac{349}{5000}\cdot
    \frac{38\min(1,D/2^{37})}{\max(38,1+\lceil\log_2 D\rceil)}
      \prod_{\ell\mid D,\ \ell\ {\rm prime}}\frac{\ell^2-1}{\ell^2-\ell-1}.
 \end{split}                                                     \tag{242}
$$
每个 $\ell$ 的 $\delta_\ell$、$I,\kappa$ 仍用原 schedule。$j(e)=\sum_{d\mid e}\mu(e/d)d/I(d)$。只在 $q,e$ 遍历 $a_n$ 的有限支撑所及格即可，其余格的贡献为零。置
$$
 \begin{split}
 Z_{qe}(n,K)
 &=\sum_{\substack{D\le2^K,\ P^+(D)=q\\e\mid r}}
       \frac{I(r)}{D}\left(a_n(D)-b(D)\right),\\
 L(n,K)&=\sum_{q,e}\kappa_q j(e)\big(\max(0,Z_{qe}(n,K))\big)^2 .
 \end{split}                                                     \tag{243}
$$
取 $K\ge n-1$ 就含全部 $a_n$。取正部的次序很重要：先在同一 $q,e$ 内对所有 $D$ 合并。没有不同目标或历史的量词，亦无实数检验向量、$\lambda$、类 $\sigma$ 或 Chebotarev 系数。$\lceil\log_2 D\rceil$ 是奇数 $D>1$ 的二进制位长；三次上整是整数比较。

定义单一命题
$$
 \boxed{\quad \mathbf S_{\rm rat}(Q,\delta):\quad
       L(n,7n^2)\le(\delta+2^{-2n})^2\quad
                    \text{对每个整数 }n\ge38 .\quad}              \tag{244}
$$
可以用较强的 $L(n,n-1)\le\delta^2$ 代替每一行。长截断只用于给出与极限问题**等价**的全有限表达式，并无实际逐项枚举到 $2^{7n^2}$ 的建议。

### 1.2 可用常数

在本节 GRH 下，下列任意一行的 (244) 均足以推出 D-CRIT §10 (12) 的新集结论。$A,R$ 是 [MIXED (240)](MIXED.md) 的两个数。各列除 $\delta$ 外都给向上取整的整数。

|$Q$|$\delta$|$10^{15}A$|$10^{15}R$|$10^{12}\sqrt{A+2\delta\sqrt R+\delta^2}$|
|---:|---:|---:|---:|---:|
|30001|.0478|22619941245245|24917478663242|199988750948|
|100001|.0471|22840627945309|25138165363305|199986166072|

### 1.3 截断等价证明

用 [DIFFERENCE §1](DIFFERENCE.md) 的 $T$ 与 $\mathcal J$，令 $V=T(b)$。由于 $b\le.0698 S^\dagger U_{38}$，$V$ 的范数由 (198)、(241) 有界。任意单格的定义也直接由有限素数支撑的几何和成立。定义 $L(n,\infty)$ 为 $\|(T(a_n)-V)_+\|^2$。**(244) 等价于** $\sup_{n\ge38}L(n,\infty)\le\delta^2$，也等价于 $\liminf_{n\to\infty} L(n,n-1)\le\delta^2$。

确实，$L(n,\infty)\le L(n,7n^2)\le L(n,n-1)$，且最左侧随 $n$ 非降。以 $\mathcal J$ 范数看，$V-T(b\mathbf1_{D\le2^{n-1}})\to0$，因为非负的 $V$ 具有有限平方和，逐格单调收敛。这给出最后一个等价，亦包括可能无穷的上确界。剩下只需证明
$$
       \sqrt{L(n,7n^2)}-\sqrt{L(n,\infty)}\le 2^{-2n}.            \tag{245}
$$
活跃格满足 $qe\le 2^n$ 且 $q=P^+(qe)$，因为 $e$ 只含较小奇素因子。每个整数最多对应一格，$\kappa_q j(e)\le4e/3\le qe$，故这些格的权之和至多 $2^{2n}$。固定其中一格，所有模型阶只用 $\ell\le2^n$ 的奇素数。由
$$
 I(\ell)\frac{\ell^2-1}{\ell^2-\ell-1}\le32/15,\qquad
     \ell^{-1+1/n}\le 3^{-37/38}<.35
$$
及 Rankin 权 $D^{1/n}$，截去的单格质量至多
$$
 2^{-7n}\prod_{3\le\ell\le 2^n}
    \left(1+\frac{32}{15}\frac{\ell^{-1+1/n}}{1-\ell^{-1+1/n}}\right)
 \le 2^{-7n}\exp\left(8\sum_{\substack{3\le h\le2^n\\h\ {\rm odd}}}\frac1h\right)
 \le 2^{-3n}.
$$
乘积只过素数，第二步用 $\ell^{1/n}\le2$。最后在每段 $[h-2,h]$ 积分 $1/(2x)$。局部系数在 $\ell\le31$ 用 $4/3$ 和 $8/5$，其余用 $2$ 和 $36/35$。取正部是 1-Lipschitz，乘格权平方根即为 (245)。

### 1.4 回到 (12)

对任意有限新集，在任意共同历史下按 $P_Q$ 及其余划分，取 $2^n$ 包含这个新集，$n\ge38$。其余每颗按 $w(p)$ 付投影，见 (173)、[MIXED (234)](MIXED.md)；全体投影的坐标和至多 $T(a_n)$。在 (244) 下
$$
    T(a_n)\le V+u,\qquad u=(T(a_n)-V)_+,\qquad \|u\|_{\mathcal J}\le\delta.
$$
不需要目标截顶或 (215)。取 (240) 中 $a_*=0$，不做 $\lambda$ 损失，直接用上述 $u$。各组 $b_G$ 取 $.0698\sqrt{y_G^{\rm mod}}$，其中 $y_G^{\rm mod}=\|T(S^\dagger U_{38})\|_G^2$ 用 MAIN 和 (241) 的上界；这里的上标区分模型与真实前缀。混合组的交叉界为
$$
 c_G=\min\{h_G b_G,\ .0698 C_{38}(v;G)\}
$$
由 (237) 给出，$v$ 为前缀投影。只取 $q=3$ 或 $37\le q\le9973$ 的完整组用混合，其余组用普通。因而每个实际范数均 $\le\sqrt{A+2\delta\sqrt R+\delta^2}<1/5$。这是 (12) 的新集要求。由 D-CRIT 的旧集价格和 [REPORT §4.2](REPORT.md) 可继续到 (N) 和指定的下游结论。这里不能从 (241) 直接推出 (244)，也没有把原核 $Y$ 换成投影后声称 T 成立。

### 1.5 核验和重放

~~~sh
bash code/mixed.sh 128 64 0 8 2 22
bash code/mixed.sh 128 64 8 14 2 22
cmp .work/mixed128_64_0_8.csv code/receipts/mixed128_64_0_8.csv
cmp .work/mixed128_64_8_14.csv code/receipts/mixed128_64_8_14.csv
python3 -I -B -S code/orderprice.py rational
python3 -I -B -S code/rational_fee.py
~~~

先完成 [BRIDGE](BRIDGE.md) 的生成和计价、[MAIN](MAIN.md) 及 [DAMP](DAMP.md) 的表。两份混合收据覆盖 450089878 行，后六段 CPU 并行墙钟 1004.32 s、峰值 629376 KiB。程序按 (234) 核各列计数与原 profile 一致，真前缀各组采用原价开方与已收投影上界中较小者。对 $\sqrt R$ 在 $10^{-12}$ 网格上整，在上整后的两个平方数上用有理数二分检验金额。生效结果由程序末尾再与表中四列逐行相核。

code/rational_fee.py 在 1023 个阶上用真实小素数权和另一套有正有负的有理权，对 971 格、12775 项逐对验算两次。最后在 73 个含真大阶的样例上核 259 格和 4363 项。全平方以共同约数直接展开，正部和负部另按逐素因子 $j(e)$ 比较。此为 (243) 的恒等式和端点测试，不以小表代替 (244)。
