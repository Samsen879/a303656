# 只筛掉合数、只读大模数与静态截断的三种限制

## 1. 三个有限下界（P-GRH-142 续，NEGATIVE STRUCTURAL）

本文不调用 GRH。数值列用 P-GRH-84 续（FINITE COMPUTATION）。讨论 [BRIDGESIFT (3970)–(3974)](BRIDGESIFT.md) 的 $241<q<2^{24}$ 支路，特别是 $s=10$、活跃零型的 $1/C$ 份。统一比较 [REPORT (4100)](REPORT.md) 的**整笔**平方余量
$$
   b^2=(.101611277229)^2=.010324851660108693918441 .                    \tag{4200}
$$
(4100) 还需兼顾其它支路和远端。下界只针对三种扩大表，不是对真实 $G_0$、原 (12) 或 T 的下界。

固定素数 $241<q<2^{22}$，取正奇数 $v$，写 $M=qv,\ n=2M+1$。令
$$
 \mathcal V_q(z)=\{v:3\mid v,\ P^+(v)<q,\ 2^{40}\le qv<2^{255},
        \ \ell\nmid n\ \text{对所有素数 }\ell\le z\}.                 \tag{4201}
$$
$q$ 只取一次，$n$ 只取桥段，强制 $3\mid v$、顶以下的全部因子限制、奇偶和列出的素性筛。允许未被筛掉的合数。对每个这样的 $n$ 只取一条形式标签，可以在抽象 $M$ 阶循环群取两个相同的生成元，给出 $h=g=D=M,\ C=\Gamma=Z_p(e)=1$ 及所有共同低位都相合的方向。这里 $Z_p(e)$ 按 REPORT 定义。形式标签无须由固定整数 9、25 实现。$q<2^{22}$ 的标签没有落入 (4100) 的 $E_0$。

用 $I,J,j$ 如 (3970)，$j$ 是非负积性函数。定义
$$
 A_z=\sum_q\frac1{q^2}\sum_e j(e)
    \left(\sum_{v\in\mathcal V_q(z),\ e\mid v}I(v)/v\right)^2,\qquad
 H_z=\sum_q\frac1{q^2}\sum_e j(e)
    \left(\sum_{\substack{v\in\mathcal V_q(z),\ e\mid v\\e^2\ge v}}I(v)/v\right)^2 .
                                                                        \tag{4202}
$$
$A_z$ 是 (3971) 中按候选者付的价格，已使用**真实 gcd 及全部重幂去重**。$H_z$ 又无偿删去了两端任一端 $e^2<v$ 的项。记 $A_z^{\ne}$ 为只取异对的价格。记 $H_z^{\ne,\circ}$ 为同样只取异对且将 $j(e)$ 换为 $j(e)-\beta(e)$ 的价格，$\beta$ 如 [RADIAL (3178)](RADIAL.md)。依 (3180)–(3183)，在上述全相合的形式标签中，这正是把按 $e=df$ 展开的方向平方和限到两端 $e^2\ge v$ 后的异对部分。因为同一方向内积增量为 $\gamma(\ell^a)(1-1/\psi(\ell^a))=j(\ell^a)-\beta(\ell^a)$，将乘积中全取常量的一项去掉即得。在这里删异对之外的项合法，原因是此形式表中每个这样的系数均非负。

另看 [MARKEDCAP (3390)](MARKEDCAP.md) 的静态扩大表。对 $2<\ell<q$ 的素数取独立非负整数 $K_\ell$，$\Pr(K_\ell\ge a)=I(\ell)/\ell^a$ 对 $a\ge1$。置
$$
 Z_{<q}=\prod_{2<\ell<q}\ell^{K_\ell},\qquad
 \Phi(x)=x^2-(x-1)_+^2,\qquad
 L_z=\sum_{241<q<2^{18}}
 \mathbf E\Phi\left(q^{-1}\!\sum_{v\in\mathcal V_q(z)}
                                    \mathbf1_{v\mid Z_{<q}}\right).    \tag{4203}
