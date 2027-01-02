# 零型在共同素因子上逐个中心化

## 1. 方向重合时使用完整历史因子（P-GRH-98 续，PROVED）

这里使用原 schedule C、[D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md)、全体新旧标签在一起的同一份历史。固定任一共同 parity $s=00,01,10,11$ 和每颗一次选定的目标。沿用 [REPORT §3.1.1](REPORT.md) 的 $M,D,C,q,r,I,\kappa$，以及 [PROJECTIVE (L1)–(L3)](../n-tail-20261213/PROJECTIVE.md) 的方向 $\theta_p(e)$。本节和 §2 不用 GRH。

取任意有限惰性素数候选表。只考虑符号合格的零型，给每颗非负系数 $w_p$，允许放入面板之外的候选与实际没有选到的类型。令 $r_p\mid x_p$，$x_p$ 只含小于 $q_p$ 的奇素数，最简单取 $x_p=r_p$。将 $\theta_p(r_p)$ 提升到 $\mathcal R_{x_p}$，即模 $x_p$ 的原始方向集，允许任意提升上的概率分布。记投影到 $f\mid x_p$ 的分布列为 $\nu_{p,f}$。相同素数作为两个端点时也可独立取两份提升。置
$$
   a_p=\frac{w_p I(x_p)}{D_p},\qquad
   \psi(f)=\#\mathcal R_f=f\prod_{\ell\mid f}(1+\ell^{-1}).
$$
下面 $\beta,\gamma$ 均为积性函数，在 1 处值为 1。记 $i=I(\ell)$。
$$
\begin{array}{c|cc}
&\beta&\gamma\\\hline
\ell\le31&2\ell/((\ell+1)i)-1&(\ell-1)/i\\
\ell>31&0&(\ell-2)(\ell+1)/(2\ell)\\
\ell^j,\ j\ge2&(\ell-1)/((\ell+1)i)&\varphi(\ell^j)/i
\end{array}                                                        \tag{3178}
$$
所有值非负。在 $\mathcal R_f=\prod_{\ell^j\Vert f}\mathcal R_{\ell^j}$ 上作正交投影
$$
     T_f=\bigotimes_{\ell^j\Vert f}
       \left(\operatorname{Id}-\frac{\boldsymbol1\boldsymbol1^t}{\psi(\ell^j)}\right),
       \qquad T_1=1 .                                                \tag{3179}
$$
这里每个因子都扣去该素数上的常向量，保留该素数的**所有**非常层，和 [PRIMITIVE (332)](PRIMITIVE.md) 只保留顶层的 $P_f$ 有别。置
$$
 \begin{split}
 z_{q,d,f}&=\sum_{p:\ q_p=q,\ df\mid x_p}a_p\nu_{p,f},\\
 \mathcal A&=\sum_{q,d}\kappa_q\beta(d)z_{q,d,1}^2,\\
 \mathcal D^2&=\sum_{\substack{q,\ d\ge1,\ f>1\\ (d,f)=1}}
       \kappa_q\beta(d)\gamma(f)\|T_fz_{q,d,f}\|_2^2 .
 \end{split}                                                         \tag{3180}
$$
最后一个和取所有 $q$、奇数 $d\ge1$、奇数 $f>1$。候选表内任取实际零型子表 $V$，以真实逐颗命中率 $\tau_p$ 和原先同一份历史计 [MOMENTS (8a)](MOMENTS.md) 的轮间正交范数，则
$$
 \boxed{\quad\left\|\left(\sum_{p\in V:q_p=q} w_p\tau_p\right)_q\right\|^2
               \le\mathcal A+\mathcal D^2 .\quad}                     \tag{3181}
$$
每个非负 $w_p$ 还可在左侧单独减小。取 $x_p=r_p$ 时 (3181) 的右侧逐对不超过原 (L3) 加入相同系数的价格。$\mathcal D^2$ 本身对加入新标签未必单调。

### 1.1 证明

