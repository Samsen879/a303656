# 1. 惰性完全分裂的显式 dyadic 上界

**P-GRH-03 · CONDITIONAL。** 使用基线 `746e4ff051208df29c8ecaf2069cc1875ced14c8`（以下 P 号同 [GRH](GRH.md)）。本篇唯一额外假设如下。

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

设 $m\ge1$ 奇，$u,v$ 为其正因子。令
$$
 K=\mathbb Q(\zeta_m,9^{1/u},25^{1/v}),\qquad L=K(i),\qquad
 d=uv\varphi(m),\quad c=3^{1-1/u}5^{1-1/v}.
$$
令 $\Theta_{m,u,v}(X)$ 为 $X<p\le2X$ 且 $p$ 惰性、$m\mid M=(p-1)/2,\ u\mid M/h_p,\ v\mid M/g_p$ 的 $\log p$ 之和。这里 $u,v$ 对应 $9,25$，尚未排序。对所有实数 $X\ge2$，有
$$
 \boxed{\quad
 \Theta_{m,u,v}(X)\le\frac1{2d}
  +\min\left\{\frac{29X}{40d}+\frac92\sqrt X\log(4dc),
                    \frac{59X}{100d}+\frac{32}5\sqrt X\log(4dc)\right\} .
 \quad} \tag{3}
$$
只有 §4 估计零点和时用到 GRH，恰为本组 $K,L$ 的 Dedekind zeta。没有假设关于阶分布的统计独立性。相比 [P206 (F6)](../n-tail-20261213/SPLITTING.md)，这里把 $i$ 真的用于计数，也去掉 $\log X\ge10^5$ 的下限。后续可保留 $c$ 或用 $c\le15$。

**文献边界。** 检查了仓库文献索引和可用网络源。当前 Cloud 白名单不含 arXiv、期刊和常用数学文献站点。Lagarias–Odlyzko (1977)、Oesterlé（版次和年份未核）、Bach–Sorenson (1996)、Grenié–Molteni（任务所列 2016 年版本）均为 **UNVERIFIED**，定理编号、准确假设未核，未引用其估计。下面给出所需特例的自证。复用仓库内已给证明的理想、Gaussian 及周期引理，未把二手转述当作外部原文。

## 2. 次数、判别式和二次扩张

### 2.1 三个基的张量积

$u,v$ 奇，故可用 $3^{1/u},5^{1/v}$，例如 $(9^{1/u})^{(u+1)/2}/3=3^{1/u}$。按 [P98 (Z2)](../n-tail-20261213/ZEROSETS.md) 取 cyclotomic 模数 $m$ 或 $4m$。两向量在 $(\mathbb Z/[u,v])^2$ 中生成的群大小是 $uv$，故 $[K:\mathbb Q]=d,[L:\mathbb Q]=2d$。关键是有理数的正实奇次根若在一个 abelian cyclotomic 域中，其所有共轭均实，而该奇次幂方程的实根唯一。比较 $3,5$ 赋值就排除了非平凡关系。这也涵盖 $3\mid m$、$5\mid m$ 时的二次子域及添加 $i$ 后的情形。没有把这个次数公式外推到偶数 $u,v$。

对模数 $b=m,4m$ 取 cyclotomic 幂基和两个根式的幂基，积单项式由次数恰为一组整的 $\mathbb Q$ 基。所有根的选择独立遍历嵌入，迹矩阵是三个迹矩阵的张量积。cyclotomic 部行列式绝对值至多 $\varphi(b)^{\varphi(b)}$，用嵌入矩阵每行的长度。$x^n-a$ 的判别式绝对值为 $n^n a^{n-1}$，由各根处导数之积。整数环判别式再除以格指数平方。因此
$$
 |\Delta_K|^{1/d}\le dc,\qquad |\Delta_L|^{1/(2d)}\le 2dc . \tag{4}
$$
$K$ 的此基判别式是奇数，因为 $\Phi_m$ 模 2 整除可分的 $T^m-1$ 且两个根式部分均奇。故 2 在 $K$ 不分歧，迹配对模 2 非退化。也可直接沿 (Z1) 的格夹逼得到 $\mathcal O_K/2$ 是有限域之积。

### 2.2 每个素理想的差和重数