$$
这一次使用更小的 top 范围，低位由同一个辅助整数决定，已经执行凸截断。未在此静态表上加 [PAIRFLOW (3404)](PAIRFLOW.md) 的动态能量约束。

结果是
$$
 \boxed{\begin{array}{c|r}
  \text{保留的价格}&10^{18}\text{ 倍下界}\\\hline
  A_{163}^{\ne}&10394753740708597\\
  H_{29}^{\ne,\circ}&10892934231228376\\
  L_{41}&10872065008628048
 \end{array}}                                                         \tag{4204}
$$
三者各自超过 $b^2$。它们是**三个分开的试验**。特别没有把 $e^2\ge v$、筛到 163 和凸截断同时使用，也不把这些下界相加。§5 还证明，在保留下来的 $H_{29}$ 的每个 $(q,e)$ 行上，把全部模数为 $qe$ 倍数的 (201)、(3298)、(3641)、(3792) 计数检验加进来依然不能排除该形式表。这包括同时加上所有这些大模数检验。

## 2. 用一个乘积函数压低两端平方和

先取一组 top 素数 $G$，最小者 $q_0$。每个 $q\in G$ 的 $v$ 暂时再限于素因子小于 $q_0$ 的任意子表 $\mathcal T_q\subseteq\mathcal V_q(z)$。以下局部记号中 $\ell$ 是奇素数，$i=I(\ell)$。取积性函数 $B(e)$，在正幂上指定
$$
 B(\ell^a)=B_\ell=\frac1{32}\max\left\{
 \left\lceil\frac{32\ell}{\ell-i}\right\rceil,\
 \begin{cases}66&\ell=3,\\32+\lfloor\lg\ell\rfloor&\ell>3.\end{cases}
 \right\}
 \quad(a\ge1),\qquad B(1)=1 .                                        \tag{4205}
$$
定义 $c(1)=1$ 及积性函数
$$
 c(\ell^k)=\frac i{\ell^k}
   \left(1+B_\ell\left[1-\frac i\ell+(k-1)(1-1/\ell)\right]\right)
 \quad(k\ge1),\qquad
 D_G=\prod_{2<\ell<q_0}\left(1+B_\ell^2\frac{i(\ell+1-i)}{\ell^2}\right).
                                                                        \tag{4206}
$$
局部 $i$ 在乘积内随 $\ell$ 变化。$D_G$ 只作平方和分母，和真阶 $D$ 分开。

在 (4202) 用向量 $\sqrt{j(e)} I(e) B(e)/e$ 作 Cauchy，$e$ 取所有以 $q_0$ 以下奇素数生成的数。由 (3976)，其范数平方正是 $D_G$。对 $e\mid v$ 合并，得到
$$
 \frac{I(v)}v\sum_{e\mid v}\frac{j(e)I(e)B(e)}e=c(v).                 \tag{4207}
$$
当 $\ell^k\Vert v$，在 $e$ 的局部指数 $0,1,\ldots,k$，和内局部权依次为
$$
            1,\ B_\ell(1-i/\ell),\ B_\ell(1-1/\ell),\ldots,
                        B_\ell(1-1/\ell).                             \tag{4208}
$$
这些权非降。按权独立抽各指数时，每个指数随机序不小于它关于 $k/2$ 的反射，因后 $a$ 个权之和不小于前 $a$ 个。用相同的独立均匀分位数逐坐标耦合，所得 $e$ 随机序不小于 $v/e$。故 $e^2\ge v$ 的权至少一半，等号处不漏。令 $0\le w_q\le q^{-2}, W_G=\sum_{q\in G} w_q>0$，
$$
 N_G=\frac1{W_G}\sum_{q\in G} w_q\sum_{v\in\mathcal T_q}c(v),\quad
 R_z=\sum_G\frac{W_G N_G^2}{D_G}.
 \qquad A_z\ge R_z,\qquad H_z\ge R_z/4 .                             \tag{4209}
$$
这是先按 $e$ 用 (4207)，再在每组内按 $q$ 用加权 Cauchy。各组不交。这里没有要求不同 $q$ 的 $\mathcal T_q$ 相同。

