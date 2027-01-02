# 原始两轴上一端为零的同轮价格

## 1. 零线和非零目标的交叉（P-GRH-28 · PROVED）

沿用 [CENTER §1](CENTER.md)。固定 parity $(i,j)$ 及各行通用的 targets。低位仍是完整环面，不要求任一坐标原始。令 $p,t$ 为同一 top $q$ 的两颗标签，$d=(r_p,r_t)$。给定各低位时的单颗比例为 $\tau_p,\tau_t$，先在 Haar 上规范为
$$
          W_{pt}=D_pD_t\int\tau_p\tau_t\,d\mu .
$$
一个合法的非负上界 $W^*_{pt}$ 给原 (12) 平方和的有序项上界
$$
 K^*(p,t)=\min\left(K(p,t),\frac{\kappa_q I([r_p,r_t])}{D_pD_t}W^*_{pt}\right).
                                                               \tag{113}
$$
理由是并集比例不大于比例和，对每个**非负**乘积先用 D-CRIT (4)，再做 Haar 估计。不同 top 不配对。$K$ 是 [GRH §2](GRH.md) 的原 (9)，包含自项。在本篇中 $W^*_{pt}$ 的选择也包括自项的两个同类情形。

对 $e\mid r_p$ 写
$$
 \theta_p(e)=\{(a,b)\bmod e:9^{aD_p/e}=25^{bD_p/e}\bmod p\},
 \qquad
 s_p=\mathbf1\{3^{h_p i}5^{g_p j}=-1\bmod p\}.
$$
它是 [P26 (L1)–(L2)](../n-tail-20261213/PROJECTIVE.md) 的方向和活跃标志。用该处所有假设，即惰性素数、同一 parity、零目标、两轴补成完整环面、原 Haar。对 $z_p=z_t=0$，
$$
 W_{pt}=s_p s_t c_{pt},\qquad
 c_{pt}=|\theta_p(d)\cap\theta_t(d)|
     =\sum_{\substack{e\mid d\\\theta_p(e)=\theta_t(e)}}\varphi(e).
                                                               \tag{114}
$$
最后一步按交中元素的阶拆分。每条循环线上阶为 $e$ 的元素是模 $e$ 生成元乘 $d/e$，相合就有 $\varphi(e)$ 个。特别是 $e=1$ 始终计入。两个目标都非零时用 [CENTER (106)](CENTER.md) 的 $b_p b_t+d\sqrt{V_p(d)V_t(d)}$，其中 $V$ 可换为该式的任一上界。

**混合配对。** 设 $z_p=0,\ z_t\ne0$。在 $\theta_p(d)$ 取一个生成元 $(a,b)$，$d=1$ 可取 $(0,0)$。本节暂略去 $t$ 端的下标，$D=D_t,\ h=h_t,\ g=g_t,\ n=(h,g),\ k=D/n$。置
$$
 w=(d,bh,ag),\qquad R=kw .
$$
有
$$
 \boxed{
 W_{pt}\le s_p\min\left\{d b_t,\quad
     \frac D t+\frac{R\sqrt t}D,\quad
     \frac R D+4\max\left((R^2/D)^{1/3},\frac D t\right)
                                      \right\}.}                 \tag{115}
$$
第一、二项自足，第三项可选。$w$ 与生成元的选择无关，一律可再放为 $w\le d$。交换端点给出另一种顺序。

### 1.1 核与方差

条件于共同低位 $(x,y)\bmod d$，P26 (L1) 给出的零端比例是 $s_p d/D_p$ 乘 $(2x+i,2y+j)\in\theta_p(d)$ 的示性函数。其余低位独立且 $q$ 部的两个比例分别已取平均，见 [PRICE §1.3](PRICE.md)。故活跃时 $W_{pt}$ 正好是 $D$ 乘非零端在上述直线约束下的完整比例。不计约束只会多出因子 $d$，给第一项。

这个约束在 $(\mathbb Z/D)^2$ 上给出一个大小 $D^2/d$ 的陪集，平移群为 $bx-ay=0\bmod d$。此处 2 可逆且 $(a,b,d)=1$。在 $(x,y)\mapsto(9^x,25^y)\bmod t$ 下，整环面上的核为 $(h\mathbb Z,g\mathbb Z)\bmod D$，大小 $k$。该核在 $bx-ay$ 下的像有 $d/w$ 个元素。所以约束后映射重数为
$$
          J=kw/d,\qquad N=|\Gamma|=D^2/(dJ)=D^2/R ,
