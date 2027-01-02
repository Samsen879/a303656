# 高度 32 的线性分裂公式

## 1. 结论（P-GRH-60 续，CONDITIONAL）

> 对每个正偶数 $a$ 和每对正奇因子 $u,v\mid a$ 满足 $u\mid v$ 或 $v\mid u$，取 $\zeta_a=\exp(2\pi i/a)$ 和正实根。数域 $K_{a,u,v}=\mathbb Q(\zeta_a,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

这是 P212 假设的一部分。不限 $a$ 的 2 部。归约到 (2293) 时只需可比分母。若希望对任意正奇因子 $u,v$ 作同样的单行公式，须在上述假设中去掉整除关系的限制，下文证明逐字相同。

取 $N=1+m_0>2^{41}$ 为奇数，$u,v\mid m_0$ 为正奇因子，满足上述整除关系。$N$ 不是完全幂。对于 $1\le k\le\lceil\lg N\rceil$ 的任意整数，§§2–5 给出显式实线性式 $\mathcal L_{m_0,u,v;k}$，使
$$
 \boxed{\quad
 \left|\mathbf1_{\{N\ {\rm prime\ and\ splits\ completely\ in}\ K_{m_0,u,v}\}}
       -\mathcal L_{m_0,u,v;k}\right|<3N^{-4} .
 \quad}                                                             \tag{2312}
$$
线性式的变量只有上面域中 $a$ 为 $m_0$ 倍数、$a<N^{2+2/k}$ 的
$\sum_\rho V(\rho) x^\rho$，$|\Im\rho|\le 32k$，含重数。系数、变换、$x$ 的表都不读 $N$ 的素性或两阶。不含其它素数的阶或分歧处的 Euler 因子。不需要舍入。线性指对带重数的零点测度积分。

* $k=1$ 时只要**固定高度 32**，$a<N^4$。$k=4$ 时高度 128，$a<N^{5/2}$。
* [SPHERE (2274)](SPHERE.md) 可在单个较小域上工作，所用高度为 $11\lceil\lg N\rceil$。这里以更多圆分模数换取高度。没有降低到实际可以计算全部零点的复杂度。
* (2312) 中的 GRH 也用于高度外的零点。没有从有限高度的真伪检验推出 (2312)。
* 对每个奇 $M$，有 $K_{2M,u,v}=K_{M,u,v}$。故在 [COMPARABLE (2292)](COMPARABLE.md) 可逐处用 $\mathcal L_{2M,u,v;1}$ 换掉 $\mathcal Z^0_{M,u,v}$，门槛不变。精确的单一未证输入见 §6。

## 2. 一次消掉所有分歧底数

### 2.1 记号

以下 $m$ 为 $m_0$ 的正整数倍，$x=m+1,\ b=\lceil\lg x\rceil$。暂不要求 $x$ 为非幂。设 $E_n=K_{n,u,v}$，$m\mid n$，$d_n=[E_n:\mathbb Q]$，$c_n(h)$ 为 $-\zeta'_{E_n}/\zeta_{E_n}$ 的 Dirichlet 系数。对 $h=1$ 定义 $c_n(1)=0$。有
$$
 d_n=uv\varphi(n),\qquad |\Delta_n|^{1/d_n}\le15 d_n.               \tag{2313}
$$
确实，先用 $n$ 的奇部上的 [P98 (Z2)](../n-tail-20261213/ZEROSETS.md) 及 [SPLIT §2.1](SPLIT.md)。扩充到 $\mathbb Q(\zeta_n)$ 的相对次数为 2 的幂，原来两根的相对次数 $uv$ 为奇数。合成域的相对次数必须同时为这两数的倍数且至多其积，故为积。分母奇，只需 3、5 的实根。将两者的 $u,v$ 个幂次分别和圆分基相乘，由次数得整元格基（不要求张满整数环）。按 [SUBFIELD §1.2](SUBFIELD.md) 的嵌入矩阵列长相乘再平方即得判别式上界。$n>2$，所有域全虚。

记 $\mathfrak r(m)=\prod_{\ell\mid m}\ell$，积仅过素数。对任意正整数 $j$ 定义
$$
    A_m=\frac{c_m(m+1)}{d_m\log(m+1)},\qquad
    C_m(j)=\sum_{d\mid(\mathfrak r(m),j)}\mu(d)d
                     =\prod_{\ell\mid(m,j)}(1-\ell).
$$
有 $0\le A_m\le1,\ C_m(1)=1,\ |C_m(j)|\le j$。关键的逐系数恒等式为
$$
 \sum_{d\mid\mathfrak r(m)}\mu(d)d\,\frac{c_{md}(h)}{d_{md}}
      =
 \begin{cases}
      C_m(j)\log(h)\, A_{mj} & h=1+m j,\ j\ge1,\\
      0 & \text{其余}.
 \end{cases}                                                       \tag{2314}
$$
这里 $A_{mj}$ 的下标是乘积 $m j$。特别地右端保留所有真幂。只用素数上的分裂条件会在递推中丢项。

### 2.2 剩余域映射的初等描述

若 $h$ 不是素数幂，两侧均为零。给定 $h=\ell^s$，在有限 Galois 域 $E$ 上看所有环同态 $\pi:\mathcal O_E\to\overline{\mathbb F}_\ell$，均保 1。每个剩余次数 $f$ 的上方素理想给 $f$ 个这样的同态，恰在 $f\mid s$ 时由 $\ell^s$ 次 Frobenius 幂映射固定。由 Euler 因子，
$$
  c_E(\ell^s)/\log\ell
       =\#\{\pi:\pi^h=\pi\}.                                       \tag{2315}
$$
这里 $\pi^h$ 指逐值取 $h$ 次方。映射总数至多域次数，可由 $\mathcal O_E/\ell$ 的维数和 CRT 得到；由此也得 $A_m$ 的界。

对 Galois 子域 $F\subset E$，延拓一个给定的映射时，$\operatorname{Gal}(E/F)$ 在所有延拓上传递。证明如下。上方素理想存在，因为非零素理想扩张再收缩等于自身（乘逆理想即证，亦见 SPLIT §2.2），有限域嵌入可延拓。取整元的加法基 $(x_i)$，则
$\prod_{g\in\operatorname{Gal}(E/F)}(T-\sum_i Y_i g x_i)$ 的系数都在 $\mathcal O_F$。用任意两个延拓分别作用，得同一多项式。代入一个延拓给出的线性根，由多项式环无零因子，必在另一侧出现同一线性根。这就证明传递性。

记 $I_\pi=\{g:\pi g=\pi\}$。它在 $F$ 的像是限制映射的稳定子。包含关系直接，反向先任取一个自同构的提升，再用上述传递性修正。在素于 $\ell$ 的单位根上，约化是单射，因为 $X^t-1$ 无重根。故 $I_\pi$ 固定这些单位根。在 $\mathbb Q(\zeta_{\ell^a})$ 上则得到整个单位群。事实上各个 $1-\zeta_{\ell^a}^j$（$(j,\ell)=1$）互为整单位倍，因指数可以互取逆。其积为 $\ell$，$1-\zeta_{\ell^a}$ 的绝对范数为 $\ell$，故该主理想商环有 $\ell$ 个元素，且 $\ell$ 上方只有一个素理想，映射唯一。

### 2.3 当 $\ell\mid m$ 时的整倍抵消

令 $\ell\mid n$。从 $E_n$ 增到 $E_{n\ell}$ 的次数为 $\ell$。每个 $\pi$ 的稳定子都包含整个相对 Galois 群。须小心 $\ell\mid u v$ 时两根上也可能有非平凡作用，不能仅从圆分部分的分歧作结论。

在 $E_{n\ell}$ 上，自同构以 $(a,z_1,z_2)$ 记，分别是对 $\zeta_{n\ell}$ 的乘指数和对两根的平移（模 $u,v$）。乘法为 $(a,z)(a',z')=(aa',z+az')$，因模数都整除 $n$。用 §2.2 取 $\sigma\in I_\pi$，其乘指数模 $n$ 为 1，模 $n\ell$ 非 1。具体地在 $\ell$ 部取 $1+\ell^{v_\ell(n)}$，其余部分必为 1。将它提升到 $[u,v]$ 的去 $\ell$ 部次幂，得 $s=(a,z)$，$a$ 仍非平凡，$z$ 只留 $\ell$ 部。因原乘指数在平移群上为 1，取幂时平移直接相加。

若 $\ell=2$，两分母奇，$z=0$。若 $\ell$ 奇，另取 $\tau\in I_\pi$ 在 $\ell$ 部的乘指数为 2。则
$$
           [\tau,s]=\tau s\tau^{-1}s^{-1}=(1,z).
$$
因为 $a$ 在整个平移群作用平凡，$\tau$ 自身的平移恰相消，而 $2z-z=z$。于是 $s[\tau,s]^{-1}=(a,0)$，得到 $I_\pi$ 中相对群的非平凡元素。两种情况都证明了所需包含关系，因相对群的阶是素数。

由传递性每个剩余域映射恰有一个延拓，Frobenius 幂是否固定也不变。因此
$$
 c_{n\ell}(\ell^s)=c_n(\ell^s),\qquad
 d_{n\ell}=\ell d_n .
$$
在 (2314) 中把 $d,\ell d$ 配成对（$\ell\nmid d$），逐对为零。

### 2.4 当 $\ell\nmid m$ 时的模数放大

若 $m\nmid h-1$，单位根已使每项为零。否则写 $h=1+m j$。$d\mid\mathfrak r(m)$ 时仍有 $\ell\nmid md$，所以只有 $d\mid j$ 可能贡献。对这些 $d$ 比较 $E_{md}\subset E_{mj}$，后者是前者添 $\zeta_{mj}$，且 $\ell\nmid mj$。每个剩余域映射的延拓数等于相对次数，因约化在新增单位根上单射，相对群的稳定子平凡。若下方映射由 $h$ 次幂固定，则每个延拓也固定，因为 $h\equiv1\bmod mj$，与自身取幂后在新增单位根上也相同；再用传递性和约化单射即知两映射相同。反方向直接。所以
$$
               c_{md}(h)/d_{md}=c_{mj}(h)/d_{mj}.
$$
这一步包括 $\ell=3,5$，没有假设下方域在 $\ell$ 不分歧。代入即得 (2314)。

## 3. 高度与卷积

### 3.1 一个不依赖 $d$ 的核

令 $L=8bk,\ h_0=1/(12k),\ \beta=11k,\ T=32k$。取 $L$ 个 $[-h_0,h_0]$ 上均匀概率密度的卷积除以在 0 的密度值 $c_0$，记为 $\sigma$。支撑半长 $D=2b/3<\log x$，后一式由 $(b-1)\log 2>2b/3$，$b\ge42$。故 $\sigma(-\log x)=0$ 且有邻域消失。它偶，中心最大，在右半轴非增，$c_0\ge1/(2D)$。这些性质由移动平均归纳得到，见 [PRIMITIVE §2.2](PRIMITIVE.md)。还有 $|\sigma'|\le1/h_0$。事实上少一次卷积的密度在 $[0,h_0]$ 上至少是其最大值的一半，因为上一次移动区间包含 $[0,h_0]$。故其最大值不超过 $2c_0$，再写最后一次移动平均的导数为端点差即得。

置
$$
 \begin{split}
   a_0&=(1-1/x)^{-1},\qquad F(t)=a_0 t e^{-\beta t}\sigma(t),\\
   v_x(t)&=(1-e^{-t}/x)F'(t),\qquad
   V_x(s)=\int_{\mathbb R}e^{st}v_x(t)\,dt,\qquad
   \Omega(s)=c_0^{-1}\big(\sinh(h_0s)/(h_0s)\big)^L .
 \end{split}                                                       \tag{2316}
$$
则 $v_x(0)=1$，$\int v_x(t)/(1-e^{-t}/x)\,dt=0$。此处省略核的参数 $k$。写 $U(s)=a_0\Omega'(s-\beta)$，有
$$
       V_x(s)=-s U(s)+(s-1)U(s-1)/x .
$$
不必对 $F$ 再加二次校准项。极点项在 $d$ 上自动抵消。

### 3.2 取零点

只在这里和 §3.3 调用 GRH。对 $d\mid\mathfrak r(m)$，使用 §1 中 $\zeta_{E_{md}}$ 即 $\zeta_{K_{md,u,v}}$ 的 GRH，不涉及第二族。记
$$
 Z_m=-\frac{1}{\log x}
       \sum_{d\mid\mathfrak r(m)}\frac{\mu(d)d}{d_{md}}
         \sum_{\substack{\rho\ {\rm of}\ \zeta_{E_{md}}\\
                   0<\Re\rho<1,\ |\Im\rho|\le T}}
                 x^\rho V_x(\rho).                                 \tag{2317}
$$
带内共轭两侧和实零点均计重数。$Z_m$ 实。用 [SPLIT §§3.1–3.3](SPLIT.md) 单域式及 [SPHERE §3.2](SPHERE.md) 的换序证明。其输入逐项满足，因 (2313) 给出 P205 §§1.1–1.4 的全虚域判别式上界，$v_x$ 有紧支撑、至少两阶连续导数，$x e^t$ 在支撑上离 1 有正距离。具体地，沿 $\Re s=2$ 的二次衰减由分部积分给出。常数项乘 $v_x(-\log x)=0$，全虚域的 Gamma 项为 $-\frac12\int v_x(t)/(1-e^{-t}/x)\,dt=0$。极点项的分子 $xV_x(1)+V_x(0)$ 在所有 $d$ 相同，分母 $d_{md}=d d_m$，故加权后乘
$\sum_{d\mid\mathfrak r(m)}\mu(d)/d_m=0$。逆 Mellin 积分在 $h$ 的系数是 $v_x(\log(h/x))$。

因此 (2314) 给出
$$
  Z_m=A_m+\sum_{j\ge2} w_m(j) A_{mj}+\varepsilon_m,\qquad
  w_m(j)= C_m(j)\frac{\log(1+m j)}{\log x}
         v_x\left(\log\frac{1+m j}{x}\right),                       \tag{2318}
$$
其中 $\varepsilon_m$ 只来自 $|\Im\rho|>T$。对每个 $m$ 实际只有有限项。

### 3.3 截断的绝对误差

继续只取 $\zeta_{K_{md,u,v}}$ 的 GRH。对 $s=1/2+i\gamma,\ |\gamma|\ge T$，在以 $s-\beta$ 和 $s-1-\beta$ 为心、半径 $1/4$ 的两个圆盘上，
$$
  |h_0\Re z|\le47/48,\qquad
  |\Im z|\ge(127/128)|\gamma|,\qquad
  \left|\frac{\sinh(h_0 z)}{h_0 z}\right|
             \le\frac{48\cosh(47/48)}{127}\frac T{|\gamma|}
             <.58\,\frac T{|\gamma|}.
$$
使用 $|\sinh(a+i b')|\le\cosh a$。由 Cauchy 导数界，$c_0^{-1}\le4b/3,\ a_0<1.001$，故 $|U(s)|,|U(s-1)|\le 10b(.58T/|\gamma|)^L$，于是
$$
                   |V_x(s)|\le20 b T (.58)^L(T/|\gamma|)^3 .
$$
在 $s_0=1/2+T$，$T+1/2<x$。由同一域的 [SPLIT (6)–(8)](SPLIT.md) 及 PRIMITIVE §2.3，$d_{md}<x^4$，有
$$
 \begin{split}
 \sum_{|\gamma|>T}(T/|\gamma|)^3
    &\le T\sum_\rho\frac{2T}{T^2+\gamma^2}\\
    &\le T\left\{ d_{md}\left(\log(15d_{md})+\log(s_0/(2\pi))\right)
                  +2/s_0+2/(s_0-1)\right\}\\
    &<6T d_{md}\log x.
 \end{split}
$$
每次估计一个指定域，不对高度以内的各域误差取绝对值。由
$\sum_{d\mid\mathfrak r(m)}d\le m\sum_{h\le m}1/h\le m(1+\log m)<xb$，
$$
         |\varepsilon_m|<2^{17} b^2 k^2 x^{3/2}(.58)^{8 b k}
                         <x^{-4}.                                  \tag{2319}
$$
末步先取 $k=1,b=42$，用 $2^{17}42^2 2^{231}(.58)^{336}<.026$；增大 $b$ 时对以 $2^b$ 代 $x$ 后的比值用 $(43/42)^2 2^{11/2}(.58)^8<1$，再增大 $k$ 用 $4(.58)^{336}<1$。

## 4. 右侧诸项的压缩

这是使用较宽支撑的理由。比中心小的幂已在 (2314) **严格消失**，$v_x(t)$ 在 $t<0$ 即使很大也不造成算术端损失。对于 $j\ge2$，有
$$
           0<t=\log((1+m j)/x)\le\log j,\qquad
           e^{-\beta t}\le j^{-11k}\exp(11 k/m).
$$
由 (2316) 和导数估计，
$$
 |v_x(t)|\le a_0(1+23 k t)e^{-11kt},\qquad
 |w_m(j)|\le 10k j^{2-11k}.
$$
后一式用 $\log x>28,\ |C_m(j)|\le j,\ a_0e^{11k/m}<1.001$，以及
$$
  1.001(1+23t)(1+t/28)e^{-t}
     \le1.001(1+(23+1/28)\cdot.37+(23/28)\cdot.55)<10,
$$
因 $t e^{-t}\le1/e,\ t^2 e^{-t}\le4/e^2$。常数中可用 $k/m\le42/(2^{41}-1)$。所以
$$
       \sum_{j\ge2} j^{4k}|w_m(j)|
       \le10 k\cdot 2^{2-7k}\left(1+\frac{2}{7k-3}\right)
       \le15/32<1/2 .                                               \tag{2320}
$$
用首项及从 2 开始的积分，右边自 $k=1$ 起递减。

## 5. 有限反演

固定开始的 $N$ 和 $k$。在 $1\le r\le N^{1/k}$ 的整数上按 $r$ 递减计算
$$
 \mathcal L(r)=Z_{m_0 r}
     -\sum_{\substack{j\ge2\\(rj)^k\le N}} w_{m_0 r}(j)\mathcal L(rj),
     \qquad \mathcal L_{m_0,u,v;k}=\mathcal L(1).                    \tag{2321}
$$
这是一条有限线性式，所有 $m=m_0 r$ 都有 $md\le m^2<N^{2+2/k}$。**不能在中途丢掉 $m+1$ 为真幂的行。** 沿乘法路径展开。长度 $h$ 的路径上 $r=\prod_{i=1}^h j_i$，系数绝对值之和即使各自乘 $r^{4k}$ 也小于等于 $2^{-h}$，直接由 (2320) 迭代。代入 (2318)，所有未越界的 $A_{m_0 r}$ 内项消去；未越界的截断误差和小于 $2N^{-4}$。初次越界的路径均有 $r^{4k}>N^4$，又 $0\le A_{m_0r}\le1$，所以越界项绝对和小于 $N^{-4}\sum_{h\ge1}2^{-h}=N^{-4}$。

由此对任何 $N$ 有 $|\mathcal L(1)-A_{m_0}|<3N^{-4}$。开头 $N$ 非真幂。若为合数 $A_{m_0}=0$。若为素数则不整除 $30m_0$，由 (2313) 的基在此素数上无分歧（圆分根及两二项式的判别式均为单位，对应基的迹矩阵非退化），(2315) 归一化后为完全分裂指示。这证明 (2312)。

## 6. 回到同一历史的 (12)

在 [COMPARABLE §1](COMPARABLE.md) 给定的全部 $M$，保留 (2290)–(2292) 的 $\psi,G,X,l$ 和二重差分。只把 (2292) 中 $\mathcal Z^0_{M,u,v}$ 换成 (2321) 中的 $\mathcal L_{2M,u,v;1}$，所得平方费用仍保留有序异对和对角的一次项，记为 $\mathcal Q^{32}(Y)$。所有候选及差分可在完全不了解 $N$ 素性及两阶时写出。**未证的单一条件**是
$$
       \boxed{\qquad
          \mathbf S_{\rm GRH}^{32}\colon\quad
          \liminf_{n\to\infty}\mathcal Q^{32}(2^n)\le .02623338 .
       \qquad}                                                      \tag{2322}
$$
在开头的 GRH 下，若 (2322) 成立，则 (2293) 后所列的全部结论成立。这里并不声称两个带容差的输入在等号边界互相蕴含。

证明只需核新误差。此处 $m_0=2M$ 且 $M$ 奇，Kummer 条件与 (2292) 逐项相同。用 [COMPARABLE §4](COMPARABLE.md) 每行两个差分的一范数各至多 $160M$，对 (2312) 累加，向量、标量的总误差分别小于
$$
  480\sum_{N>2^{41}}N^{-3}\le240\cdot 2^{-82}<2^{-74}.             \tag{2323}
$$
故在 (2296) 可用 $\eta=2^{-74}$。对 $\mathcal Q^*$ 的每个有限截断同样得上界 $.026233381$，从 [FRONT §6.12](FRONT.md) 的前缀接入。具体地，对任何有限面板、每一 parity、每颗一次指定的目标、新旧全体历史，原 D-CRIT §10 (12) 均有 $B_V<1/25$，得到 (N)，再由 P1 得 LP，另加 A2、V 得 [REPORT §3.1](REPORT.md) 的密度结论。不改变 schedule 或阈值。

此推论只用 §1 的第一族，GRH 的全部使用位置是 §§3.2–3.3。即使取 $|\Im\rho|\le32$，(2322) 仍是越来越多不同域中的**联合**估计。按域次数取绝对值再加，只能给极粗的界。该变换没有证明 GRH 逻辑上不能推出 (2322)，也未把一个逐域常数改善视为该联合估计。关于只保留已有 GRH 数值后果的具体障碍见 [JOINTTRACE §1](JOINTTRACE.md)。

## 7. 数值与重放

本目录执行

~~~sh
set -euo pipefail
python3 -I -B -S code/flatheight.py | cmp - code/receipts/flatheight.txt
python3 -I -B code/lowbeta.py | cmp - code/receipts/lowbeta.txt
~~~

第一条用标准库检查 §§3–6 的常数，并另外作如下检查。

1. 对 $m=6,10,12,18,30,36,42,50,54,60,70,90$，取 $u$ 为奇部，$v=u/(u,5)$，遍历每个 $\ell\mid m$，所有模 $m\ell$ 乘指数 $\equiv1\bmod m$ 且不等于 1 的提升及全部两轴平移。为第二个自同构取两套平移。按群乘法核 §2.3，27012 例，其中 22572 例 $\ell\mid uv$，4440 例 $\ell=2$。这里核的是从任一此类提升得到纯提升的运算，不预设惯性群含所有平移。
2. 在 $2\le m\le100$ 偶、$\ell\le1007,\ \ell^s\le10000$ 上，由圆分域 $1/\varphi(\ell^{v_\ell(n)})$ 和去掉 $\ell$ 部后的整除关系直接复算 10950 个 (2314) 的局部式，其中 905 个 $\ell\mid m$。对 $\ell>5,\ \ell^s\equiv1\bmod m$ 用 $u$ 为奇部，$v=u/(u,3)$，另核 1175 例，含 358 个 $s>1$ 的例子。一边取幂，一边直接枚举两阶，惰性素数中心与 fibrekit 核对。
3. 取 $k=1,2,3$，对 180 行的有理试表，系数直接取 (2320) 之前的上包络配一个交替符号。分别将 2593 条乘法路径直接求和，与从最后一行反解所得的第一行比较，并核全部 180 行。

第二条仅作浮点诊断，使用 mpmath 1.3.0，46 位，**不认证任何零点齐全性**。用较小的卷积次数在小域检查符号、中心归一化、真幂和 Gamma 项，非 (2319) 的适用区间。

* $m=4,\ u=v=1$，$L=18,\ h_0=1/12,\ \beta=11$。两域为 $\mathbb Q(i)$ 和 $\mathbb Q(\zeta_8)$，均全虚。其 Euler 因子比较等价于在 8 的正、负两个本原实特征上各取一半的负值（按四个奇类直接检验）。支撑内 $5,9,13,17$ 的系数分别是 $\log5,-\log3,\log13,-\log17$。算术值 $1.0002520081964823$，在高度 32 内检出的正纵坐标各 14 个，连同负纵坐标的零点和为 $1.0002502783367266$。扣去另三项后得到 $.9999982701402442$。
* $m=2$ 的对照试算，$L=12$。首域为 $\mathbb Q$，全虚域公式不适用。只用 Dirichlet beta 的低零点，差约 $.188814$。相应的奇特征 Gamma 因子给出的补项为 $\int F(t) x e^t/(1+x e^t)^2 dt/\log x$，因为 $\int v_x(t)(x e^t)^{-1}/(1-(x e^t)^{-2})\,dt=\int F'(t)/(1+x e^t)\,dt$。实算补项 $-.1882629776404211$，补后差 $.000551009$ 以内。这个诊断不用于 §6。