## 3. 下和的有限计算

### 3.1 统一子表和拒绝列

令
$$
 s=2^{42},\quad w_q=2^{-60}\lfloor 2^{60}/q^2\rfloor,\quad
 b_\ell=\lfloor4\lg\ell\rfloor,\quad
 \mathcal L(v)=\sum_{\ell^a\Vert v}a b_\ell,\quad
 c_*(\ell^a)=s^{-1}\lfloor s c(\ell^a)\rfloor.                       \tag{4210}
$$
$c_*$ 积性。全部奇素数至 4093 各成一组，此后按相同的 $b_\ell$ 依序分组。以 $G$ 为 top 时 $v$ 仅用此前各组的素数，取

* 3 处指数 1 至 12，5、7 至多 7，11 至 31 至多 4，37 至 241 至多 2。
* 大于 241 的素数指数至多 1。每个 4093 以上的组至多选 5 个不同素数。
* $160\le b_q+\mathcal L(v)<888$。

因为 $\tfrac78\cdot4\lg\ell\le b_\ell\le4\lg\ell$（3 单验，$\ell\ge5$ 由 $4\lg\ell\ge8$），末条保证 $2^{40}\le qv<2^{255}$。再加各处拒绝条件即给出 $\mathcal T_q$。先只取下门槛 160，端点权为 $c_*(v)$。把下式按 $v$ 求和并在 $G$ 内按 $w_q/W_G$ 平均，得到 $F_G(h)$，
$$
 c_*(v)\,\mathbf1_{(2qv+1,35)=1}\mathbf1_{h\mid 2qv+1},
            \qquad h=1\ \text{或素数 }11\le h\le z.                 \tag{4211}
$$
令 $T_G$ 为同一支持 $b_q+\mathcal L(v)\ge888$ 而不加任何拒绝条件的 $c_*$ 总和。$b_q$ 在组内不变。由并集界
$$
 N_G\ \ge\ n_G=
    \left[F_G(1)_{\rm low}-\sum_{11\le h\le z,\ h\ \rm prime}
                   F_G(h)_{\rm up}-(T_G)_{\rm up}\right]_+ .          \tag{4212}
$$
所有负项和正项使用相同的截短权和同一个子表，再用 $c_*\le c$。未把负项减自另行缩小的分布。

### 3.2 至 4093 的单素数

固定 $h$，模数 $H=35h$，列下标 $0\le t\le160,\ a\bmod H$。初始值为
$\mathbf1_{t=0}\mathbf1_{(2a+1,35)=1}\mathbf1_{h\mid 2a+1}$。
加入 $\ell$ 时令 $k_\ell$ 为 3.1 中的幂次上限，
$$
  F'_t(a)=\mathbf1_{\ell>3} F_t(a)+
     \sum_{k=1}^{k_\ell} c_*(\ell^k)\,
                 F_{[t-kb_\ell]_+}(\ell^k a).                        \tag{4213}
$$
这枚举 $\mathcal L(v)\ge t$。单颗 $q$ 付款读加入它**以前**的 $F_{160-b_q}(q)$。表包含非单位输入，在 $\ell\mid H$ 的步骤同样适用。

以 $s^{-1}$ 为单位将 (4213) 每项乘法下取整。记表为 $f$。从 $\epsilon=0$ 出发，令
$$
  \epsilon'=\epsilon+k_\ell/s+
      \sum_{k=1}^{k_\ell}\lceil \epsilon c_*(\ell^k)\rceil_s,\qquad
        \lceil x\rceil_s=s^{-1}\lceil sx\rceil.                       \tag{4214}
$$
逐步 $f\le F\le f+\epsilon$。按 $t$ 降序更新，旧的 $t=0$ 另存。到达 4093 后只需单位输入上的均值 $\mu_t$ 和中心化标准差 $\sigma_t$。以 $f$ 的均值下整作 $\mu_t^-$，上整加 $\epsilon$ 作 $\mu_t^+$。取
$$
 \sigma_t^+\ge
   \sqrt{\mathbf E f_t^2-(\mu_t^-)^2}+\epsilon .                       \tag{4215}
