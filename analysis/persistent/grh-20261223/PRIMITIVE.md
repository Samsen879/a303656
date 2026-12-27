# 只含第一族零点的方向偏差

## 1. 截断高度与量词（P-GRH-99 · CONDITIONAL）

本篇具体使用以下**第一族**假设。

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本篇每个计算点只用 $(M,u,u)$、$u\mid t$ 的这一假设。$M$ 为奇数，$N=2M+1>2^{39}$，$t\mid M$，$W\le(\mathbb Z/t)^2$ 为任一子群。设
$$
 E=K(W;M)=\mathbb Q\left(\zeta_M,(9^i25^j)^{1/t}:(i,j)\in W\right),
 \qquad d_E=\varphi(M)|W|.
$$
根取正实，指数取整数代表。由 [SUBFIELD (253)–(254)](SUBFIELD.md) 此域次数为 $d_E$，根判别式不超过 $15d_E$；**只从所列满平面的第一族推得** $\zeta_E$ 的相同零点结论。定义 $I_W(N)$ 为 $N$ 是素数且在 $E$ 中完全分裂的指示。

有以下两个结论。

1. 第 2 节给出一个与 $E$ 无关的变换。只用 $\zeta_E$ 高度 $T=16R b$ 内的带内零点（含重数），$b=\lceil\log_2 N\rceil,\ 1\le R\le16$，(330) 可以直接恢复 $I_W(N)$。对于分轴的 $W$，这比 [SPECTRUM (227)](SPECTRUM.md) 所用的 $256b$ 更低；不再需要第二族，代价是保留一个显式实积分。
2. 对 $N\equiv3\bmod4,\ 2^{39}<N\le Y$ 和 $D\mid M$ 的每个**形式候选**任取 $0\le\alpha(N,D)\le1$，在真素数、真共同阶时把它作为 [SPREAD (325)](SPREAD.md) 零方向的份额，即已经含活跃标志的 $s_p u_{0p}$。$Y$ 可以是任意有限上端。方向偏差 $\Delta$ 与纯联合零点和范数 $\Delta_{\rm z}$ 满足
$$
             \boxed{\qquad |\Delta-\Delta_{\rm z}|
                       <2^{-42} R^{-159} .\qquad}                  \tag{329}
$$
$\Delta_{\rm z}$ 不含任何极点主项、判别式项或 Gamma 项。其公式 (333) 可在不知 $N$ 的素性、两阶或零方向时写出。比如 [SPREAD (327)](SPREAD.md) 取 $\alpha=\mathbf1_{D=M}$ 乘相应 parity 的模 15 条件。$R=2$ 即得 $2^{-201}$ 的绝对误差。这里的 $R$ 只是高度乘数，非指关系长度。

两条均只把待估量化成明确的有限谱数据。**控制不同数域的带符号偏差仍是缺口**。所需的数域次数可接近 $M^3$，高度不大不能使实际计算可行。

## 2. 一条候选上的 explicit formula

若 $N$ 是真幂（$N=a^k,\ a,k\ge2$），直接给 $I_W(N)=0$，在以下所有和中跳过。其余情形作下述构造。设 $\delta=.69,\ n_0=4b$。$\sigma$ 是 $n_0$ 个区间 $[-\delta/n_0,\delta/n_0]$ 上均匀概率密度的卷积。建立根表 $\mathcal X$，包括

* $\log((N+M)/N)$；
* 对每个 $\ell\mid M$，写 $A=\ell^{v_\ell(M)},\ H=M/A$，包括所有满足 $N/2<k<2N,\ k=\ell^a,\ a\ge1,\ H\mid k-1$ 的 $\log(k/N)$。

可保留重复根。根均非零。置
$$
 P(t)=\prod_{x\in\mathcal X}(1-t/x),\quad v(t)=\sigma(t)P(t)/\sigma(0),\qquad
 V(s)=\int_{-\delta}^\delta e^{st}v(t)\,dt,\quad
 Z_E(T)=\sum_{\rho:\ |\Im\rho|\le T} N^\rho V(\rho).