固定同轮 $p,t$ 及一对提升。写 $m=(x_p,x_t)$，$b\mid m$ 为两提升相合的最大模数。按 CRT，每个 $\ell^h\Vert m$ 只须数初始相合层 $c=v_\ell(b)$。模约数的原始方向相合当且仅当两个生成向量的行列式为零。故 $b$ 是 $m$ 与行列式的 gcd，且在原模数上 (L2) 的 $u_{pt}$ 整除 $b$。先在实际历史对非负乘积用 D-CRIT (4)，后在 Haar 上用 (L2)，这一对乘权并去掉 $\kappa_q$ 后至多
$$
 \frac{w_pw_t I([r_p,r_t])u_{pt}}{D_pD_t}
          \le a_pa_t\,b/I(m).                                        \tag{3182}
$$
这里没有把额外低位加进真实转移。

把 $b/I(m)$ 的局部因子 $\ell^c/i$ 用下式放大，
$$
 \begin{split}
 K_\ell(h,c)
   &=1+\sum_{j=1}^h\bigg[\beta(\ell^j)
       +\gamma(\ell^j)\left(\mathbf1_{c\ge j}-\frac1{\psi(\ell^j)}\right)\bigg]\\
   &=\frac{\ell^c}{i}+\frac{\mathbf1_{\ell>31,\ c=0}}{\ell},
                         \qquad h\ge1 .                              \tag{3183}
 \end{split}
$$
确实第一层在 $\ell\le31$ 时两种值是 $1/i,\ell/i$。在 $\ell>31$ 时，保留相合时的 $\ell/2$，不合时只放到 $1/2+1/\ell$，使 $\beta(\ell)=0$。在第一层固定常数 1 且相合时不放大的条件下，这个系数由 $1+\gamma(1-1/\psi)=\ell/2$ 唯一确定。更高层新增恰好 $\varphi(\ell^j)\mathbf1_{c\ge j}/i$。无共同素因子时局部价取 1。于是
$$
            b/I(m)\ \le\ \prod_{\ell\mid m}K_\ell(h,c)
                       \ \le\ b/I(b).                               \tag{3184}
$$
后端正是 (L3) 的局部求和。中间的非负积按 (3183) 第一行展开，在每个素数处至多取一项，取 $\beta$ 的幂组成 $d$，取 $\gamma$ 的幂组成 $f$。故 $(d,f)=1$。方向项的积是 (3179) 在这两个模 $f$ 方向之间的矩阵元。先对独立提升求平均，再对完整候选表的有序对求和，利用 $T_f=T_f^t=T_f^2$ 得 (3180)。扩大表发生在逐对非负的 (3184) 处。特别 $p=t$ 时 (3182) 仍然逐提升有效。

### 1.2 可核对的有限恒等式

从本目录执行

~~~sh
python3 -I -B -S code/radial.py check | cmp - code/receipts/radial_check.txt
~~~

[收据](code/receipts/radial_check.txt) 包括 3348 个局部深度、441 个真实标签（26 个 $C>1$）、1764 次 parity、2855 个同轮有序对。直接枚举 1394 对的共同低位点。另按 (3179) 的边际和展开核 739 个方向格，含 145 个有不同素因子的格，其中模数不超过 55 的 686 格也用所有原始方向的稠密矩阵核对。所有相同 $q$ 上的未乘 $\kappa_q$ 结果完全一致，(3184) 第二段有 858 个严格小于。

## 2. 平均项从桥段左端到无穷（P-GRH-98 续，PROVED）

设
$$
  p>2^{41},\qquad p\equiv3\bmod4\text{ 为素数},\qquad
  q=P^+(D)=P^+(M)>97,\qquad u=M/q^{v_q(M)}.                        \tag{3185}
$$
$M\ge2^{40}$，每个 $M$ 只出现一次。允许 $q\mid C$。取任意 $r\mid x\mid u$，在 (3180) 的候选表包含全部符号合格者或其任一子表，给 $0\le w_p\le1/C$。则
$$
\begin{array}{c|r|r|r|r}
s& 10^{18}F_s &10^{18}H_s&10^{18}\mathcal A&
          \sqrt{\mathcal A} \\ \hline