用 $c_E(n)$ 表示 $-\zeta'_E/\zeta_E$ 的 Dirichlet 系数，$E=K,L$。由 [P205 §1.1](../n-tail-20261213/SPLITTING.md) 的理想分解与范数乘法，在 $K$ 的素理想 $\mathfrak p$ 上，若 $2\notin\mathfrak p$，则 $\mathcal O_L$ 在这里由基 $1,i$ 给出。事实上 $z\in\mathcal O_L$ 的两个系数分别是 $(z+\bar z)/2,(z-\bar z)/(2i)$，横杠在此只表示固定 $K$ 的非平凡自同构，分子处理后均在 $\tfrac12\mathcal O_K$。故模 $\mathfrak p$ 的分解由 $T^2+1$ 决定。$N\mathfrak p\equiv1\bmod4$ 时分裂，$\equiv3\bmod4$ 时惰性。

若 $\mathfrak p\mid2$，则 $(1+i)^2=2i$ 迫使每个上方素理想的分歧指数为偶数，因 $v_{\mathfrak p}(2)=1$。这些指数乘相对剩余次数之和是 2，故恰有一个，上方剩余次数为 1。为核对这个和，取 $\mathcal O_L$ 在 $i$ 系数上的像为分式理想 $J$，核为 $\mathcal O_K$。模 $\mathfrak p$ 后，像为 $J/\mathfrak p J$，任何像为零的类均可减去 $\mathfrak p\mathcal O_L$ 中元素后由 $\mathcal O_K$ 表示。且 $\mathfrak p\mathcal O_L\cap\mathcal O_K=\mathfrak p$，因为乘 $\mathfrak p^{-1}$ 后落在 $\mathcal O_L\cap K=\mathcal O_K$。故总维数为 $1+1=2$，再用素理想分解取范数即可。

逐个 $\mathfrak p$ 的 Euler 项给出
$$
 c_K(n)/d-c_L(n)/(2d)\ \ge0,\qquad
 \frac{\zeta_L(s)}{\zeta_K(s)}
      =\sum_{0\ne I\subseteq\mathcal O_K}\frac{\chi_4(NI)}{(NI)^s}
           \quad(\Re s>1),                                     \tag{5}
$$
其中 $\chi_4$ 在 $1,3\bmod4$ 分别为 $1,-1$，偶数为 0。分裂时系数差为零，惰性时只保留奇数幂的 $K$ 项，分歧时保留一半。被 $\Theta$ 计入的 $p$ 不整除 $30m$，由 (Z1) 在 $K$ 完全分裂，各素理想范数均为 $p\equiv3\bmod4$，故差为 $\log p$。

### 2.3 避免把同一零点的误差计三次

还需 $\zeta_L/\zeta_K$ 在 $0<\Re s<1$ 全纯。$K=\mathbb Q$ 时 (5) 是交错的奇数级数，部分和有界，分部求和即可。其余 $K$ 全虚，写 $d=2h$。以下只为证明全纯性，极限时不需知道任何域的单位基长度。

每个逆理想类选与 2 互素的整理想 $\mathfrak c$。给定代表 $\mathfrak a$，在 $\mathfrak a^{-1}/\mathfrak p\mathfrak a^{-1}$ 对每个 $\mathfrak p\mid2$ 选非零元，由 CRT 同时取到一个 $x$，则 $x\mathfrak a$ 是所需代表。令 $l=N\mathfrak c$。在 $\mathfrak c$ 上使用
$$
             w(x)=\chi_4(l)\chi_4(N_{K/\mathbb Q}x).
$$
它在 $4\mathfrak c$ 的陪集上常值，$w(0)=0$，按单位不变，且 $x\ne0$ 时等于 $\chi_4(N((x)\mathfrak c^{-1}))$。因模 2 的迹配对非退化，可取整数 $y\in\mathcal O_K$ 使 $\operatorname{Tr} y$ 奇。$1+2y$ 模 4 可逆，范数由乘法矩阵得 $1+2\operatorname{Tr}y\equiv3\bmod4$。乘它置换 $\mathfrak c/4\mathfrak c$ 且使权变号，故陪集权之和为 0。

按 P205 §§1.2–1.3 的单位子群、对数基本域 $\mathcal F$、伸缩 $g_\eta$ 和嵌入 $\sigma$，直接用未归一化格计算
$$
 \int_{\mathcal F}\int_0^\infty t^{hs}
       \sum_{x\in\mathfrak c}w(x)e^{-\pi t\|g_\eta\sigma x\|^2}
                              \frac{dt}{t}\,d\eta .