$$
其中 $\Gamma\le(\mathbb F_t^\times)^2$ 为平移群的乘法像。把 parity 系数及 $z_t^{-1}$ 分别乘到两轴，在一个陪集中计 $x'+y'=1$ 的点数 $E$，得 $W_{pt}=DE/N$。第三项即 [P399 (C10)](../n-tail-20261213/COUPLED_COSETS.md) 的 $m=1$，其条件为素域的任意乘法子群、一个完整陪集、同一非零目标。

第二项须保留方差的中心。对 $\Gamma$ 全部陪集设点数为 $E_u$，总和 $t-2$。两个异点的有序比在 $\Gamma$，两个分量互异且各不为 1。比确定两点，因两条线性方程有唯一解。第一或第二分量等于 1 的元素合计至少 $2N/(t-1)-1$，由投影的核大小和交点只有单位元得出。因此
$$
 \sum E_u(E_u-1)\le N-2N/(t-1)+1,\qquad
 \sum (E_u-\bar E)^2\le t-1-N/(t-1)^2<t,\quad
 \bar E=(t-2)N/(t-1)^2\le N/t.
$$
于是 $E\le N/t+\sqrt t$。这将 P140 所用的直积方差界推广到这里的联合线性限制，未假设像分解成两个独立子群。

### 1.2 检查

在本目录运行 `python3 -I -B -S code/angles.py`。按 fibrekit 取 $7\le p,t\le600$ 的 56 颗惰性素数。逐项核 172 个同轮有序相交数，其中 12 个异素数对有 $c>1$。在 $p\ne t,\ d>1$ 上直接列出 36 个完整陪集投影，10 个像不是直积，6 个 $J<k$。对每个活跃 parity 和可达非零目标共 12781 组，逐项核 (115) 的根式界，并比较目标零时的命中数和 (114)。

## 2. 接在 $2^{38}$ 右方的各类目标（P-GRH-29 · PROVED）

选择下表一行。$U$ 为任意有限惰性子面板，$M\ge2^j,\ C\le c_*$。**仅在 $z_p\ne0$ 时**要求 $C k=M/(h,g)\le K$。其余面板与原全体历史任意。把 $s_p$ 改写为 $\sigma_p=\mathbf1_{z_p=0}s_p$，对整数 $m\ge1$，记
$$
 R_m(U)=
 \sum_{\substack{p,t\in U,\ q_p=q_t\\r_p\ne r_t}}
 \frac{\kappa_q I([r_p,r_t])\sigma_p\sigma_t}{D_pD_t}
 \sum_{\substack{e\mid (r_p,r_t),\ e>m\\\theta_p(e)=\theta_t(e)}}\varphi(e).
$$
同轮有序配对。对 $m=1$，内和是 $c_{pt}-1$。若 $m>1$ 则删的是全部不超过 $m$ 的相合约数，不是把 $c_{pt}$ 直接减去 $m$。由 (113)–(115) 及 (106) 逐项上界所给的平方价满足
$$
 \boxed{\ \mathcal N(U)^2\le\sum_{p,t\in U}K^*(p,t)
                        <10^{-6} L+R_1(U) .\ }                     \tag{116}
$$
表中最后一列为 $L$。
$$
 \begin{array}{c|c|c|r}
 j&c_*&K&L\\\hline
 37&1&32&1889\\
 37&1&64&2399\\
 37&1&128&3613\\
 37&3&32&10427\\
 37&5&32&25461\\
 48&1&128&431\\
 48&3&128&2366\\
 60&9&1024&5360
 \end{array}
$$
前三行也可以用 $R_9(U)$ 替换 $R_1(U)$ 并将 $L$ 加 2718。这里和后文的 $K^*$ 对非零端使用 (104) 和 (106) 的相应上界，对混合至少采用 (115) 中的第二项（即不比它更贵）。

### 2.1 对同一个 $D$ 的使用条件

较一般地，定义候选位置 $(D,c)$，$1\le c\le c_*$ 为奇数，
$$
 l_c=j-\lceil\log_2 c\rceil,\quad D\ge2^{l_c},\quad (2cD+1,15015)=1.
$$
原命题中把 $p$ 放在 $(D_p,C_p)$，因 $p>2^{38}$ 故素性筛成立。此外，(116) 对下列更一般的填法也成立。一个位置可空着，可放一颗相同 $D$ 的零目标（无论 $C$ 多大），或放若干颗相同 $D$ 的非零目标。不能重复使用标签。取 $k_c$ 为 $\le K/c$ 的最大奇整数，令
$$
  e_c=k_c\sqrt{(2c+1)/2^{l_c}},\qquad b_c=1/(2c)+e_c,\quad
  S_c=\sqrt{k_c b_c},\quad T_c=((2c+1)k_c^3)^{1/4}.
