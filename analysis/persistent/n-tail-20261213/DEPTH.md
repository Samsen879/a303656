# 先揭示所有第一位的次序障碍

## 1. 类、构造和结论（P-NTAIL-03，NEGATIVE STRUCTURAL）

考虑 [TARGET.md](TARGET.md) 的同一指数环面，把每个 prime-primary 坐标按通常的低位到高位拆成独立均匀数字。这里 $q$ 总指周期素因子，$p$ 总指被覆盖问题的惰性素数。允许任意分轮、合并和两轴不同步，单轴单素数的低位不得晚于高位。每个 $p$ 归入所读数字的最后一轮。次序和每轮 $0<\delta_j\le1/2$ 可以随面板和固定 targets 改变，一旦选择就不随低位状态改变。

记 $i_*$ 为 **第一轴 $a$ 的第二个三进数字** 所在轮。在本文构造的面板中它一定存在。令 $s_*$ 为所有 $q\ge4097$ 在两轴的第一位中，处于 $i_*$ 或更晚的不同轮数。定理适用的第一类为 $s_*\le b$，其中 $b$ 是与面板无关的任意给定非负整数。例如先揭示所有第一位再揭示所有第二位，无论同一深度内如何排序或合并，均有 $b=0$。把整个 3-primary 块放在最后有限多轮内也在类中。

要排除的费用至少逐轮支付
$$
 \mathcal B=\sum_j\frac{\mathbb E_{\rm Haar}(\sum_{p\in R_j}\tau_p)^2}{4\delta_j(1-\delta_j)} .\tag{1}
$$
这里 $\tau_p$ 是给定先前全部数字后的本轮 fibre 比例，平方在期望内。包括 R01/S1 的 $\Phi$ 及同型上包络，因为对角线用 $\mathbb E\tau_p^2\le \sup\tau_p\,w_p^c$，每个交叉项用 Haar 乘积积分，inflation 至少为 1。整块时 (9) 亦满足。此定义 **不** 包括先对真实并集消重、用正部截断或直接估计 distorted measure 的其它判据。

给定实数 $y\ge1$，令 $X=\lceil\exp(y^2)\rceil$。取 $V_y$ 为满足下列条件的全部素数
$$
 10^7<p\le X,\quad p\equiv19\bmod36,\quad
 3^{(p-1)/3}\not\equiv1\bmod p,\qquad
 t^2\nmid p-1\quad\text{对每个奇素数幂 }t\ge4097 .\tag{2}
$$
取固定 $c=(1,0)$，所有 $z_p=0$。令 $R_0=2\cdot4096\cdot15=122880$。只要 $\log y>72\cdot52$，便有
$$
 \mathcal B\ \ge\ \frac{(\log y/72-52)^2}{R_0+s_*} .\tag{3}
$$
特别地，取 $y=\exp(72(53+\sqrt{R_0+b}))$，整个上述次序类的费用都超过 1。对任意指定阈值同样可取更大 $y$。更一般地若 $s_*=o((\log y)^2)$，费用也趋于无穷，(3) 本身给出有限的显式检验。这是对真实 $9,25$、真实素数和一个固定 target 向量的障碍。它不否定按素数递增、每次揭示完整 primary 坐标的 T，也不否定按 $q^j$ 大小混排数字。

## 2. 从调和质量到费用（同一 NEGATIVE STRUCTURAL 证明）

$p\equiv19\bmod36$ 给 $p\equiv3\bmod4$、$9\mid p-1$。因 $3^{(p-1)/3}\ne1$，$\operatorname{ord}_p3$ 的 3 赋值是 $v_3(p-1)$，平方不改 3 赋值，故 $9\mid h_p$。由非平凡三次根 $\zeta$ 有 $-3=(2\zeta+1)^2$，所以 $-3$ 的阶为奇数且等于 $h_p$。特别
$$
 (a,b)=((h_p-1)/2,0)\quad\Longrightarrow\quad 3\cdot9^a+25^b=0\bmod p .
$$
解集是指数群到 $\mathbb F_p^\times$ 的同态 $(a,b)\mapsto9^a25^{-b}$ 的一个陪集。每个非空陪集占比相同，故 $\mathbb E_{\rm Haar}\tau_p=\mu(F_p)\ge1/(p-1)>1/p$。这直接保留 P-z0。用到的有限域乘法群循环性也可从根数见出。其指数为所有元素阶的 lcm，把各素数的最大幂从相应元素中取出并相乘，得到该阶的元素，而全群都满足该次幂为 1，故此阶等于群大小。

