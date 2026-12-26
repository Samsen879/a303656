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
