# 用较小的实际指标给大 top 的跨窗行和定价

## 1. 一窗的三次矩（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

在 [GAPCOVER §§1–2](GAPCOVER.md) 的同一原 (12)、固定 parity 及每颗一个既定目标、schedule C、同一全体历史上，任取 $256\le j<1024$ 的整数，$X=2^j,L=\ln X$。$X<p\le2X$ 只取惰性素数。记
$$
 \begin{aligned}
 M&=(p-1)/2,\quad h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,
 \qquad A=\min(M/h,M/g),\quad B=\max(M/h,M/g),\\
 C&=(A,B),\quad P=AB,\quad D=[h,g]=M/C,\quad q=P^+(D),\quad r=D/q^{v_q(D)} .
 \end{aligned}
$$
$I,\kappa_q$ 如 [BARE (1608)](BARE.md)，$\tau$ 是正约数个数。为免与阶混淆，记小指标截点为 $H=X^\xi$，大 top 截点为 $V=X^v$，其中 $.16\le\xi\le.20,\ .25\le v\le.36$。$z$ 可逐窗选定；本篇只在 [GAPCOVER (2495)](GAPCOVER.md) 的 $M\mu_p\le 2.1 X^z$ 用它。令 $\mathcal U_j$ 是任意满足
$$
                z_p\ne0,\quad M\mu_p\le 2.1 X^z,\quad
                      A\le H,\quad q>V                                  \tag{3620}
$$
的子集，$\mu_p$ 为 Haar 下的命中率。对正奇数定义 $b$ 使 $1*b=(I\tau)^3$，左侧是 Dirichlet 卷积，右侧是逐点乘方。§2 给出显式 $\mathcal B(i)$，控制 $\sum_{d\le2^i,\ d\ {\rm odd}} b(d)/d$。则
$$
 \boxed{\quad e_j=\sum_{p\in\mathcal U_j}
          \frac{I(r)\tau(r)\,A\cdot 2.1 X^z}{M(q-1)}
   \le\frac{3.38}{L}\,X^{\xi/3+z-v}
     \left(\frac{\mathcal B(\lceil(1-v)j\rceil)}{v}\right)^{1/3}.\quad}   \tag{3621}
$$

**证明。** 对奇数 $a\le H$，有 $a\varphi(a)\le X^{.4}\le\sqrt X/(120L)$，后式在 $j=256$ 已成立，$X^{.1}/L$ 在此后递增。若 $A=a$，有一轴指标被 $a$ 整除。用 [LOGSPLIT (1145c)](LOGSPLIT.md) 对两族 $(a,a,1),(a,1,a)$ 的 Dedekind zeta 的 GRH，两个轴序都计入，$J(a)=a/\varphi(a)$，得
$$
 \sum_{p:A\le H}\frac{A^{3/2}}M
 \le\frac{4\cdot.3691}{L}\sum_{a\le H,\ a\ {\rm odd}}\frac{J(a)}{\sqrt a}
 \le\frac{2.01\sqrt H}L.                                               \tag{3622}
$$
具体地，$J(a)=\sum_{d\mid a}\mu_{\rm ar}(d)^2/\varphi(d)$，$\mu_{\rm ar}$ 为 Möbius 函数。奇数 $s\le T$ 的 $1/\sqrt s$ 之和不超过 $\sqrt T$，从 1 起用 $s^{-1/2}\le\sqrt{s}-\sqrt{s-2}$ 归纳。再按 [GAPCOVER (2496) 的证明](GAPCOVER.md) 用 $\sum_{d\ {\rm odd}}\mu_{\rm ar}(d)^2/(d\varphi(d))\le1.36$。

另写 $M=qn,\ Y=X/q$，则 $r\mid n$，$Y/2<n\le Y$，下端点由 $M$ 奇保证。由于 $b$ 非负，展开卷积后内层用 [LOGGRID §2](LOGGRID.md) 的奇数半窗倒数和 $\le1$。固定 $q,n$ 至多还原一颗，于是
$$
 \begin{split}
 \sum_{p\in\mathcal U_j}\frac1M\left(\frac{I(r)\tau(r)}{q-1}\right)^3
 &\le \sum_{q>V}\frac1{q(q-1)^3}
        \sum_{\substack{Y/2<n\le Y\\n\ {\rm odd}}}\frac{(I(n)\tau(n))^3}n\\
 &\le \frac{1.021}{V^3 vL}\ \mathcal B(\lceil(1-v)j\rceil).             \tag{3623}
 \end{split}
$$
外和只过素数。最后一步用第一族 $(1,1,1)$ 的 RH 在 [CROSSING (149)](CROSSING.md) 取 $s=1$，并用 $(q-1)^{-2}\le V^{-2}(1-2^{-62})^{-2}$。以 $1/M$ 为权，将 (3622)、(3623) 作 Hölder 配对，$2.1\cdot2.01^{2/3}\cdot1.021^{1/3}<3.38$，得到 (3621)。

## 2. 约数权的幂级数

为保留 $d$ 的大小信息，对奇素数 $\ell$ 取 $m_\ell=\lfloor4\lg\ell\rfloor,\ T_\ell=Z^{m_\ell}/\ell$，$\lg$ 底为 2。对于 $x=I(\ell)^3$ 有 $b(\ell)=8x-1$，$b(\ell^a)=x(3a^2+3a+1)$ 对 $a\ge2$。记
$$
 P_\ell(T)=1+(8x-1)T+xT^2\left\{\frac{19}{1-T}
             +\frac{18T}{(1-T)^2}+\frac{6T^2}{(1-T)^3}\right\}.       \tag{3624}