(2) 保证 $q\ge4097$ 的任何周期数字都只有第一位，且所有奇素数 $q<4097$ 的指数都不超过 15，否则 $t=q^8\ge4097$ 违规。$p$ 必须读到 $i_*$，所以最后一轮只能落在上述 $s_*$ 轮或至多 $R_0$ 个小素数数字所在轮。即使其它未使用的坐标穿插其间也无影响。由 $4\delta_j(1-\delta_j)\le1$ 和两次 Cauchy，
$$
 \mathcal B\ge \sum_j\left(\sum_{p\in R_j}\mu(F_p)\right)^2
 \ge \frac{(\sum_{p\in V_y}1/p)^2}{R_0+s_*}.
$$
给定完整前缀后的均匀计数再平均就是原环面的概率，这里没有把小块估计搬到高位，没有用 distorted measure 的独立性。在更大环境环面中仍可单取这些素数的非负项。以下自证
$$ \sum_{p\in V_y}1/p\ge \log y/72-52.\tag{4} $$

## 3. 同余和非立方条件（同一 NEGATIVE STRUCTURAL 证明）

写 $\sigma=1+1/y$，所以 $1<\sigma\le2$。以下先用 $p^{-\sigma}$。由积分夹逼 $y\le\zeta(\sigma)\le1+y$，这里 $\zeta(\sigma)=\sum_{n\ge1}n^{-\sigma}$。

**同余。** 记 $S_m=\sum_{p\equiv1\bmod m}p^{-\sigma}$。模 9 单位群为 2 生成的六阶群，模 36 用 CRT 再乘模 4 的二阶群。取所有把各生成元送到相应单位根的字符 $\chi$，非单位处取零。逐项几何级数求和给出单位为 1 的示性函数。由唯一分解、绝对收敛的 Euler 乘积和 $-\log(1-z)=\sum_{j\ge1}z^j/j$，
$$
 \frac1{\varphi(m)}\sum_{\chi\bmod m}\log\left|\sum_{n\ge1}\frac{\chi(n)}{n^\sigma}\right|
 =S_m+\sum_{j\ge2,\ p^j\equiv1\bmod m}\frac{p^{-j\sigma}}j.
$$
余项在 $[0,1]$，因为 $\sum_{n\ge2}1/(n(n-1))=1$。模 36 非主字符的部分和绝对值至多 12（完整周期相消），乘以递减正权后由分部求和绝对值仍至多 12。因此 $S_{36}\le(\log(2y)+11\log12)/12\le(\log y)/12+3$。

模 9 非主字符的 Dirichlet 级数实部都大于 $2/5$。按 $1,2,4,5,7,8$ 的顺序，奇字符的实部为 $(1,-1,1,-1,1,-1)$ 或 $(1,1/2,-1/2,1/2,-1/2,-1)$，周期内部分和非负，第一步后已保证加权和至少 $1-2^{-\sigma}$。偶非主字符的实部为 $(1,-1/2,-1/2,-1/2,-1/2,1)$。每个完整块按端点配对，由 $x^{-\sigma}$ 凸性，外端两项之和不小于两对内项之和的平均。第一块更有下界 $1-(1/2+1/4+1/5+1/7)/2>2/5$。主字符级数至少为 $2y/3$，所以 $S_9\ge(\log y)/6-2$。素数 $1\bmod9$ 必为 $1$ 或 $19\bmod36$，相减得
$$
 \sum_{p\equiv19\bmod36}p^{-\sigma}\ge (\log y)/12-5 .\tag{5}
$$

**立方例外。** 令 $\mathcal C=\{p:p\equiv1\bmod9,\ 3^{(p-1)/3}=1\bmod p\}$。将证明
$$ \sum_{p\in\mathcal C}p^{-\sigma}\le(\log y)/18+10 .\tag{6} $$
下面给出只用多项式和整数行列式的证明，不假设带有效误差的 Chebotarev 定理。

