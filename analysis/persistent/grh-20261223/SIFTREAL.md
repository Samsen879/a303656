# 在同一共同约数下按素性必要条件重算端点

## 1. 原表与重计费（P-GRH-98 续，PROVED）

沿用 [BRIDGESIFT (3970)–(3974)](BRIDGESIFT.md)。本篇的筛、整数枚举和上界均不用 GRH。目标是直接上界真素数表中的 $\mathcal A$，特别是活跃零型 $s=10$ 的 $1/C$ 份。[SIFTEXT (4235)](SIFTEXT.md) 表明，若仅在固定小素数筛中做更精的估价，仍会留下太多带权候选者。这里从有序对总价中提出一个**单端真素数和**，直接检掉其中能证明为合数的标签，跨区间的搭档保留共同约数。

$p>2^{41}$ 是惰性素数，$M=(p-1)/2$，$3\mid M$，$q=P^+(M)=P^+(D)$。写
$$
       v=M/q^{v_q(M)},\qquad m=M/q,\qquad
       y_p=I(v)/M,\qquad J(x)=x/I(x)=\sum_{e\mid x}j(e).
                                                                      \tag{4600}
$$
这里 $I(\ell)=4/3$（奇素数 $\ell\le31$）或 2（$\ell>31$），按不同素因子乘，$j(e)\ge0$。$m$ 可被 $q$ 整除。每个 $q$ 以下使用的标签集合 $\mathcal P_q$ 如 (3970)，包括全部 $p>2^{41}$，不设上门槛。对任一本文所算 top 段 $B$，
$$
 \mathcal A(B)=\sum_{q\in B}\sum_{e\ge1}j(e)S_{q,e}^2,\qquad
 S_{q,e}=\sum_{p\in\mathcal P_q,\ e\mid v} y_p .                      \tag{4601}
$$

取与 (3975) 相同的步长
$$
   b_\ell=\lceil427\lg(\ell)/40\rceil,\qquad
   L(x)=\sum_{\ell^a\Vert x}a b_\ell,\qquad N=427 .                    \tag{4602}
$$
每个实际标签满足 $L(M)\ge N$。给每段另选一个整数 $N_q>N$。令 $\mathcal L_q$ 为 $L(M)<N_q$ 的标签，$\mathcal H_q$ 为其余标签。分别记 $S_{q,e}$ 在它们上的和为 $S^L_{q,e},S^H_{q,e}$。先在任一有限子表上计算，再取正项极限。由
$S^2=(S^H)^2+S^L(S+S^H)$ 得精确恒等式
$$
 \begin{split}
 \mathcal A(B)&=\mathcal A_H(B)+\mathcal R_L(B),\\
 \mathcal A_H(B)&=\sum_{q\in B}\sum_e j(e)(S^H_{q,e})^2,\\
 \mathcal R_L(B)&=\sum_{q\in B}\sum_{p\in\mathcal L_q}
      y_p\sum_{e\mid v}j(e)(S_{q,e}+S^H_{q,e}).
 \end{split}                                                         \tag{4603}
$$
两端都短、仅一端短时各自的重数由恒等式给定。没有用两个范数的乘积替代短长交叉项。$N_q$ 只是本文计算的分界，(4100) 的起点和原 schedule C 均不变。

## 2. 搭档的一列通用上界

### 2.1 一段共用的轮廓

取 $G\subseteq B$ 由一段连续素数构成，$q_+=\max G$，$N_q=N_G$ 在 $G$ 上相同。令 $R=1155=3\cdot5\cdot7\cdot11$，对 $a\bmod R$ 和 $i\ge0$ 定义
$$
 \begin{split}
 I_{a,R}(f)&=\prod_{\ell\mid f,\ \ell\nmid(a,R)} I(\ell),\\
 F_i(a)&=\sum_{\substack{f\text{ 正奇},\ P^+(f)\le q_+,\ L(f)\ge i\\
                     3\mid af,\ (2af+1,R)=1}} I_{a,R}(f)/f,\\
 T_g(s)&=\max_{\substack{a\bmod R\\(a,R)=g}}
       \big(F_{[N-b_{q_+}-s]_+}(a)+F_{[N_G-b_{q_+}-s]_+}(a)\big),
          \qquad g\mid R.
 \end{split}                                                        \tag{4604}
$$
$P^+(1)$ 视为 1。因可用的素数只有有限个，正幂用几何级数即可。对任意 $q\in G$、$P^+(e)<q$ 的正奇数 $e$，
$$
            S_{q,e}+S^H_{q,e}
         \le\frac{I(e)}{q e}\, T_{(e,R)}(L(e)).                        \tag{4605}
$$
对于搭档 $p'$，$e\mid v'$ 时写 $M'=qef$，则 $f=q^{v_q(M')-1}v'/e$ 满足 (4604) 的支撑限制。$a=qe\bmod R$，其 gcd 为 $(e,R)$。因 $q\le q_+$，第一列步长门槛可取 $N-b_{q_+}-L(e)$，第二列可取 $N_G-b_{q_+}-L(e)$，分别截至非负。$I(v')\le I(e)I_{a,R}(f)$。给定 $q,e,f$ 只能有一个 $p'$。这也覆盖 $p'=p$。

### 2.2 单端计算