$$
在 $\Re s>1$ 依 P205 的轨道换元，此式等于该类 (5) 级数乘
$w_0(\pi^{-s}\Gamma(s))^h l^{-s}/(h2^{h-1})$，$w_0$ 为有限单位指数。核可先按绝对值换序。大端因 $w(0)=0$ 指数下降，小端按 $4\mathfrak c$ 分陪集，用 [本地 Gaussian 恒等式 (Z9)](../n-tail-20261213/KUMMER.md) 后频率零项消失。具体取直接格与对偶格在 $\overline{\mathcal F}$ 上非零最短长度的共同正下界 $\rho$，可取两格在 $\eta=0$ 的最短长度之小乘 $\exp(-\max_{\overline{\mathcal F},i}|\eta_i|)$。两端的非零频率和分别由
$\sum_{j\ge1}(2j+3)^d e^{-\pi j^2\rho^2 T}$ 控制，$T=t$ 或 $1/t$，小端再乘 $4^d t^{-h}/\operatorname{covol}(\sigma(4\mathfrak c))$。这是把不交半径 $\rho/2$ 球按宽度 $\rho$ 分组。故整个积分对 $s$ 全纯。由 Gamma 无零性和有限类求和，得所需全纯性。特别，$K$ 的每个非平凡零点按重数包含在 $L$ 的零点中。这一步不引入任何新的零点假设。

## 3. 光滑 explicit formula

### 3.1 成对的零点展开

对 $E=K,L$ 记 $n=[E:\mathbb Q]$、$\Delta=|\Delta_E|$，置
$$
 \xi_E(s)=s(s-1)\Delta^{s/2}\gamma_E(s)\zeta_E(s),\qquad
 \gamma_E(s)=
 \begin{cases}
 \pi^{-s/2}\Gamma(s/2)&E=\mathbb Q,\\
 ((2\pi)^{-s}\Gamma(s))^{n/2}&E\text{ 全虚}.
 \end{cases}
$$
由 P205 (F1)–(F3) 这是全纯函数，$\xi_E(s)=\xi_E(1-s)$。对 $L$ 使用同一个证明，§2.1 的单项式基、全虚性和 $\Delta\le(225n)^n$ 满足 P205 §§1.1–1.4 用到的全部输入。对 $\mathbb Q$，将 (Z9) 用在 $\mathbb Z$ 得 $\theta(t)=t^{-1/2}\theta(1/t)$，$\theta(t)=\sum_{j\in\mathbb Z}e^{-\pi j^2t}$。在 $\Re s>1$ 积分 $(\theta(t)-1)t^{s/2}/(2t)$，按 $t=1$ 断开并在小端代入反演，得
$$
 \gamma_{\mathbb Q}(s)\zeta(s)
 =\frac1{s-1}-\frac1s+
 \int_1^\infty(\theta(t)-1)\frac{t^{s/2}+t^{(1-s)/2}}{2t}\,dt.
$$
Euler 乘积排除 $\Re s>1$ 的零点，在 $1+it,\ t\ne0$ 用 P206 §2 中 $3+4\cos v+\cos(2v)\ge0$ 的乘积论证。对称性和两极点留数排除其余边界以及 $\Re s<0$。故零点恰在开临界带。

给出所用展开以固定常数项。写 $F(z)=\xi_E(1/2+z)$，偶函数。对 $R\ge4$ 取
$$
 \log |F(z)|\le M(R):=100 n(R+5)\log(1000n(R+5))\quad(|z|\le R),
 \qquad \log |F(3/2)|\ge-3n .
$$
前者反射到 $\Re s\ge1/2$。全虚域至 2 用 P205 (F2)，向右 $\zeta_E$ 至多 $2^n$，有理域至 2 用 $\zeta(s)=s/(s-1)-s\int_1^\infty\{x\}x^{-s-1}dx$。两种 Gamma 的自变量实部在 $[1/4,R+1]$，绝对值至多 $4+\lceil R+1\rceil!$，由定义分两段积分。代入 (4) 即够。后者在 $s=2$ 用 $\zeta_E(2)\ge1,\Delta\ge1$。