$$
因为对均值零空间的投影不会增加范数，$F-f$ 造成的标准差误差至多 $\epsilon$。程序将 $\mathbf E f_t^2$ 在 $s^{-2}$ 格下整加一格，再开根上整。

### 3.3 大组

对每个大组 $G$ 令 $\gamma_k$ 为 $\{c_*(\ell):\ell\in G\}$ 的 $k$ 次初等对称式，$0\le k\le5$。从 $\gamma_0=1$ 起，每个素数只做一次降序加法 $\gamma_k\gets\gamma_k+c_*(\ell)\gamma_{k-1}$，各自上下整。写 $b=b_q$。组内每个乘积作用在模 $H$ 单位上都是置换，故
$$
 \mu'_t=\sum_{k=0}^5\gamma_k\mu_{[t-kb]_+},
 \qquad \sigma'_t\le\sum_{k=0}^5\gamma_k\sigma_{[t-kb]_+}.            \tag{4216}
$$
第二式只用了范数三角不等式。令 $w(a)=\sum_{q\in G,\ q\equiv a\bmod H} w_q$，在更新**以前**取 $t=160-b$。与均匀分布作差并用 Cauchy，
$$
 |F_G(h)-\mu_t|\le \frac{\sigma_t}{W_G}
           \sqrt{\varphi(H)\sum_{a}w(a)^2-W_G^2}.                     \tag{4217}
$$
在 $2^{-60}$ 单位下对根式上整，乘 $\sigma_t^+$ 除 $W_G$ 上整，正列可截到非负。此处没有任何素数均匀分布的假设。

$(T_G)_{\rm up}$ 只需把 (4213)、(4216) 的初值换为 $\mathbf1_{t=0}$，去掉余类，递推到 $t=888$，每次在加入本组前读 $888-b$，全部上整。$D_G^+$ 用 (4206) 各局部值及累乘上整，同样在本组前读。对每组将 $W_G n_G^2/D_G^+$ 乘 $10^{18}$ 下整，记还原总和为 $r_z$。由 (4209)，
$$
      A_z\ge r_z,\qquad H_z\ge r_z/4 .                                \tag{4218}
$$

所有乘积移位、均值、开根及其它单向取整用整数。$s$ 格以无符号 64 位存，乘积用无符号 128 位，最终付款用 GMP。核对 (4213) 中的未逐格检验相加，标量上和在每步都支配任一部分和。加过 3 后标量零下标只增不减，末项检查 $<10^5s<2^{64}$。均值的平方和、$\varphi(H)\sum_a w(a)^2$ 计算前或计算时检查范围，$\sum_a w(a)^2\le W_G^2$。$s c(\ell^k)$ 的分子分母乘法按 (4206) 清分母，$k$ 依 3.1，$4\lg\ell$ 的下整用 $\ell^4$ 的二进位数减一。$t$ 只至 888，$H\le5705$。根的整数上整从大于等于平方根的二次幂起反推，终止时检查是否需加一。

## 4. 换成带凸截断的静态表

### 4.1 同一投影的随机变量

沿用 (4203) 的独立 $K_\ell$，在组 $G$ 只乘 $2<\ell<q_0$。置
$$
 y_\ell(k)=1+B_\ell\left(k-\frac{i+k}{\ell}\right),\qquad
 Y=\prod_\ell y_\ell(K_\ell),\qquad
 \tau_3=K_3\prod_{\ell>3}(1+K_\ell).                                 \tag{4219}
