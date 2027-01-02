# 把不同素数的加法碰撞按比值的陪集合计

## 1. 三种目标都由一个方向量控制（P-GRH-28 续，PROVED）

本篇 §§1–5 不用 GRH。沿用 [RINGPAIR §3](RINGPAIR.md) 记号，$p,t$ 为惰性素数，$D,D'>300001$ 是两共同阶，$h,g,n,k=D/n$ 及带撇量均为真阶数据。令 $e\mid(D,D')$；针对 (12) 取相同 top、$e=(r_p,r_t)$。把 $W_{pt}(e)=\int f_{p,e} f_{t,e}$ 扩充到零目标，$f_{p,e}$ 仍为两轴在给定模 $e$ 余类后命中比例乘 $D$。实际目标已一次给定，parity 任意，积分为 Haar。同颗只允许同一目标。记
$$
 \begin{gathered}
 \theta_p(e)=\{(x,y)\bmod e:9^{xD/e}=25^{yD/e}\bmod p\},\\
     c=c_{pt}(e)=|\theta_p(e)\cap\theta_t(e)|,\quad
     d=\min(D,D'),\quad b=\frac ce,\quad
     Z=\frac{W_{pt}(e)}{e\sqrt{kk'}} .
 \end{gathered}                                                      \tag{2399}
$$
$c$ 不问目标是否允许为零。总有 $1\le c\mid e$。

**定理。** 两端目标任意，含自配对，有
$$
 \boxed{\qquad
      Z\le\min\left(1,\left(1+\frac{8}{5\sqrt e}\right)b^{1/4}\right).
 \qquad}                                                            \tag{2400}
$$
当 $k=k'=1$ 时，即两端各自 $h=g,\ h'=g'$，有
$$
       \boxed{\qquad
      W_{pt}(e)/e\le
        \min\left(1,\left(1+\frac{11}{20\sqrt d}\right)b^{1/4}\right).
       \qquad}                                                      \tag{2401}
$$
因此在不区分目标的情况下也能保留方向量。四次根的代价不能当成零零对的线性折扣。若另有分型界，下面给出取小方法。

## 2. 不同素数，两个非零目标

### 2.1 保留两个差都是单位的碰撞

沿用 [RINGPAIR (2373)、(2382)–(2383)、(2398)](RINGPAIR.md) 的两个乘法子群 $\mathcal U,\mathcal V$，大小 $H=hh'/U,G=gg'/V$，其中 $U=(e,h,h'),V=(e,g,g')$。$J=|\mathcal U\cap\mathcal V|=HGc/(DD')$。设 $N$ 数 $x+y=1$ 在 $a\mathcal U\times b_0\mathcal V$ 的解，$a,b_0$ 为所选目标确定的单位。令
$$
 \tau_h=H\epsilon_h=H/h+H/h'-1,\quad \Delta_h=H-\tau_h
$$
及交换后的 $\tau_g,\Delta_g$。本节 $\tau$ 是退化比的个数。写 $\mathcal R(A,B)=(A+\sqrt{A^2+4B})/2$，则
$$
 \boxed{\quad N\le
    \mathcal R\big(\tau_h,\ \mathcal R(\Delta_h\tau_g,\
                            \Delta_h J\Delta_g^2)\big).
                   \quad}                                          \tag{2402}
$$
可同时取交换两群后的界和 $N\le\min(H,G)$。

对任一单位 $w$，记 $E(w)$ 为下列四元组的数目：
$$
    v_1,v_2,v_3,v_4\in\mathcal V,\qquad
       v_1-v_2=w(v_3-v_4),\qquad v_1-v_2,\ v_3-v_4\text{ 均为单位}.
$$
一对有序元素之差为单位，等价于它们的比不在 $\tau_g$ 个退化类中。因此
$$
          \sum_{w\in R^\times}E(w)=G^2\Delta_g^2,
      \qquad
          \sum_{w\in\mathcal U}E(w)\le J G\Delta_g^2 .             \tag{2403}
$$
第一式由两个差确定唯一 $w$。第二式利用 $E$ 在每个 $\mathcal V$ 陪集恒定，因为可同时平移后两个变量的乘法坐标。每个陪集至多含 $J$ 个 $\mathcal U$ 元素，全部和付 $G$ 次。若允许两个差都是零因子，第一式的唯一性就会失效。

### 2.2 一条平方不等式和一次 Cauchy

对 $w\in\mathcal U,\ 1-w\in R^\times$，记
$$
                 m_w=\#\{v,u\in\mathcal V:v-wu=(1-w)/b_0\}.
$$
有 $Gm_w(m_w-\tau_g)\le E(w)$。确实同时乘以 $\mathcal V$ 的每个元素给出 $G$ 个不同右端，其中每个有 $m_w$ 个解。固定一个解，至多有 $\tau_g$ 个解的第一分量与之相差非单位，因指定第一分量已确定另一个。其余解对正好给 (2403) 的碰撞，四元组能还原右端，故没有重计。

令 $M$ 为这 $\Delta_h$ 个 $m_w$ 的和。由 (2403) 和 Cauchy，
$$
             M(M-\Delta_h\tau_g)\le\Delta_h J\Delta_g^2 .
$$
这在 $\Delta_h=0$ 时也成立。另一方面，原来 $N$ 个解按第一变量比 $w=x/\tilde x$ 配对，同 RINGPAIR §2.1，至多 $N\tau_h$ 对不合格。合格对指定 $w$ 后，$(y/b_0,\tilde y/b_0)$ 落在 $m_w$ 的表里，每对能复原，故 $N(N-\tau_h)\le M$。这证明 (2402)。估计 $M$ 时改为同一陪集内所有比值一起计费，保留的 $J$ 是产生方向折扣的关键。

## 3. 正规化及各类型

### 3.1 两颗不同素数的非零型

设 $P=\sqrt{UV}/e$，则 (2383) 给 $Z=PN/\sqrt{HG}$。因为 $P\le1$，已得 $Z\le1$。两种次序中，选 $\epsilon_h\sqrt{H/G}$ 和 $\epsilon_g\sqrt{G/H}$ 较小的一边在先，不妨前者在先。于是
$$
 \begin{split}
 P\epsilon_h\sqrt{H/G}&\le P\sqrt{\epsilon_h\epsilon_g}\le 2/e,\\
 P^2\epsilon_g &\le 2/e,\qquad
 P^4 J/H=\frac{U^2V^2}{e^4}\frac{gg' c}{V DD'}\le c/e=b.
 \end{split}
$$
在 (2402) 取 $\Delta_h\le H,\Delta_g\le G$，分别乘外根 $P/\sqrt{HG}$，内根 $P^2/(HG)$，得
$$
      Z\le \frac1e+\sqrt{\frac1{e^2}+\frac1e+\sqrt{\frac1{e^2}+b}} .
                                                                      \tag{2404}
$$
若 $k=k'=1$，则 $U=V=e,\ H=G,\ P=1,\ \epsilon_h=\epsilon_g\le2/d,\ J/H=b$。于是 (2404) 中三个误差位置的分母 $e$（包括两处平方及一次项）均可换为 $d$，$b=c/e$ 保持原值。

若右侧的误差分母统一为 $l$，则 $b\ge1/l$。用两次 $\sqrt{1+v}\le1+v/2$ 有
$$
      Z/b^{1/4}
        \le1+\frac{l^{-1/4}+\tfrac12 l^{-1}+\tfrac12+
                                       \tfrac14 l^{-1/2}}{\sqrt l}.
$$
分子在 $l\ge3$ 小于 $8/5$，在 $l>300001$ 小于 $11/20$。若 $e=1$，直接用 $Z\le1$。这证明 (2400)–(2401) 的本型。

### 3.2 自配对、零零和混合

同一颗时 $c=e$。任给模 $e$ 两轴余类，固定一轴后另一轴至多有一次满足，故 $f_{p,e}\le e D/\max(h,g)\le e\sqrt k$，而均值至多 $\sqrt k$。乘法积分至多 $ek$。

两端零型用 [ANGLES (114)](ANGLES.md) 得 $W\le c$。混合对不妨 $t$ 为非零型。由同篇 §1.1，若零型可行，在乘法像一个陪集内，设像大小 $L=(D')^2/(k'w)$，其中 $w\le e$。若非零端命中数为 $B$，则 $W=D'B/L$。每对不同命中的两分量比确定该对，故 $B(B-1)\le L-1$。因此
$$
                   Z\le\frac1{\sqrt e}+\frac{1}{2\sqrt{D'}} .
$$
这一步用 $B\le\sqrt L+1/2$ 及 $k'\le D'$。当 $e\ge3$，除以 $b^{1/4}$ 后至多 $e^{-1/4}+\tfrac12 (D')^{-1/4}<1$。$e=1$ 时两个完整均值相乘即可。上述 ANGLES 证明只要 $e$ 同时是两个共同阶的因子，对任意这样给定的 $e$ 原样成立。没有要求齐次方向在实际 parity 下可解。

## 4. 去掉乘法常数

在 (2399) 的同一范围，有一个便于逐组计价的统一式，
$$
           \boxed{\qquad W_{pt}(e)\le
              \sqrt{kk'}\,e^{1-\delta}c^\delta,\qquad
                               \delta=249/1000 .\qquad}            \tag{2405}
$$
而且 $kk'>1$ 时可取 $\delta=1/4$。

**改变先取比的轴。** 在 (2402) 的外层还可将 $\tau_h$ 换为
$$
       \tau_*=\min(H/h,G/g)+\min(H/h',G/g')-1 .
$$
这是因为 $x$ 在某个投影不变时，$y$ 也在同一投影不变。固定第一个解，第二个解既可由自己的 $x$ 复原也可由自己的 $y$ 复原。故 $P\tau_*/\sqrt{HG}\le2/e$ 在两种次序都成立，因每个最小值至多为几何平均，且 $(U,V)$ 在两条轴上分别不超过 $h,g$ 和 $h',g'$。此处 $(U,V)$ 表示有序对。于是不用先按外层一次项选次序，可选使 $J/H,J/G$ 中较小者出现在内层。由
$$
        \frac{J}{\sqrt{HG}}=\frac{c}{\sqrt{kk'UV}}
$$
及 $P\le1$，(2404) 内层根号的 $b$ 可换成 $b/\sqrt{kk'}$，其它位置不变。只在非零异对上作此替换。

**证明 $kk'>1$ 的版本。** $kk'\ge3$。先取 $e\ge100$。由 $b\ge1/e$ 得
$$
        Z/b^{1/4}\le e^{-3/4}+
          \sqrt{e^{-3/2}+e^{-1/2}+\sqrt{e^{-1}+1/\sqrt3}}<1 .
$$
取 $e<100$。若 $k\ge25$，对 $p$ 端用 [BARE (1611)](BARE.md) 的完整均值，对 $t$ 端用 $f_{t,e}\le e\sqrt{k'}$，
$$
           Z\le\max(k^{-1/2},\,2.1 k^{1/6}D^{-1/3})
             \le\max(1/5,2.1 D^{-1/6})<100^{-1/4}.
$$
这里使用 (1611) 的证明只需 $D>300001$，$hg=Dn>50^3$，不需要无穷段的窗号或 GRH。$k'\ge25$ 同理。其余 $k,k'<25$ 时 $h,g,h',g'\ge d/25$，从而 (2404) 的误差分母都能用 $d/25>12000$，$b\ge1/100$。于是
$$
       Z/b^{1/4}\le\frac{100^{1/4}}{12000}
              +\sqrt{\frac{10}{12000^2}+\frac{10}{12000}
                       +\sqrt{100/12000^2+1/\sqrt3}}<1 .
$$
自配对、混合与零零在 §3.2 已经得到 $Z\le b^{1/4}$。

**最后 $k=k'=1$。** 若 $c=e$ 就用 $Z\le1$，否则 $c\mid e$ 且 $e$ 为奇数，$e/c\ge3$。由 $(1+11/(20\cdot547))^{1000}<3$ 及 (2401) 得 (2405)。这里只使用二进窗以外也成立的 $d>300001$。

## 5. 全部有序对改为非负方向和（P-GRH-28 续，PROVED）

### 5.1 精确的正系数

取 $\delta=249/1000$，或对不含 $kk'=1$ 异对的情形取 $1/4$。按 [CELLBUDGET](CELLBUDGET.md) 用 $I,\kappa$ 和 $J(u)=\sum_{v\mid u}\mu(u/v)v/I(v)$。$J(u)$ 是约数权，与 §2 的群交大小区分。对奇素数 $\ell$ 置
$$
 F_a=\ell^{a(1-\delta)}/I(\ell^a),\quad
 G_j=\ell^{j\delta},\qquad F_{-1}=G_{-1}=0.
$$
对 $\lambda\mid u$ 定义乘法系数 $A(u,\lambda)$，每个局部因子为
$$
 A(\ell^a,\ell^j)=
      (F_a-\mathbf1_{j<a}F_{a-1})(G_j-G_{j-1})
                 \quad(0\le j\le a).                              \tag{2406}
$$
它们非负，因 $\ell^{3/4}\ge I(\ell)$。$A(1,1)=1$。对 $c\mid e$ 有
$$
  \frac{e^{1-\delta}c^\delta}{I(e)}
       =\sum_{u\mid e}\sum_{\lambda\mid(u,c)} A(u,\lambda),\qquad
         \sum_{\lambda\mid u}A(u,\lambda)=J(u).                    \tag{2407}
$$
第一式逐素数先固定 $j$ 对 $a$ 求和，$a=j$ 处没有减项，随后的差望远镜，最后对 $j$ 加回 $G_{v_\ell(c)}$。在 $c=e$ 再对 $e$ 反演得第二式。特别地，$A(u,\lambda)/J(u)$ 是不依赖于素数标签的概率分布。

由 (114) 中两条循环线按元素阶的分解，$\lambda\mid e$ 时，$\lambda\mid c$ 等价于 $\theta_p(\lambda)=\theta_t(\lambda)$。所以对任何固定 top 的有限表，任取非负权 $v_p$，有
$$
 \begin{split}
 \sum_{p,t}\frac{v_p v_t}{I(e)}
       e^{1-\delta}c_{pt}(e)^\delta
     =\sum_u\sum_{\lambda\mid u} A(u,\lambda)
              \sum_{\theta}\left(
        \sum_{\substack{p:\,u\mid r_p\\\theta_p(\lambda)=\theta}}
                                  v_p\right)^2,\qquad e=(r_p,r_t).
 \end{split}                                                       \tag{2408}
$$
外层 $u$ 遍历出现的低位约数。结合 (2405)，取 $v_p=\sqrt{k_p}I(r_p)/D_p$，每轮乘 $\kappa_q$，即得到对全部预选目标的同一平方上界。自配对不缺失。真实历史的放大只用原 (4) 给 $I([r_p,r_t])=I(r_p)I(r_t)/I(e)$，上式没有在该历史下作相消。

### 5.2 按一个 $(q,u)$ 格定义的系数

令
$$
 T_{pt}(u)=\frac{\sum_{\lambda\mid u,\ \theta_p(\lambda)=
                                \theta_t(\lambda)}A(u,\lambda)}{J(u)}
                    \quad (u\mid e).
$$
则 $0<T_{pt}(u)\le1$，且 $v\mid u$ 时 $T_{pt}(v)\ge T_{pt}(u)$。逐个素数，取 $h=v_\ell(c)$，若 $a\le h$ 局部比值是 1。若 $a>h$，则为
$$
   \ell^{-\delta(a-h)}
      \frac{1-L\ell^\delta/\ell}{1-L/\ell},
       \quad L=\begin{cases} I(\ell)&a=1,\\1&a>1.\end{cases}       \tag{2409}
$$
由 (2406) 求和即得。只须另查 $h=0,\ a=1\to2$。写 $y=\ell^\delta$，去分母后要
$$
  (\ell-I(\ell)y)(\ell-1)y-(\ell-I(\ell))(\ell-y)
       =(y-1)\{\ell(\ell-I(\ell))-I(\ell)(\ell-1)y\}\ge0 .
$$
$\ell=3$ 时 $y\le3^{1/4}<15/8$，$\ell\ge5$ 时
$y\le\ell^{1/4}\le(\ell-2)/2\le\ell(\ell-I(\ell))/(I(\ell)(\ell-1))$。
第一处 $\ell=5$ 可直接四次方，随后用比值递增。

### 5.3 缺方向数据时的上界

若只测每个 $\ell^j\mid e$ 中 $j\le l$ 的方向，发现首个不同层为 $j$ 时就知 $v_\ell(c)=j-1$。在全部已测层相同时，可用 $v_\ell(e)$ 上界 $v_\ell(c)$。更一般地，用任何 $c\mid\widehat c\mid e$ 即可在 (2400)、(2401)、(2405)、(2407) 的第一式及 (2409) 作上界，取约数仍单调。特别地，在 $C^\circ_{pt}(u)=\sqrt{kk'} T_{pt}(u)$ 中换成这样的上界也允许，要求对所算这对标签的全部 $u$ 使用同一个 $\widehat c$。

## 6. 三种接回 (12) 的方法（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

保留 [RINGPAIR §4](RINGPAIR.md) 的所有约定，沿用 [FREQMATCH (2248)–(2251)](FREQMATCH.md) 和 [UNIONCAP (2208)–(2209)](UNIONCAP.md)。每个 parity 和面板使用原 schedule C、同一新旧历史，逐颗固定的目标。给定一对及获准类型，写 $W^*$ 为不用目标值、对该类所有目标统一成立的 $W_{pt}(e)$ 上界。可始终用 (2405)。也可取 (2400) 或 (2401)，再按实际类型取小，例如两端非零异对可用 (2402) 两种次序乘 $DD'/(HG)$、(2385)、(2398)、(312) 的两支，零零用 (114)，混合用 (115)。选用的额外条件以各式为准。

1. **逐对常数。** 在 (2389) 中再与 $W^*/s$ 取小，$s=s_{11}$，对这对非零异素数的每个 $u$ 相同。这给原 (2390) 的进一步减价，不增加其它费用。其余配对可以保持原系数。
2. **单一方向和。** 对未付行所有允许类型用同一个 $C^\circ_{pt}(u)$，取 $\delta=249/1000$，或只测指定层后的上界。这不需要两端均非零。零型和非零型皆已付者仍置零。此法的乘子可能比其它方法大，不保证优于 (2390)，优点是 (2408) 的平方和。
3. **整对分配。** 对某一对及其类型，可把 $C^\circ_{pt}(u)$ 乘
$$
      \min\left(1,\frac{W^*}{\sqrt{kk'}\,e^{1-\delta}
                                                   \widehat c^\delta}\right)
                                                                      \tag{2410}
$$
用于全部 $u\mid e$，$C^\circ$ 此时也使用 $\widehat c$。也可以在该对上取上述各套适用系数与原来 [FREQMATCH (2249)](FREQMATCH.md) 的**凸组合**，各组合权不随 $u$ 变。不能对各 $u$ 分别选最便宜的一套，因为一般不能把两项和式的最小值放入求和号。

对每对给定一组按此允许的实际系数 $K_{pt}^{i_p i_t}(u)$。两颗索引皆为同一颗时只按一个类型，用 (2405) 仍可。代入 (2250) 得 $Z^{\rm orb}_c(a)$，其中下标 $c$ 是 parity，不是方向数。充分的单一输入为
$$
      \boxed{\quad\mathbf S^{\rm orb}_{\rm GRH}\colon\quad
        \max_{c\in\{00,01,10,11\}} Z^{\rm orb}_c(a)/s_c^*\le1 .\quad}
                                                                      \tag{2411}
$$
如 (2390)，任选 (2209) 整行，在每个有限表上可选一套合法系数使不等式通过。

**证明。** 第一种按 RINGPAIR §4。后两种由 (2407) 得每对
$$
           W_{pt}(e)/I(e)\le\sum_{u\mid e} J(u)K_{pt}^{i_p i_t}(u).
$$
还可同第一种作凸组合。每套对固定的该对和类型随取约数非减，第一种沿用 FREQMATCH §2 和 (2389)，第二、三种由 (2409) 与 (2410) 的常数倍得到。因此 (2213) 在 $b_p(u)T_{qu}$ 换成 (2250) 的这份行和后逐颗成立。这里只在同一历史中每颗取一次实际类型，事后才在每格取上界。(2214) 起照原证明得到 (12) 的 $B_V<1/25$，继而有 (N)、LP，加 A2、V 得 [REPORT §3.1](REPORT.md) 的密度结论。使用的 GRH 只在 (2194) 第一族 $(1,1,1)$ 和 UNIONCAP §2.3 清单 I、II 的既有付款处，具体两族和参数同 FREQMATCH §2 末段，未增加域。**(2411) 未证。**

## 7. 检查和价格比较（P-GRH-84 续，FINITE COMPUTATION）

### 7.1 全组合的检查

在 $7\le p<t\le47,\ p\equiv t\equiv3\bmod4$ 上取所有 $e\mid(D,D')$。用 CRT 在整数模 $pt$ 上直接构造两群，每个元素的两个指数须模 $U$ 或 $V$ 相合，分别按其真阶列一次。对两种次序直接统计 $E(w)$、一切单位目标的 $m_w$、$M$、$N$，验证 (2403)、(2402) 两层去根后的不等式，外层用 $\tau_*$。再对全环目标（含零因子）用四次方检查 $W^4\le(kk')^2e^3c$。共 28 组，其中 5 组 $c<e$，14359 个有解目标，3891120 次比值和单位右端检验。这里只是小数值检验，特别未用这些小例推广 (2405) 的 $d$ 范围。对素数到 4096，另在 $y=\lfloor10^4\ell^{1/4}\rfloor/10^4$ 及 $0\le a,h\le6$ 核正系数的局部恒等式；把 $y$ 取到四次根真值的单调性检查用整数四次方。

### 7.2 两个大阶例子

沿用 [RINGPAIR §8.1](RINGPAIR.md) 及其素性和真阶证书。逐个素数幂 $l$ 查唯一的 $z$ 使 $9^{D/l}=25^{zD/l}$，两边分别取自己的 $D$。因为每端两轴都满阶，$l$ 上的两个方向相同当且仅当 $z$ 相同。

|指数|检查层 $l$ 及两斜率|$c$|
|---|---|---:|
|85,49,0|3 上 1,2；5 上 4,2|1|
|116,86,13|3 上 2,2；9 上 8,5；5 上 4,3；7 上 5,6|3|

在第一行，较小的共同阶仅有 252 位，两颗非零型都未预付。方向使 $W/e$ 的上端从 $B$ 支的 $.02624$ 量级降至 $1.99\cdot10^{-19}$ 以下。第二行的上界为 $322359301\cdot10^{-40}$，只比较公式，因为清单 II 已付款。

### 7.3 两个全窗中的实际差额

取 $2^{41}<p\le2^{43},q\le31$ 的全部 24601 颗及相同 top 的 89258161 个无序异对。用 parity 00，零目标无资格。这里只比较以下**截顶前**的两套上界值，每对乘 $2\kappa_q I([r,r'])/(DD')$，已含两种次序。$s=[U,V]$，用 (2239) 的 $m_p$ 再同 (312) 的 $E^+/n$ 取小，同时在 $b_p$ 中用该 $m_p$。沿用 [FREQMATCH (2249)](FREQMATCH.md)、[SELECTOR (312)](SELECTOR.md) 的记号，
$$
 \begin{split}
    B_p &= k+UVm_p/n,\qquad
    W_0=\min\{sK_{pt}^{f,11}(s),m_pm_t+(UV-1)\lambda_p\lambda_t,
                                                    \sqrt{B_pB_t}\},\\
    W_+ &= \sqrt{kk'}(e^3\widehat c)^{1/4}
                  \begin{cases}
                     1+11/(20\sqrt d)&kk'=1,\\
                     1+8/(5\sqrt e)&kk'>1 .
                  \end{cases}
 \end{split}
$$
比较 $W_0$ 与 $\min(W_0,W_+)$。$\widehat c$ 只查到平方，见 §5.3。这里没有使用 (2405) 的去常数版本，也没有把 (2385) 一起取小。

$e=1$ 时第一支至多 $\sqrt{kk'}$，不用查。另当
$$
   2e\,2^{\lceil(\lg e)/4\rceil}\le
         L=\min(\max(h,g),\max(h',g')), \qquad e\ge3 ,
$$
有 $B_p/k\le1+e^2/L\le1+e^{3/4}/2\le e^{3/4}$，同理于另一颗，可跳过。两次筛都只可删除**无差额**的对。余下 135818 对，含 2375 对 $kk'=1$。逐对以 $2^{100}$ 为分母向下取整根或有理项，按每个误差小于一单位给上端，乘 $s$ 时误差也乘 $s$。若 $W_0$ 的上端已不超过 $\sqrt{kk'}e^{3/4}$ 的下端，仍能跳过测方向，共 135495 对。最后 323 对都实测，155 对 $\widehat c=1$。分别对旧、新两项取整区间，差额下端用旧下端减新上端再与 0 取大。若新支下端已不小于旧上端，差额精确为 0。各对价款向外取整到 $10^{-30}$ 后加总。

|范围|确定且仅有的严格减价对数|总差额下端|总差额上端|
|---|---:|---:|---:|
|$D=D'$|3|3938442789087141|3938442789087144|
|$D\ne D'$|212|96519099810144654|96519099810144866|
|其中 $kk'=1$，合并两类|73|25404020574578839|25404020574578912|
|全部|215|100457542599231795|100457542599232010|

表的价格单位为 $10^{-30}$。两窗全额仅省约 $1.005\cdot10^{-13}$。收据中的 0 行旧、新总价只含筛余 135818 对。未得逐颗截顶并扣 (2194) 额度后的同额节省，未把此表从 (2411) 的预算中扣除。

### 7.4 重放

按 [UNIONCAP §4.1](UNIONCAP.md) 准备 .work/selplus_4096_3_13.rows.csv。脚本重验与 selplus_4096.txt 首行 SHA-256 相同。小环与大例的两条命令不依赖这个大表。

~~~sh
set -euo pipefail
python3 -I -B -S code/ringwitness.py | cmp - code/receipts/ringwitness.txt
python3 -I -B -S code/pairorbit.py | cmp - code/receipts/pairorbit.txt
bash code/orbitfilter.sh | cmp - code/receipts/orbitfilter.txt
python3 -I -B -S code/orbitprice.py | cmp - code/receipts/orbitprice.txt
~~~
