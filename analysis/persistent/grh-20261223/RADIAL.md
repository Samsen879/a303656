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