00&0&0&0&0\\
01&148906694171475&5628024416495&169781492237423&.013030022726\\
10&351060700112506&9094151338562&375401625100520&.019375283872\\
11&228203785446209&7115648135129&250566207230791&.015829283220
\end{array}                                                         \tag{3186}
$$
每格都是上界。$F_s,H_s$ 分别表示下述 $d\le55$ 中 $q\le3\cdot10^7$ 和其后各项的上界，末两列在上整之前合计。比如在 10 类若 $\mathcal D\le.02$，(3181) 开平方给 $.027846034280$。这里只算出平均项，**没有假定或证明**真正的 $\mathcal D$ 足够小。

### 2.1 从 $M$ 直接筛

令 $\sigma_s(M)$ 为 00 类的 0、01 类的 $\mathbf1_{M\equiv1,3\bmod5}$、10 类的 $\mathbf1_{3\mid M}$、11 类的后两标志的异或。由 [ORIENT §1.2](ORIENT.md)，对真素数这是 (L1) 的符号合格标志，因 $C$ 奇，对 $C>1$ 仍相同。设 $R=15015$。令 $v$ 取非负权函数，在此取 $v(M)=\sigma_s(M)$。和式中 $n$ 为奇数，写 $n=q^a y,\ P^+(n)=q,\ (q,y)=1$。定义
$$
 \begin{split}
 G_{d,v}^*&=\sum_{q>97}
   \left(\sum_{\substack{n\ge 2^{40}/d,\ P^+(n)=q\\(2dn+1,R)=1}}
                  v(dn)\frac{I(y)}n\right)^2,\\
 \rho(d)&=\beta(d)I(d)^2/d^2,\qquad
           \mathcal A\le\sum_{d\ {\rm odd}}\rho(d)G_{d,v}^* .          \tag{3187}
 \end{split}
$$
确实 $d\mid x_p$ 时 $M/d=n$ 有同一个 top，$I(x_p)\le I(d)I(u/d)$，且 $a_p\le I(x_p)/M$。同一推导适用于 (3180) 中 $a_p\le I(x_p)v(M)/M$ 的任意非负列，特别无需知道方向分布。

对 $d=1,3,\ldots,55$ 同时计算。按 [CENTER §§2.2–3.2](CENTER.md) 的 (108)、(110)、(112) 递推，取 $Q=30000000,\ b_\ell=\lceil20\lg\ell\rceil$，初始定点单位 $2^{-52}$。初值 $t_{0,x}$ 取 $\mathbf1_{(2x+1,R)=1}v(x)$ 的上整，其余零。处理 $\ell$ 时
$$
 g_{i,x}=\sum_{a\ge1}\ell^{-a} t_{\max(0,i-ab_\ell),\ell^a x},
 \qquad
 t_{i,x}\gets t_{i,x}+I(\ell)g_{i,x}.
$$
旧 $t$ 用于右侧。$g$ 在 0 号起自最大 0 号 $t$ 除以 $\ell-1$ 的上整，重复 $\lceil54/\lg\ell\rceil$ 次同步上整迭代，正下标照 CENTER §3.1。若 $\ell>97$，在此轮对第 $d$ 列累加
$$
              g_{800-\lfloor20\lg d\rfloor,d}^2                     \tag{3188}
$$
至 $F_s$ 的相应内项。因为达到真下限的 $n$ 一定达到此离散下限，$\kappa_\ell=1$。每步只须持有 $0\le i\le\max(0,800-b_\ell)$ 的旧 $t$ 和 $g$，更大下标的 (3188) 在更新前以 $(t_{i-b_\ell,\ell d}+g_{i-b_\ell,\ell d})/\ell$ 上整即可。下一步的下标上限非增。各素数切换点和 $W$ 保持 CENTER §3.1，记录 $x\bmod W$ 及 $(x,R/W)$，后者只保留 $d\le55$ 奇数能出现的值。删去的素数已小于所有后继乘子，故舍弃类别不可达。各阶段类别数为 15015、2310、315、60、21。其余同 (112) 取最大值和向上取整。0 号 $t<2^{61}$，下标方向非增，$g\le 2^{60}$，乘 4 与累加仍在无符号 64 位内，平方累加逐次核无符号 128 位未回绕。定点数转回时平方除以 $2^{104}$。

