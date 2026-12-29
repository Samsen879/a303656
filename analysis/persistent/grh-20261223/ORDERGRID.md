# 桥段里两颗素数共同读到的格

## 1. 取阶时已经确定的方向信息（P-GRH-93 续，PROVED）

本篇 §§1–3 不用 GRH。对 $p,t>5$ 两颗 $3\bmod4$ 的素数取同一 top $q$，允许 $p=t$。取 [SELECTOR §1](SELECTOR.md) 的一份 parity $c=(c_1,c_2)$、每颗预先给定的目标、各自对到期高位作平均，及
$$
 \begin{gathered}
 h_p=\operatorname{ord}_p9,\quad g_p=\operatorname{ord}_p25,\quad
 D_p=[h_p,g_p],\quad n_p=(h_p,g_p),\quad C_p=(p-1)/(2D_p),\quad
 r_p=D_p/q^{v_q(D_p)},\\
 A_p=D_p/h_p,\quad B_p=D_p/g_p,\qquad
 e=(r_p,r_t),\quad U=(e,h_p,h_t),\quad V=(e,g_p,g_t),\quad L=UV,\\
 \sigma_p=\mathbf1_{(3^{c_1}5^{c_2})^{D_p}=-1\bmod p},\qquad
 w_p=(U A_p,V B_p).
 \end{gathered}                                                       \tag{2640}
$$
$A_p,B_p$ 只在本篇表示两个法向量分量与共同阶的 gcd，与 (2532) 的指标不同。因 $C_p$ 为奇数，$\sigma_p$ 也是两端符号 $\chi_p(3^{c_1}),\chi_p(5^{c_2})$ 不同的指示，$\chi_p$ 为 Legendre 符号。仅在 $\sigma_p=1$ 时允许活跃零型。令 $d=|\theta_p(e)\cap\theta_t(e)|$，定义见 [ANGLES (114)](ANGLES.md)。

**上下界。** 设 $\ell^j\Vert e$，在两个端点上分别取
$$
       (a,b)=\big(\min(j,v_\ell(A_p)),\min(j,v_\ell(B_p))\big)
