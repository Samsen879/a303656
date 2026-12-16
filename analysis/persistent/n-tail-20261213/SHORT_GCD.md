# 完整 gcd 在短区间上的平方和与大值分布

记
$$
 G(r)=\gcd(9^r-1,25^r-1),\qquad f(r)=\frac{\ln G(r)}{r\ln25}
                     <\frac{\ln9}{\ln25}<0.69 \quad(r=1,2,\ldots).
$$
本篇不按阶是否原生剔除素数，尤其同一素数在多个 $G(r)$ 中被重复计数，含全部重数。$D_p=r$ 的原生质量 $A_r$ 自动满足 $A_r\le f(r)$。

## 1. 任意子集的平方和（P-NTAIL-441 · PROVED）

取整数 $1\le T\le L$，$E\subseteq\{L-T+1,\ldots,L\}$，$k=|E|\ge1$。则
$$
 \boxed{\quad \left(\sum_{r\in E}\left(\frac{r f(r)}{L}\right)^2\right)^{1/2}
             \le 13\left(1+\frac{15kT}{L}\right).\quad}            \tag{A1}
$$
例如 $T\le\sqrt L/10$ 时，左边小于 15，$T\le\sqrt L$ 时不超过 208。稀疏集可用更长的跨度。这里的结论同时保留了偏移和同一素数的重数，不要求 $T$ 固定。

### 1.1 多个真实幂点的插值

令 $Q=(9,25),\ A=Q^L$，指数按两分量分别取。给 $r\in E$ 的 $Q^{L-r}$ 任意正整数重数 $s_r$，令 $n_r=s_r(s_r+1)/2,\ n=\sum n_r$。要求整式 $F$ 在这些点具有至少相应的重数，不作其他要求。则
$$
                 \prod_{r\in E}G(r)^{s_r}\ \mid\ F(A).             \tag{A2}
$$
直接用 [POWER_CHORD (C4)–(C5)](POWER_CHORD.md) 取该文的 $L=1,\ t=L$，全部格为 $\mathbb Z^2$，全部平移指数为 $L-r$。$G(r)$ 与 15 互素。此处只用整除方向；关键是同一素数处沿同一条主单位曲线逐个剥离不同根，单独作 CRT 只能得 lcm。

这些条件给出 [LOG_DILATION §3](LOG_DILATION.md) 的有理理想，$s_r$ 次幂在对数坐标下仍为极大理想的同一次幂。纯实幂中心可取 $J=2$，故取
$$
         M=2\lceil2\sqrt{7n}\rceil,\qquad 12\le M\le13\sqrt n ,
$$
次数 $\le M$ 的条件行空间加上 $A$ 求值行必升秩。具体用
$$
         \left(\binom i u\binom j v(9^i25^j)^{L-r}\right)_{i+j\le M},
                \qquad u+v<s_r ,
$$
即各 Hasse 导数乘回中心的相应单项式。取极大独立子组，添加 $A$ 行。沿此行展开任一最大子式，余子式作为整数行给出合格的 $F$，故该子式被 (A2) 左边整除，且至少一个子式非零。

任何一行的 Euclidean 长度至多 $(M+2)2^M 25^{M(L-r)}$，求值行至多 $(M+2)25^{ML}$。由行列式的行长上界，
$$
 \begin{aligned}
   \sum_{r\in E}s_r\ln G(r)
   &\le ML\ln25+(n+1)\ln(M+2)+nM\ln2+M\ln25\sum_{r\in E}n_r(L-r)\\
   &\le M\ln25\left(L+\sum_{r\in E}n_r(1+L-r)\right).              \tag{A3}
 \end{aligned}
$$
末步因 $M\ge12$，有 $(M+2)^2 2^M\le25^M$。这里直接估第一张表的最大子式即可。若另取第二条不含首条曲线因子的短关系来消元，高度条件也要把各行对数长度之和压在 $ML$ 量级，本估计省去那一步。

### 1.2 选择重数