$$
对 $0\le i\le1024$，令 $V_i(Z)$ 取 [LOGGRID (2526)](LOGGRID.md) 中 $j=i,\ b=63$ 的式子，且
$$
 \begin{split}
 \delta&=\sum_{127<\ell<2^{16}}\frac{156}{\ell^2}+\frac{156}{65535},\\
 \mathcal B(i)&=\frac1{1-\delta}\sum_{k=0}^{4i}
       [Z^k]\exp(V_i(Z))\prod_{3\le\ell\le127}P_\ell(T_\ell).
 \end{split}                                                           \tag{3625}
$$
以上 $\ell$ 都是素数。则 $\delta<1/4$ 且 $\sum_{d\le2^i,\ d\ {\rm odd}}b(d)/d\le\mathcal B(i)$。确实，约数的总格号不超过 $4\lg d$。对 $\ell>127$，(3624) 高幂部分在 $Z=1$ 至多 $156/\ell^2$，在括号取 $T=1/128,\ x=8$ 即可。将它全部放到第零格，然后以 $\exp$ 放大非负级数，所增因子至多 $\exp(\delta)\le(1-\delta)^{-1}$，其中 $\ell\ge2^{16}$ 用整数尾和。对一次项用第一族 $(1,1,1)$ 的 RH 在 (2527) 及其后的前缀和比较，故可以用 $V_i$。该证明对每个截断度数均成立，在 $4i<64$ 时尾部大素数一次项不贡献。没有假定误差逐格同号。

## 3. 一起合并不同窗的搭档

取非负递减（允许相等）实数 $t_{256},\ldots,t_{1023}$，在 $\mathcal U_j$ 非空处严格正。对 $\mathcal U=\bigcup_j\mathcal U_j$ 的实际并集，在同一全体历史的 [PRICE §1](PRICE.md) 范数下有
$$
 \mathcal N(\mathcal U)^2\le
       1.223\left(t_{256}+.694\sum_j t_j\right)
                       \sum_{j:t_j>0} e_j/t_j .                         \tag{3626}
$$

**证明。** 在 [PRICE (46)–(48)](PRICE.md) 中，取 $J_1=A,\ Z_1=2.1 X^z$，前者由给定两轴模 $d\mid r$ 后的条件命中率 $\le dA/M$，后者由 (3620)。所有 $q>31$，故 $\kappa_q=1$。改 Schur 权为 $g_p=t_j/M$。对任意正奇数 $a$ 和 $256\le k\le1023$，在 $2^{255}<an\le2^k$ 的奇数 $n$ 上，以 [SHARPROW (3600)](SHARPROW.md) 的常数 $1.223$ 分部求和，得
$$
 \sum_{\substack{2^{255}<an\le2^k\\n\ {\rm odd},\ 2an+1\ {\rm prime}}}
           \frac{I(n)}{an}
       \le1.223\frac{J(a)}a(1+(k-255)\ln2).
$$
当 $2^{255}/a<1$ 时从 1 开始积分，仍保持同一上端项。令 $t_{1024}=0$，将此式乘 $t_k-t_{k+1}$ 相加，右边括号换成 $t_{256}+.694\sum_j t_j$，左边第 $j$ 窗的每项正好乘以 $t_j$。在 (47) 取 $a=qd$，沿用 $j(d)I(d)J(d)/d\le1$，得行和上界 $1.223(t_{256}+.694\sum_jt_j)I(r)\tau(r)/(q-1)$。在 (48) 取 $s_p=1$，除以 $g_p$ 后正好得到 (3626)。行中另一颗没有限在本窗。

给定逐窗正有理上端 $d_j\ge e_j$，初始每窗自成一段。对连续段 $B_0$ 置 $w(B_0)=.694|B_0|+\mathbf1_{256\in B_0},\ d(B_0)=\sum_{j\in B_0}d_j$。当两相邻段的 $d/w$ 从左向右严格增加时合并，直到没有这种相邻段。每次段数减一，故过程有限。取各段 $t_j=\sqrt{d(B_0)/w(B_0)}$，直接代入得到
$$
          \boxed{\quad \mathcal N(\mathcal U)\le
               \sum_{B_0}\sqrt{1.223\,w(B_0)d(B_0)}.\quad}              \tag{3627}
$$
不需要该分段最优。此步骤和 (3600) 均不用更多零点假设。

## 4. 复算

在本目录运行

~~~sh
python3 -I -B -S code/indexholder.py | cmp - code/receipts/indexholder.txt
~~~

(3624) 各分母都用有限阶几何级数正向递推，指数函数按导数递推。每次除法按 $2^{-96}$ 向上，最后再除以向下的 $1-\delta$。在 $2^{17}$ 以下 65,536 个奇数上从素因子直接生成 $(I\tau)^3$ 和 $b$，逐数核卷积、逐窗核 17 个前缀与半窗。另核 $2.01,1.021,3.38$ 和高幂余量。例 $\lceil\text{程序给出的 }\mathcal B(176)\text{ 上端}\rceil=19369388354908670596022$。分段与总费用另见后续合账。有限核对不验证 GRH。