对 $q>Q$ 用 (110) 的 $G$ 行和其后求和式，$F$ 取最终 $t_0$ 在 $(x,W)=(d,W)$、$(x,R/W)=(d,R/W)$ 类别的最大值的平方。这里 $q$ 与新增低位素数均与 $R$ 互素。每列都乘 $\rho(d)$ 后加总得 $H_s$。这一尾估计沿用 CENTER §2.3 的无条件界。

### 2.2 全部剩余约数

当 $v\le1$，对 $d>55$ 可用 (108) 的 $G(\max(0,40-\lceil\lg d\rceil))$ 代 $G_{d,v}^*$。逐项取 $d<65536$，每个 $\rho(d)$ 先上整至 $2^{-90}$，这一段的价格不超过 $15184133345695\cdot10^{-18}$。更大的 $d$ 用
$$
 \sum_{d\ {\rm odd}}d\rho(d)
 \le\left(1-\frac{2}{37}\right)^{-1}
    \prod_{3\le\ell\le31,\ \ell\ {\rm prime}}
       \left(1+\ell\rho(\ell)+\frac{I(\ell)}{\ell(\ell+1)}\right).       \tag{3189}
$$
局部从二次幂开始是几何和，$\ell>31$ 时一次项为零，局部增量之和至多 $\sum_{n\ge37}2/(n(n+1))=2/37$。从右侧减去 $d<65536$ 的 $d\rho(d)$ 下整至 $2^{-90}$ 的和，剩余小于 $.106$。乘
$$
             \max_{17\le b\le41} 2^{1-b}G(\max(0,40-b))
$$
的上界，得到最多 $62640303759\cdot10^{-18}$。$b=41$ 一格包含所有 $d\ge 2^{40}$。以上也证明了对所有有限截断取同一界的合法性。

### 2.3 重放

先按 CENTER §2.4 核 (108)，再从本目录运行

~~~sh
for s in 1 2 3; do bash code/radialsieve.sh "$s"; done
python3 -I -B -S code/radial.py price | cmp - code/receipts/radial.txt
~~~

每张[大表](code/receipts/radialsieve_2.csv)有 1857858 个奇素数、1857834 个合格 top 和 39087128307 个递推位置，单张 CPU 不超过 66.2 秒。小表 $Q=137,\ u=3,\ J=9$，独立枚举 $n\le65535$ 中 1559 个满足 top 条件的数，依次筛 28 个奇数，合计 37776 次贡献，84 列的正项下界检验通过。[有理数收据](code/receipts/radial.txt) 两次同输出。

## 3. 同一份均值同时负担两种目标（P-GRH-116 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本节只用第一族 $(1,1,1)$ 的 $\zeta_{\mathbb Q}$ 零点假设，调用点是 [PAIREDSIFT §3.1](PAIREDSIFT.md) 和 [HALF §§1–3](HALF.md) 的 (370)、(176)，即 $2^{24}<q\le2^{64}$ 的素数和及更大 $q$ 的三行。沿用 §1 的历史、面板和固定 parity。取 (3185) 的有限候选表。置
$$
 \begin{gathered}
  L=M^2/(hg)=P,\quad K=97,\quad H(L)=\max\{h_0:h_0\mid L,\ h_0\le K\},\\
  w^{(0)}=1/C,\qquad w^{(1)}=\min\{1,\sqrt{K H(L)}/L\},\\
  b=.5002,\quad \epsilon=.000131,\quad
  v_s(M)=\sigma_s(M)+(1-\sigma_s(M))b .                             \tag{3190}
 \end{gathered}