令 $z$ 是复原始九次单位根，$t=\sqrt[3]3$ 为实根。$z$ 的多项式 $Z^6+Z^3+1$ 平移 $Z\mapsto Z+1$ 后首一、模 3 为 $Z^6$、常数为 3，故不可约。这里首一整多项式的有理分解可化为首一整分解（两本原多项式之积本原，由逐素数模去即得），模 3 分解后两非常数因子的常数项都会被 3 整除，矛盾。$\mathbb Q(z)$ 的六个自同构送 $z$ 到 $z^a$，$a\in(\mathbb Z/9)^\times$，两两交换。若 $t$ 在该域中，各共轭都因与复共轭交换而为实，必等于 $t$。对六个像求和却为有理数，因为每个 $z^j$ 的六个像之和等于对全部九次根的幂和减去三次根的幂和。这样 $6t$ 有理，矛盾。该域已含三次单位根，故 $T^3-3$ 没有根，三次式不可约。于是 $\mathcal R=\mathbb Z[z,t]$ 是秩 18 的整环，基为 $z^i t^j,\ 0\le i<6,\ 0\le j<3$。

在每个 $p\in\mathcal C$ 上，群循环性给出模 $p$ 的六个原始九次根和三个不同的 3 的立方根。每对指定一个 $\mathcal R\to\mathbb F_p$ 的求值。18 个行向量线性独立，因为这两个次数范围内的多项式在 $6\times3$ 的笛卡儿积上全零时，逐轴按次数判断只能是零。复数上的 18 对共轭根也同理。对非零 $\beta\in\mathcal R$，乘 $\beta$ 的整数矩阵行列式绝对值 $N(\beta)$ 为正，等于 18 个复求值绝对值之积（求值矩阵把乘法对角化）。若系数绝对值均 $\le M$，则每个复值至多 $6(1+1.5+1.5^2)M<30M$，所以 $N(\beta)\le30^{18}M^{18}$。若在某个 $p$ 上有 $b_p$ 个零求值，就有 $p^{b_p}\mid N(\beta)$。把这些行补成模 $p$ 可逆的整数矩阵并左乘，得到 $b_p$ 行皆被 $p$ 整除即证。

对由 $\mathcal C$ 组成的无平方因子正整数 $d$，每个 $p\mid d$ 各选一行，共有 $18^{\omega(d)}$ 种。取系数在 $0,\ldots,\lfloor d^{1/18}\rfloor$ 的元素，有多于 $d$ 种，指定各行的值至多 $d$ 种。碰撞之差给出一个非零 $\beta$，在所选各行消失，且 $d\mid N(\beta),\ N(\beta)\le30^{18}d$。固定 $\beta$，由 $N(\beta)/d$ 可知 $d$ 至多 $30^{18}$ 种。给定 $\beta,d$，行选择数至多
$$
 \prod_{p\mid d} b_p\le\prod_{p\mid d}p^{b_p-1}\le N(\beta)/d\le30^{18}.
$$
$1\le d\le u$ 所有 $\beta$ 的系数箱至多 $3^{18}u$ 个元素，故行选择总数至多 $3^{18}30^{36}u$。用 $d^{-\sigma}=\int_d^\infty\sigma u^{-\sigma-1}\,du$ 求和，
$$ \prod_{p\in\mathcal C}(1+18p^{-\sigma})\le 3^{18}30^{36}\,\frac{\sigma}{\sigma-1}\le 2\cdot3^{18}30^{36}y . $$
用 $\log(1+x)\ge x-x^2/2$ 和 $\sum_{p\in\mathcal C}p^{-2\sigma}\le\sum_{n\ge19}n^{-2}\le1/18$，即得 (6)。常数项至多 $(\log2)/18+\log3+2\log30+1/2<10$。

## 4. 剔除大的平方因子（同一 NEGATIVE STRUCTURAL 证明）

令 $Q=4097$，$\mathcal E=\{p:\exists t\ge Q\text{ 为奇素数幂},\ t^2\mid p-1\}$。自证
$$
 \sum_{p\in\mathcal E}p^{-\sigma}
 \le\frac{56}{4096}\log y+17 .\tag{7}
$$

先对单个奇素数幂 $t$ 和实数 $Y\ge2$ 上筛 $p=1+t^2 n,\ 1\le n\le Y$。置 $z=Y^{1/8}$，令 $\mathcal D$ 是不超过 $z$、与 $t$ 互素的无平方因子正整数。$\mu$ 在本节为 Möbius 函数，$\varphi$ 为 Euler 函数。置
$$
 G=\sum_{m\in\mathcal D}\frac1{\varphi(m)},\qquad
 \frac{\lambda_d}{d}=\frac1G\sum_{d\mid m,\ m\in\mathcal D}
 \frac{\mu(m/d)\mu(m)}{\varphi(m)}\quad(d\in\mathcal D).
