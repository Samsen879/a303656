# A303656 · Wave 4 R03 S4 · REF-D-ARITH

**第一位独立 referee，审查 W4-R02-S2，裁决 ACCEPT。** 接受候选式 (1)、固定参数下已剔除部分的有效收敛、top 为 3 时的零目标取等，以及两个指定子族并集的窗口外上界。D-ARITH 只获得部分进展。全轮余项、(N) 和 A303656 均为 UNRESOLVED。本票只代表本次 AI 审查，未有人类数学审查。

## 1. 裁定对象与量词

**PROVED · VERIFIED。** 沿用冻结假设：“令 $\ell$ 为奇素数，$X\ge2$ 为实数，$K,J,\lambda$ 为整数，满足 $K\ge0$、$J\ge1$、$\lambda\ge1$。令 $V$ 为任意有限个互异素数 $p>X,\ p>3,\ p\equiv3\pmod4,\ \operatorname{top}(p)=\ell$ 的集合，且 $c\in\{0,1\}^2$。”

设 $h_3=\operatorname{ord}_p9,\ h_5=\operatorname{ord}_p25$，$b=\min(h_3,h_5),\,H=\max(h_3,h_5),\,D=\operatorname{lcm}(h_3,h_5)$，top 是 $D$ 的最大素因子。记 $A(V)=\sum_V1/H$。两阶都整除 $(p-1)/2$，这是平方子群的奇数阶。设 $m=(p-1)/(2H),\, I=(p-1)/(2D),\,e_H=\ell/(\ell,H),\,v=m/e_H$。因为 $\ell\mid D\mid Hm$，$v$ 是正奇整数。$H$ 按整数大小选取，允许 $\ell\nmid H$。

为使裁决可独立使用，以下列全决定剩余集合的阈值。$j(u)=\lfloor\log_2u\rfloor$，$\mathcal H_\ell$ 是仅含 $\le\ell$ 的奇素因子的正整数集，含 1。令 $s$ 为这些奇素数的数目，$E=\prod_{3\le q\le\ell,\ q\text{ prime}}(1-1/q)^{-1}$。定义

$$
L_j=1+\lceil\log_2(j+1)\rceil,\quad T_j=\lambda(j+1)^sL_j^2,\quad
y_j=\max(\ell,\lfloor\sqrt{j+1}\rfloor),\quad
P_j=\prod_{3\le q\le y_j,\ q\text{ prime}}\left(1+\left\lfloor{T_j-1\over j(q)}\right\rfloor\right).
$$

取 $W_j=2^j/[\lambda(j+1)^2P_j]$，$U_j=\max\{u\in\mathbb Z_{\ge0}:32\lambda L_j^2u^3\le2^j\}$，$g(v)=1+\lfloor j(v)/2\rfloor$，$r_J=\lceil\log_2(J+1)\rceil$。$R_y(I)$ 保留 $I$ 中所有 $>y$ 的素数幂。$\rho(p)$ 是非零整数向量 $(u,w)$ 满足 $9^u25^w=1\bmod p$ 的最短 sup norm。

令 $t=\lceil\log_2\ell\rceil,\ \chi=\lceil\log_2 E\rceil,\ d_\ell=2t(\chi+1)$。$0<2K<\ell$ 时优先取出 $\mathcal L=\{m^{d_\ell}\le K^{d_\ell}H\}$，其余参数取 $\mathcal L=\{m\le K\}$。其预算 $B$ 在 §3 定义。只在 $\ell=3$ 分解 $(p-1)/2=d3^\alpha5^\beta,\ (d,30)=1$，令 $r=\alpha+\beta$，$w_d$ 是使 $3^{2w}\ge(2d)^3$ 的最小正整数。令 $f(1)=1$，$d>1$ 时 $f(d)=2^{j(d)}j(d)(j(d)+1)$。$n_X$ 取 $\lambda$ 与所有满足 $2\cdot5^u+1\le X$ 的正整数 $u$ 的最大值。标记所有 $r>n_Xw_df(d)$ 的素数。其他轮无标记。

$S(V)$ 是 $\mathcal L$ 之外 $b<2^J$ 的倒数阶和。$Z(V)$ 是 $\mathcal L$ 之外、$b\ge2^J$、无标记且满足以下全部条件的倒数阶和，$j=j(H),\,i=j(b)$：

$$
vT_j>Hg(v),\quad H j(p)<bT_i,\quad R_{y_j}(I)>W_j,\quad \rho(p)>U_j.
$$

当 $v>1$ 时再要求 $\eta(a)J_\ell(a)QT_j>Hg(Q)^2$，其中 $Q$ 为 $v$ 的最大素因子，$a=v/Q$，$J_\ell(a)=1024E^2(a/\varphi(a))^2+160$，$\eta(1)=2$，其余正奇数 $\eta(a)=2^{j(a)}j(a)(j(a)+1)$。所有和都限制于 $V$。裁定的不等式为

$$
0\le A(V)-S(V)-Z(V)\le
 B+\frac{16E+12}{\lambda r_J}+\frac1{\lambda J}+
 \mathbf1_{\ell=3}\frac3{n_X}. \tag{R1}
$$

在三处同时以 $\gamma_p\in[0,1/H_p]$ 替换 $1/H_p$，结论仍成立。对全体素数，左侧按被删项的非负和定义。给定 $K=0,J=1$ 及任一固定 $\lambda$，该被删部分对 $1/H_p$ 和实际最大 fibre 权重都有可算收敛模数。$\ell=3,\ c=(1,0)$ 时每个固定 $z_p=0$ 就能同时实现所有 $1/H_p$。在 $X=10^7$ 的数值区间中，下端取三个明确素数的贡献，指**整个指定子族**。对其任意有限子集只有同一上界，空集的质量为零。

## 2. 原始质量与降维的边界

**PROVED · VERIFIED。** 在 $\mathbb Z/h_3\times\mathbb Z/h_5$ 上固定 $u$，$25^v$ 无重复，故一行至多一个点。固定 $v$ 亦然。所有目标（含 0）的点数至多 $b$，除以 $h_3h_5$ 得到 $1/H$。上升到两个轴分别具有公倍周期的 torus，每个本原指数对原像一样多。因此此比例也是先算新坐标占比、再按原始均匀测度平均的结果。对固定上下文中的低位投影、特定 lift section 或受早期目标改变的测度，这个平均公式没有给出逐点上界。

令 $L=\langle9,25\rangle$。两生成元交换，对 $D$ 的每个完整素数幂取一个达到该阶的生成元幂，再相乘，即得阶 $D$ 的元素。$L$ 又含于 $x^D=1$ 的根集，故 $|L|=D$。当 $\ell=3$ 时，两阶为 3 的幂，相互整除，$D=H$。从至少一底取出阶 3 元素 $s_0$，则 $(2s_0+1)^2=-3$。所以 $-3$ 属于奇阶平方群，其平方是 9，$\langle-3\rangle=\langle 9\rangle$。在 $(1,0)$ 类，$25^v=-3\,9^u$ 两边分别遍历两个嵌套子群，恰有 $b$ 对。由此得到固定零目标取等；其他类、其他目标均受同一上界。对于恰好实现上界的这个目标向量，还有一个直接检验：在 $(u,v)=(0,0)$ 的函数值是 $3+1=4$，所有 $p\in V$ 都不整除 4。因此该点同时避开这一组零目标。这个证据只针对该目标向量；(N) 的量词还遍历一切固定目标向量。

任意轮中，平方群的奇阶还确保 $3,5$ 中各有且只有一个符号使之分别落在 $\langle9\rangle,\langle25\rangle$。事实上 $t^h=\pm1$ 对 $h=\operatorname{ord}(t^2)$ 成立，$(t^2)^{(h+1)/2}=\pm t$。从而 $-3^{c_1}/5^{c_2}\in L$ 恰在 $3^{c_1}5^{c_2}$ 为非平方时发生；有交时陪集交大小为 $h_3h_5/D$。这也验证一般轮零目标比例 $\delta_p(c)/D$。特别在 $3\mid D$ 时，对 $(1,0)$ 比例为 $1/D$。若至少一底是非平方，四个类中恰有两个贡献 $1/D$，四类平均至少贡献 $1/(2D)$。