用下列正奇数 $m$ 的表 $\mathcal X_q$ 覆盖 $\mathcal L_q$ 的短端。表中可能有合数标签。
$$
 \begin{gathered}
  3\mid m,\quad P^+(m)\le q,\quad qm\ge 2^{40},\quad b_q+L(m)<N_q,\\
  n=2qm+1,\qquad
  (n,\prod_{5\le\ell\le z_G}\ell)=1,\qquad
  2^{qm}\equiv1\ \text{或 }-1\bmod n ,
                                                                     \tag{4606}\\
              z_G=\min(503,\max(43,6|G|+11)).
 \end{gathered}
$$
乘积只取素数。真素数 $n>2^{41}$ 不会被误删。确实乘 2 置换模 $n$ 的非零类，将全体相乘并约掉其积可得 $2^{2qm}=1\bmod n$，素域中平方根只有两种。此处不需要伪素数计数估计。

对每个 $m$ 定义
$$
 A_G(m)= I(m)\sum_{e\mid m} a(e)\,T_{(e,R)}(L(e)),
 \qquad a(e)=j(e)I(e)/e .                                            \tag{4607}
$$
则
$$
       \boxed{\quad
       \mathcal R_L(B)\le
           \sum_{G\subset B}\ \sum_{q\in G}\ \sum_{m\in\mathcal X_q}
                      \frac{A_G(m)}{m q^2} .
       \quad}                                                        \tag{4608}
$$
这里 $G$ 取 $B$ 的固定分组。对短端在 (4603) 用 (4605)，再用 $v\mid m$ 在 $I(v)$ 和约数表两处作正项放宽。即使 $q\mid m$，(4605) 也只对 $e\mid v$ 使用。含 $q$ 的约数仅在放宽之后通过 (4607) 的非负项加入。(4606) 中 $q$ **允许等于** $P^+(m)$，这是计入重复顶幂所必需的。

## 3. 短端的整数程序（P-GRH-84 续，FINITE COMPUTATION）

### 3.1 保留全部共同约数

[程序](code/siftreal.cpp) 以 [bridgesift.cpp](code/bridgesift.cpp) 的单调上表计算 (4604)。取 $R_0=R,\ h=1$，在 $i=0$ 用 $\mathbf1_{3\mid a}\mathbf1_{(2a+1,R)=1}$ 起步，其余格为零。依 (3981)–(3983) 加入各素数。即使 $11\mid a$，$I_{a,R}$ 也已按此处理。大于 241 后各素数都与本模数互素。按 $2^{-50}$ 格上整，先将两列相加再按 16 个 gcd 类取最大，向上换到 $2^{-30}$ 格。$q_+$ 只增，$N_G$ 不增，因而长度表只需保留到 $N_G-b_{q_+}$。单个大段分开重放时从 3 起逐颗加入，仍能计算它的全体所需列。门槛 0 的几何迭代不依赖任何被截掉的格。

对尚未加入的素数集合中属于 $R$ 的一部分取其积 $d$。当前数 $m$ 的转移列为
$$
 C_{m,d}(s)=I(m)\sum_{e\mid m} a(e)T_{d(e,R)}(s+L(e)).
                                                                    \tag{4609}