$$
所有 $y_\ell(0)>0$，由 $B_\ell i<\ell$，其中 3 处为 $B_3 i=11/4$，其余直接由 (4205)。$\tau_3$ 是先前各素数产生的约数中被 3 整除的个数。设 $\tau_q=\sum_{v\in\mathcal T_q}\mathbf1_{v\mid Z_{<q}}$，则 $\tau_q\le\tau_3$。由几何级数，
$$
 \begin{gathered}
 \mathbf E K_\ell=\frac i{\ell-1},\qquad
 {\rm Var}\,K_\ell=\frac{i(\ell+1-i)}{(\ell-1)^2},\qquad
 \mathbf E[K_\ell\mid K_\ell\ge k]=k+\frac1{\ell-1}\quad(k\ge1),\\
       \mathbf E Y=1,\qquad \mathbf E Y^2=D_G,\qquad
                \mathbf E[Y\tau_q]=\sum_{v\in\mathcal T_q}c(v).       \tag{4220}
 \end{gathered}
$$
最后一式在每个正幂用 $\mathbf E[y_\ell(K_\ell)\mathbf1_{K_\ell\ge k}]=c(\ell^k)$，没有用 $\tau_q$ 与 $Y$ 独立。

$\Phi(x)=\max_{0\le u\le1}(2ux-u^2)$ 对 $x\ge0$ 成立。取同组共用的 $t>0$，每个 $q$ 用 $u=\min(1,tY/q)$，平方扣款用 $u^2\le t^2Y^2/q^2$。令
$$
            J_G(t)=\mathbf E\,Y\tau_3(1-q_0/(tY))_+.
$$
于是
$$
 \sum_{q\in G}\mathbf E\Phi(\tau_q/q)
    \ \ge\ W_G\left[2t(n_G-J_G(t))-t^2D_G^+\right]_+ .              \tag{4221}
$$
先将左边每个非负项乘 $w_q q^2\le1$，再用 (4220) 和 $\tau_q\le\tau_3,\ q\ge q_0$。此处截断后的上限已进入 $u$，没有从未截断的下界直接推断 (4221)。原 (4203) 比所取子表更大，因 $\Phi$ 非降。

### 4.2 损失上和

写 $d=65/64,\ B_0=1536$，取 $a\ge\prod y_\ell(0)$。以整数格记录 $Y\tau_3$ 质量，从指数 0、质量 1 出发。各 $\ell$ 的 $k=0$ 留原格，$1\le k\le K$ 向右移一个整数 $b$，满足
$$
               d^b\ge y_\ell(k)/y_\ell(0) .                          \tag{4222}
$$
到 $B_0$ 一律合并并当作无穷。相应局部乘子是
$$
 y_\ell(k)(k+\mathbf1_{\ell>3})
 \begin{cases}
      1-i/\ell & k=0,\\
      i(\ell-1)/\ell^{k+1} & k\ge1 .
 \end{cases}                                                         \tag{4223}
$$
每次从每个格向各目标格按上整转移。此处 $K$ 在素数段 $3,5$–$7,11$–$31,37$–$241,251$–$4093,>4093$ 上分别为 $18,12,7,4,3,2$。剩余局部乘子之和送入无穷格，上界
$$
    24(K+2)^2/\ell^{K+1}.                                             \tag{4224}
$$
事实上 $y_\ell(k)(k+1)\le3(k+1)^2$，$i\le2$，
$\sum_{m\ge0}(m+1)^2/3^m=9/2$。这里应保留 $(1-1/\ell)$，用
$(1-1/\ell)\sum_{m\ge0}(m+1)^2/\ell^m=(1+1/\ell)/(1-1/\ell)^2\le3$，
故系数 $18$ 已够。

设所得上和各格为 $H_j$。由于第 $j<B_0$ 格中 $Y\le a d^j$，有
$$
   J_G(t)\le H_{B_0}+\sum_{j<B_0}H_j\left(1-\frac{q_0 d^{-j}}{ta}\right)_+ .
                                                                        \tag{4225}
$$
每步以 $s^{-1}$ 格上整 $a$ 和 (4223) 的非负因子。预存 $d^{-j}$ 的上下界，从 1 起按 $64/65$ 逐步双向取整。用上界核对 (4222)，在 (4225) 用下界，$ta$ 和最终各损失项上整。每组取
$t=s^{-1}\lfloor s\,i n_G/(16D_G^+)\rfloor,\ 1\le i\le16$
中的最大可证下界（$t=0$ 时给 0）。收益向下，扣款向上。先将每组下界乘 $10^{18}$ 下整再相加。所有 $K_\ell$ 的分布都保留到了尾部。这里没有把 3.1 的 $v$ 幂次限制误用成 $K_\ell$ 的限制。