$$
只过 $\zeta_E$ 带内零点。则
$$
 \boxed{\left|(\log N) I_W(N)
        -\frac{NV(1)+V(0)}{d_E}
        +\frac12\int_{-\delta}^\delta\frac{v(t)}{1-e^{-t}/N}\,dt
        +\frac{Z_E(T)}{d_E}\right|
       \le\frac{R^{1-4b}}{8N^3}.}                                   \tag{330}
$$
故把后三项之和取负、除以 $\log N$ 后舍入即可。对形式合数没有任何非素数上的阶要求。

### 2.1 支撑内的素数幂

令 $c_E(k)$ 为 $-\zeta'_E/\zeta_E$ 的 Dirichlet 系数。若不为零，则 $k=\ell^a$，有某素理想的剩余次数整除 $a$。由 $E$ 含所有阶数整除 $M$ 的单位根，去掉 $\ell$ 部后在剩余域中仍互异，故 $H=M/\ell^{v_\ell(M)}\mid k-1$。当 $\ell\mid M$，上述根表已覆盖全部可能项。当 $\ell\nmid M$，$k\equiv N\bmod M$，而 $\exp(.69)<1.994,\ \exp(-.69)>.501$，所以只有 $N,N+M$ 可能出现。后一项也被消掉。由于 $N$ 非真幂且 $v(0)=1$，得到
$$
             \sum_{k\ge1}c_E(k)v(\log(k/N))/d_E=(\log N)I_W(N).
$$
在中心用的是 $N$ 为素数时不分歧、Galois 域有一个次数 1 的素理想当且仅当完全分裂（[SUBFIELD §2](SUBFIELD.md)）。中心素数不整除 $30M$。

### 2.2 变换尾部

$\sigma$ 偶且自中心起非增，因为再卷一次相当于取移动区间平均，该平均在右半轴非增。故 $\sigma(0)\ge1/(2\delta)$。对 $0\le j\le n_0$，将各次导数分别落在不同的区间因子上，$\sigma^{(j)}$ 是总变差不超过 $(n_0/\delta)^j$ 的有限有符号测度。这个事实也可只对光滑检验函数求积分：对一个因子取导即得到端点差乘 $n_0/(2\delta)$。对 $v$ 作 $n_0$ 次分部积分，有
$$
 |V(s)|\le
 \frac{e^{\delta/2}}{\sigma(0)}
 \left(\frac{n_0}{\delta|s|}\right)^{n_0}
                 \prod_{x\in\mathcal X}(1+2\delta/|x|),
             \qquad \Re s=\tfrac12 .
$$
确实给 $j$ 个不同线性因子各取一次导数，系数 $n_0!/(n_0-j)!\le n_0^j$，这些因子各付 $\delta/|x|$，未取导者各付 $1+\delta/|x|$。把所有子集相加即为上式。对固定 $\Re s=2$ 只需把 $e^{\delta/2}$ 换为 $e^{2\delta}$。

每个 $\ell\mid M$ 的根有 $|x|\ge H/(2N)>1/(4.01 A)$，故根因子 $\le6A$。区间端点之比为 4，最多只有 3 能给第二个根，此时两者之一满足 $|x|\ge(\log 3)/2>.54$，这项改用上界 4。固定根 $\log(1+M/N)>.4$，因子不超过 5。于是
$$
 \prod_{\ell\mid M} 6\ell^{v_\ell(M)}
 \le M^{3/2}\prod_{3\le\ell\le36,\ \ell\ {\rm prime}}6/\sqrt\ell
 <191 M^{3/2}.