$$
及相同定义的 $(a',b')$。在 $p=t$ 时直接取 $\alpha=\beta=j$。在 $p\ne t$ 时，
$$
 \begin{cases}
 \alpha=a+b,\quad \beta=j,&(a,b)=(a',b'),\\
 \alpha=\beta=\min\big(\{\min(a,a'):a\ne a'\}
                \cup\{\min(b,b'):b\ne b'\}\big), &\text{其余}.
 \end{cases}                                                         \tag{2641}
$$
于是
$$
              d_-=\prod_{\ell^j\Vert e}\ell^\alpha
                    \ \mid\ d\ \mid\
              d_+=\prod_{\ell^j\Vert e}\ell^\beta .                    \tag{2642}
$$
若每层只给这两对赋值及法向量的原始性，两个端点都可达到。这里说的是局部直线数据，不是断言有实现指定方向的素数。

**证明。** 由 (114)，$v_\ell(d)$ 是两条线相同的最大层数，0 层总算相同。每条线由一个原始法向量给出，分量赋值正是上述两数，至少一数为 0。若两法向量没有共同的单位坐标，则第一层已经不同且 (2641) 给 0。否则把共同单位坐标归一成 1，每层相合当且仅当剩余坐标相等。两剩余坐标赋值若不同，其差的赋值正是较小者。赋值若均为 $s$，二者之差的赋值至少 $s$，至多截在 $j$。这时 $s=a+b$。取剩余坐标相同可达 $j$；取 $\ell^s,2\ell^s$ 可达 $s$，因 $\ell$ 为奇素数。CRT 合并给 (2642)。

选用短方向数据时，对每个 $\ell$ 读至 $\ell^i\le4096$ 的最大层 $i\le j$，无则取 $i=0$。若在已读部分首次于 $i_0$ 不同，就定 $\alpha=\beta=i_0-1$。若全同则把 $\alpha$ 提至 $\max(i,\alpha)$。其余不变。因比较的是同一个 $d$，上界和下界可同时使用。完全不读赋值时也可以直接用 $1,e$。

## 2. 长方格内有序差与中心化

在两轴模 $U,V$ 的共同 $L$ 格上工作。归一化函数为 $D$ 乘条件命中率。$W_{pt}$ 表两颗这种函数在 Haar 上的乘积均值。此处每端先从模 $e$ 的两轴条件平均到这个共同矩形，即使有零目标也合法。确实，按 CRT，给定 $U,V$ 之后，两边余下的周期在每轴分别条件独立。自项则 $U=(e,h),V=(e,g)$ 已包含这一端的所有低位信息。以下省去下标时只指其中一颗。

在 $D>300001$ 时用 [UNIFORM (173)](UNIFORM.md) 的 $\Gamma$，亦见 [BARE (1608)](BARE.md)。在较小的 $D$ 用 $\Gamma=D/\max(h,g)$ 即可，这个值在所有 $D$ 也能用，因为条件于模 $f\mid r$ 时最长轴的剩余周期至少为 $\max(h,g)/f$，均值至多 $\Gamma$，平方均值至多 $f\Gamma^2$。

对非零目标，令 $E$ 是完整的 $h\times g$ 周期上的命中数，$N_i$ 是其中落在第 $i$ 个格的数，$\sum_i N_i=E$。置
$$
 H=h/U,\quad G=g/V,\quad T=(H,G),\quad
 R=\sum_i N_i(N_i-1),\qquad
 B=2\left\lfloor\frac12\left(
   \frac{(H-1)(G-1)-(T-1)^2}{2}
        +\frac{T^2-1}{4}-\sigma_p(T-1)\right)\right\rfloor .            \tag{2643}
$$
则 $R\le B$。这里 $U,V$ 不必由同一分母在单颗上同时截出。[SIGNENERGY (792)](SIGNENERGY.md) 的计数只用两比值群为 $\langle9^U\rangle,\langle25^V\rangle$。在本矩形中恰为这两个群，大小 $H,G$，交大小 $T$。在交群方块外，第一比值取逆使前两个相对符号之一变号。方块内的三列置换及同除最后一列仍在交群内，故该式的三个符号类计数逐项有效。该文 $\epsilon\ge\sigma_p$，最后 $R$ 是偶数，得到 (2643)。

定义
$$
 \begin{split}
 \lambda&=\sqrt p/n,\qquad
 m^-=\max(0,1/(2C)-\lambda),\qquad
 m=\min(\Gamma,1/(2C)+\lambda),\qquad E^+=nm,\\
 P&=L(E^++B)/n^2,\qquad J=D/\max(H,G),\\
 E_0&=\max(nm^-,\min(L/2,E^+)),\\
 V_*&=\min\big\{(L-1)\lambda^2,\ (LB+E_0(L-E_0))/n^2\big\}.
 \end{split}                                                         \tag{2644}
$$
特例 $h=g=(p-1)/2$ 先改用 $m^-=(p-3)/(4n),\ m=(p+1-4\sigma_p)/(4n)$ 再算其余量，依 (795)–(796)。一般有 $m^-\le E/n\le m$。在 (313) 之前的常频率公式中，令 $a=(p-1)/h,b=(p-1)/g$，双平凡给 $(p-2)/(abn)$，与 $1/(2C)$ 相差 $1/(abn)$。其余至多 $(ab-1)\sqrt p/(abn)$，合并即得，并可用 $\Gamma$。

第 $i$ 格的归一化函数为 $L N_i/n$。因此平方均值是 $L(E+R)/n^2\le P$，上确界至多 $J$（先定短轴）。方差为 $(LR+E(L-E))/n^2$，后一二次式在允许区间的最大值取于 $E_0$。另一方面共有 $L-1$ 个非常频率，每个系数模由 (313) 至多 $\lambda$。这证明 (2644) 的 $V_*$ 确为方差上界，处理了实际均值可能小于上界的情况。

## 3. 整数差的扣除及零型混合

### 3.1 同格配对

取两端非零型。沿用 (2643)–(2644)，加撇号表示 $t$ 端，不带撇号表示 $p$ 端。对任意正整数 $a,b$ 和任意整数 $j$ 置 $F(y)=y E^+$ 若 $y\ge0$，若 $y<0$ 则 $F(y)=y n m^-$。记
$$
 \begin{split}
  Q(a,b,j)=\big\{&a^2B+b^2B'+L j(j+1)\\
                &+F(a^2-(2j+1)a)+F'(b^2+(2j+1)b)\big\}/(2ab).
 \end{split}                                                          \tag{2645}
$$
这里 $F'$ 指另一端同定义的函数。任选有限的三元组表 $\mathcal T$，空表最小值约定 $+\infty$。有
$$
 \begin{split}
 W_{11}\le W^+_{11}:=\min\bigg\{&
 \sqrt{P P'},\ mm'+\sqrt{V_* V_*'},\ mJ',\ m'J,\\
 &\frac L{nn'}\min_{(a,b,j)\in\mathcal T}Q(a,b,j)
 \bigg\}.                                                             \tag{2646}
 \end{split}
$$
前四项分别是 Cauchy、中心化后的 Cauchy 及两种逐点上界。末项对 $x_i=aN_i-bN_i'$ 用 $(x_i-j)(x_i-j-1)\ge0$。求和后代入两端的二阶矩，按系数正负分别取一阶矩上界和下界，再乘 $L/(nn')$。特别只用 $a=b=1,\ j=-1,0$ 就可取
$$
    \frac L{nn'}\left(\min(E^+,E^{+\prime})+\frac{B+B'}2\right).
                                                                        \tag{2647}
$$
这项把通常用两个二阶矩的算术平均中 $\tfrac12(E^++E^{+\prime})$ 换成较小者。对真值 $E,E',R,R'$ 亦成立。更一般地，固定 $a,b$ 及真值时，最好的 $j$ 为 $\lfloor(aE-bE')/L\rfloor$。确实，给定总和 $s$ 的 $L$ 个整数平方和最小为
$$
               \Lambda_L(s)=(2j+1)s-Lj(j+1),\quad j=\lfloor s/L\rfloor .
$$
上述非负式给下界，取相邻两个整数给等号。它比直接放成 $s^2/L$ 多出 $L\{s/L\}(1-\{s/L\})$。故即使二阶矩是精确的，连续 Cauchy 的平衡点也不一定可用。

### 3.2 一端为零

零型在 $p$ 端且 $\sigma_p=1$ 时，定义
$$
 W^+_{01}=\min\left\{ w_p m',\quad
   m'+(w_p-1)\lambda'-(d_--1)\frac{\sqrt t-1}{t-1},\quad
   D_t/t+w_p\lambda',\quad m'+\sqrt{(w_p-1)V_*'},\quad J'
 \right\}.                                                            \tag{2648}
$$
这是混合项的上界。零端投到矩形保留 $w_p$ 个频率，均为模 1 系数，见 (311)–(313)。它们是一条仿射陪集指示的 Fourier 系数乘 $w_p$，所以该端均值为 1，方差为 $w_p-1$，逐点至多 $w_p$。分别得到第一、四、五项。第二项是 (312) 中保留 $d_-$、省去两项轴向扣除。第三项是 (115) 的第二项，因 $w_p=(e,A_ph_t,B_pg_t)$ 及 $k_t/D_t=1/n_t$。用仿射陪集的说法时，两颗零型有同一个 parity 平移，按 (114) 的线性方向比较。

还可给 (2648) 用一次整数扣除。置 $s=L/w_p$，$\Psi_l(y)=\Lambda_l(y)-y$ 对非负整数定义，约定 $\Psi_0(0)=0$、$\Psi_0(y)=+\infty$ 当 $y>0$。令 $N$ 是非零端落在那 $s$ 格中的总点数。则 $W_{01}=w_p N/n'$，且
$$
 0\le N\le E^{+\prime},\qquad
 \Psi_s(N)+\Psi_{L-s}\big(\max(0,\lceil n'm^{-\prime}\rceil-N)\big)
       \le B'.                                                        \tag{2649}
$$
因为这两部分贡献的同格有序异点数之和正是 $R'$，且 $\Psi_l(y)$ 随非负整数 $y$ 不减。取满足条件的最大整数即可。$s=L$ 时只看 $N\ge\lceil n'm^{-\prime}\rceil$。下文基础表只用 (2648)，不收取 (2649) 所能再省的部分。

### 3.3 统一选择

令 $W_{00}^+=d_+$，$W_{10}^+$ 按 (2648) 换序。$W^+_{ij}$ 只在每端的零型均获准时保留相应项，$p=t$ 时只保留 $i=j$，非零型均可选。取
$$
 K_c(p,t)=\min\left\{\Gamma_p\Gamma_t\min(z_p(e),z_t(e)),
               \ \max_{i,j}\frac{W^+_{ij}}e\right\},
 \qquad z_p(e)=\min\left(1,\frac{D_p}
         {e\Gamma_p\max(h_p/(h_p,e),g_p/(g_p,e))}\right).
                                                                        \tag{2650}
$$
第一项是 [AXISCOUPON §2](AXISCOUPON.md) 的全类型逐对估计，另一项由 (114)、(2642)、(2646)、(2648) 得到。已证明 $W_{pt}\le e K_c(p,t)$，没有要求不同的对同时达到各自的最大值。基础表 $\mathcal T=\{(1,1,-1),(1,1,0)\}$。可选只用 $1,e$，只用 (2641)–(2642)，或再加 4096 以内的方向，分别记作 $K^{(0)},K^{(1)},K^{(2)}$。三者逐项非增。若不需要有限的方向数据，$K^{(1)}$ **只用素数和两轴真阶**。

## 4. 分列的单一算术输入（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

令 $Y$ 和 $b_{mc}'$ 取 [MIXPLAN §3](MIXPLAN.md) 的任一整行，$S_{mc}=\sum_D R_{D,c}^{(m)}$ 取 [PAIDMIX (2548)](PAIDMIX.md)、[DUALORDER (2532)–(2539)](DUALORDER.md)，无穷上端从 $p>2^{256}$ 起。对 $i=0,1,2$ 置
$$
   G_{c}^{(i)}(Y)=
        \sum_{\substack{Y<p,t\le2^{256}\\q_p=q_t}}
        \frac{\kappa_q I([r_p,r_t])}{D_pD_t}\,eK_c^{(i)}(p,t).
                                                                        \tag{2651}
$$
用 (1608) 的 $I,\kappa$，只含惰性素数，包括对角和有序异对。保持原 D-CRIT §10 (12) 的 schedule C、每颗一个固定目标、全体新旧面板同一份历史。一个只用真阶和素数的充分条件是
$$
   \boxed{\quad
      \mathbf S_{\rm GRH}^{\rm grid}\colon
       \forall c\in\{00,01,10,11\}\quad
           \exists\, (Y,m,\text{表行}) \quad
        \sqrt{G_c^{(1)}(Y)}+S_{mc}\le b_{mc}' .
   \quad}                                                              \tag{2652}
$$
必要时可把 $i=1$ 换为 2。**(2652) 未证。** 例如只用 12_cut、$Y=2^{41}$、$m=1$ 时，可统一取 $.101072611534$。无需每颗在所有搭档上选出同一个使 (2650) 最大化的类型。

**条件结论和证明。** 在上述逐字 GRH 及 (2652) 下得原 (12)、(N)、LP，另加 A2、V 得 [REPORT §3.1](REPORT.md) 的密度结论。按 [ANGLES (113)](ANGLES.md) 的顺序，先对实际非负乘积使用 D-CRIT (4)，后在 Haar 上用 (2650)。所得非负上界求和便是 (2651)。对于一段只给前缀以外且 $p\le2^{256}$ 的素数付费，任何有限面板的子和不超过这笔全表上界。此处按对取小仍保证
$$
     G_{c}^{(2)}(Y)\le G_{c}^{(1)}(Y)\le G_{c}^{(0)}(Y)
                             \le G_{\rm ax}(Y,2^{256}) .
$$
沿用 (2617) 的同一见证和整套支付，改用此桥段平方范数上界即得结论。也可在 [BRIDGESHARE (2618)–(2622)](BRIDGESHARE.md) 的每段用限制在该段的 (2651)，因为各段按真实 top 正交。没有从完整历史的费用中直接减去旧段。以上比较不用 GRH，条件推论的每一次零点假设由 MIXPLAN §1 所列的 [USEFIELDS](USEFIELDS.md)、[OWNHAT §1](OWNHAT.md)、[QPIN §1](QPIN.md) 和 [TOPCUT §1](TOPCUT.md) 的相同两族及参数逐项继承，选 cut 行时高端按 (2613a)。没有引用 GRH 来估计 (2651) 或 $S_{mc}$ 的缺项。

## 5. 检验与重放

用 [pairgridcheck.py](code/pairgridcheck.py) 和 [pairgrid.cpp](code/pairgrid.cpp) 的 factors 模式。后面的抽样另记在 [GRH](GRH.md)。这里没有把小素数代入只对大 $D$ 有效的 (173)。

1. 对 $3^5,5^3,7^2,11^2,13^2$ 各环的原始法向量按单位倍数取一次，181160 个有序对分为 245 组赋值。逐组用行列式的 gcd 核实 (2641) 所给的上下端都可达。
2. 用 fibrekit 取 $7\le p\le500$ 的 49 颗惰性素数，151 个同 top 有序对，四种 parity。开 348 张不同的单端矩形表，逐个列出每个目标的命中格，核 82392 个非零型的 (2643)、均值两侧、频率方差，以及零目标是否可解。相同的格子计数向量只存一份。按 (2649) 用两群的真实点数检查 2680 种混合，另在非零型对的 58692 种组合上，分别用 $(a,b)=(1,1),(3,2),(2,3),(1,5),(7,1)$ 检验真值最优 $j$ 的 (2645)，共 293460 次。对角只取相同的给定目标。最后每对每列把 (2650) 与所枚举的最大值比较，604 项通过。
3. 从 [GRH §12](GRH.md) 的五份 samples 取 $p\le 2^{256}$ 的 6734 颗不同素数，按收据文件名递增、文件内首次出现的顺序，各与本身以及同 top 之前最近八颗（不足时全取）配对，得 21065 对。用因子表独立剥除 9、25 的真阶，核实每个候选的素性判据和 (2641)。其中 3542 对的 $e\ge2^{32}$。另对异对的各个实测素数幂，直接找到第一端的一个生成元，在第二端代入幂同余，检查 61495 项。使用至 4096 的局部方向后，12 对仍只能确定真交点数的上下界。
4. 两表共 $18(151+21065)=381888$ 个报价，逐个以 110 位 Decimal 和另一套程序复算，转成二进浮点后相对差限 $10^{-10}$、绝对差限 0。18 个数是原价系数、(1875) 的系数、(2650) 的三种方向档各四列及短方向不用 (2647) 时四列。比较的是这些浮点实现，**不做向上取整认证**。两轴均生成全部平方时，令 $y=2E_0$，它是整数。方差分子四倍用整数 $4LB+y(2L-y)$，避免两大浮点数相减。两套复核中的第一轮 Decimal 及 C++ 精度问题、原因和修正见 [LOG](LOG.md) 的 22:15–22:19 条。

~~~sh
set -euo pipefail
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -Wall -Wextra code/pairgrid.cpp -lgmpxx -lgmp -o .work/gridfull
python3 -I -B -S code/pairgridcheck.py .work/gridfull | cmp - code/receipts/pairgridcheck.txt
~~~