## 5. 逐个大模数使用分裂计数的限制

这里比较已有显式检验右端的常数。**不假设合数也满足真素数上的 GRH 定理。** 以下证明这些数值检验对更大的整数表自动成立，因而不能单独排除 (4204) 的形式标签。

取任意正奇数 $M$ 的子集，$n=2M+1$ 每个只出现一次。取 $X\ge2^{38}$、正奇数 $m$ 满足
$$
                         m\ge \sqrt X/2 .                             \tag{4226}
$$
从中任取满足 $m\mid M$ 的部分，允许任何进一步限制。两类区间的对数和分别满足
$$
 \begin{array}{ll}
 X/2<n<2X:&(3X/(8m)+1)\ln(2X)<.77\sqrt X\ln X,\\
 X<n\le2X:&(X/(4m)+1)\ln(2X)<.514\sqrt X\ln X .
 \end{array}                                                         \tag{4227}
$$
左边的界来自间距 $4m$，最后一步只用 $\ln(2X)/\ln X\le39/38$。因此给每个 $n$ 再乘绝对值至多 1 的权，绝对值仍有同一上界。

* 对 [ATOMS (201)](ATOMS.md) 第一行，令 $X=2^j,\ m\le X$，$u,v\mid m$，此段 $v$ 仅表示域参数，$d=uv\varphi(m)$。若 $m$ 有 $k$ 个不同奇素因子，则 $k\le j$ 且
$$
 \frac m{\varphi(m)}\le\prod_{a=1}^k\frac{2a+1}{2a}
     \le\sqrt{2k+1}\le\sqrt{2j+1}.                                   \tag{4228}
$$
第二式逐项平方用 $(2a+1)^2/(2a)^2\le(2a+1)/(2a-1)$。由 $77^6<2^{38}$ 及 $(79/77)^6<2$，有 $\ln(2j+1)<(\ln X)/6$。于是
$$
 \begin{split}
 2.02\ln(2d)&\ge2.02(\ln X-\ln(2j+1))/2>.84\ln X,\\
 X/(4d\ln2)&\le .722\sqrt{2j+1}\sqrt X<.25\sqrt X\ln X .
 \end{split}                                                         \tag{4229}
$$
末式在 $j=38$ 核对，$\sqrt{2j+1}/j$ 递减。三角权在 $[0,1]$ 上，故计数与主项的**绝对差**小于检验误差。因每个 $n$ 都可任选是否纳入，这同时允许任意形式阶给出的所有这些列。

* 对 [RADIALBLIND (3298)](RADIALBLIND.md) 的三角权，各方向之差逐点绝对值至多一，(4229) 取 $d=\ell\varphi(m)$ 即足。其锐截权在 $\ln X\ge27$ 用 (4227) 第二行，显然小于 $40\sqrt X\ln^2 X$。此处不需要不同模数分别构造方向，任一统一的方向表均可。

* [TRIANGLE47 (3641)](TRIANGLE47.md)、[TRIANGLE88 (3792)](TRIANGLE88.md) 的两条上界以及其非空符号支，在 (4226) 下也自动成立。因为奇数 $m$ 有 $\varphi(m)\ge\sqrt m$，逐个奇素数幂即知。[RADICALDISC (3780)](RADICALDISC.md) 的指数也逐项至少为 $t/2$，故 $\mathcal D\ge\sqrt m$。两式对数中的参数分别不小于 $12\sqrt m$ 和 $15\sqrt m$，只算误差项就至少 $2.243\sqrt X\,(\ln X)/4$，已高于 (4227) 第二行。无倒数的一列还有 $\sqrt2$ 因子。