$$
再用 $2\delta e^{\delta/2}<2$ 和 $2\cdot4\cdot5\cdot191<2^{13}$，对 $|\gamma|\ge T=16Rb$ 得
$$
   |V(1/2+i\gamma)|\le
      2^{13} N^{3/2}(2.76 R)^{-4b}(T/|\gamma|)^2
        \le N^{-4}R^{-4b}(T/|\gamma|)^2 .                          \tag{331}
$$
末步因 $2^{26}(2^{11}/2.76^8)^{40}<1$ 且 $b\ge40$。

### 2.3 单域公式中的常数

由 [SPLIT §§3.1–3.3](SPLIT.md) 的 (6) 及 SUBFIELD §§1.2–1.4，$E$ 全虚，归一化的 $-\zeta'_E/\zeta_E$ 在 $\Re s=2$ 等于
$$
 \frac1{d_E}\left(\frac1s+\frac1{s-1}
                         -\sum_\rho^{\rm sym}\frac1{s-\rho}\right)
   +\frac{\log|\Delta_E|}{2d_E}
   +\frac12\big(\Gamma'(s)/\Gamma(s)-\log(2\pi)\big).
$$
乘 $N^s V(s)$ 作逆 Mellin 积分。常数乘 $v(-\log N)=0$。极点两项给 $(NV(1)+V(0))/d_E$，对每个 $1/(s-\rho)$ 得 $N^\rho V(\rho)$。这里 $\sigma$ 是紧支撑分段多项式，逐次取移动平均即证；乘 $P$ 后仍分段多项式且有 $n_0-2$ 阶连续导数。可在各节点用相邻多项式的 Taylor 差乘半直线分解，差到 $n_0-2$ 次为零。因而 [SPECTRUM §2](SPECTRUM.md) 逐项反演及 SPLIT §3.3 的对称换序适用，所需竖线二次衰减已在 §2.2 给出。

由 P205 §1.3 的 Gamma 极限积，$\Gamma'/\Gamma$ 内除常数外有 $\sum_{j\ge0}(1/(j+1)-1/(j+s))$。沿 $\Re s=2$ 逐项可积，用 $j\le2|s|$ 时各项绝对值至多 $2/(j+1)$，余项至多 $2|s|/j^2$。每一 $1/(j+s)$ 给 $\int v(t)(N e^t)^{-j}dt$，几何和绝对收敛，得到 (330) 的实积分及其符号。这一积分在同次数或不同次数的归一化差中均消掉。

**使用的零点假设**为 §1 的 $(M,u,u)$ 第一族、$u\mid t$，经 (254) 给 $\zeta_E$ 的 GRH。令 $s_0=1/2+T$，由 (6) 在实点取实部、$\Gamma'/\Gamma(s_0)\le\log s_0$ 及根判别式界，按 [SPLIT (8)](SPLIT.md) 同样有
$$
 \frac1{d_E}\sum_\rho\frac{2T}{T^2+\gamma^2}
 \le \log(15d_E)+\log(s_0/(2\pi))+
                   \frac{2}{d_E}\left(\frac1{s_0}+\frac1{s_0-1}\right)
 < 5\log N .
$$
用到 $d_E\le M^3$ 和 $s_0<N$。结合 (331)，舍弃部分的模小于 $N^{-7/2}R^{-4b}\,5T\log N$。由于 $8\cdot5\cdot16\cdot.694 b^2<2^{(b-1)/2}$ 从 $b=40$ 成立（相邻比直接比较），得到 (330)。

## 3. 方向的最小模数

### 3.1 正交分拆

令 $\mathcal R_e$ 为 [RAYS §1.1](RAYS.md) 的方向集合，这里取**原线**方向，$\mathcal R_1$ 为单点。向量的范数按计数测度。对 $f\mid e$ 的投影 $\mathcal R_e\to\mathcal R_f$，每个纤维均有 $\psi(e)/\psi(f)$ 个元素。确实逐素数幂归一化一个单位坐标为 1 后，每提高一级，另一坐标都有 $\ell$ 种提升，从模 1 到模 $\ell$ 则有 $\ell+1$ 个方向。令 $L_{ef}$ 把模 $f$ 的向量拉回到模 $e$，$S_{ef}$ 反向在纤维上**求和**，$E_{ef}=(\psi(f)/\psi(e))L_{ef}S_{ef}$ 为正交平均，置
$$
 P_f=\sum_{m\mid f}\mu(f/m) E_{fm}
     =\prod_{\ell\mid f}(1-E_{f,f/\ell}).
$$
按 CRT，平均投影在不同素数处作用于不同因子，沿同一素数链相乘取较低一级，所以乘积展开为所写的 Möbius 和。对任意向量 $z$，
$$
 \sum_{\theta\in\mathcal R_e}\left|z_\theta-\frac{\sum z}{\psi(e)}\right|^2
      =\sum_{\substack{f\mid e\\f>1}}\frac{\psi(f)}{\psi(e)}
                          \|P_f S_{ef}z\|^2 .                       \tag{332}
$$
证明是每条链用相邻两级条件平均之差和常数分解恒等算子，再作直积。第 $f$ 个投影为 $(\psi(f)/\psi(e))L_{ef}P_f S_{ef}$，其范数平方由纤维大小给出。$f=1$ 是均值，已在左边减掉。

### 3.2 去掉与最小模数不互素的反演因子

对于候选 $M=CD,\ f\mid D,\ F\mid D$，取 $t=C[F,f]$，对 $\theta=(i,k)\in\mathcal R_f$ 在 $(\mathbb Z/t)^2$ 取子群
$$
 W(F,f,\theta)=
  \left\langle (t/(CF),0),(0,t/(CF)),\ (t/(Cf))(i,-k)\right\rangle .
$$
线向量提升至别的代表不会影响群，因前两轴已含分母 $C$ 的元素。最后一项模前两轴的阶恰为 $f/(F,f)$，因为 $(i,k,f)=1$。所以群大小为 $(CF)^2 f/(F,f)$，不依赖方向。记相应的域为 $E(F,f,\theta)$，次数为 $d(F,f)$，省略 $M,D$。

当 $p=N$ 为素数，按 (255) 的完全分裂检验，$I_W(N)=1$ 等价于
$$
        h_p,g_p\mid D/F,\qquad
                   9^{iD/f}=25^{kD/f}\pmod p .
$$
符号由第三个生成元给出；从 $p-1$ 到 $M$ 可去掉因子 2，因两个底数在 $\mathbb F_p$ 内的阶均为奇数。后一条件不含 $F$。故将 $I_W(N)$ 乘 $\mu(F)$ 对 $F\mid D$ 求和，先精确取出 $D_p=D$，此时后一条件恰在唯一的 $\theta_p(f)$ 成立。若 $N$ 为合数，所有指示都是 0。

若某个 $\ell\mid(F,f)$，有 $h_p,g_p\mid D/F$ 时，$9^{D/f}$ 和 $25^{D/f}$ 的阶均整除 $f/\ell$。故这一项在方向的模 $f/\ell$ 纤维上恒定，被 $P_f$ 完全消去。即使 $F$ 同时含有 $f$ 外的因子也成立。于是 (332) 的第 $f$ 个分量中，只用 $(F,f)=1$，此时 $t=CFf$。在整个过程中 $\alpha(N,D)$ 是向量公用的标量。

### 3.3 所需的联合零点和

记 $q=P^+(D),r=D/q^{v_q(D)}$。对每个 $q,e>1,1<f\mid e$ 取下列模 $f$ 的向量，$N$ 只遍历 §1 的非真幂候选：
$$
 \begin{split}
 B_{qef}
 &=-P_f
     \sum_N\ \sum_{\substack{D\mid M,\ P^+(D)=q\\ e\mid r}}
       \frac{\alpha(N,D) I(r)}{D\log N}
       \sum_{\substack{F\mid D\\(F,f)=1}}\frac{\mu(F)}{d(F,f)}
           \left(Z_{E(F,f,\theta)}(16Rb)\right)_{\theta\in\mathcal R_f},\\
 \Delta_{\rm z}^2
 &=\sum_{q,e>1}\kappa_q H(e)
          \sum_{\substack{f\mid e\\f>1}}
                 \frac{\psi(f)}{\psi(e)}\|B_{qef}\|^2 .
 \end{split}                                                       \tag{333}
$$
此处 $H(e)$ 恰是 (325) 的方向权。将 (330) 用在上一节的反演上，$P_f$ 消去所有常数向量，所以只剩 (333) 与截断误差。用的是 $m=M,\ u=v\mid CFf$ 的**第一域** GRH，经 SUBFIELD §1.4。没有对任一未知 Fourier 系数假定平方根消去。

### 3.4 全体方向与全体模数上的误差

固定 $N,D$。应用 $P_f$ 前，每个方向误差分量的模至多
$$
        \epsilon_{ND}=
        \frac{I(r)\tau(D)}{D\log N}\frac{R^{1-4b}}{8N^3}
           \le \frac{R^{-159}}{2N^3\log N} .
$$
用到 $I(r)\le\tau(D)\le2\sqrt D$。$P_f$ 是收缩，故这一对 $N,D$ 在 (333) 全部坐标中的合计范数至多
$$
 \epsilon_{ND}
 \left(\kappa_q\sum_{e\mid r,\ e>1} H(e)
                 \sum_{f\mid e}\frac{\psi(f)^2}{\psi(e)}\right)^{1/2}
 \le \epsilon_{ND}\sqrt{7/3}\,D .
$$
因为 $\psi(f)/\psi(e)\le f/e$、$\sum k^{-2}\le7/4$，且 $H(e)\le\varphi(e)$（逐素数验 $I(\ell)^2 w_\ell\ge1$）。最后 $\sum_{e\mid r}\varphi(e)\psi(e)=r^2$，由原始向量数或逐素幂望远镜即得。

对给定 $N$ 用 $\sum_{D\mid M}D\le M(1+\log M)<.52N\log N$，故范数误差小于 $.4R^{-159}N^{-2}$。再用 $N\equiv3\bmod4$ 的步长，
$$
 .4\sum_{N>2^{39},\,N\equiv3\bmod4}\frac1{N^2}
 \le\frac{.4}{4(2^{39}-1)}<2^{-42}.
$$
逆三角不等式与 (332) 给 (329)。即使 $Y$ 远大于桥段起点，这笔误差也不用按窗数再次放大。

## 4. 检查与限制

从本目录运行

~~~sh
python3 -I -B -S code/primitive.py | cmp - code/receipts/primitive.txt
~~~

[收据](code/receipts/primitive.txt) 核对有理指数、对数界及 $b=40$ 至 2048 的端点；用卷积密度的容斥公式检查八个中心高度，该项只是实现核对。由素数幂逆枚举 $1027\le N<65536,\ N\equiv3\bmod4$ 的 16128 个位置，其中有 173 个分歧候选和 3 个 $N+M$ 处的异位候选。另取 $N>2^{39}$ 的 299 次根距离检查，138 次相距不到 1%。以直接枚举方向核 184 次 (332) 分拆和 260 个群大小，再以小惰性素数核 2220 组 $(p,D,f)$，含 7156 个消去的反演项。没有用数值零点来证明 GRH。

若只对每个域独自取绝对值，等次数的极点项会消失，但 $P_f$ 要用到的角度间差异没有被控制。[REPEATED](REPEATED.md) 的改动表保留右半平面零极点，却不能同时保留 (330) 的精确 Dirichlet 系数及函数方程。故本篇确实记录了一种改动时会被破坏的信息。仍需在未改动的数域上对 (333) 的带符号和给足够小的上界。