**PROVED · VERIFIED（非零项的附属界）。** 设 $i_t=(p-1)/h_t$，$u=i_3+i_5+\gcd(i_3,i_5)-3,\ v'=i_3i_5-1-u$。乘法群循环可由前段的 lcm 与根数论证应用到全部非零元得到。对每陪集用在相应子群上平凡的 $i_t$ 个角色取平均，所有角色在 0 处取 0。$z\ne0$ 时，将 $x+y=z$ 除以 $z$，各 Jacobi sum 前的相位模 1。双平凡角色给 $p-2$，单平凡有 $i_3+i_5-2$ 项，互逆且均非平凡有 $\gcd(i_3,i_5)-1$ 项。这后两类绝对值均为 1，分别来自丢掉一项的非平凡角色和与 $x/(1-x)$ 的换元。其余 $v'$ 项绝对值为 $\sqrt p$，因为非平凡 Gauss sum 平方模经 $x=ty$ 求和得 $p$；在乘积中按 $x+y$ 分组，非平凡乘积角色的零和组消失，得到 $G(\chi)G(\psi)=J(\chi,\psi)G(\chi\psi)$。两个归一化因子相乘为 $i_3i_5h_3h_5=(p-1)^2$。故非零质量至多 $(p-2+u+v'\sqrt p)/(p-1)^2$，同时受 $1/H$ 限制。对全部目标取平均另有最大质量至少 $1/p$。这些计算都没有触碰 distorted second moment。

## 3. 大 top 与可增长的指数

**PROVED · VERIFIED。** 记 $a(k)=\lfloor(k+1)/2\rfloor$, $t_m=\ell/(\ell,m)$，$U(x)=\sum_{n\le x,\ n\in\mathcal H_\ell}1/n$。固定奇数 $m$ 后，写 $H=t_m n$，由 $p=1+2mt_m n$ 可知每个 $n$ 对应至多一个素数。保留 $p>X$ 得

$$B_\ell(k;X)=\sum_{m\le k,\ m\ {\rm odd},\ m\ge1}{E-U((X-1)/(2mt_m))\over t_m}.$$

舍去前缀后是 $E[a(k)/\ell+(1-1/\ell)a(\lfloor k/\ell\rfloor)]$。这一步同时包括 $\ell\mid H$ 和 $\ell\nmid H$；例如 $p=271$ 的阶是 $15,27$，top 为 5，$H=27,\ D=135,\ m=5$。

定义 $B^*(k)=B_\ell(k;X)$；当 $k<\ell$ 时取它与 $k[52(1+\lceil\log_2(1+2t^2)\rceil)+8]/\ell$ 的较小者。对于 $\mathcal L$ 的增长情形，$B=B^*(2K)+20K/\ell$，其余情形 $B=B^*(K)$。

为重建 $B^*$ 的第二个界，$m\le k<\ell$ 强制 $\ell\mid H$，可写 $H=\ell n$。定义 $E(u)=\prod_{3\le q\le\ell}(1-q^{-u})^{-1}$，只取素数。由 $\lfloor\ell/q\rfloor\ge\ell/(2q)$ 与 $q/(q-1)\le3/2$ 有 $\sum_q\log q/(q-1)\le3\log(\ell!)/\ell\le3\log\ell$。取 $\delta=1/(2t)$，因 $q^\delta\le\sqrt2<3/2$，在 $1-\delta\le u\le1$ 上有 $q^u-1\ge2q/3-1\ge(q-1)/2$（$q\ge3$）。积分对数导数给 $E(1-\delta)\le8E$。置 $Y=2^{2t^2}$，则 $\sum_{n>Y,\ n\in\mathcal H_\ell}1/n\le Y^{-\delta}E(1-\delta)\le8$，因为 $E\le\prod_{k=2}^\ell k/(k-1)=\ell\le2^t$。另以 $\delta'=1/\log\ell$ 在 $[1,1+\delta']$ 积分，得 $E\le e^3 E(1+\delta')\le e^3(1+\log\ell)$，复得候选较粗的大 top 常数。

对 $n\le Y$ 用下节的一式筛，令 $A_0=2m\ell,\ C=A_0/\varphi(A_0)\le3m/\varphi(m)$。保留使 $1+A_0n$ 为素数的 $n$，通过 $1/n=1/Y+\int_n^Y x^{-2}dx$，其倒数和至多 $(8C+4)[1+\log(1+\log Y)]$。再展开 $m/\varphi(m)=\sum_{d\mid m}\mu^2(d)/\varphi(d)$，对奇 $m\le k$ 求和得到最多 $k\prod_{q\ge3}(1+1/[q(q-1)])\le k e^{1/2}<2k$。由此 $\sum_m(8C+4)\le52k$。把每个 $m$ 的光滑尾 8 计入，除以 $\ell$ 并向上取所列二进对数，就得 $B^*$。

当 $0<2K<\ell$ 且 $H\le2^{d_\ell}$ 时，增长条件给 $m\le2K$。其余 $H$ 的 $m$ 数目至多 $K H^{1/d_\ell}$，在 $\ell\nmid H$ 支上因 $\ell\mid m$ 还能除以 $\ell$。对 $H>2^{ud_\ell}$，有 $H^{1/d_\ell-\delta}\le2^{-u\chi}$。$\ell\mid H$ 支的 $H^{-1+\delta}$ 和为 $\ell^{-1+\delta}E(1-\delta)$。合并两支得该尾至多
$$2^{-u\chi}(1+\ell^\delta)K E(1-\delta)/\ell \le 20KE/(\ell\,2^{u\chi}).$$
$u=1$ 时 $E\le2^\chi$，得 $20K/\ell$。$\chi\ge1$，所以这个子族另有显式收敛模数，枚举 $H\le2^{ud_\ell},\, m\le K2^u$ 即可。$m\le K$ 时另一方面 $w_p^c\ge1/p\ge1/[(2K+1)H]$。

同一较小阶 $b$ 的不同素数整除 $(9^b-1)(25^b-1)<225^b$。任一阶形如 $a\ell,\ 1\le a\le T$，按此阶分桶，用 $H\ge a\ell$、$\log_2p\ge1+j(\ell)$ 逐桶计费，合计至多 $8a(T)/(1+j(\ell))$。对于 $b\le T$ 全体，改用 $H\ge\ell$ 及奇数和 $\sum_{b\le T,\ b\ {\rm odd}} b=a(T)^2$，得到 $8a(T)^2/[\ell(1+j(\ell))]$。这些单独的补充估计没有从 (R1) 再扣去同一素数。

## 4. 两个 upper-bound sieve 的独立推导

**PROVED · VERIFIED。** 用一套权重同时核算两个 main term，并保留不同的 remainder。令步长 $A_0$ 是正整数，双式时取偶数 $A_0\ge2$。令 $\nu=1$ 对应 $1+A_0 n$，$\nu=2$ 对应 $n(1+A_0n)$。令 $z=L^{1/4}$，$\mathcal D$ 是不超过 $z$ 且与 $A_0$ 互素的 squarefree 数，含 1。对 $q\nmid A_0$ 取 $g(q)=\nu/q,\ h(q)=\nu/(q-\nu)$，乘法延拓到 squarefree 数。双式中的两个根为 $0,-A_0^{-1}$，彼此不同；$2\mid A_0$ 使 $q-\nu>0$。

取 $G=\sum_{d\in\mathcal D}h(d),\ y_r=\mu(r)h(r)/G$，设 $w_d g(d)=\sum_{d\mid r,\ r\in\mathcal D}\mu(r/d)y_r$。因 $\mathcal D$ 对取因子封闭，逐因子 Möbius 求和给 $\sum_{r\mid d,\ d\in\mathcal D}w_dg(d)=y_r$，且 $w_1=1$。写 $r=ds$，有
$$
|w_d|={h(d)\over g(d)G}\sum_{\substack{s\le z/d\\ (s,A_0d)=1\\s\ {\rm squarefree}}}h(s)\le1 .
$$
因为对于每个这样的 $s$，$ts,\ t\mid d$ 都在表内并唯一，其 $h$ 权重求和为 $h(s)\prod_{q\mid d}(1+h(q))=h(s)h(d)/g(d)$。对 $l=[d,e]$ 有 $g(l)=g(d)g(e)\sum_{r\mid(d,e)}1/h(r)$，于是 $\sum_{d,e}w_dw_e g([d,e])=\sum_r y_r^2/h(r)=1/G$。这也直接给出单式的 totient 版本。

展开每个 $n$ 上所有适用 $w_d$ 之和的平方。对两种筛，对应素数全部大于 $z$ 时只有 $d=1$，平方为 1。对任一 $l=[d,e]$，CRT 给 $\nu^{\omega(l)}$ 个余类，每一类的整数个数偏离 $L/l$ 小于等于 1。逐项绝对值给出

| 条件 | 平方和 main term | 误差的绝对值至多 | 小素数补项 |
|---|---:|---:|---:|
| $1+A_0n$ 为素数 | $L/G$ | $(\#\mathcal D)^2\le z^2$ | 若 $1+A_0>z$ 则 0，否则 $\le z$ |
| $n,\ 1+A_0n$ 均为素数 | $L/G$ | $(\sum_{d\in\mathcal D}2^{\omega(d)})^2\le z^2(1+\log z)^2$ | $n\le z$ 至多 $z$ 个 |

末行用 $2^{\omega(d)}\le\tau(d)$ 与 $\sum_{d\le z}\tau(d)\le z(1+\log z)$。计数由平方和加补项控制，即使落入小素数范围的平方权小于 1 也成立。

单式中，令 $C=A_0/\varphi(A_0)$。把 $n\le z$ 分成 $A_0$ 上的光滑部分和互素部分，前者倒数和至多 $C$；后者按 radical 分组，每个 $d$ 的倒数和至多 $\prod_{q\mid d}1/(q-1)=h(d)$。所以 $CG\ge\log(\lfloor z\rfloor+1)\ge(\log L)/4$。$L\ge3$ 时 $\log L\le\sqrt L,\ 1+\log L\le2\log L$。当 $A_0=2He_H,\ L\le H$ 时无补项，所得界为 $(8C+2)L/(1+\log L)$。任意步长允许补 $z$ 给 $(8C+4)L/(1+\log L)$。$L=1,2$ 直接数整数；$x\ge1$ 的实数版本由取整及 $x/(1+\log x)$ 单调性得出。

双式中，取 $u,v\le\sqrt z,\ (uv,A_0)=1$，按 $\operatorname{rad}(uv)=d$ 分组。一个 $q$ 的正贡献几何和为 $(1-1/q)^{-2}-1=(2q-1)/(q-1)^2\le 2/(q-2)$。乘法展开得 $G\ge(\sum_{u\le\sqrt z,(u,A_0)=1}1/u)^2\ge(\log z)^2/(4C^2)$。故 main term 至多 $64C^2 L/(\log L)^2$。置 $x=(\log L)/4$，平方误差除以 $L/(\log L)^2$ 等于或小于 $16[(x+x^2)e^{-x}]^2\le36$，用 $xe^{-x}\le1/e$ 和 $x^2 e^{-x}\le4/e^2$。补项的对应比值至多 $(8/(3e))^2<1$，因为 $t^2e^{-3t/4}$ 的最大值在 $t=8/3$。$L\ge3$ 时乘以至多 4 换回 $(1+\log L)^2$，得到 $(256C^2+148)L/(1+\log L)^2$，原稿放宽为 $256C^2+160$ 成立。$L=1,2$ 直接成立。

**FINITE COMPUTATION。** 实际可用的负对照为 $A_0=6,L=628,z=628^{1/4}>5$。双式模 5 的两个根为 0、4，整数计数为 250，均值为 $1256/5$，误差 $-6/5$。把双式也写成“每个模数误差至多 1”会在这个例子失败。候选按余类逐个计费；这个失败只属于较强的错误替代式。核验器另以 exact linear solve 求平方型的权重，而非复用原稿 Möbius 代码，60 组表与 cutoff 的结果见 §10。

## 5. 五种壳内贡献与预算相加

**PROVED · VERIFIED。** 固定一壳 $2^j\le h<2^{j+1}$。除 3 外每个允许素数的指数都在 $0,\ldots,j$ 中；定好这些指数后，相邻的 3 幂相差因子 3，而壳的比值为 2。故该壳至多 $(j+1)^{s-1}$ 个光滑阶。将 $j+1$ 按 $2^{a-1}<j+1\le2^a$ 分组，每组 $\sum 1/(j+1)\le1$，得到

$$
\sum_{\substack{h\in\mathcal H_\ell\\h\ge2^J}}{1\over T_{j(h)}}\le
{1\over\lambda}\sum_{a\ge r_J}{1\over(a+1)^2}
\le{1\over\lambda r_J}. \tag{R2}
$$

| 被剔除的条件 | 独立计数方式 | 预算 |
|---|---|---:|
| $vT_j\le Hg(v)$ | 每个 $H$ 上的一式筛 | $(16E+2)/(\lambda r_J)$ |
| $v>1,\ \eta(a)J_\ell(a)QT_j\le Hg(Q)^2$ | 每个 $H,a$ 上的双式筛 | $1/(\lambda r_J)$ |
| $Hj(p)\ge bT_i$ | 按较小阶的整数乘积分组 | $8/(\lambda r_J)$ |
| 前行排除后 $R_{y_j}(I)\le W_j$ | 每一整壳按 $(p-1)/2$ 唯一计数 | $1/(\lambda J)$ |
| $\rho(p)\le U_j$ | 每一整壳把各非零关系转成整数因子 | $1/(\lambda r_J)$ |

**第一行。** $g(v)\le1+\log v$，$T_j\ge1+\log H$，而 $x/(1+\log x)$ 在 $x\ge1$ 递增。满足条件的 $v$ 因此不超过 $H$。若不为空，取最大者 $L$；把范围放宽为整个 $[1,L]$。用 $C(2He_H)\le2E$ 以及 $L/(1+\log L)\le H/T_j$，得不同 $p$ 至多 $(16E+2)H/T_j$。除以 $H$ 并用 (R2)。这个证明并未要求离散函数 $v/g(v)$ 单调。

**第二行。** 固定 $H,a$ 时 $A_0=2He_Ha$，$C(A_0)\le2Ea/\varphi(a)$。所计素数由一个同时使 $Q,1+A_0Q$ 为素数的 $Q$ 指定。若有被删者，取满足该大小条件的最大素数 $L$；它有限，因为 $x/(1+\log x)^2\to\infty$。把 $Q$ 扩到 $[1,L]$ 后用 §4，再用 $L/(1+\log L)^2\le H/[\eta(a)J_\ell(a)T_j]$，得至多 $H/[\eta(a)T_j]$ 项。只需在端点使用大小条件，完全不用 $x/(1+\log x)^2$ 在原点附近单调。奇 $a$ 的 $\sum1/\eta(a)\le1/2+(1/2)\sum_{u\ge1}1/[u(u+1)]=1$，除以 $H$ 求和即得。候选的范围注释也成立。若 $\ell=3,\ a=1,\ Q\ge H$ 且 $Q\le H(j+1)/(32J_3(1)\lambda L_j^2)$，则 $2J_3(1)QT_j\le H(j+1)^2/16\le H j^2/4\le Hg(Q)^2$。这里只需上界，无须证明该区间必有素数对。

**第三行。** 给定 $b$ 后，$\sum\log_2p<b\log_2 225$ 来自不同素数的乘积整除两个幂差的乘积。按条件 $1/H\le\log_2p/(bT_i)$；用 (R2) 与 $\log_2 225<8$。继续保留的素数满足 $j(p)<T_j$，从而 $p<2^{T_j}$。另有 $H/b<T_i/j(p)\le\lambda(i+1)^{s-1}L_i^2$，因为 $p\ge2H+1$ 强制 $j(p)\ge i+1$。

**第四行。** 写 $N=(p-1)/2=DI$，则 $R_{y_j}(N)=R_{y_j}(I)$，因为 $D$ 的素因子都不大于 $\ell$。由 $N<2^{T_j}$ 得每个 $q\le y_j$ 在 $N$ 中的指数最多有 $1+\lfloor(T_j-1)/j(q)\rfloor$ 个选项。整个光滑部分至多 $P_j$ 个值；粗糙部分至多 $\lfloor W_j\rfloor$ 个值。每个 $N$ 对应唯一 $p=2N+1$。全壳用 $1/H\le2^{-j}$ 一次计费得到 $1/[\lambda(j+1)^2]$。$W_j<1$ 时该类为空；求和用 $\sum_{j\ge J}(j+1)^{-2}\le1/J$。

**第五行。** 用 $U=U_j$，对 $[-U,U]^2$ 中非零向量模相反数只取一份，共 $2U(U+1)\le4U^2$ 份。向量 $(a,b')$ 产生整数 $|9^{a_+}25^{b'_+}-9^{a_-}25^{b'_-}|$，其中 $a_-=\max(-a,0)$。唯一分解使其非零，且小于 $225^U$。任一命中素数整除至少一个整数，故这些不同素数的 $\log_2p$ 之和小于 $32U^3$（$U=0$ 直接为空）。$p\ge2H+1>2^{j+1}$ 给壳预算 $32U^3/[2^j(j+1)]\le1/[\lambda(j+1)L_j^2]$。按 (R2) 同样分组。这个预算使用两底的真实整数高度。仅用 $|L|=D$ 的鸽巢论证只能从 $(\lfloor\sqrt D\rfloor+1)^2>D$ 得 $\rho\le\lfloor\sqrt D\rfloor$。原稿用抽象例 $s_0=3^n,\ (1,1+s_0)\in(\mathbb Z/s_0^2)^2$ 检验此限制也正确：$(1,s_0-1)$ 给零关系；若两坐标绝对值至多 $s_0-2$，则 $i+j=hs_0$、$h=0,\pm1$、$j\equiv-h\bmod s_0$，从而 $j=-h$ 且 $i=h(s_0+1)$，只能皆零。

加上 §3 的 $B$ 和 §6 的标记预算，四个以 $r_J^{-1}$ 计费的常数和为 $(16E+2)+1+8+1=16E+12$。逐次删除避免重复扣减，放宽各上界的适用集合只会增加总预算。$S,Z$ 不交给 (R1) 的左界。有限项 $S$ 中 $p<25^b<25^{2^J}$，故有显式 cutoff；另按 $b<2^J$ 的至多 $J^s$ 个光滑值和 $\prod p<225^b$ 得 $S\le J^s\log225/\log X$。

作为对共同指数条件的端点检查，$\lambda=1,\ u=j+1\ge\max\{\ell^2,2,[8(s+5)/\log2]^4\}$ 时，$y_j\le\sqrt u,\ L_j\le u$，$P_j$ 的每因子至多 $u^{s+2}$。于是 $\log(u^2P_j)\le(s+5)\sqrt u\log u\le2(s+5)u^{3/4}\le u\log2/4\le j\log2/2$。故 $W_j\ge2^{j/2}$。在 $I$ 的素因子统一不超过给定 $Y$ 的子族，另取 $J+1\ge Y^2$，$R_{y_j}(I)=1$ 排除 $Z$。取 $X\ge25^{2^J}$ 时 $S$ 亦为空。这一有效性断言限定了 $I$ 的素因子，不对全轮作同样断言。

## 6. Signed packing、标记与真实窗口

**PROVED · VERIFIED。** 此处 $\ell=3$，写 $p=1+2d3^\alpha5^\beta$。因 $3\mid H\mid(p-1)/2$，$\alpha\ge1$。由 §2，3 和 5 各有一个符号落入 $L$；由 $2d\equiv-3^{-\alpha}5^{-\beta}\bmod p$，$2d$ 亦可选符号。取三个绝对底数 $2d,3,5$，相应权重为 $(2w_d/3,1,3/2)$。令 $P(x)=\sum w_i(x_i)_+$，正文使用的凸体为 $C_r=\{x:P(x),P(-x)\le r/2\}$。

同一平移中两格点之差 $v$ 满足 $P(\pm v)\le r$。把无符号乘积写成既约正分数 $A/B$。三个底的对数（底 3）分别至多是给定的三个权重，故 $A,B\le3^r\le(p-1)/2$。若 $A=B$，依次对 2、3、5 取赋值，先得 $v_1=0$，再得 $v_2=v_3=0$。所以不同格点给 $0<|A-B|<p$，且 $0<A+B\le p-1$。带符号群像相同所要求的 $A\equiv B$ 或 $A\equiv-B$ 都已排除。这是本次审查中最危险的一步。例如模 7 中带符号底数 $2$ 与 $-5$ 恰相等；只检查两个整数各自小于 $p$ 会漏掉异号碰撞。原证明保住了因子 $1/2$。

任意平移的格点数因此至多 $|L|=H$。在单位立方体上平均平移参数后，用 $\sum_{z\in\mathbb Z^3}\mathbf1_{C_r}(z-u)$ 积分，换元给 $\operatorname{vol}(C_r)$。在恰有 $a$ 个正坐标的固定正负卦限，换加权坐标后的区域为两单纯形的乘积，Jacobian 是 $1/w_d$。于是
$$
H\ge{(r/2)^3\over w_d}\sum_{a=0}^{3}{\binom3a\over a!(3-a)!}
={5r^3\over12w_d}. \tag{R3}
$$
平均不需要假定每个平移恰等于体积。§10 的 125 个实际平移说明格点数确实会变。

固定 $d,r$，因 $\alpha\ge1$ 至多有 $r$ 个指数对。用 (R3)，所有 $r>n_Xw_df(d)$ 的质量至多 $(12w_d/5)\sum_{r>n_Xw_df(d)}r^{-2}\le12/[5n_X f(d)]$。$d=1$ 给 $12/(5n_X)$。其余 $d$ 至少为 7，各二进壳中的奇数至多 $2^{j-1}$，故 $\sum_{d>1}1/f(d)\le\frac12\sum_{j\ge2}1/[j(j+1)]=1/4$。两项相加给 $3/n_X$。在纯幂形状 $p=1+2\cdot3^r$，$w_1=1$，每 $r$ 只有一个候选，$r>n$ 的质量至多 $(12/5)\int_n^\infty x^{-3}dx=6/(5n^2)$。

再核实际窗口的混合指数推论。令 $Y=\log((X-1)/2)>\log15$，$A_1=\log3,\ A_2=\log5$，取权重 $(\log(2d),A_1,A_2)$ 和高度 $U=\log d+\alpha A_1+\beta A_2$。此时分子分母不超过 $e^U=(p-1)/2$，同一体积论证给 $1/H\le12\log(2d)A_1A_2/(5U^3)$。当 $\alpha,\beta\ge1$，每个指数对配给左下方边长 $A_1,A_2$ 的互不重叠矩形。矩形内 $Y-\log15<t=\log d+x+y\le U$，故积分 $t^{-3}$ 至少为 $A_1A_2/U^3$。整个象限的切片密度为 $\max(t-\log d,0)\le t$，总预算至多 $12\log(2d)/[5(Y-\log15)]$。$\beta=0$ 时用宽度 $A_1$ 的区间，得 $6\log(2d)\log5/[5(Y-\log3)^2]$。对 $X=10^7,\ d=1$，$(10^7-1)^3>30^3\,2^{55}$ 保证 $Y-\log15>(55/3)\log2$，混合项小于 $36/275$。加 §8 的纯幂上界得小于 $131/1000$；这个较大的子族与 §8 的 $10^{-5}$ 子族适用条件不同。

## 7. 有效性和精确阶的剩余和

**PROVED · VERIFIED。** 对每个有限 $t$，$H\le t$ 蕴含 $p\mid9^{h_3}-1$，特别 $p<9^t$。记 $C_{\ell,X}(t)$ 为本轮 $p>X,H\le t$ 的素数个数。对各素数积分 $\int_H^\infty t^{-2}dt$ 后单调取极限，得到
$$\sup_{V\ {\rm finite}} A(V)=\int_1^\infty C_{\ell,X}(t)t^{-2}\,dt.$$
该恒等式允许 $+\infty$。只数 $Z$ 中的素数得到精确余项积分。每壳的余项个数为 $N_j^*$ 时，分别乘 $2^{-j-1}$ 与 $2^{-j}$ 求和，给余项下、上界。有限 $t$ 可枚举，仍需要一条控制整个积分的估计。

对有序阶 $(a,b')$，令 $G(a,b')=(9^a-1,25^{b'}-1)$（此处括号是 gcd）。若一个素因子属于本桶而有一个阶是真因子，把相应指数除以阶商的某个素因子，它仍出现于一个直接父桶；反向显然成立。因此从 $G$ 中把所有父桶所含素因子的全部幂剥掉，所剩 $P(a,b')$ 的惰性素因子恰有这两个准确阶。仅把父桶乘积除一次一般不是定义，重复取 gcd 除尽是一个终止算法。按 $\ell\mid[a,b']$ 的光滑有序对计数，不同桶的惰性素因子不交。用整数大小作较粗上界的分母为 $\log\max\{X,2[a,b']+1\}$，因为每一个计入的 $p$ 同时满足这两个下界。

第 3 轮可简化。令 $G_k=(9^{3^k}-1,25^{3^k}-1)$，$G_0=8$，$Q_k=G_k/G_{k-1}$。旧素因子 $q\mid G_{k-1}$ 不能为 3；两个底的升幂因子在模 $q$ 下均为 3，故两边各自的 $q$ 进赋值不变，gcd 也不变。新商只包含首次出现的素因子。令 $\omega_X$ 只计 $p>\max(3,X),\ p\equiv3\bmod4$ 的不同素因子，则
$$\sup_V M_{(1,0)}(V)=\sum_{k\ge1}3^{-k}\omega_X(Q_k)\qquad(\ell=3). \tag{R4}$$
$M_c(V)=\sum_{p\in V}\max_z |F_p^c(z)|/(h_3h_5)$。未估部分要在 $\omega_X$ 中另加 §1 的全部剩余条件。即使获得 $\log G_k=o(3^k)$，通过每素数至少 $2\cdot3^k+1$ 取对数也只产生 $o(1/k)$，不足以推出可求和。候选给的形式反例也满足其所声称的范围：$1+2\cdot3^k(6i+1)$ 的 $3$ 进层次互异于其他 $k$，$k\ge16,\ i\le\lfloor3^k/[k(1+j(k))]\rfloor$ 时每数不超过 $3^{2k}$。其乘积对数除以 $3^k$ 至多 $2\log3/(1+j(k))$，而各层个数除以 $3^k$ 的和依二进分组发散。这是整数候选的反例，没有把它们算成 $Q_k$ 的素因子。

原稿的例外收费亦可直接验算。相关惰性素数整除 $(3^{3^k}+1)/2<3^{3^k}$，因为 $-3\in\langle9\rangle$。每个又大于 $3^k$，故整桶质量小于 $1/k$。如已知 $k>L$ 例外桶的有效个数上限 $e$，它们合计至多 $e/(L+1)$。同理若每二进块至多 $e_j$ 桶则收费 $2^{-j}e_j$。这些是已知相应输入时的蕴含，冻结材料未给输入。写 $u_k=3^{-k}\log Q_k$，用 $\log p>k\log3$ 得第 $k$ 项至多 $u_k/(k\log3)$，因此块平均的可算总尾足够；这比直接数不同惰性因子要求更强。

**PROVED · VERIFIED（固定参数的有效模数）。** 取 $K=0,J=1$，因 $p>3$ 不整除 8、24，两阶都是大于 1 的奇数，故 $S=B=0$。所有被删项之和对有限 $V$ 至多 $(16E+16)/\lambda$。这给出随 $\lambda$ 改变删项规则时的统一误差。固定 $\lambda$ 后，想算出原来那批被删项，还要给出随 prime cutoff 变动的误差。取 $h,l\ge2,\ n\ge1$ 且
$$P\ge\max\{X,25^{2^h},1+2^{l+1}5^n\}.$$
对 $p>P$，由 $p<25^b$ 有 $b>2^h$。保持原 $n_X$、原 $\lambda$ 和原标记，在 §5 的五行中只从 $J=h$ 求和。原标记中 $d\ge2^l$ 的 $\sum1/f(d)\le1/(2l)$；$d<2^l$ 的只能有 $r>n$，因为否则 $2d3^\alpha5^\beta+1\le1+2^{l+1}5^n$。每个这样的 $d$ 收费至多 $12w_d/(5n)$。由此原来被删项超过 $P$ 的尾至多
$$
\frac1\lambda\!\left(\frac{16E+12}{r_h}+\frac1h\right)
+\mathbf1_{\ell=3}\frac{12}5
\left(\frac{2^l w_{2^l}}{n}+\frac1{2n_X l}\right). \tag{R5}
$$
给定有理精度 $\varepsilon>0$，先增大 $h$ 使第一项小于 $\varepsilon/3$，再选 $l$ 控制最后的 $1/l$ 项，最后选 $n$ 控制 $2^lw_{2^l}/n$ 项。用 $\lceil X\rceil$ 的整数上界可取 $\lfloor X\rfloor+1$。仅需试除、模幂及有限枚举来判断原来的删项条件，$\rho(p)\le U_j$ 通过有限向量方框判断。这样得到有理前缀 $F$ 和证书区间 $[F,F+\varepsilon]$。对实际最大权重，有限段直接求整个 torus 的最大 fibre 即可。任意实权 $\gamma_p$ 也受同一数值尾界，但要计算其前缀须另有计算 $\gamma_p$ 的方法。此处可算不表示实际可运行到所给 cutoff。

随着 $\lambda$ 增长，$T_j,n_X$ 不减，$W_j,U_j$ 不增，故规则保留更多素数。若有对每个 $\lambda$ 相同的预算 $Z_\lambda(V)\le T$，由 (R1) 令 $\lambda\to\infty$ 得 $A(V)\le T$，反向来自 $Z_\lambda(V)\le A(V)$。这条等价中对所有 $\lambda$ 的同一预算尚缺。

**FINITE COMPUTATION（检验错误的全轮读法）。** 固定 $\ell=3,\ X=10^7,\ K=0,\ J=1,\ V=\{86\,093\,443\}$。这里 $j=25,\ H=b=3^{16},\ v=I=1,\ r=16,\ L_j=6$。取 $\lambda=2^{31}$，则 $vT_j>H$、$j(p)=26<T_j$、$U_j=0$，$W_j\le2^{25}/(2^{31}26^2)=1/43264<1$，且 $r\le n_X$。所以本例 $Z_\lambda(V)=A(V)=1/43046721$。然而 $40/\lambda=5/268435456<1/43046721$。把“被删项至多 $40/\lambda$”改作“全轮至多 $40/\lambda$”在单素数上就失败。取 $\lambda=1$ 时同一素数因 $T_j=936\le H$ 被删，可见两次估计改变了集合。本例甚至可给出入选余项的最小整数参数：$H=936\cdot45990+81$，故第一项严格不等式最早在 $\lambda=45991$ 成立。此时 $32\lambda L_j^2=52981632>2^{25}$，且 $P_j\ge2$ 使 $\lambda(26)^2P_j\ge62179832>2^{25}$，另两项及无标记条件亦成立。对应阶证书在 §8，程序在 §10。

**UNRESOLVED。** 固定窗口的全轮 $Z$ 尚无适用的有效总预算，(R5) 的收敛模数没有覆盖 $Z$。固定 $\ell$ 的结论也没有完成对所有轮的全局求和。即使未来得到一个有效起点，仍要控制给定窗口与起点之间的正贡献。

## 8. Top 为 3 的窗口外证书与有理端点

**FINITE COMPUTATION。** 固定 $X=10^7,\ell=3,\ K=1$，此时 $t=2,\chi=1,\ d_\ell=8$。在增长子族，$H=3^k$、$m$ 为正奇数、$m^8\le3^k$，候选 $P=1+2m3^k$。独立验证器反过来先枚举 $m$，对 $1\le k\le30$ 保留满足两不等式的对。共有 217 对，涉及 **154 个不同的整数**，最大为 $25\,118\,718\,115\,547\,179$。同一整数可在不同 $k$ 出现，只有准确 $H$ 能入账。双底 $h=3^k$ 次幂均未通过的有 211 对，仅 9 通过有 2 对，仅 25 通过有 1 对，两底通过有 3 对。逐次立方求出三个命中的两阶。在这三项中另外在小整数中搜索素性证人，不限定取 9 或 25，结果如下。

| $P$ | $m$ | $(\log_3 h_3,\log_3 h_5)$ | 独立素性证人 $g$ |
|---:|---:|---:|---:|
| 86,093,443 | 1 | $(16,16)$ | 4 |
| 258,280,327 | 1 | $(15,17)$ | 11 |
| 411,782,264,189,299 | 1 | $(30,30)$ | 5 |

**PROVED · VERIFIED（证书为何充分）。** 检验 $u=g^{h/3}\bmod P,\ u^3=1\bmod P,\ \gcd(u-1,P)=1$。对每个素因子 $q\mid P$，$g^h=1\bmod q$，且 $g^{h/3}\ne1\bmod q$。由于 $h$ 是 3 幂，$g$ 在模 $q$ 下准确阶为 $h$。故 $q\ge h+1$；检验 $(h+1)^2>P$ 即排除合数。两底的准确阶独立用首次立方到 1 的层数确认。特别在第一项两底的 $3^{15}$ 次幂都是 $56\,412\,582$，$3^{16}$ 次幂均为 1。一个底在模候选整数下未通过 $h$ 次幂便排除了该对作为指定双阶素数的可能，无须推定每个落选整数均为合数。

**FINITE COMPUTATION。** 纯幂 $P=1+2\cdot3^r$ 在此窗口从 $r=15$ 开始。$15\le r\le30$ 中其余 13 个整数都验证了 $2^{P-1}\ne1\bmod P$。这一步比仅排除“$m=1$”更强，在后面的并集计算中确实需要。对 $r>30$，素数形状必有 $r\not\equiv3\bmod4$ 且 $r\not\equiv1\bmod6$，分别源于模 5、7。独立从 $\gcd(2\cdot3^i+1,35)=1$ 恢复 8 个模 12 余类，并对 $31\le r\le288$ 的全部 172 个允许指数各做两次 modular nonidentity。令 $k=\lfloor(8r-1)/9\rfloor=\lceil8r/9\rceil-1$，344 次检验均得 $t^{3^k}\not\equiv1\bmod P,\ t=9,25$。只在 $P$ 确为素数时，两阶均整除 $3^r$；于是 $H=3^i,\ i\ge k+1$，给 $8(r-i)\le i$，即 $m^8\le H$。对这些 172 个大整数没有使用 probable-prime 假设。

**PROVED · VERIFIED（无限端点）。** 三个命中给精确下界
$$L_0=3^{-16}+3^{-17}+3^{-30}={6377293\over205891132094649}.$$
令 $\mathcal U=(32,33,34,36,38,40,41,42)$ 为 $r>30$ 各允许类的首项。$m=1$ 的所有剩余素数必有 $H=3^r$，所以几何级数给
$$M_{\rm unit}\le L_0+\frac{\sum_{u\in\mathcal U}3^{-u}}{1-3^{-12}}
  =\frac{282429056503}{9118231936698355380}.$$
上端与 $L_0$ 之差为 $21529/27354695810095066140$。

对增长子族，在 $k\ge31$ 每层正奇数 $m$ 的数目至多 $(1+3^{k/8})/2$。由 $3^{31}<71^8,\ 3\cdot6^8<7^8$，首层的 $3^{k/8}$ 用 71 控制，后续乘 $7/6$；除以 $3^k$ 后相邻比至多 $7/18$。得
$$M_{\rm grow}\le L_0+
\frac{3/2+71/(1-7/18)}{2\cdot 3^{31}}
=L_0+\frac{863}{9059209812164556}
=\frac{280601755}{9059209812164556}=U_{\rm grow}.$$
区间宽度约 $9.52622\cdot10^{-14}$。这里对所有 $k>30$ 使用求和上界，未把三个命中视为无限子族的完整名录。

对 $r>288$，八个余类的首项为 $\mathcal V=(290,292,293,294,296,297,298,300)$。对 $u\in\mathcal V$，凸函数 $x\mapsto(u+12x)^{-3}$ 在每个以整数为中点的单位区间上的平均至少为中点函数值。因此
$$\sum_{a\ge0}(u+12a)^{-3}\le\int_{-1/2}^\infty(u+12x)^{-3}dx=\frac1{24(u-6)^2}.$$
乘 (R3) 给纯幂素数的 $12/5$，加增长子族已计的全部质量。$r\le288$ 的合格素数都在增长子族中；$r>288$ 有重叠时只会放宽上界。并集因此满足
$$
L_0\le M_{\cup}\le U_{\rm grow}+\sum_{u\in\mathcal V}{1\over10(u-6)^2}
=\frac{8889135058675471676858958083110843822361}
{924722526595443523419153284585412259205376000}<10^{-5}.
$$
这也是所有四类、所有固定目标的统一上界。下界及精确加和的解释使用 $(1,0)$ 的最大权重，所有素数可同时取零目标。$U_{\rm grow}\simeq3.097419762\cdot10^{-8}$，并集上端约 $9.612759291\cdot10^{-6}$。二者与全体 top-3 素数的待估上界是三个不同的问题。

## 9. 文献、陷阱和裁决记录

此处的 VERIFIED 指本 referee 核到对应的原文或在上文给出证明；UNVERIFIED 用于引文访问状态。报告中没有需要调用下列外部定理才能成立的算术步骤。

| 候选引用 | 原文核对及适用范围 |
|---|---|
| Balister–Bollobás–Morris–Sahasrabudhe–Tiba，*Erdős covering systems*，arXiv:2211.01417，§§2–3、Definition 3.1、Lemma 3.2 | VERIFIED。有限乘积 $Q=\prod S_k$，每个 $S_k$ 至少两点，hyperplane 的各因子是单点或全因子，按最大固定坐标分轮。$\mathbb P_0$ 为均匀测度，$\alpha_k$ 为本轮覆盖在该 fibre 的比例，继以 Definition 3.1 改变测度。取固定 $0<\delta\le1/2$，若 $\sum_k\mathbb E_{k-1}[\alpha_k^2]/[4\delta(1-\delta)]<1$，则这些 hyperplanes 不覆盖 $Q$。Definition 3.1 的参数区间还列 0，此分母要求正 $\delta$。Lemma 3.2 本身不要求无平行对。本文只核引用界面。[原文 pp. 2–4](https://arxiv.org/pdf/2211.01417) |
| Pomerance–Shparlinski，*Smooth Orders and Cryptographic Applications*，ANTS 2002，LNCS 2369，§3 Theorem 3，p. 344 | 本 referee 在作者提供的原文中 VERIFIED，候选作者曾记为 UNVERIFIED。$L(x,y)$ 计奇素数 $p\le x$ 中 $\operatorname{ord}_p(2)$ 为 $y$-smooth 者；$u=\log x/\log y$，$\rho$ 为 Dickman–de Bruijn 函数。原文区间为 $\exp(\sqrt{\log x}\,\log\log x)\le y\le x$，其中只有 $\log x$ 在根号内。结论为 $L(x,y)\ll u\rho(u/2)\pi(x)/\log(2u)$。引言说明隐常数 absolute，定理陈述未给可在 $10^7$ 代入的数值常数。其书面定理的底数是 2，亦未计入本报告的 $1/H$ 权重。[作者原文 pp. 338、343–344](https://math.dartmouth.edu/~carlp/PDF/paper128.pdf) |
| Bugeaud–Corvaja–Zannier，*An upper bound for the G.C.D. of \(a^n-1\) and \(b^n-1\)*，Math. Z. 243 (2003), 79–84 | 出版信息已核。出版社只提供订阅预览，作者目录的 PostScript 原稿本次未能打开；定理原文、编号、全部假设与关于起点的原文措辞保留 UNVERIFIED。§7 的论证只把 $o(3^k)$ 当作假设检验强度，逻辑结论不依赖此引文。[出版页](https://link.springer.com/article/10.1007/s00209-002-0449-z) · [作者目录](https://irma.math.unistra.fr/~bugeaud/publi.html) |
| 项目定义与输入 | dossier §2.1 和冻结 fibrekit 的本地副本已逐项比对，ACP 来源 pin 为 4548059e32dbbec29cc6bf597bea3591698a380c。W3 来源 pin 为 b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa。对 (R1) 的证明没有调用 V、A2、P1、L3、L4、SC、Theorem A、R(146)、Proposition H、Wronskian 或未核的 global extension。早先状态以原报告所处时点解读，新状态以本次冻结 frontier 为准。 |

**FINITE COMPUTATION。** 在共同 $9\times9$ torus，以 $p=7,19$、$c=(1,0)$、两个目标均为 0 计算，每个 fibre 的点数分别为 27、9，交集有 3 点，并集 33 点，剩余 48 点。目标固定后的两项质量和为 $36/81$。$p=7$ 的本原 fibre 对 $z=0$ 的点数为 3，而 $z=1,\ldots,6$ 各为 1，这个例子区分了“有同一个最大化目标”与“任意目标都给取等”。另对 $p=19,\ c=(0,0),\ z=2$ 直接得本原 5 点、模 3 投影 4 点。此处的全部数量均在完整 torus 上直接计数，核验器给出定义。

| 风险 | 审查决定 |
|---|---|
| P-z0 | VERIFIED。零目标显式计数，而且它实现 top-3 全部倒数阶质量。 |
| P-proj、低位条件概率 | VERIFIED。推导中只用本原 torus 的均匀质量和全体原像的平均。无 projection、lift section、固定 fibre 上的未证转移。 |
| fixed targets、四类一致性 | VERIFIED。每个 $p$ 单独选一次 $z_p$，固定于所有行和低位状态。上界对四类统一；取等及正的全子族下界有明确的同一类和同一零目标。 |
| common avoider 与 single-class converse | VERIFIED。加和是各 fibre 质量之和，一般有重叠。报告未由质量和推出任意给定目标向量有共同避点，也未由单类 covering 推出 pretend zero。实现最大和的全零向量有 §2 单独给出的避点。 |
| effectivity、闭合路线、审查独立性 | VERIFIED。有限证书、无限子族的解析余量、全轮未知余项分别列明。未借已冻结或未审命题封闭全局；未进入 held §10、重型 replay 或其他槽位，未咨询其他 referee。 |

**PROVED · 裁定。** 候选实际使用的数学步骤以上均为 VERIFIED；没有导致主定理改写的 FIXABLE、FALSE 或 UNJUSTIFIED 步骤。把 $40/\lambda$ 移给全轮的替代命题为 FALSE，§7 给出一个实际素数；候选没有作此断言。以现有固定窗口宣称已经得出一般全轮有效总量属于 UNJUSTIFIED 的加强。最危险处选 §6 的异号碰撞排除；§4 的 CRT 误差是另一处独立核实的常数风险。

## 10. 复算范围、来源与时间

**FINITE COMPUTATION。** 独立代码附于下节，也以单独的 Python 文件交付。只需 Python 3.9+ 标准库。以下命令中最后一个参数可省略；指定随本任务上传的 fibrekit 才同时执行与其定义的交叉检测。

~~~sh
python3 -IS W4-R03-S4-verify.py 'fibrekit(20261207-152114).py'
~~~

| 独立检查 | 实际输入与结果 |
|---|---|
| 幂与素性 | §8 的 217 对、154 个不同候选整数，准确命中 3 个。13 个纯幂候选由 Fermat 反证判合。172 个指数的 344 个 nonidentity 全部通过。计算 (7) 类上端、增长上端、并集上端均为 exact Fraction。 |
| 两种筛的平方型 | 用 $M_{de}=g([d,e])$，直接求解 $M x=e_1$，核对 $x_1=G$，归一化权重 $w=x/G$。在 $(A_0,z)=(2,1),(6,5),(10,13),(14,21),(30,23)$，两种 $\nu$，$L=1,2,7,29,128,628$，共 60 组。每组检查实计素数数、完整平方和与双侧 remainder。小表刻意独立选择 $z,L$，检查的是更原始的恒等式与误差。另在 19 个小截止（覆盖 2、3、4、5、6 的四次幂边界及邻点）和步长 1、2、3、6 上做 114 组合法 $z=L^{1/4}$ 检验，涵盖单式的奇步长、$G$ 的下界及小素数补项。$L=256$ 时，单式步长 1 漏在筛阈内的素数为 2、3；双式步长 2 的小素数对为 $(2,5),(3,7)$。使用有理级数包住对数核对最终常数。 |
| Native fibres | 对 $7,11,19,31,43,59,163,271$ 八素数、四个 parity 类及每个 $z$ 共 2416 个 $(p,c,z)$ 计数，与冻结 fibrekit 一致。验证最大质量包络、零项与非零 Jacobi 界。$p=59$ 各类零 fibre 为空，最大点数 15、周期 $29\times29$。 |
| Primitive | 以小 gcd 的因子直接求阶，在 $(1,1),(3,3),(9,9),(3,9),(9,3),(15,27),(27,15),(81,27),(27,27)$ 得 $8,7,19,1,1,271,1,163,109$。$Q_1,\ldots,Q_4=7,19,109,163$；109 非惰性。 |
| Signed packing | $p=163,\ r=4,\ H=81$。采用分母 5 的全部 125 个三维平移，每个平移所有格点的带符号群像均不同。格点数最少 20、最多 39，网格平均 $3517/125$；通过放大凸体的独立格点计数复核这个平均。连续平移均值来自 (R3)，为 $80/3$，不同于有限网格平均。 |
| 作用域反控制 | $\lambda=2^{31}$ 的单素数余项、模 7 的符号边界、共同 torus 的 27/9/3/33 计数，以及模 19 的 5/4 投影见 §§6–9。 |

另将作者报告内嵌的标准库程序原样取出，以本次随附的 fibrekit 运行，程序 PASS，作者程序报告本次运行的 wall time 为 **0.329803 秒**，包括启动的外部计时为 **0.406988 秒**。独立验证器的单次实测为 **0.372697 秒 wall、0.372694 秒 CPU**。这些是本次的 bounded checks。冻结 R02-X06 的既有回执仅认作以前的有限证据，其时间不计入本审查。

输入身份：本次 assembled prompt 的 SHA-256 为 22c39fce8b08e9fa14d2699c38e6359717e74ae106bed83f9120d3289bc4376e，待审报告为 9fe0163c23ac93443c1bfef81d97fbb709ec4a491528c3ef24277257d4218cc8，卡片为 3ca2e0bce284a6e8343f7b3cf87f1f040e33b06c5cbcf04b7a619d411e4bff27，fibrekit 为 ba5c91c8971d28ef3ff61d6d151133a4f4c2791ae86955a75363bb2b38c7e674。独立代码使用不同枚举顺序、另找的素性证人、线性方程求权重与有理端点交叉核算。单独提交的候选卡与报告末尾的候选卡逐字比对一致。独立核验器 SHA-256 为 1dd439156a02aaab6126812532590dc201f82b5f50b634564726ac2ceb754a21。本次仅核对所引文献，没有对外联络或 GitHub 写入。

可观察审查墙钟自 2026-12-07 15:22:23 UTC（首次读钟，已打开冻结输入）至 15:39:34 UTC（报告封存前）为 17 分 11 秒。此次未达到请求的 90 分钟。平台可读墙钟和程序计时，不能独立认证逐分钟净数学思考时间；未遇到可证实的硬性会话时限。原作者的 90 分 6 秒属于原任务。本文在完成冻结审查和有限反控制后结束，没有用等待或扩大扫描补时。

## 11. 随文可运行的独立核验器

~~~python
#!/usr/bin/env python3
"""Scoped independent W4-R03-S4 verifier. Standard library, Python >= 3.9.
Usage: python3 -IS W4-R03-S4-verify.py [path/to/fibrekit.py]
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, gcd, isqrt, lcm, prod
from pathlib import Path
import runpy
import sys
from time import perf_counter, process_time


def factors(n):
    ans = {}
    q = 2
    while q*q <= n:
        while n % q == 0:
            n //= q
            ans[q] = ans.get(q, 0) + 1
        q += 1
    if n > 1:
        ans[n] = 1
    return ans


def small_prime(n):
    return n >= 2 and all(n % q for q in range(2, isqrt(n)+1))


def tripling_level(t, p, max_level):
    """Smallest i <= max_level with t^(3^i)=1. p may be composite."""
    x = t % p
    for i in range(max_level+1):
        if x == 1:
            return i
        x = (x*x % p)*x % p
    return None


def window():
    hits, counts = [], Counter()
    # Reverse the nesting of the candidate generation. isqrt three times is
    # the exact integer eighth root. Stop at the frozen k=30.
    cap = isqrt(isqrt(isqrt(3**30)))
    mods = set()
    pairs = 0
    for m in range(1, cap+1, 2):
        for k in range(1, 31):
            h = 3**k
            p = 1 + 2*m*h
            if h < m**8 or p <= 10**7:
                continue
            pairs += 1
            mods.add(p)
            levels = tuple(tripling_level(t, p, k) for t in (9,25))
            counts[tuple(i is not None for i in levels)] += 1
            if None in levels or max(levels) != k:
                continue
            # A separate primality witness, searched independently of 9,25.
            # If q | p is prime, g^(h/3) has exact order 3 modulo q,
            # hence g has order h modulo q, so q >= h+1 > sqrt(p).
            for g in range(2, 65):
                u = pow(g, h//3, p)
                if pow(u,3,p) == 1 and gcd(u-1,p) == 1:
                    break
            else:
                raise AssertionError(("missing primality witness",p))
            assert (h+1)**2 > p
            hits.append((p,m,k,*levels,g))
    assert pairs == 217 and max(mods)==25118718115547179
    assert counts == {(False,False):211,(True,False):2,(False,True):1,(True,True):3}
    assert [z[:5] for z in hits] == [
        (86093443,1,16,16,16),(258280327,1,17,15,17),(411782264189299,1,30,30,30)]
    assert pow(9,3**15,86093443)==pow(25,3**15,86093443)==56412582
    pure_misses = [2*3**r+1 for r in range(15,31) if r not in (16,17,30)]
    assert all(pow(2,p-1,p)!=1 for p in pure_misses)
    # Generate allowed exponent classes from modular arithmetic, independently
    # of any list of residues in the report.
    admissible = {i for i in range(12) if gcd(2*3**i+1,35)==1}
    exp_list = [i for i in range(31,289) if i%12 in admissible]
    assert len(exp_list)==172
    for r in exp_list:
        p = 2*3**r+1
        last_excluded = (8*r-1)//9
        assert 9*last_excluded < 8*r <= 9*(last_excluded+1)
        for t in (9,25):
            assert pow(t,3**last_excluded,p)!=1
    first = lambda n: sorted(n+1 + ((i-n-1)%12) for i in admissible)
    lower = sum(F(1,3**item[2]) for item in hits)
    unit_upper = lower + sum(F(1,3**i) for i in first(30))/(1-F(1,3**12))
    assert 3**31 < 71**8 and 3*6**8 < 7**8
    grow_upper = lower + F(1,2*3**31)*(F(1,1-F(1,3))+F(71,1-F(7,18)))
    union_upper = grow_upper + sum(F(1,10*(i-6)**2) for i in first(288))
    assert lower==F(6377293,205891132094649)
    assert unit_upper == F(282429056503,9118231936698355380)
    assert unit_upper-lower == F(21529,27354695810095066140)
    assert grow_upper-lower == F(863,9059209812164556)
    assert grow_upper == F(280601755,9059209812164556)
    assert union_upper < F(1,100000)
    assert (10**7-1)**3>30**3*2**55
    assert F(36,275)+F(1,100000)<F(131,1000)
    print("window pairs, distinct candidates, flags",pairs,len(mods),dict(counts))
    print("order certificates (p,m,k,i9,i25,witness)",hits)
    print("pure composites, checked exponents",len(pure_misses),len(exp_list))
    print("starts after 30 and 288",first(30),first(288))
    print("endpoints",lower,unit_upper,grow_upper,union_upper)
    print("union strict margin",F(1,100000)-union_upper)


def linear_solve(mat, target):
    # Exact Gauss-Jordan elimination; no precomputed sieve weights.
    n = len(target)
    rows = [list(row)+[v] for row,v in zip(mat,target)]
    for i in range(n):
        k = next(k for k in range(i,n) if rows[k][i])
        rows[i],rows[k]=rows[k],rows[i]
        pivot = rows[i][i]
        rows[i] = [x/pivot for x in rows[i]]
        for k in range(n):
            if k != i and rows[k][i]:
                a = rows[k][i]
                rows[k] = [v-a*w for v,w in zip(rows[k],rows[i])]
    return [row[-1] for row in rows]


def sieve():
    checked = 0
    for A,z in ((2,1),(6,5),(10,13),(14,21),(30,23)):
        ds = [d for d in range(1,z+1) if gcd(A,d)==1 and
              all(ex==1 for ex in factors(d).values())]
        for nu in (1,2):
            def val(n):
                return F(nu**len(factors(n)),n)
            matrix = [[val(lcm(d,e)) for e in ds] for d in ds]
            dual = linear_solve(matrix,[F(d==1) for d in ds])
            G = sum(prod(F(nu,q-nu) for q in factors(d)) for d in ds)
            assert G==dual[0]
            weights = [a/G for a in dual]
            assert weights[0]==1 and max(map(abs,weights))==1
            loss = sum(nu**len(factors(d)) for d in ds)**2
            for L in (1,2,7,29,128,628):
                weighted,actual = 0,0
                for n in range(1,L+1):
                    v = 1+A*n
                    relevant = v if nu==1 else v*n
                    weighted += sum(w for d,w in zip(ds,weights) if relevant%d==0)**2
                    actual += (v>z and small_prime(v) and
                               (nu==1 or (n>z and small_prime(n))))
                assert actual<=weighted and abs(weighted-L/G)<=loss
                checked += 1
    # A=6, L=628, z=L^(1/4)>=5. A single least common multiple already
    # violates an erroneous "1 per modulus" error for the two-form case.
    A,q,L=6,5,628
    roots=[x for x in range(q) if x*(1+A*x)%q==0]
    count=sum(n%q in roots for n in range(1,L+1))
    err=count-F(L*len(roots),q)
    assert roots==[0,4] and err==-F(6,5)
    print("rational sieve table/cutoff tests",checked,"CRT witness",roots,count,err)


def orbit(t,p):
    x=1
    out=[]
    while True:
        out.append(x)
        x=x*t%p
        if x==1:
            return out


def local(ref):
    checked=0
    for p in [7,11,19,31,43,59,163,271]:
        assert small_prime(p) and p%4==3
        a,b=orbit(9,p),orbit(25,p)
        H,D=max(len(a),len(b)),lcm(len(a),len(b))
        if ref:
            assert tuple(map(len,(a,b)))==ref["periods"](p)
        for c in product(range(2),repeat=2):
            counts=Counter((3**c[0]*x+5**c[1]*y)%p for x,y in product(a,b))
            sign=pow(3**c[0]*5**c[1],(p-1)//2,p)
            assert F(counts[0],len(a)*len(b))==F(int(sign==p-1),D)
            assert max(counts.values())<=min(len(a),len(b))
            i,j=(p-1)//len(a),(p-1)//len(b)
            u=i+j+gcd(i,j)-3
            v=i*j-1-u
            excess=max(0,max(counts[z] for z in range(1,p))*i*j-(p-2+u))
            assert excess**2<=p*v*v
            if max(factors(D))==3 and c==(1,0):
                assert F(counts[0],len(a)*len(b))==F(1,H)
            if p==7 and c==(1,0):
                assert [counts[z] for z in range(p)]==[3,1,1,1,1,1,1]
            if p==59:
                assert counts[0]==0 and max(counts.values())==15
            if ref:
                assert ref["fibre_counts"](p,c)==[counts[z] for z in range(p)]
            checked+=p
    print("native counts (p,c,z)",checked,"fibrekit cross-check",bool(ref))


def primitive():
    cases=[(1,1),(3,3),(9,9),(3,9),(9,3),(15,27),(27,15),(81,27),(27,27)]
    values=[]
    for a,b in cases:
        n=gcd(9**a-1,25**b-1)
        # Directly factor these small gcds and independently select exact orders.
        powers=factors(n)
        bucket=prod(q**e for q,e in powers.items()
                    if (q==2 and (a,b)==(1,1)) or
                    (q>2 and (len(orbit(9,q)),len(orbit(25,q)))==(a,b)))
        values.append(bucket)
    assert values==[8,7,19,1,1,271,1,163,109]
    old=8
    quotients=[]
    for k in range(1,5):
        h=3**k
        n=gcd(9**h-1,25**h-1)
        quotients.append(n//old)
        assert n%old==0 and gcd(n//old,old)==1
        old=n
    assert quotients==[7,19,109,163]
    print("exact-order buckets",values,"new factors",quotients)


def packing():
    assert sum(F(comb(3,i),factorial(i)*factorial(3-i)) for i in range(4))/8==F(5,12)
    # Enumerate all 125 translations on the denominator-five grid.
    # Double-count the counts by enumerating points in the dilated body.
    p,r,H=163,4,81
    signed=[next(g for g in (t,-t) if pow(g,H,p)==1) for t in (2,3,5)]
    def inside(point):
        coords=[x*w for x,w in zip(point,(4,6,9))]
        return max(sum(max(v,0) for v in coords),sum(max(-v,0) for v in coords))<=3*r*5
    hist=Counter()
    for shift in product(range(5),repeat=3):
        residues=set()
        for z in product(range(-4,5),repeat=3):
            if inside([5*x-y for x,y in zip(z,shift)]):
                g=prod(pow(s,i,p) for s,i in zip(signed,z))%p
                assert g not in residues
                residues.add(g)
        assert len(residues)<=H
        hist[len(residues)]+=1
    radial_count=sum(inside(z) for z in product(range(-15,16),repeat=3))
    assert radial_count==sum(n*mult for n,mult in hist.items())
    assert F(5*r**3,12)<=H
    print("translated packing at 163: min/max/mean",min(hist),max(hist),F(radial_count,125))


def strict_scope():
    # For K=0,J=1 and lambda=2^31, the very first named outside prime
    # belongs to the residual. Literal checks of (*), without a full scan.
    p=86093443
    H=b=3**16
    j=H.bit_length()-1
    scale=2**31
    L=1+j.bit_length()
    T=scale*(j+1)*L**2
    assert (p-1)//(2*H)==1 and j==25 and L==6
    # The exact parameter where this prime first enters the remainder.
    first_scale=H//((j+1)*L**2)+1
    assert first_scale==45991
    assert (first_scale-1)*936==43046640 < H < first_scale*936==43047576
    assert 2**j < 32*first_scale*L**2
    assert 2**j < 2*first_scale*(j+1)**2  # P_j>=2 from q=3.
    assert H*(p.bit_length()-1) < b*first_scale*936
    assert first_scale >=16
    assert T>H and H*(p.bit_length()-1)<b*T
    assert 2**j < scale*(j+1)**2  # W <= 2^j/(lambda*(j+1)^2) < 1.
    assert 2**j < 32*scale*L**2   # U=0.
    assert 16 <= scale and F(40,scale)<F(1,H)
    assert (j+1)*L**2 <= H  # with lambda=1 it fails the first condition.
    # Keeping only A,B < p fails for the signed generators 2 and 5 at p=7.
    assert 2 == (-5)%7 and 2+5==7
    # Two honest fixed zero fibres on the common 9x9 torus.
    sets=[{(a,b) for a,b in product(range(9),repeat=2)
           if (3*pow(9,a,q)+pow(25,b,q))%q==0} for q in (7,19)]
    seven,nineteen=sets
    assert (len(seven),len(nineteen),len(seven&nineteen),len(seven|nineteen))==(27,9,3,33)
    assert (0,0) not in seven|nineteen
    fibre={(a,b) for a,b in product(range(9),repeat=2)
           if (pow(9,a,19)+pow(25,b,19))%19==2}
    assert len(fibre)==5 and len({(a%3,b%3) for a,b in fibre})==4
    print("residual witness",p,scale,F(40,scale),F(1,H))
    print("common torus sizes 27/9/3/33; signed boundary 2+5=7; projection 5/4")

def log_bounds(n):
    """Rational enclosures from log(y)=2*atanh((y-1)/(y+1)), 1<=y<=2."""
    def normalized(y):
        t=(y-1)/(y+1)
        pieces=10
        lower=2*sum(t**(2*i+1)/(2*i+1) for i in range(pieces))
        error=2*t**(2*pieces+1)/((2*pieces+1)*(1-t*t))
        return lower,lower+error
    k=n.bit_length()-1
    lo2,hi2=normalized(F(2))
    lo,hi=normalized(F(n,2**k))
    return k*lo2+lo,k*hi2+hi


def legal_sieve_edges():
    # Integer changes in floor(L^(1/4)), odd steps for the single form,
    # and the small primes omitted by the main square.
    cases=0
    for L in (1,2,3,15,16,17,80,81,82,255,256,257,624,625,626,628,1295,1296,1297):
        z=isqrt(isqrt(L))
        assert z**4<=L<(z+1)**4
        _,hi=log_bounds(L)
        for A in (1,2,3,6):
            C=prod((F(q,q-1) for q in factors(A)),start=F(1))
            ds=[d for d in range(1,z+1) if gcd(d,A)==1 and
                all(e==1 for e in factors(d).values())]
            for nu in ((1,2) if A%2==0 else (1,)):
                G=sum(prod((F(nu,q-nu) for q in factors(d)),start=F(1)) for d in ds)
                if nu==1:
                    assert C*G>=sum(F(1,n) for n in range(1,z+1))
                    total=sum(small_prime(1+A*n) for n in range(1,L+1))
                    low=sum(1+A*n<=z and small_prime(1+A*n) for n in range(1,L+1))
                    price=8*C+(2 if A+1>z else 4)
                else:
                    U=isqrt(z)
                    assert G>=sum(F(1,n) for n in range(1,U+1) if gcd(n,A)==1)**2
                    total=sum(small_prime(n) and small_prime(1+A*n) for n in range(1,L+1))
                    low=sum(small_prime(n) and small_prime(1+A*n) for n in range(1,z+1))
                    price=256*C*C+160
                assert low<=z
                assert total*(1+hi)**nu<=price*L
                if (A,L,nu)==(1,256,1):
                    assert low==2  # 2 and 3.
                if (A,L,nu)==(2,256,2):
                    assert low==2  # (2,5) and (3,7).
                cases+=1
    print("legal cutoff and small-prime boundary tests",cases)


if __name__=="__main__":
    start,cpu=perf_counter(),process_time()
    ref=runpy.run_path(str(Path(sys.argv[1]))) if len(sys.argv)>1 else None
    window()
    sieve()
    local(ref)
    primitive()
    packing()
    strict_scope()
    legal_sieve_edges()
    print("PASS; wall_s=%.6f cpu_s=%.6f"%(perf_counter()-start,process_time()-cpu))
~~~

=== REFEREE CARD ===
Claim ID / target: W4-R02-S2 / D-ARITH
Referee number: 1 of 2 (W4-R03-S4)
Verdict: ACCEPT
Corrected statement (if any): 无。接受候选式 (1) 对所有指定有限 V 的删项预算；K=0、J=1、固定 λ 时已剔除部分有可算收敛模数。top=3、c=(1,0) 时固定 z_p=0 同时实现 1/H_p。X=10⁷ 之外整个 m⁸≤H 子族质量位于 [6377293/205891132094649, 280601755/9059209812164556]；并入全部 p=2·3ʳ+1 后仍小于 10⁻⁵。
Most dangerous step: Signed packing 要同时排除 A≡B 和 A≡−B (mod p)。在同一平移内控制差向量的正负两部，得 A,B≤(p−1)/2；唯一分解排除 A=B，且 0<A+B≤p−1 排除异号碰撞。
Steps marked FALSE or UNJUSTIFIED (list): 候选证明内无。将删项预算 40/λ 当作全轮预算的加强为 FALSE，p=86093443、λ=2³¹ 即反例。一般剩余 Z 的有效总上界为 UNRESOLVED。
Numerical tests run (what, result): 217 个 (k,m) 对对应 154 个不同整数，3 个准确阶命中；13 个纯幂合数，172 个指数的 344 项 nonidentity，所有有理端点均通过。另通过 60 组有理平方筛检验、114 组合法阈值检验、2416 个原生目标计数、9 个有序 primitive 桶、4 个新商、125 个 signed packing 平移及单素数余项反控制。作者内嵌程序亦重放 PASS。
Citations not verified: Bugeaud–Corvaja–Zannier (Math. Z. 243, 79–84) 的定理全文与起点措辞未核，仅出版信息已核；本裁决未使用它。BBMST Definition 3.1/Lemma 3.2 和 Pomerance–Shparlinski Theorem 3 已核原文。
=== END CARD ===