在 $H_{29}^{\ne,\circ}$ 每个保留的端点，若落入以上任一权的正支撑，则 $qv=(n-1)/2\ge X/4$（三角权时 $X$ 为整二次幂，锐截权时 $n>X$）。故
$$
                  qe\ge q\sqrt v\ge\sqrt{qX}/2 .                      \tag{4230}
$$
在模数须读 $qe$ 的检验中，任何 $qe\mid m$ 都满足 (4226)。即便容许把 $qe$ 缩小至 $qe/15$，也仍然如此。以上论证适用于同一批任意标签，允许同窗不同列都选中它们。只对这些大模数计数作非负组合或对已获数值不等式作逻辑推论，均无法排除此形式表。$m<\sqrt X/2$ 的联合输入、同一底数的代数约束和零点误差之间的抵消都没有被试验。这里没有声称 GRH 与 (4100) 逻辑独立。

## 6. 去对角，及留给真素性的一个单端必要量

### 6.1 对角的上界

在 (4202) 的 $A_z$ 中一个 $v$ 的对角恰为 $I(v)/(q^2v)$。舍去素性、上门槛及所有幂次限制，仅保留 $3\mid v$、$P^+(v)<q$、奇数和 $qv\ge2^{40}$，得到
$$
  \Delta=\sum_{241<q<2^{22}}q^{-2}
    \sum_{\substack{v\ {\rm odd},\ P^+(v)<q,\ 3\mid v\\qv\ge2^{40}}}
                   I(v)/v\ \le .000276939765810652 .                  \tag{4231}
$$
用向上步长 $b_\ell=\lceil8\lg\ell\rceil$，在 320 饱和。初始标量 $A_t=\mathbf1_{t=0}$。对 4093 及以下各奇素数，先取 $q^{-2}A_{320-b_q}$ 收费（只在 $q>241$），再按
$$
 Y_0=A_0/(\ell-1),\quad
 Y_t=(A_{[t-b_\ell]_+}+Y_{[t-b_\ell]_+})/\ell\quad(t\ge1),\qquad
 A'_t=\mathbf1_{\ell>3}A_t+I(\ell)Y_t                                \tag{4232}
$$
加入该素数的所有正幂。其后按相同 $b_\ell$ 分组，先加入整组后收费。取 $a=\sum 2/\ell$，$w=\sum\ell^{-2}$，都是本组和。整组改为全部有序串，包括重复字母，按字母独立给 $2/\ell$。任何乘子至少有一个这样的串，且权不减。新列为
$$
 Y_0=A_0/(1-a),\qquad Y_t=A_t+aY_{[t-b_\ell]_+}\quad(t>0),\qquad
 A'=Y,\qquad \text{收费 }wY_{320-b_\ell}.                             \tag{4233}
$$
[核验程序](code/siftext_check.py) 全程按 $2^{-64}$ 格上整，检查每组 $a<1$，处理 295946 个奇素数、643 组。

对奇素数幂 $\ell^a$，(3178) 给 $\beta(\ell^a)/j(\ell^a)\le\ell^{-a}$。当 $a\ge2$ 比值为 $1/(\ell^{a-1}(\ell+1))$，$a=1,\ell>31$ 时为 0，其余由 $2\ell/(\ell+1)-i\le(\ell-i)/\ell$ 得到。故 $\beta(e)/j(e)\le1/e$。$H_z$ 内 $v\ge2^{40}/q>2^{18}$，$e\ge\sqrt v>512$，从而
$$
      A_z^{\ne}\ge r_z-\Delta,\qquad
      H_z^{\ne,\circ}\ge\frac{511}{512}\cdot\frac{r_z}4-\Delta .       \tag{4234}
$$
这说明超支在不同候选者之间的项中仍然存在。

### 6.2 可以单端核对的必要条件

固定 $z$。在 3.1 用来计算 $n_G$ 的同一张候选者子表上，再删去一部分。记保留者在 (4209) 的均值为 $N'_G$，其余者的均值为 $d_G=N_G-N'_G$，都按未取整 $c(v)$。若保留者的 (3971) 型平方价不超过 $b^2$，则
$$
 \frac{\sum_G W_G n_G d_G/D_G^+}{\sum_G W_G n_G^2/D_G^+}
                \ \ge\ 1-b/\sqrt{r_z}\qquad (r_z>0).                  \tag{4235}