$$
$H(L)$ 与长轴无关。每颗若实际取零型则付 $w^{(0)}$ 份，非零型付 $w^{(1)}$ 份。两者都可单独降低。在零型中活跃者按 §1 取 $x=r$、$w=1/C$、真方向。记由这张**全部活跃候选表**算出的 (3180) 的偏差为 $\mathcal D_s$，不要求这些候选的实际目标为零。用 (3187) 的 $v_s$ 代替 $\sigma_s$，对应的平均上界记为 $\mathcal A_s^+$。对每颗真实目标按上述份额乘原 $\tau_p$ 后，和的轮间正交范数满足
$$
 \boxed{\quad
     \mathcal N_{\rm paid}^2\le
        \mathcal D_s^2+\mathcal A_s^++V+
                   \mathbf1_{s\ne00}\,\epsilon\, U/2 .
          \quad}                                                     \tag{3191}
$$
$U,V$ 的数值取 (3195)、(3198) 的上界。$L\le97$ 的非零目标在这里全部支付，且不需要 (811) 的第二个条件。这里只对桥段候选表用 (3191) 时，$p>2^{256}$ 的同类项一律不在该表。

### 3.1 最大均值与一个非负核

始终先展开实际非负乘积，按 (113) 转到 Haar。零型支出经 $M$ 归一化后均值为 1 或 0。对非零型写 $w=w^{(1)}$，$\mu=M\mathbf E_\mu\tau_p$（右下标表示 Haar）。由 HALF §2 的陪集上界和 [SELECTOR (313)](SELECTOR.md)，
$$
  \mu\le\tfrac12+L\sqrt p/M,\qquad
  w\mu\le\tfrac12+K\sqrt p/M\le b,\qquad
  w L\sqrt p/M\le\epsilon .                                         \tag{3192}
$$
最后两式用 $wL\le K$、$p/M\le2.001$ 及 $M\ge2^{40}$。

现在对活跃候选一律使用真方向点质量，包括实际选非零的候选。对不活跃候选用每个素数上都均匀的方向分布，取 $x=r$ 和 $a_p=I(r)v_s(M)/M$。对活跃候选也是这个 $a_p$。将这些列代入 (3180)，一切 $f>1$ 的项中不活跃列都被 (3179) 消掉。于是总价至多 $\mathcal A_s^++\mathcal D_s^2$。其逐对展开包含以下两种费用。

* 实际零零对的整项由 (3182)–(3183) 支配。
* 其余对的 Haar 均值乘积由 (3192) 支配。确实 $m=(r,r')$，任意两个方向的 (3183) 乘积至少是 $1/I(m)$。乘以 $a_pa_t$ 足够支付 $I([r,r'])v_s(M)v_s(M')/(MM')$。即使实际目标非零，采用活跃零型的虚拟方向也成立。此处没有对中心化项取历史密度上界。

### 3.2 混合项不用第二笔方向偏差