$$
$d$ 与 $m$ 互素，$d(e,R)$ 表示 $d$ 乘以 $(e,R)$。目标为 $C_{m,1}(0)$。从 $m=1$ 的各列 $T_d$ 出发。加入 $\ell^k\Vert m_{\rm new}$，$k\ge1$，$\ell\nmid m$，令 $d'=d\ell$ 若 $\ell\mid R$，否则 $d'=d$。对 $i=I(\ell),\ b=b_\ell$ 有
$$
 \begin{split}
 C_{m\ell^k,d}(s)=i\bigg(
   C_{m,d}(s)
   &+(1-i/\ell) C_{m,d'}(s+b)\\
   &+(1-1/\ell)\sum_{t=2}^k C_{m,d'}(s+tb)\bigg).
 \end{split}                                                        \tag{4610}
$$
这是将 $e$ 的 $\ell$ 指数在 (4609) 内逐项分开。正幂各级 $a(\ell^t)$ 正是两种显示的系数。第 0 次幂直接复制。每步用整数清分母，只在最外层上整到 $2^{-30}$ 格。

程序依次处理 $3,5,7,11$ 的所有可行幂，3 的零次跳过。随后按素数递增递归枚举 $m$ 的其余素因子及其正幂，最大不超过 $q_+$。若当前指数和为 $h=L(m)$，只保留列至
$N_G-1-b_{\min G}-h$，每次 (4610) 的源索引都在旧列范围内。不再扩展的叶子只需 $s=0$。因此一批 $q$ 和大量有共同前缀的 $m$ 可以复用完整约数列。

### 3.2 同时检验一段 $q$

每个 $G$ 至多 64 颗素数。每个 $m$ 只在
$$
       q\ge\max(P^+(m),\lceil2^{40}/m\rceil),\qquad
       b_q\le N_G-1-L(m)                                             \tag{4611}
$$
的连续区间运行 (4606)。前四个小素数均已处理且都小于 $\min G$。其余情况下由当前最大素因子决定 (4611) 的第一个限制。对 $5\le\ell\le z_G$ 预存每个 $a\bmod\ell$ 下 $2qa+1\not\equiv0\bmod\ell$ 的素数位集。以 $a=m\bmod\ell$ 查表，按位求交。计算余数时先以 $\lfloor2^{64}/\ell\rfloor$ 作倒数，初余数 $r$ 在 $[0,2\ell)$，且 $r\ge\ell$ 时只能有 $r=\ell$。后一点由
$m<2^{36}$ 及 $\ell\le503$ 可知，倒数的商误差小于 $2^{-28}<1/\ell$。

置 $M=qm$，$n=2M+1$，取 $P=2^{64}$（标量）或 $P=2^{52}$（支持 AVX-512 IFMA 的分组计算）。按每 24 个标签一批，以 Montgomery 表示检验 $2^M$。程序核对 $M<2^{44}$ 和 $u=-n^{-1}\bmod 2^{64}$。初始 $x=P\bmod n$，从高到低读 $M$ 的 44 个二进位 $\epsilon$。置
$$
             H(y)=\frac{y+(yu\bmod P)n}{P},
         \qquad
       x\gets\begin{cases}
         H(2^\epsilon x^2)& P=2^{64},\\
         2^\epsilon H(x^2)& P=2^{52}.
       \end{cases}                                                  \tag{4612}
$$
分子能整除 $P$，两种新值模 $n$ 都为 $2^\epsilon x^2/P$。标量版保持 $x<2n$，因 $n<2^{45}$，故 $2^\epsilon x^2<8n^2<Pn$，分子用 128 位足够。分组版保持 $x<3n$，因 $2(1+9/128)<3$，每个乘法的因数只读低 52 位即可。IFMA 先取 $x^2$ 的高低两段 $h,l$，再取 $v=lu\bmod P$。两个低段的和是 $P$ 的倍数，只有 $l=0$ 时为 0，所以 $H(x^2)=h+\lfloor vn/P\rfloor+\mathbf1_{l\ne0}$。将 $M$ 左移 20 位后，可以从各次倍增前的第 63 位依次读取 $\epsilon$。末尾至多减两次 $n$ 后与 $\pm P\bmod n$ 比较。这个检验没有把通过者判为真素数。$M<2^{44}$ 也直接来自 (4602)、$L(M)\le467$。未处理完一批时补无价副本，不把补位计入次数或价格。

对每个通过者，令 $c$ 为 (4610) 得到的 $A_G(m)$ 的 $2^{30}$ 倍整数上界，按 $2^{-90}$ 格支付
$$
                   \left\lceil 2^{60}c/(qM)\right\rceil
                     \quad\text{个单位}.                            \tag{4613}
$$
$m$ 的上界由 $q\ge251,\ L(M)\le467$ 给出 $m<2^{36}$，因为 $2^{(40\cdot467)/427}/251<2^{36}$。$qM<2^{58}$，(4610) 的中间量以 128 位计算，除法缩到 64 位时检查范围，(4613) 的 128 位合计也检查溢出。标签数按每个 $q$ 不超过 $2^{36}$ 估计也在 64 位内。

## 4. 只有两端都长的部分还用原有包络

### 4.1 按本轮门槛计算

在 [BRIDGESIFT (3975)–(3979)](BRIDGESIFT.md) 将长度门槛 427 换成 $N_q$，其它量保持该文直接低段的定义，包括这一节的 $R_0=105$，不使用 (4604) 的 $R=1155$。共同约数 $e$、端点乘子 $f$、$M=qef$ 在这里都可按原文放宽。$p\in\mathcal H_q$ 保证
$$
                  L(f)\ge [N_q-b_q-L(e)]_+ .                         \tag{4614}
$$
把本段的基列记为 $T$，拒绝列为 $D_\ell$，同端双拒绝为 $C_{\ell t}$，$\ell,t\in\{11,13,17,19,23\}$。本节 $T$ 的下标不再用 (4604) 的 gcd 类。取原共同约数正权及 $q^{-2}$ 的积分号 $\langle\ \rangle_B$。逐个 $q$ 先固定所放宽的两个端点表，实际标签在满足 (4614) 的部分内。两端拒绝总次数为 $r$ 时用 $\mathbf1_{r=0}\le 1-r+\binom r2$，再对异端拒绝的交叉项用三角不等式，即得
$$
 \mathcal A_H(B)\le
   \langle T^2\rangle_B-2\sum_\ell\langle TD_\ell\rangle_B
   +\left(\sum_\ell\sqrt{\langle D_\ell^2\rangle_B}\right)^2
   +2\sum_{\ell<t}\langle TC_{\ell t}\rangle_B .                     \tag{4615}
$$
这里的三角不等式仅在每个子段内部使用。在最后一项按 (3979) 下的说明放宽，$T$ 取同一模 3 输入的最大值，双拒绝列只要求模 $3\ell t$ 的限制。正、负、同端双拒绝三类表依次用模数 $105,105\ell,3\ell t$。$D_\ell^2$ 也用 $105\ell$。

[长端程序](code/siftreal_tail.cpp) 使用 (3981)–(3985) 的相同整数计算，取 $2^{50}$ 为存储单位的分母。单颗 $q$ 从 $n=N_q-b_q$ 开始查表，$n$ 按 $q$ 非增，故可以逐次截短。对共同约数的质量表先算至 241 并取尾和 $V_i$，$i$ 是 $L(e)$ 的下限。不能把有向的两个尾和之差直接当作逐格的有向界。按 (3984)，对固定余类及非负非降搭档价 $G_j$，总价为
$$
             V_0G_0+\sum_{j=1}^n V_j(G_j-G_{j-1}).                   \tag{4616}
$$
此处 $G_j$ 是**真**端点表中以 $n-j$ 为下门槛的相应乘积。先在 (4616) 代入单侧 $V$，再对代入后的非负尾和差乘以同向的端点列。每单颗的积分先以 $2^{-132}$ 格向所需方向取整，最后各子段的 $D_\ell^2$ 集合在共同整数分子上开根上整。

### 4.2 同一张下表给出两种方向的价格

加参数 `separate` 时对 (4615) 的 $D_\ell^2$ 重新算上表。默认在 $\langle TD_\ell\rangle_B$ 的下表上同时计入下列误差，给出 $D_\ell^2$ 的上界，减少重复计算。本段都以 $S=2^{50}$ 格的**整数**为单位，精确表也先乘 $S$ 比较。记模数 $H=105\ell$。

端点表 $F$ 取 $D_\ell$。在任一步，存储下表 $f$ 与真表之差至多
$$
                         0\le F_i(a)-f_i(a)\le 2^{24}.                \tag{4617}
$$
证明如下。假设原来最大误差为 $w$。加入奇素数 $p$ 的几何和列 $Y$ 按 (3981)、(3983) 计算，误差不超过 $w/(p-1)+p/(p-1)+1$。门槛 0 处，输入误差的几何和给第一项，每次下整损失的几何和给第二项。还未达到固定点而只做 56 轮时余量至多
$1229 S p^{-56}/(p-1)<1$。确实若已加入 $a$ 个奇素数，无筛总权不超过
$\prod_{i=1}^a(1+1/i)=a+1$，而程序检查奇素数不超过 1228 个。正门槛的误差界由从小到大递推保持。因乘子至多 2，更新后 $w$ 可取 $(1+2/(p-1))w+7$。从零出发，最终小于 $7\cdot1229^2<2^{24}$。

对共同约数尾和记下表为 $v_i(a)$，取
$$
          R_V\ \ge\sum_{a\bmod H}\max_{0\le i\le n}
                                    (V_i(a)-v_i(a)).                 \tag{4618}
$$
刚加入 241 时的下表是从逐格质量下表累加得到，故可以用
$$
 S\prod_{3\le p\le241}
    \left(1+\frac{I(p)(p+1-I(p))}{p^2}\right)
       -\sum_{a\bmod H}v_0(a)                                       \tag{4619}
$$
作 $R_V$，首项每次相乘向上取整。这里 $p$ 只取素数，乘积是 (3976) 的总质量，各余类在下限 0 处的差已支配本类的一切尾和差。此后每次加入 $p>241$，取
$$
              R_V\gets R_V+\left\lceil\frac{2R_V}{p-1}\right\rceil+3H .
                                                                      \tag{4620}
$$
事实上 (3983) 对 $V$ 使用一个置换，若令 $Y$ 的各类最大误差之和为 $A$，则 $A\le (R_V+A)/p+H$。门槛 0 处已求到有向取整的固定点。故 $A\le(R_V+pH)/(p-1)$，更新 $V$ 时 $V+2Y$ 不需要再次下整。缩短长度表不增加误差。

在 (4616) 取 $G_j=F_{n-j}(qa)^2/S$，则换成 $v$ 所少的价，合计各类后至多
$$
        R_V\left\lceil\frac{(\max_a f_0(a)+2^{24})^2}{S}\right\rceil .
                                                                      \tag{4621}
$$
因为每一类中 $G_j-G_{j-1}$ 非负，望远镜求和后只需 $G_n$。在 $v$ 的非负差上则直接乘
$\lceil(f_{n-j}(qa)+2^{24})^2/S\rceil$。两个整数同用分母 $S^2$。这只需 (4617)、(4618)，没有要求 $f$ 的相邻差具有单侧性。在 (4621) 中的乘法使用两个 64 位因子和 128 位积，缩位和上整累计均检验溢出。

## 5. 两种独立复核（P-GRH-84 续，FINITE COMPUTATION）

### 5.1 全范围筛前数

固定
$$
 N_q=\begin{cases}
 468&241<q\le503,\\
 460&503<q\le4001,\\
 452&4001<q\le9973 .
 \end{cases}                                                        \tag{4622}
$$
按 (3972) 的 17 个旧子段逐段分组。每段按素数升序，每 64 颗为一个 $G$，末组取余下各颗。

[计数程序](code/siftreal_count.cpp) 不枚举 $m$。令 $M=3qu$，$X=\lfloor(2^{40}-1)/3\rfloor$。无论顶幂是否重复，(4606) 首行在固定 $q$ 下的标签数恰为
$$
 \sum_{0\le h<N_q-b_q-b_3}[t^h]\prod_{3\le p\le q}(1-t^{b_p})^{-1}
                  -\Psi_o(\lfloor X/q\rfloor,q).                     \tag{4623}
$$
$p$ 遍历素数。$\Psi_o(x,q)$ 是不超过 $x$、素因子都不超过 $q$ 的正奇数个数，含 1（$x\ge1$）。第一项计所有长度合格的 $u$，第二项扣 $3qu<2^{40}$。后者必在第一项中，因为 $251\cdot3^{21}>2^{40}$，故 $\Omega(3qu)\le21$，重数计入，$L(3qu)<427+21<N_q$。

第一项对每颗 $p$ 将次数从小到大更新，$h\ge b_p$ 时加上更新后的 $h-b_p$ 项。第二项从 1 的指示开始，按
$$
 \Psi_o(x,p)=\Psi_o(x,p-1)+\Psi_o(\lfloor x/p\rfloor,p)                \tag{4624}
$$
加入各奇素数。令 $U=\lfloor\sqrt X\rfloor$，只需 $0\le x\le U$ 和 $x=\lfloor X/k\rfloor,\ 251\le k\le U$。先按 $x$ 递增更新前表，再按 $k$ 递减更新后表。后表的第二项在 $kp\le U$ 时读后表第 $kp$ 项，在 $kp>U$ 时读前表第 $\lfloor\lfloor X/p\rfloor/k\rfloor$ 项。表值始终不超过 $X/251<2^{31}$。第一项所计的 $u$ 不超过 $2^{44}$，用 64 位绰绰有余。

[合表程序](code/siftreal_prices.py) 用试除另列全部 $q$，用 $2^{40(b_q-1)}<q^{427}<2^{40b_q}$ 校验步长，将[独立数表](code/receipts/siftreal_count.csv)的每组 (4623) 之和与实际递归检验前的标签数比较。相同 $m$ 配不同 $q$ 分别计数。

### 5.2 缩尺真素数和大数模幂

[复核](code/siftreal_audit.py) 将 $2^{40}$ 缩为 $2^{17}$，$N$ 取 $\lceil17\cdot427/40\rceil$，$N_q=N+24$，在 $(241,251],(251,313],(1583,1999]$ 逐个 $m$ 试除分解，筛出 $M\le2^{21}$ 内的真素数。短端一定在此范围。用有理数遍历每个短端的全部约数，核对递归价格覆盖 (4607)，再按 $e\mid v$ 对真素数算到这个上限，核对每个非空短列的 $S+S^H$ 部分和及总价。三段筛前各 207、2195、2233 个标签，合计 12 个重复顶幂，核对 3654 个非空短列。另用 [GMP 模幂](code/siftreal_mul.cpp) 复核 $2^{40}<M<2^{44}$ 上 120000 个边界与固定序列值，标量和 IFMA 两路均过。[收据](code/receipts/siftreal_audit.txt) 末列按 $2^{-90}$ 作单位。以上核对均不以候选通过等价于素数为前提。

## 6. 主扣款与独立子段（P-GRH-84、98 续）

[合计收据](code/receipts/siftreal_prices.txt) 的原 17 个子段中共有 28,637,988,953 个筛前标签，9,121,098,922 个执行模幂判断，3,163,923,482 个保留。这些都是 $(q,m)$ 的次数。对前四段另算 (4615) 的上表和下表，除 $D_\ell^2$ 外所有整数逐项一致，每段 (4615) 的两种有向上界相差至多 $64444406\cdot10^{-18}$。

为给出独立可用的区间，另把 $(997,1259]$ 在 1129 处分开。短端两半各自重新用 (4604)–(4613) 计算，长端在 1129 另作一次列合计。对每个带号列，在使用 (4615) 的平方根前核对两半之和逐项等于原列。分开后以两半替换原行，**没有**把两次计数相加。以下以 $b_B$ 表示得到的 $\mathcal A(B)$ 上界。两表的金额列将上界放大 $10^{18}$ 倍并向上取整。原 (3972) 在 $9973$ 的两侧各自先相加再上整，比逐段上整后相加分别少 10 和 3 个单位。下面的总比较使用原 (3972) 数字。
$$
 \begin{array}{c|r|r}
    B&\text{本次上界}&\text{(3972) 原上界}\\\hline
    (241,9973] & 40742058618060256 &49190072955299131\\
    (9973,2^{24})&33673178319733561&33673178319733561\\
    (241,2^{24})&74415236937793817&82863251275032692
 \end{array}                                                        \tag{4625}
$$
与 (3972) 的总上界相比，节约 $8448014337238875\cdot10^{-18}$。依 [SIFTEXT (4200)](SIFTEXT.md) 取
$b=.101611277229,\ b^2=.010324851660108693918441$。以下每段末列把 $10^{18}b^2$ 减去本段上界再下整。
$$
 \begin{array}{c|r|r}
       B&10^{18}\mathcal A(B)\text{ 上界}&\text{余量下界}\\\hline
    (241,1129] & 10216383495731170 & 108468164377523\\
    (1129,2503] & 10288408074838769 & 36443585269924\\
    (2503,4999] & 10232551332283236 & 92300327825457\\
    (4999,9973] & 10004715715207081 & 320135944901612
 \end{array}                                                        \tag{4626}
$$
四个区间**单独**都小于整笔平方余量。总上界仍超过整笔平方余量，不能据此把四段都标为已付。§8 对更高的 $q$ 用不同的区间划分，也只作独立比较。

## 7. 在 (4100) 中可同时抵扣的有序对

上一节所给的每个 $b_B$ 其实也是以下更大表的上界。令 $Q_p=P^+(M_p)$，将 (4601) 的集合扩大为
$$
 \mathcal U_Q=\{p>2^{41}: p\equiv3\bmod4,\ p\text{ 素},\quad
              3\mid M_p,\ Q_p=Q\},\qquad
 \widehat v_p=M_p/Q_p^{v_{Q_p}(M_p)},\qquad
 \widehat y_p=I(\widehat v_p)/M_p .                                  \tag{4627}
$$
展开时仍在相同的 $Q$ 内配对。理由是 (4605)、(4606)、(4614) 从未使用真阶 top $q_p=P^+(D_p)$ 与 $Q_p$ 相等，对未重算的 (3972) 高段也可在 (3975) 前同样放宽。

用 [REPORT §3.1.3](REPORT.md) 的桥段余表和 $G_0$，令 $K_{pp'}$ 为其中同一 $q=q_p=q_{p'}$ 的有序对金额。对每个 $q$ 和正奇数 $e$，可选在 $Q,Q'\in B$ 上的任意非负矩阵 $W^{q,e}$，只要求对每个非负实向量 $x$ 有
$$
               \sum_{Q,Q'}W^{q,e}_{QQ'}x_Q x_{Q'}\le\sum_Q x_Q^2.     \tag{4628}
$$
两个端点若均在 $\bigcup_{Q\in B}\mathcal U_Q$，置
$$
 B_{pp'}=\widehat y_p\widehat y_{p'}\!
        \sum_{e\mid(\widehat v_p,\widehat v_{p'})}
             j(e)W^{q,e}_{Q_p Q_{p'}},\qquad
 \boxed{\quad G_0\le b_B+\sum_{p,p':\,q_p=q_{p'}}[K_{pp'}-B_{pp'}]_+ .\quad}        \tag{4629}
$$
其余有序对的 $B_{pp'}$ 取 0。和式遍历桥段余表内同一 $q$ 的全部有序对，含对角。确实，取
$x_Q=\sum_{p:\,q_p=q,\ p\in\mathcal U_Q,\ e\mid\widehat v_p}\widehat y_p$
（只用桥段余表）。逐 $q,e$ 用 (4628)，再按 $j(e)$ 求和，得
$$
 \sum_{p,p':\,q_p=q_{p'}} B_{pp'}
 \le\sum_e j(e)\sum_Q\sum_q x_Q(q,e)^2
 \le\sum_e j(e)\sum_Q\left(\sum_q x_Q(q,e)\right)^2
 \le b_B .                                                          \tag{4630}
$$
最后一步即 (4627) 的正项表。再逐对应用 $K\le B+[K-B]_+$。这给出 $G_0$ 的算术界，不需要把带 $Z$ 的核写成 Gram 矩阵。另一分支已付过的有序对金额，应先从 $K$ 中除去再用 (4629)。

取单位矩阵时，(4629) 包含 (3973) 的全部抵扣，同时允许 $q_p=q_{p'}<Q_p=Q_{p'}$。另一个选择为把 $Q=q$ 的对角位保留为 1（若有此位），其余 $Q>q$ 的子矩阵取 $w_Qw_{Q'}$，剩下位置全为 0，其中 $w_Q\ge0$ 且 $\sum_{Q>q}w_Q^2\le1$。由 Cauchy 满足 (4628)。这保留原来 $q=Q=Q'$ 的全部可用抵扣，可以同时从 $q<\min(Q,Q')$、$Q\ne Q'$ 的有序对中抵扣。逐对取两种矩阵的较大系数一般不满足 (4628)。不同的 $q,e$ 可各自选择，不同不交的 $B$ 可分别用一个矩阵族再相加。

对原历史还可使用一个与 $e$ 无关的权。若对每个 $q$ 取非负 $w_{q,Q}$ 满足 $\sum_Q w_{q,Q}^2\le1$，令 $W^{q,e}_{QQ'}=w_{q,Q}w_{q,Q'}$。在 (4627) 的支持上取
$$
 \theta_p=\frac{w_{q,Q_p}\,I(\widehat v_p)}
      {\sqrt{\kappa_q}\,C_p\Gamma_p I(r_p)},                          \tag{4630a}
$$
其余取 0。这里 $0\le\theta_p\le1$。若 $Q_p=q$ 则 $\widehat v_p/r_p\mid C_p$。若 $Q_p>q$，写 $Q_p^{\nu}\Vert M_p$，则
$\widehat v_p=(C_p/Q_p^{\nu})D_p$，所以
$I(\widehat v_p)/I(r_p)\le 2C_p/Q_p^{\nu}\le C_p$。两者都满足 $r_p\mid\widehat v_p$。用 $K$ 的乘积形式和 $J$ 的整除单调性得
$$
 \theta_p\theta_{p'}K_{pp'}
   \le w_{q,Q_p} w_{q,Q_{p'}} \widehat y_p\widehat y_{p'}
           J((r_p,r_{p'}))\le B_{pp'} .                              \tag{4630b}
$$
此处只写两端在支持上时的式子。由 (4630) 和 [BRIDGESIFT (3974)](BRIDGESIFT.md) 的同历史三角不等式，实际范数至多
$\sqrt{b_B}+\sqrt{\sum (1-\theta_p)(1-\theta_{p'})K_{pp'}}$。例如 $q\in B$ 时取 $w_{q,q}=1$，仍可在 $q\notin B$ 的各轮另取一行非零权。这不是对 $\sqrt{G_0}$ 直接应用三角不等式。

在 $s=10$ 的活跃零型上，仍可原样用 [FIRSTSIEVE (3484)](FIRSTSIEVE.md) 对每颗不超过 $1/C$ 的份额取平方价上界 $b_B$，或按 [BRIDGESIFT (3974)](BRIDGESIFT.md) 计同一历史下的余份。本文没有给出 (4629) 正部余项或 (4100) 远段和足够小的上界。

缩尺时另取真 $Q\le31$ 的 434 个标签，含 17 个 $q<Q$。对单位矩阵以及单留 $q$ 对角、其余 $Q>q$ 取 $w_Q=1/3$ 的矩阵，直接枚举全体同 $q$ 有序对的 (4629) 付款项，与 1735 行 $(q,e)$ 的 (4630) 逐种核对总数。第二种有 24 个 $q<\min(Q,Q')$、$Q\ne Q'$ 的有序对。样本含 17 个单列的顶下降标签，逐颗试除验素并计算两阶。这里只检验矩阵等式。

## 8. 让 $9973$ 以上也能独立分为四段

不加新的小素数筛。下面利用 (3972) 的整段上界辨认其中已经收费的一段，独立付款时把这段改派给右邻段。令
$$
 X=118000,\quad Y=2^{17},\quad E=(X,Y],\quad
 b_0=.006024695186178520+.004344900597116955
    =.010369595783295475.                                            \tag{4631}
$$
(3972) 在 $2^{15}<q\le Y$ 的两笔上界合计 $b_0$ 略超过 $b^2$。这里只使用 (4627) 的 $Q$，下记为 $q$。在 $q\in E$ 引入一张辅助表，收取所有正奇 $v$ 满足
$$
     3\mid v,\quad P^+(v)\le X,\quad qv\ge2^{40},\qquad
                 (2qv+1,5\cdot7\cdot11\cdot13\cdot17\cdot19\cdot23)=1 .
                                                                     \tag{4632}
$$
令 $M=qv$，不要求 $2qv+1$ 真为素数，也不设上限。按 (4601) 定义该表的价 $A_E^*$。用 $\widehat{\mathcal A}$ 表示扩大至 (4627) 的真素数价。则
$$
         \widehat{\mathcal A}((2^{15},X])+A_E^*\le b_0 .              \tag{4633}
$$
确实，左端两表的 top 互不相交。旧表 (3975)–(3979) 仅需每个 $M$ 至多一颗、$M$ 为奇数且 $3\mid M$、长度门槛和列出的筛位，故同样覆盖这两表的并。这是对整个原上界一次使用。不能从一个真价格的上界中随意扣去候选表的价格。

### 8.1 右端辅助表至少占用了多少

取 [SIFTEXT (4205)–(4208)](SIFTEXT.md) 的 $B_\ell,c(v)$。只用 $\ell\le X$ 的奇素数，记 $i=I(\ell)$，定义
$$
 \begin{split}
 H_\ell(z)&=\mathbf1_{\ell\ne3}
      +i t\left[1+B_\ell(1-i/\ell+(1-1/\ell)t)\right],
              \qquad t=\frac z{\ell-z},\\
 H(z)&=\prod_{\ell\le X}H_\ell(z_\ell),\qquad
 D=\prod_{\ell\le X}\left(1+B_\ell^2 i(\ell+1-i)/\ell^2\right).
 \end{split}                                                        \tag{4634}
$$
此处 $z$ 是逐素数的输入向量。局部正幂项为 $\sum_{a\ge1}c(\ell^a)z_\ell^a$，两项几何级数即得。令 $S=2^{64}$，$w_q=S^{-1}\lfloor S/q^2\rfloor$，$W=\sum_{q\in E}w_q$。对 (4632) 的七个筛位取
$$
 m_\ell=\max_{a\ne0\bmod\ell}
                  \sum_{\substack{q\in E\\q\equiv a\bmod\ell}}w_q .
$$
在 $H(\mathbf1)$ 中，$\ell\nmid v$ 的质量恰为 $H(\mathbf1)/H_\ell(1)$，给定这种 $v$ 只在一类 $q$ 上拒绝。$\ell\mid v$ 时没有拒绝。按 $q$ 加权平均，在每个筛位用这一个最大值。另将 $v<2^{40}/X$ 的总质量用 $v^{-1/8}$ 估计，得到
$$
 \begin{split}
 R&=H(\mathbf1)
        \left(1-\sum_\ell\frac{m_\ell}{WH_\ell(1)}\right)
     -(2^{40}/X)^{1/8}H((\ell^{-1/8})_\ell),\\
 \frac1W\sum_{q\in E} w_q \sum_{v\ {\rm 满足}\ (4632)}c(v)
          &\ge R,\qquad
 A_E^*\ge W[R]_+^2/D .                                               \tag{4635}
 \end{split}
$$
最后一步使用 (4209) 的两次 Cauchy。对固定 $q$，在 $P^+(e)\le X$ 上取向量
$\sqrt{j(e)}\sum_{e\mid v}I(v)/v$ 和 $\sqrt{j(e)}I(e)B(e)/e$，第一列的和只用 (4632) 的 $v$。内积为 $\sum_v c(v)$，第二列范数平方为 $D$。再用 $w_q\le q^{-2}$，按 $w_q$ 的质量取第二次 Cauchy。对无限表，先把 $v$ 有限截断，取极限后再用 (4635) 的均值下界。

### 8.2 单独付右端

舍去素性与长度门槛，允许 $v$ 含一切 $Y$ 以下奇素因子，保留 $3\mid v$。$q$ 的两端全部正幂给 $(q-1)^{-2}$。局部 $a,b$ 次幂配对时，权为 $i^{\mathbf1_{\max(a,b)>0}}\ell^{-\max(a,b)}$。在 $\ell=3$ 两个指数均须为正，其余素数允许 0。以最大指数分组得到
$$
 \widehat{\mathcal A}(E)\le
     \left(\sum_{q\in E}\frac1{(q-1)^2}\right)
        \frac43\prod_{5\le\ell\le Y}
               \left(1+\frac{I(\ell)(3\ell-1)}{(\ell-1)^2}\right).
                                                                     \tag{4636}
$$
乘积只过素数。在 3 处的局部和为 $(4/3)\sum_{a\ge1}(2a-1)3^{-a}=4/3$。

### 8.3 两侧价格的整数比较

[计算](code/siftreal_partition.py) 用 (4634) 的局部有理数，$H(\mathbf1)$ 依次下整到 $S^{-1}$ 格，$D$ 和 (4636) 的乘积上整。$W,m_\ell$ 均由精确整数类和取得。用于 (4635) 的两个八次根都用整数平方根迭代三次，给出 $(n/d)^{1/8}$ 上界 $a/S$ 时再验
$(a-1)^8d\le nS^8<a^8d$。$H$ 的正幂系数非负，故传入各自的根上界并在乘积中上整即可。另逐项检验 6 个素数在 (4636) 的局部和对两个指数取至 12 的直接求和误差都在 $(0,10^{-4})$。

[收据](code/receipts/siftreal_partition.txt) 给
$$
       10^{18}A_E^*\ge 72499406566019,\qquad
       10^{18}\widehat{\mathcal A}(E)\le 1714584818940040 .                    \tag{4637}
$$
在 (4633) 先扣前者，$Y$ 之后的旧上界加上后者，得到下列与 (4626) 同单位的独立区间。
$$
  \begin{array}{c|r|r}
    B&10^{18}\widehat{\mathcal A}(B)\text{ 上界}&\text{余量下界}\\\hline
    (9973,16384] & 6900878683241850 & 3423972976866843\\
    (16384,32768] & 7944664397089100 & 2380187263019593\\
    (32768,118000] & 10297096376729456 & 27755283379237\\
    (118000,2^{24}] & 10172624275047179 & 152227385061514
  \end{array}                                                       \tag{4638}
$$
前两行直接取 (3972) 子段的原上界。最后一行的 $2^{24}$ 不是素数，开闭均可。合并高段时仍用 (4625)，因为 (4637) 的两侧所用对象不同，移交区间后单独相加会多付。(4633) 中被扣去的金额只来自扩大后的辅助表。

## 9. 数值与重放

[短端代码](code/siftreal.cpp)、[长端代码](code/siftreal_tail.cpp) 共同使用 [bridgesift.cpp](code/bridgesift.cpp) 的整数列。短端每行在两个开闭端点和 $N_q$ 后是本组出现的不同 $m$ 数、筛前 $(q,m)$ 数、执行模幂检验数、通过者数、(4613) 的单位数。长端每行的第一个整数为列号，0、$-\ell$、$\ell$、$\ell t$ 分别是 $T^2,TD_\ell,D_\ell^2,T\widetilde C_{\ell t}$，金额用 $2^{-132}$ 格，尚未乘 (4615) 的系数 2。两表均按列出的整数合并，先在同一段做 (4615) 的有符号计算，再与 (4608) 的整数一起向上换到十进制格。开根只用整数平方根。CPU 计时和指令集提示写到标准错误，不参与价格。

~~~sh
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 700000
ulimit -c 0
bash code/siftreal_audit.sh | cmp - code/receipts/siftreal_audit.txt
bash code/siftreal_count.sh | cmp - code/receipts/siftreal_count.csv
bash code/siftreal_tail.sh 503 separate | cmp - code/receipts/siftreal_tail_503.csv
bash code/siftreal_tail.sh 9973 | cmp - code/receipts/siftreal_tail_9973.csv
bash code/siftreal_tail.sh 1259 1129 | cmp - code/receipts/siftreal_tail_1129.csv
for group in 241_503 503_997 997_1999 1999_4001 4001_9973 997_1129 1129_1259
do
    bash code/siftreal.sh "${group%_*}" "${group#*_}" | cmp - "code/receipts/siftreal_$group.csv"
done
python3 -I -B -S code/siftreal_prices.py | cmp - code/receipts/siftreal_prices.txt
python3 -I -B -S code/siftreal_partition.py | cmp - code/receipts/siftreal_partition.txt
~~~

每次只运行一条，使用 x86-64、GNU C++17、GMP 和 Python 标准库。每个脚本内只有一个计算线程。短端按 CPU 支持选择 (4612)，前两批初算使用标量模幂，后续使用 IFMA。再用 IFMA 重放前两批，(241,503] 和 (503,997] 两份收据都与标量版逐字一致。所有正式子批都有逐批超时和虚拟内存限制。未把任何一批高段的候选端点当成已经证明的真素数。