$$
确实 (4209) 对保留者给 $\sum W_G(N'_G)^2/D_G^+\le b^2$。分母记 $R$，它至少为 $r_z$。用 $N_G\ge n_G$ 和 Cauchy，分子至少为 $R-b\sqrt R$。因此在 $z=23$ 时须再删去上述单端权的至少 $.541146058$ 份，在 $z=163$ 时至少 $.016384783$ 份。若目标是对真素数及其真阶的 (3971) 直接上界，可以将 $d_G$ 取为合数与真 top 不合的候选者的总权，按上述子表逐个 $v$ 检验，不用枚举异对。该量只给出必要条件。若另走保留真实历史和方向的路线，并无先证 (3971) 的要求。

## 7. 收据、复算和适用范围

金额乘 $10^{18}$，各列向下。$r_z$ 分段依次为 $241<q<2^{12}$、$2^{12}<q<2^{19}$、$2^{19}<q<2^{22}$。$L_z$ 列全部只用 $241<q<2^{18}$。

|筛至 $z$|第一段|第二段|第三段|$r_z$ 合计|$L_z$ 下界|
|---:|---:|---:|---:|---:|---:|
|23|20258225952569039|27338427320933233|1441588208127100|49038241481629372|16146286071443981|
|29|18529680159021856|24924170809514196|1313080432512734|44766931401048786|14468471519906377|
|31|16974092519827110|22757445619966234|1197846695703591|40929384835496935|12988365842875329|
|97|7642984689679270|9834763134271417|512827655460395|17990575479411082|—|
|127|5948864684642600|7529009040960553|391515692685488|13869389418288641|—|
|163|4629154035312038|5744589022997547|297950448209664|10671693506519249|—|

另有 $L_{37}\ge.011853469138135515$ 和 $L_{41}\ge.010872065008628048$。代 (4234) 得 (4204)。完整收据按 $\lfloor\lg q\rfloor$ 逐列，见 [投影](code/receipts/siftext.txt)、[截断](code/receipts/siftext_cap.txt)、[交叉核验](code/receipts/siftext_check.txt)。

~~~sh
set -euo pipefail
export TMPDIR="$PWD/.work"
bash code/siftext.sh | cmp - code/receipts/siftext.txt
bash code/siftext_cap.sh | cmp - code/receipts/siftext_cap.txt
python3 -I -B -S code/siftext_check.py | cmp - code/receipts/siftext_check.txt
~~~

[主程序](code/siftext.cpp) 回测将单颗分界换为 11，顶至 31。$>11$ 的各组只用选中素数的一次幂，在 160 的原门槛枚举完整乘积与精确格权。共 173677 次终点检验，113034 个初筛合格者，其中 1562 个被 11 拒绝。按 $h=1,11$ 直接和检查 16 个区间。截断程序在 3、5、7、11 的 $0\le K_\ell\le6$ 上直接作有理求和，以 $q=13,\ t=2^k/4,\ 0\le k\le6$ 检查 (4225) 覆盖这些部分和，且每个上界小于相应部分和两倍。Python 另验 $2^{12}\le qv<2^{16}$、$17\le q\le61$、$z=13$ 的 718 个标签、43406 个有序对、1624 个 $(q,e)$，用有理数核对 gcd、(4207)、(4209) 和 624 个局部等式。数值比较 $\ln2>.693$ 只用 $\operatorname{arctanh}(1/3)$ 的首五项。

**结论。** 把 (3971) 的端点余类筛做精确、并将筛限推至 163，仍不能靠此项单独付清 (4100)。即使只在 (3971) 保留很大的共同约数，也需要利用小于 (4226) 的模数、真素性或真底数约束等额外信息。静态表改用 (3390) 的凸截断也在 $z=41$ 单独过线。本文没有给出真价格小于 $.01$ 的上界，也不排除原 (12)。