$$
则 $\lambda_1=1,\ |\lambda_d|\le d$。按不同素因子之积 $m$ 分组，全部正整数中根基为 $m$ 的倒数和为 $\prod_{q\mid m}1/(q-1)=1/\varphi(m)$。故 $G\ge\sum_{n\le z,(n,t)=1}1/n\ge(2/3)\log z$（只须去掉一个奇素数的倍数）。

对 $p>z$，$\sum_{d\mid p,d\in\mathcal D}\lambda_d=1$。将平方和扩至全部 $1\le n\le Y$，每对 $d,e$ 的同余模 $[d,e]=\operatorname{lcm}(d,e)$ 只有一个剩余类，计数与 $Y/[d,e]$ 相差至多 1。由 $\sum_{r\mid m}\varphi(r)=m$（按分母约分）和 $\sum_{d\mid n}\mu(d)=\mathbf1_{n=1}$（按素数展开），有
$$
 \sum_{d,e\in\mathcal D}\frac{\lambda_d\lambda_e}{[d,e]}
 =\sum_{r\in\mathcal D}\varphi(r)
 \left(\sum_{r\mid d,\ d\in\mathcal D}\frac{\lambda_d}d\right)^2
 =\sum_{r\in\mathcal D}\frac{\mu(r)^2}{G^2\varphi(r)}=\frac1G.
$$
因此素数总数至多 $z+Y/G+z^4\le14Y/\log Y$，用到 $\sum_{d\in\mathcal D}|\lambda_d|\le z^2$ 和 $\log Y\le\sqrt Y$。

计 $p\le x$ 时，$Q\le t\le x^{1/4}$ 取 $Y=x/t^2\ge\sqrt x$，在非空时上述条件满足。其余 $t>x^{1/4}$ 直接用 $x/t^2$，并放宽到全部整数。对 $x\ge2$，
$$
 \#\{p\le x:p\in\mathcal E\}
 \le \frac{28}{4096}\frac{x}{\log x}+2x^{3/4},
$$
因为 $\sum_{n>v}1/n^2\le1/\lfloor v\rfloor\le 2/v$。乘 $\sigma x^{-\sigma-1}$ 从 2 积到无穷。用 $v=\log x$，
$$
 \int_2^\infty\frac{x^{-\sigma}}{\log x}\,dx
 =\int_{\log2}^{\infty}\frac{e^{-v/y}}v\,dv\le\log y+2
$$
（拆在 $v=y$）。第二项积分至多 $2\sigma/(\sigma-3/4)\le16$。这给 (7)。

由 (5) 减去 (6)、(7)，余下的对数系数至少 $1/12-1/18-56/4096>1/72$，常数损失不超过 $5+10+17=32$。删除 $p\le10^7$ 至多再付 $1+\log(10^7)<18$，删除 $p>X$ 至多付 $\int_X^\infty x^{-\sigma}dx\le y e^{-y}\le1$。用 $p^{-1}\ge p^{-\sigma}$ 得 (4)，从而 (3)。本证明的算术常数均为绝对显式常数，没有等待一个未知的起点。

## 5. 检验及适用界线（同一构造的核对）

`python3 -I -B code/depth.py`。对 25 组参数有理核对上筛二次型、权重及实际模数计数。对 $p\le5000$ 满足 $\mathcal C$ 的 33 个素数，验证了 18 个求值的满秩。对 $10^7<p\le3\cdot10^7$ 用 Eratosthenes 筛及 fibrekit 查得 $19\bmod36$ 的素数 99315 个，其中立方例外 33239 个，非立方中再删大平方条件 0 个，留下 66076 个。此窗内大平方条件实际自动满足，因为 $p-1$ 被 18 整除，且 $t\ge4097$ 的 3 幂最小为 $6561$，其他奇素数幂与 18 互素。逐个检查 $9\mid h_p$、零解和最后一位。若相同深度按素数递增、两轴同步，本窗中有 102 个不同末位标签 $(j,q)$。例如 $p=10000747,\ h=g=5000373$ 的末位标签是 $(4,3)$。逐项将 $1/p$ 向下舍入至 $10^{-15}$ 的和为 $0.003650087494079$。有限窗只核对构造，不是 (3) 的大数值见证。

这条障碍不要求每个 $p$ 的零解在某个共同指数上同时出现。使用的是一个固定的 targets 向量，所有 $p$ 共享同一个乘积空间。式 (1) 正是缺少并集消重的步骤。即使能证明实际共同避点存在，也不会反驳这个关于费用的下界。
