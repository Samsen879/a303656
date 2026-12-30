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