零端归一化后在共同模 $m$ 上支撑一条直线，只有 $m$ 个 Fourier 系数，模均为 1。非零端每个非常系数乘份额后模至多 $w L\sqrt p/M$，见 [ORDERGRID (2648)](ORDERGRID.md)。故有序混合对除均值外只须支付
$$
 \epsilon(m-1)\,\frac{I([r,r'])}{MM'}\le \epsilon K_{pt}^*,\qquad
 K_{pt}^*=\frac{I([u,u'])(u,u')}{MM'}                               \tag{3193}
$$
（同轮，否则置零）。这里 $u=M/q^{v_q(M)}$，有 $r\mid u$。以 [RAYS §1](RAYS.md) 的 $j$ 展开，
$$
 K_{pt}^*=\frac{I(u)I(u')}{MM'}\sum_{d\mid (u,u')}j(d).
$$
这是非负的正半定核。设 $X,Y$ 是实际零型和非零型的 0–1 列，互不相交，则
$$
 2X^tK^*Y\le\tfrac12(X+Y)^tK^*(X+Y)
                 \le\tfrac12\boldsymbol1^tK^*\boldsymbol1 .           \tag{3194}
$$
第一步就是 $(X-Y)^t K^*(X-Y)\ge0$，两种顺序已包含。00 类不用此项，因为实际零型全空。

$\boldsymbol1^tK^*\boldsymbol1$ 使用 (365)–(369) 的 $D=M,\ J=40$，在 (365) 的 $\mathcal M_c$ 只保留与 15015 互素的条件。这样每个 $M$ 只有一行，整个推导只需 $P^+(M)=q$ 和素性，不要求真实 $D=M$。保留第 1 至 10 组，去掉第 0 组 $q\le97$。记 [无符号表](code/receipts/radialcross.csv) 第 40 行的组别整数为 $J_i$，则
$$
           U=2^{-150}\sum_{i=1}^{10}J_i+3610\cdot10^{-12}.             \tag{3195}
$$
末项来自 (176) 的最后三行，$60^2+3^2+1^2=3610$。它也是 $q>2^{64}$ 时 (3193) 未乘 $\epsilon$ 的原始核全表价。

### 3.3 在非零端扩充小指标表

取 $d\mid u$，置 $M=dq f,\ a=M/h,\ a'=M/g$。此处 $a'$ 指同一颗的第二个指标。记 $V_p^M(d)$ 为 (812) 的真方差除以 $d$，即把 $M\tau_p$ 先按模 $d$ 两坐标作 Haar 条件平均，再取方差并除以 $d$。置
$$
 m_0=(a,q f)(a',q f),\qquad
 m_K(f)=\max_{i\mid f,\,j\mid f,\,ij\le K}ij.
$$
仍有 $(d,h)(d,g)L=d^2m_0$。**这里不能从 $q f$ 中直接删 $q$。** 将 $H=H(L)$ 分解为 $ij$，其中 $i=(a,H),\ j=H/i\mid a'$。因为 $i,j\le K<q$，
$$
 m_0\le\frac LH (i,f)(j,f)\le\frac LH m_K(f),\qquad
 w^2Lm_0\le K m_K(f),\qquad w^2 m_0\le m_K(f).                      \tag{3196}
$$
当 $L\le K$ 时 $H=L$，其余用 $w^2\le KH/L^2$。并且 $w^2L\le K$。由 (3192) 和 (3196)，
$w^2\mu m_0\le(1/2+K\sqrt p/M)m_K(f)$。
沿 (812) 计同格异点和非常频率，得到
$$
 \begin{split}
 w^2 V_p^M(d)
 &\le w^2\min\left(\frac{2.001 L m_0}{q f},
                         \frac{\mu m_0}{q f}+\frac L{2d}\right)\\
 &\le\min\left(\frac{2.001 K m_K(f)}{q f},
                         \frac{b m_K(f)}{q f}+\frac K{2d}\right).
 \end{split}                                                        \tag{3197}
$$
第一行第一支只用至多 $(d,h)(d,g)$ 个系数、每个模至多 $L\sqrt p/M$，第二支只用 [SIGNENERGY (792)](SIGNENERGY.md)。这些步骤对任意 $L$ 均成立。

在实际非零非零对从 $m=(r,r')$ 放到 $d=(u,u')$，有 $m\mid d$。Haar 下方差 $m V_p^M(m)\le d V_p^M(d)$，由条件平均是正交投影。乘非负的 $I([r,r'])\le I([u,u'])$ 后，中心化项可按两侧 (3197) 的平方根相乘再乘 $I([u,u'])d/(MM')$。这是 HALF §3.1 的同一张表，只把 $b_0=.5001$ 换成了 $b=.5002$。用 (3197) 第二行不超过旧包络乘 $b/b_0$，故所有两侧乘积只付一次比率。对 $q>2^{64}$ 也可以直接用 $w^2 V_p^M(d)\le1$，因
$$
 bK/q+\sqrt{2.001 K^3/(2M)}<1 .
$$
这里先从 (3197) 的两支中取 $K/(2d)$ 与 $2.001 K^2d/M$ 的几何平均上界。因此末三行完整价仍够。由 [方差收据](code/receipts/widevar_report.txt) 的倒数第二行，含这三行有
$$
                  V=\frac{5002}{5001}\cdot
                         .000025133298033554<.00002514 .              \tag{3198}
$$
这就证明了 (3191)。

### 3.4 不再付同一目标两次

若只按真假类型分摊，不能把有符号的方向偏差逐颗相减。(3191) 中不活跃方向列的用途只是支付均值。这里还有一个完全可计算的全表公式。在任一有限活跃候选表上，取 $x=r,\ w_p=1/C$，给同轮两端置
$$
   z=(r,r'),\quad c=u_{pt}\text{ 如 (L2)},\quad
   g(z)=\sum_{d\mid z}\beta(d).
$$
由 (3180)、(3183) 可用
$$
 \mathcal D_s^2=
 \sum_{\substack{p,t\ {\rm active}\\q_p=q_t}}
 \frac{I(r)I(r')}{MM'}
 \left[\frac{c}{I(z)}
       \prod_{\ell\mid z,\ \ell>31,\ \ell\nmid c}(1+2/\ell)
                    -g(z)\right].                                    \tag{3199}
$$
和中有对角，单项可以为负。若只能确定部分层不相合，则按 $c$ 的任意**整除上界**替换第一项里的 $c$（包括相应的积），这是因为 (3183) 对 $c$ 的各素指数非降。可用 [ORDERGRID (2641)–(2642)](ORDERGRID.md) 的 $d_+$，也可以用小模数上的直接幂剩余。**有负号的 $g(z)$ 必须对同一张候选表计算。** 若上界 $c=z$，第一项就是 (3193) 在 $r,r'$ 的核，仍不够小。

对 $f>1$ 也能在 (3180) 内改用 [PRIMITIVE (332)](PRIMITIVE.md) 的本原投影。精确式为
$$
       \|T_f z\|^2=
       \sum_{\substack{v\mid f\\{\rm rad}(v)={\rm rad}(f)}}
               \frac{\psi(v)}{\psi(f)}\|P_v S_{fv}z\|^2.              \tag{3200}
$$
此处 $z$ 为列向量，$S$ 为沿方向纤维求和。每个素数的正交分解去掉第 0 层后相乘即得。由于模 $v$ 的每方向有 $\psi(f)/\psi(v)$ 个提升，从求和改成拉回的平均并计算平方范数就给出上述比。这样只需作各个素数处都真正有变化的投影。

### 3.5 合计与重放

以下 $R_s$ 是 (3191) 中除 $\mathcal D_s^2$ 之外的上界。所有字段均向上取整。
$$
\begin{array}{c|r|r|r|r}
 s&10^{18}\mathcal A_s^+&10^{18}R_s&\sqrt{R_s}&\sqrt{R_s+.02^2}\\\hline
 00&228518373685460&253656697373490&.015926603448&.025566710727\\
 01&444798978730969&483639456032706&.021991804293&.029726073674\\
 10&591573522679167&630413999980905&.025108046519&.032100062305\\
 11&510442831968762&549283309270499&.023436793921&.030810441563
\end{array}                                                         \tag{3201}
$$
这里用同一份未上整的 $\mathcal A_s^+,U,V$ 合计，$\mathcal A_s^+$ 使用 (3187)–(3189)，在 $d>55$ 仍用 $v_s\le1$。$U\le.209193184942107109,\ \epsilon U/2\le.000013702153613709,\ V\le.000025138323688030$。00 行的 $\mathcal D_s=0$。其余三行最后一列需另证 $\mathcal D_s\le.02$ 或在满足此条件的子表上用。

先按 HALF §§2–3、PAIREDSIFT §§1–3 核旧表。从本目录执行

~~~sh
for s in 4 5 6 7; do bash code/radialsieve.sh "$s"; done
bash code/pairedsift.sh 15015 251 8 4
cmp .work/pairedsift_15015_251_8_4.csv code/receipts/radialcross.csv
python3 -I -B -S -c "import sys;sys.path.insert(0,'code');from pairedsift import direct,ranges;t='.work/pairedsift_15015_251_8_4';direct(t,105,2,4);ranges(t+'.txt')"
python3 -I -B -S code/radialmix.py check | cmp - code/receipts/radialmix_check.txt
python3 -I -B -S code/radialmix.py price | cmp - code/receipts/radialmix.txt
~~~

四表各用 CPU 71.2 秒以内，$s=4,5,6,7$ 表示 00、01、10、11 的合并列。无符号双端筛的 C++ 主计算 CPU 99.65 秒以内，独立核小表 26250 对与 290 行范围。[投影核对](code/receipts/radialmix_check.txt) 另有 113400 个人造输入、37353 颗惰性素数（630 颗 $L>97$）、144907 个约数、460 个条件矩与一个 10 行样表的全部 1024 种切分。[总价](code/receipts/radialmix.txt) 小表 112 列共 91344 次贡献。两份 Python 收据都重算过两次。

## 4. 代回有限桥段（P-GRH-126 续，CONDITIONAL）

仍在 §3 逐字 GRH 下。按 [REPORT §3.1.2 (2998)](REPORT.md) 的原条件和定义，所有调用保持该处的 [USEFIELDS](USEFIELDS.md)、[MIXPLAN §1](MIXPLAN.md)、[TOPCUT §1](TOPCUT.md) 清单，本节只增用 §3 指定的第一族 $(1,1,1)$。令 $\mathfrak G(\mathcal I;\alpha)$ 表示把 $\mathfrak G_{\rm ax}$ 的桥段有序对限于 $q=q'\in\mathcal I$，每项乘以非负的 $\alpha_p\alpha_{p'}$。对每个固定 $s$ 任选一组 $q>97$ 的轮 $\mathcal I$，再选其中满足 (3185) 的任意候选子表 $B$，全限于 $p\le2^{256}$。置
$$
 \alpha_p=\begin{cases}
 \max\big\{\sigma_s(M)(1-1/C),\,1-w^{(1)}\big\},&p\in B,\\
 1,&p\notin B.
 \end{cases}
$$
$\mathcal D_s(B)$ 取 $B$ 上的 (3199)，也可换成其合法上界。桥段平方范数可用
$$
 G_s^*=\min\left\{\mathfrak G_{\rm ax},\
  \mathfrak G(\mathcal I^c;1)+
       \left(\sqrt{R_s+\mathcal D_s(B)^2}
                   +\sqrt{\mathfrak G(\mathcal I;\alpha)}\right)^2\right\}.   \tag{3202}
$$
特别对 $B$ 内 $C=1,\ P\le97$ 的标签，$\alpha_p=0$。这里上式内的 $R_s$ 取 (3201) 的第二个整数列乘 $10^{-18}$，不需要实际面板的历史或目标。

**另一条充分条件**是对每个 $s$ 存在上述选择使
$$
 \boxed{\quad
 \sqrt{G_s^*}+\left(\mathfrak R_{\rm cut}
     -5\sum_{p>2^{256}}\frac{\kappa_q I(r)L_j(C)}M\right)
                          \le .101430127144 .\quad}                   \tag{3203}
$$
**未证。** (2998) 蕴涵 (3203)。在列出的 GRH 与 (3203) 下得到原 (12)、(N)、LP，另加 A2、V 得 REPORT §3.1 的密度结论。

**证明。** 固定任一真实面板和首次达到阈值的整轮。对桥段中实际采用的同一个逐点见证，若见证来自 $B$，按该颗类型拆成两份。第一份不超过 (3191) 的实际非负和，第二份至多是 $\alpha_p$ 乘原见证。故在所选轮中第一份用 (3191)，其余（含不在 $B$ 的桥段素数）按 [AXISCOUPON §2](AXISCOUPON.md) 的每对估计乘 $\alpha_p\alpha_{p'}$。不活跃的零目标不可能提供见证。在同组用三角不等式，组外正交，再与原来整个桥段的界取小。固定 $B$ 时使用的是含所有候选的 (3181)，没有针对真实子表删去 (3199) 的负项。沿用 REPORT §4.1 的前缀和远端估计即得结论。