$$
非零目标须在该位置满足
$$
 \sum\max(b_p,D/p)\le1,\quad \sum\sqrt{k b_p}\le S_c,\quad
 \sum(p k^3/D)^{1/4}\le T_c,\quad
 \sum k\sqrt p/D\le e_c .                                        \tag{117}
$$
对原命题每个位置至多一颗，$k\le k_c$ 且 $p/D\le2c+1$，由 (104)、$D/p<1/(2c)$ 及 $b_c\le1$ 得 (117)。一般填法只用于 (116) 及 $R_9$ 变式，不改变真实素数在早期轮或余项中的信息。

### 2.2 四份价格

取一对位置。在 (113) 中暂不用取小。由 (117) 第一项，零对零的 1、混合的 $D/t$、非零对非零的均值乘积，分别合计都不超过 1。由 $I([r,s])\le I(r)I(s)$，按 top 使用 Cauchy 得第一份上界，见 [CENTER (112)](CENTER.md)。第二份给非零偏差，第三份给混合误差。合起来是
$$
 \begin{split}
 &\left(\sum_c \sqrt{G_c(l_c)}\right)^2\\
 &+\sum_{c,c'}\left[
 S_c S_{c'}P_{SS}(l)+2 S_c T_{c'}P_{ST}(l)+T_c T_{c'}P_{TT}(l)
 \right]\\
 &+\sum_{c,c'}\max(e_c,e_{c'})P_0(l),
 \qquad l=\lfloor(l_c+l_{c'})/2\rfloor .                          \tag{118}
 \end{split}
$$
第二项同 CENTER (109)，第三项因 (115) 的误差在该端总和至多 $d e_c$，两种次序只可能有一种发生。这里的最大值在一对**有序**位置上取，求和仍含反向配对。

零对零只余 $c_{pt}-1$。$r_p\ne r_t$ 时正好是 $R_1$，$r_p=r_t=r$ 时用 $c_{pt}-1\le r$。固定第一个位置 $(D,c)$，$D=rq^a$。第二个位置的 $q$ 幂取所有正次幂，得 $\sum_{b\ge1}q^{-b}=1/(q-1)$。第四份上界为
$$
 \sum_{c,c'}\min\{H_c(l_c),H_{c'}(l_{c'})\},\qquad
 H_c(l)=\sum_q\frac{\kappa_q}{q-1}
  \sum_{\substack{P^+(D)=q,\ D\ge2^l\\(2cD+1,15015)=1}}
             \frac{I(r)}D .                                       \tag{119}
$$
不遗漏两端同一位置内的自项。$c=c'=1$ 时，对任意 $e=3,5,7,9$，写 $D=eD_1$，$e\mid r$ 保证 top 不变。低位权至多 $I(e)I(r/e)$。由素性筛及 Cauchy，$R_1-R_9$ 不超过
$$
 \sum_{e=3,5,7,9}\varphi(e)\,(I(e)/e)^2\,
                   G_e(37-\lceil\log_2 e\rceil)<.002718 .         \tag{120}
$$
这里 $e=9$ 时 $I(e)=4/3$。已在求和中放掉方向、符号和低位不同的要求。

### 2.3 计算与验证

(119) 复用 CENTER §3.1 的上取整，$Q=2000000,\ u=8$，四个截点为 $2500,50000,1300000,1550000$。将每个 top 的平方改为乘 $1/(q-1)$，再乘 $3\kappa_q$ 后向上取整到 $2^{-52}$。每步不超过 $4\cdot2^{60}$，用 128 位累计。尾项按 CENTER (110) 取 $\nu=2,h=2,c=0$，$F$ 取对应的末次 $t_0$ 最大值。因只有一次低位积，局部对数上界只需 $2/\ell+4/\ell^2$，分母仍有两个 $q-1$。第一行的四份严格上界为
$$
 .001084230,\quad .000250209,\quad .000136898,\quad .000416944.
$$
末项中无穷尾部小于 $.000004461$。这四项相加小于 $.001889$。其它各行逐项同算。

从本目录按 CENTER §§2.4、3.2 备好收据再执行 `bash code/hybrid.sh`。与 [equal.csv](code/receipts/equal.csv) 逐字节比对，全部边界由 [hybrid.py](code/hybrid.py) 用有理数与根式上包络检查。$j=37,c_*=9,K=32$ 的同法上界 $.079312$ 已单独超过 $.04$，不列入 (116)，也不能据此推测真实价格超支。