盘 $|z-3/2|<4R$ 内每个 $|\alpha|\le R$ 的零点除以相应 Blaschke 因子（中心值模 $\le1/2$，边界模 1）。最大模原理给出其重数总和
$N(R)\le(M(4R+2)+3n)/\log2$。特别 $\sum_{|\alpha|>4}\log(10|\alpha|)/|\alpha|^2<\infty$，分二倍段即可。在半径 $R$ 不经过零点时置
$$
 H_R(z)=F(z)\prod_{|\alpha|<R}
             \frac{R^2-\bar\alpha z}{R(z-\alpha)} .
$$
在圆盘上它无零、全纯且偶，边界模等于 $|F|$。对非负调和函数 $M(R)-\log|H_R|$，把中心与 $3/2$ 处的 Poisson 平均比较，前者不超过后者乘 $(R+3/2)/(R-3/2)$，由 Poisson 核下界直接得出（将全纯对数的幂级数与 $1+2\Re\sum_{j\ge1}(3e^{it}/(2R))^j$ 相乘取圆均值）。后者不超过 $M(R)+3n$。故 $\log H_R$ 的 $j\ge1$ 次 Taylor 系数模至多 $6(M(R)+3n)R^{-j}$，由边界非负差的 Fourier 系数即得。一次项为零，在 $|z|\le R/2$ 导数模至多 $48|z|(M(R)+3n)/R^2$。反射因子的对数导数按 $\pm\alpha$ 配对，每对模至多 $4|z|/R^2$。对固定的 $z$ 满足 $F(z)\ne0$，让 $R\to\infty$，两个误差均趋零，给出
$$
 \frac{\xi'_E}{\xi_E}(s)=
     \sum_{\rho}^{\rm sym}\frac1{s-\rho}. \tag{6}
$$
按 $\rho,1-\rho$ 配对，中心零点依重数计。以下不需要假设零点单重，也不需任何未指定的整函数指数因子。

### 3.2 紧支撑权

取 $a=4/3$ 或 $9/8$，写 $\delta=\log a$。令 $w(t)$ 在 $[1,2]$ 等于 1，在 $t\le1/a$ 或 $t\ge2a$ 为零，两段之间按 $\log t$ 线性。记
$$
 W(s)=\int_0^\infty w(t)t^{s-1}dt=
       \frac{((2a)^s-1)(1-a^{-s})}{\delta s^2}.
$$
两次分部积分即可，$W(0)=\log(2a)$。在 $\Re s=2$ 反演，单项 $(2\pi i)^{-1}\int y^s ds/s^2$ 等于 $\max(0,\log y)$，矩形向左或向右闭合，由分母的二次衰减和远侧的指数因子得出；$y=1$ 可直接积分。故常数项乘 $W(s)X^s$ 积分为 $w(1/X)=0$。对 $\Re r<2$，
$$
 \frac1{2\pi i}\int_{(2)}\frac{W(s)X^s}{s-r}ds=X^r W(r),
$$
因为 $1/(s-r)=\int_1^\infty t^{r-s-1}dt$，换序后 $w(t/X)$ 在 $t\le1$ 消失。

对 (6) 逐对换序合法。具体地 $|W(2+it)|\le100/(1+t^2)$。对一对虚部绝对值 $T\ge4$ 的零点，两个倒数和为 $2z/(z^2-\alpha^2)$，$z=3/2+it,\ \alpha=\rho-1/2$。在 $|t|\le T/2$ 模至多 $8(2+|t|)/T^2$，在 $|t|\ge2T$ 至多 $4/|t|$。中间每项分别至多 $1/\sqrt{1+(t\pm T)^2}$。三段乘 $(1+t^2)^{-1}$ 后的积分合计小于 $200\log(10T)/T^2$，可由 $\int_0^{3T}(1+v^2)^{-1/2}dv\le1+\log(3T)$ 检验。用上节的 $N(R)$ 即可。左边的 $-\zeta_E'/\zeta_E$ 则用绝对收敛级数。

### 3.3 两域之差

令 $Z_E=\sum_{\rho\text{ of }E}X^\rho W(\rho)$。从 (6) 解出 $-\zeta_E'/\zeta_E$ 并作上述积分。若 $K$ 全虚，两个域的归一化 Gamma 对数导数完全抵消，因此
$$
 \sum_n w(n/X)\left(\frac{c_K(n)}d-\frac{c_L(n)}{2d}\right)
    =\frac{XW(1)}{2d}+J-\frac{Z_K}d+\frac{Z_L}{2d},\qquad
                  J=\frac{W(0)}{2d}.                         \tag{7}
$$
若 $K=\mathbb Q,d=1$，则改为 $J=\tfrac12\int_0^\infty w(t)\,dt/(t(1+Xt))$。确实，令 $\psi=\Gamma'/\Gamma$，归一化之差多出 $(\psi(s/2)-\psi(s))/2$ 及被消去的常数，由 P205 §1.3 的 Gamma 极限积，前者为
$\sum_{j\ge0}((1/2)/(j+s)-1/(2j+s))$。在 $\Re s=2$，$j\le 2|s|$ 用 $2/(j+1)$，其余用 $|s|/j^2$，总绝对值至多 $8+2\log(2+2|s|)$，故可逐项积分。$j=0$ 消去 $W(0)/2$，余下正负相间的几何级数即所给 $J$。两种情况都有 $0\le J\le1/(2d)$。

## 4. 使用假设和常数

**本步调用且只调用 $\zeta_K,\zeta_L$ 的 GRH（§1 的 $m,u,v$）。** 所有 $\rho=1/2+i\gamma$。由 §2.3，$K$ 在 $L$ 中的零点子多重集在 (7) 上的系数从 $1/(2d)$ 改为 $-1/(2d)$。所以
$$
 \left|-\frac{Z_K}d+\frac{Z_L}{2d}\right|
      \le\frac{\sqrt X}{2d}\sum_{\rho\text{ of }L}|W(1/2+i\gamma)|.
$$
对于 $\beta>1/2,\ s_0=1/2+\beta$，由 (6)
$$
 \frac1{2d}\sum_{\rho\text{ of }L}\frac{2\beta}{\beta^2+\gamma^2}
     \le \log(2dc)+\log\frac{s_0}{2\pi}
         +\frac1d\left(\frac1{s_0}+\frac1{s_0-1}\right).          \tag{8}
$$
取实部后用 (4)、$\zeta'_L/\zeta_L(s_0)\le0$ 和 $\psi(s_0)\le\log s_0$。最后一点把 $\log t\le\log s_0+t/s_0-1$ 对 $e^{-t}t^{s_0-1}/\Gamma(s_0)$ 积分即得。

用 $w\ge0$ 和 $W$ 的乘积公式，
$$
 \left|W(1/2+i\gamma)\right|\le
 \min\left(W(1/2),\frac{D_a}{1/4+\gamma^2}\right)
 \le B_a\,\frac{2\beta}{\beta^2+\gamma^2},\quad
 D_a=\frac{(\sqrt{2a}+1)(1+1/\sqrt a)}{\log a},\quad
 B_a=\frac{D_a+(\beta^2-1/4)W(1/2)}{2\beta}.
$$
下列分数均向上。末两项是 (7) 中的主项系数与 (8) 的乘子。

|$a$|$\beta$|$W(1/2)$|$D_a$|$W(1)/2$|$B_a$|
|---:|---:|---:|---:|---:|---:|
|$4/3$|4|$6/5$|$171/10$|$29/40$|$9/2$|
|$9/8$|$13/2$|$49/50$|$413/10$|$59/100$|$32/5$|

(8) 右边 $\le\log(4dc)$，因为 $\pi>3,\ d\ge1$ 且两行均有 $s_0/6-1+1/s_0+1/(s_0-1)<2/3<\log 2$。用 (5) 和 $w$ 在所需窗上为 1 即证 (3)。例如 $m\le X,\ X\ge2$ 时，$d\le X^3$，第二种误差至多 $6.4\sqrt X\log(60X^3)$，仍保留 (3) 的首项 $1/(2d)$。

## 5. 重放

在本文目录运行 `python3 -I -B -S code/split.py`。表中对数下界用 $2\sum_{j=0}^{15} t^{2j+1}/(2j+1)$，$t=(a-1)/(a+1)$，平方根作 $10^{-16}$ 网格整数包围。检查包括 cyclotomic 与两根式的迹判别式、模 4 范数变号、两域分裂选择、$m=1$ 边界和 (3) 对真实窗的数值比较。具体有 70 个迹矩阵、107 个模 4 范数、9900 个局部系数、104315 个两阶分裂判定和 5100 个实窗比较。实窗甚至只用 $\log p<0.7(1+\lfloor\log_2(2X)\rfloor)$、$c\ge1$。数值对照不验证零点假设。