记 $a_r=r f(r)/L,\ U=(\sum_{r\in E}a_r^2)^{1/2}$。这里 $G(r)\ge8$ 故 $U>0$。取 $s_r=\lceil4\sqrt k\,a_r/U\rceil$。则
$$
  \sum s_r a_r\ge4\sqrt k\,U,\qquad
     \sum s_r\le5k,\qquad \sum s_r^2\le25k,\qquad n\le15k .
$$
最后三式用 Cauchy 和 Euclidean 三角不等式。代 (A3)，由 $\sqrt{15}<4$ 得 (A1)。

## 2. 一个 dyadic 块里大 gcd 的次数（P-NTAIL-442 · PROVED）

若 $X$ 为任意正整数，$\delta>0$，有
$$
   \boxed{\quad
    \#\{r\in[X,2X)\cap\mathbb Z: f(r)\ge\delta\}
                                      <61\,\delta^{-4} .\quad}     \tag{A4}
$$
若集合非空必须 $\delta<0.69$。取 $k=\lceil4/\delta^2\rceil\ge8$。若 $X<3k^2$ 直接计数即可。否则把区间切为长度至多 $\lfloor X/(3k)\rfloor+1$ 的至多 $3k$ 段。假使某段有 $k$ 个所求的 $r_i$，置 $L=\max r_i$，$t_i=L-r_i\in[0,X/(3k)]$。以下是为了减少 (A1) 常数而对一次重数作的专门估计。

取最小的 $M$ 使 $\binom{M+2}2\ge k+1$，则 $M\le\sqrt{2k}$，因为 $M(M+1)/2\le k$。任选 $k+1$ 个总次 $\le M$ 的单项式，取它们在 $Q^{t_i}$ 及 $Q^L$ 处的方阵。行列式非零，因为相异的 $k+1$ 个正实指数基的非零线性组合至多有 $k$ 个不同实根（除去一个指数项的指数后求导，用 Rolle 归纳）。同 (A2) 的展开给
$$
   k\delta(1-1/(3k))
   \le\sum_i\frac{\ln G(r_i)}{L\ln25}
   \le \frac{4\sqrt{2k}}3+\frac{(k+1)\ln(k+1)}{2L\ln25}.
$$
末步取每行的最大项乘 $\sqrt{k+1}$，用 $\sum t_i\le L/3$。同除 $\sqrt k$ 后左端至少 $2(1-1/(3k))\ge23/12$，右端至多 $4\sqrt2/3+(k+1)/(18k^2)<1.90$，因 $\ln(k+1)\le\sqrt k,\ L\ge3k^2$。这排除了该段。故总数小于 $3k^2<61\delta^{-4}$，用了 $k\le(4+0.69^2)/\delta^2$。

### 2.1 对原生阶的直接后果

记 $N_r$ 为 $p>10^7$ 的惰性素数中 $D_p=r$ 的个数。则每个这样的 $p$ 都满足 $p\ge2r+1$，且整除 $G(r)$。所以
$$
              \frac{N_r\ln(2r+1)}{r\ln25}\le A_r\le f(r) .
$$
可在 (A1) 或 (A4) 中以任一更小量代入。举例，若 $D_p=3^a5^b$ 且两阶相等，(9) 的同格价格对 $N_r^2$ 有 $3^a/r^2$ 这一量级的因子。即使 (A4) 对大值的**格数**给出常数，也未排除单个大值格的昂贵价格。

## 3. 核验

`python3 -I -B -S code/short_gcd_windows.py`。取 $L=4,6,9,12,15,21,27,33$，偏移取 $(0,1),(0,3),(0,1,3)$，用一次及逐项递增重数，窗口次数 1、2、4。144 个表中 104 次求值升秩，直接验最大子式 gcd 比例。640 个整数核向量直接验乘积，次数 2、4 的样本有 56 个系统共享素数 7。对 $1\le L\le3000$ 的 25757 个子集和 121 个 dyadic 计数检验，以 `bit_length` 和 $\ln25>4\ln2$ 做外向比较。另有 10025 组维数及 1997 组分块常数检验。无关于 parity、所有固定 targets 和全部先前 targets 的额外假设，未移动任何局部命中界。
