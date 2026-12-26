# 从真实投影中分离完整周期均值

## 1. 两个均值和两项偏差（P-GRH-25 · PROVED）

在 [MOMENTS §1](MOMENTS.md) 的原 (12) 和同一个全体历史上，$U$ 为所有目标非零的一个任意有限子面板。记
$$
 n=(h,g),\quad k=D/n=(A/C)(B/C),\quad D=[h,g]=r q^a,\quad p=2CD+1 .
$$
$E_p$ 为完整 $h\times g$ 周期内的命中数。对每颗素数，给定一个上界
$$
     E_p/n\le b_p,\qquad
     b_p=\min\left(\frac{A}{C},\frac{Z'_1}{C},
                              \frac1{2C}+\frac{\sqrt p}{n}\right)
                                                                     \tag{104}
$$
可用，也可改取任何较大上界。$Z'_1$ 如 [PAIRS (101)](PAIRS.md)。第三个上界由 [P140 §1.1](../n-tail-20261213/MOMENT.md) 所引 [PINNED (R2)](../n-tail-20261213/PINNED.md) 取整前的方差证明得 $E_p\le hg/p+\sqrt p$，再用 $D/p<1/(2C)$。

按共同阶合并，定义三列非负量
$$
     B_D=\sum_{p:D_p=D} b_p,\qquad
     S_D=\sum_{p:D_p=D} \sqrt{k b_p},\qquad
     T_D=\sum_{p:D_p=D} (p k^3/D)^{1/4}.
$$
求和只含 $U$。对每个 $q$，同时遍历 $D,D'$ 的 top 均为 $q$ 的所有有序对，$D=rq^a,\ D'=s q^{a'},\ d=(r,s)$。则
$$
 \boxed{\begin{split}
 \mathcal N(U)^2
  \le\sum_{q,D,D'}\frac{\kappa_q I([r,s])}{D D'}\bigg[
     &B_D B_{D'}\\
    +&d
      \left(S_D\sqrt{\frac dD}+\frac{T_D}{D^{1/4}}\right)
      \left(S_{D'}\sqrt{\frac d{D'}}+\frac{T_{D'}}{(D')^{1/4}}\right)
                                          \bigg].
 \end{split}}                                                       \tag{105}
$$
(105) 不要求 $p$ 很大，不调用分裂假设。保留了自配对及所有跨窗项。均值项里省掉了共同低位 $d$；在偏差项中两端都要另付，第一项随 $d/D$、第二项随 $D$ 衰减。

### 1.1 证明

固定一颗标签和 $d\mid r$。按 Haar 读两轴模 $d$ 的值，记条件命中率为 $\eta_{p,d}$。由 P140 (L3)，令 $v=(d,n)$，将命中点按两轴的模 $(h,d),(g,d)$ 分入 $d v$ 格，数目为 $N_i$。写 $b=E_p/n$。则
$$
 \int D\eta_{p,d}=b,\qquad
 V_p(d)=d^{-1}\int(D\eta_{p,d}-b)^2
           =\frac v{n^2}\left(\sum_i N_i^2-\frac{E_p^2}{dv}\right).
$$
每一个格对应的陪集大小是 $x=h/(h,d),\ y=g/(g,d)$。从 P140 的比值和方差计数，所有格中异点对合计至多 $xy=Dn/(dv)$，所有格的偏差平方和至多 $p$。第二句先用所有陪集对的均值，之后把选中格的中心改为本组均值，平方和只能更小。于是
$$
  0\le V_p(d)\le\min\left(\frac{b v}n+\frac k d,\frac{p v}{n^2}\right)
         \le b_p k\frac dD+\left(\frac{p k^3}{D^2}\right)^{1/2}.   \tag{106}
$$
末式用 $v\le d$ 及 $\min(x,y)\le\sqrt{xy}$。这里 $V_p(d)$ 中的 $b$ 必须是真均值。

同轮的两颗素数 $p,t$ 可相同。先对非负函数 $\tau_p\tau_t$ 用 D-CRIT (4)，给出 $I([r,s])$ 倍的 Haar 上界。然后在 Haar 下用 $d=(r,s)$ 条件化，得到 $\int\eta_{p,d}\eta_{t,d}$，理由见 [PRICE §1.3](PRICE.md)。**此时**才可把均值拿出。Cauchy 给出
$$
 D D'\int\eta_{p,d}\eta_{t,d}
     \le b_p b_t+d\sqrt{V_p(d)V_t(d)} .
$$
由 (106) 开平方，用 $\sqrt{x+y}\le\sqrt x+\sqrt y$，再将每个 $D$ 的三列求和，得到 (105)。这个证明从未在偏置历史下减 Haar 均值，也不把非负核随意视作正定。

### 1.2 检查

本目录运行 `python3 -I -B -S code/center.py`。在 $p\le310$ 的惰性素数、四类 parity 上，$p\le120$ 取所有非空非零目标，以上取 $1,2,3$ 与原点之和中的非空非零目标。4733 个投影逐格核 (106)，取较小值时 4231 项用方差界，502 项用比值界。对目标 1 的非空标签另以完整模 $d$ 方格核 212 个有序异素数对和 127 个自对，其中 30 项的协方差严格为负。

## 2. 直接接在 $2^{38}$ 之后的整段上界（P-GRH-26 · PROVED）

任取以下一行。对 $M\ge2^j$、$C\le c_*$、$k=D/(h,g)\le k_*$ 的所有非零目标标签，原 (12) 的同一历史下，任意有限面板合计范数严格小于末列。其余标签和 targets 任意。各行是独立的选择，合并时可把每颗只归入一行后加范数。特别是前四行都可以直接接在 $p\le2^{38}$ 的新计算前缀右方。这里没有按窗数乘损失。

$$
\boxed{\begin{array}{c|c|c|c}
 j& k_*&c_*&\mathcal N\\\hline
 37&32&1&.0405\\
 37&16&3&.0566\\
 37&8&5&.0660\\
 37&5&7&.0723\\
 42&10&9&.0573\\
 48&32&9&.0404\\
 60&100&15&.0333
\end{array}}                                                       \tag{107}
$$
本节无需 GRH。使用小规模整数递推给无穷 Euler 和的严格上界。$c_*$ 只限定共同半指数，不要求两个阶都等于 $M$。

### 2.1 五列纯整数参数和

以下 $D,D'$ 遍历所有奇整数 $>1$，不检查素性或两阶的可能性。写 $D=q^a r,D'=q^{a'}s$，仍限同一 top，$d=(r,s)$。令
$$
\begin{split}
 G(l)&=\sum_q\kappa_q\left(\sum_{D\ge 2^l:\,P^+(D)=q}
                          \frac{I(r)}D\right)^2,\\
 P_{\alpha,\beta,\lambda}(l)
    &=\sum_{\substack{q,D,D'\\DD'\ge 2^{2l}}}
        \frac{\kappa_q I([r,s]) d^\lambda}{D^\alpha(D')^\beta}.
\end{split}                                                        \tag{108}
$$
从左到右的五列依次为 $G$、$P_{3/2,3/2,2}$、$P_{3/2,5/4,3/2}$、$P_{5/4,5/4,1}$ 和 $P_{1,1,1}$。以 $P_{SS},P_{ST},P_{TT},P_0$ 记后四列。$P_0$ 仅作保留原始同轮核的对照，未计入 (107)。例如
$$
 (G,P_{SS},P_{ST},P_{TT},P_0)(37)
    <(.005509,.000005381,.000000522,.000000321,.946).
$$

具体应用时，对 $1\le c\le c_*$ 的奇数取
$$
 l_c=j-\lceil\log_2 c\rceil,\quad
 b_c=\frac1{2c}+ k_*\sqrt{\frac{2c+1}{2^{l_c}}},\quad
 S_c^*=\sqrt{k_* b_c},\qquad T_c^*=((2c+1)k_*^3)^{1/4}.
$$
给定 $D,C=c$ 至多一颗 $p=2cD+1$，$D\ge2^{l_c}$。所以这三个系数支配 (104) 及 (105) 中本颗的三列。在均值项中取 $I([r,s])\le I(r)I(s)$，**只对分离后的 $q$ 之和**用 Cauchy。偏差项用 $l=\lfloor(l_c+l_{c'})/2\rfloor$。于是平方范数至多下式（$c,c'$ 均取上述奇数）。
$$
 \begin{split}
 \left(\sum_c b_c\sqrt{G(l_c)}\right)^2+
  \sum_{c,c'}\big[
      S_c^* S_{c'}^* P_{SS}(l)
   +2 S_c^* T_{c'}^* P_{ST}(l)
   + T_c^* T_{c'}^* P_{TT}(l)\big].
 \end{split}                                                       \tag{109}
$$
第一行参数给出的两个加数依次小于 $.001377851$ 与 $.000260447$。没有对带 $I([r,s])$ 的均值核使用正定性。

### 2.2 有限部分的向上递推

$G$ 取 $Q=30000000,\ u=64$，其余取 $Q=2000000,\ u=32$。对 $3\le\ell\le Q$ 的奇素数，置 $b=\lceil u\log_2\ell\rceil$，用 $\ell^u$ 的二进长度精确求出，因为奇数不是 2 的正幂。将每个 $\ell$ 的出现记为 $b$ 个单位。达到实际对数下限的一定也达到离散下限。

用数组 $t_i$ 记录已处理低位的权总和，限离散大小至少 $i$，$i\le0$ 一律取 $t_0$。初始 $t_0=1,\ t_i=0$（$i>0$）。对 $0<z<1$ 定义
$$
   (H_{z,b}t)_i=\sum_{e\ge1}z^e t_{i-eb}.
$$
故 $w=H_{z,b}t$ 用 $w_0=t_0z/(1-z),\ w_i=z(t_{i-b}+w_{i-b})$ 计算。每次先当 $\ell=q$ 收 top，再将它吸收为低位。记 $I_\ell=I(\ell)$。

* $G$ 取 $z=1/\ell$，此 top 贡献 $\kappa_\ell w_{ul}^2$。更新为 $t+I_\ell w$。
* $P$ 取 $x=\ell^{-\alpha},\ y=\ell^{-\beta},\ z=\ell^{-(\alpha+\beta-\lambda)}$。此 top 贡献 $\kappa_\ell (H_{y,b}H_{x,b}t)_{2ul}$，因为两个 top 幂都要正，且 $d$ 不包括 top。更新时令 $U=t+H_{x,b}t+H_{y,b}t$，取
$$
                   t+I_\ell(U-t+H_{z,2b}U).
$$
这按两个指数的最小值及剩余单边指数分解，局部 $I_\ell$ 最多一次。$U-t$ 由两个正项计算，没有把上界作差。

所有递推值向上取整至固定单位。五列单位依次为 $2^{-52},2^{-50},2^{-52},2^{-52},2^{-36}$。$G$ 中 $z$ 精确，$P$ 中各比值 $\ell^{-k/4}$ 放大至
$$
       (1+\lfloor (2^{224}/\ell^k)^{1/4}\rfloor)\,2^{-56}.
$$
内层先下取整再取整数四次根不改变结果。每个比值至多 $1/2$。top 的各列乘 3 后再按相应单位（$G$ 用平方单位）计算整数和。至 $l=80$ 只需存到 $80u$ 或 $160u$。

**整数范围。** 各数组随下标不增，由正递推和向上取整保持。$G$ 的每步检查 $t_0<2^{61}$（此处按定点整数），$w_0\le 2^{60}$，top 平方乘 4 后至多 $2^{122}$，累加用无符号 128 位且断言未回绕。其余列检查 $t_0<2^{60}$，几何递推输出不超过输入的首项，故 $U_0<3\cdot2^{60}$。乘比值分子前的两数之和小于 $2^{63}$，乘积和上取整偏移均在 128 位内。更新还检查 $H_x t+H_y t+H_zU$ 的首项小于 $2^{61}$。每列 top 数少于 $3\cdot10^7$，每步贡献小于 $2^{62}$。

### 2.3 上限以后的全部 top

暂去掉 (108) 的大小限制，设 $F$ 是 §2.2 处理完 $Q$ 后 $t_0$ 的数值上界，$G$ 列改用该上界的平方。以下 $x=\log Q,\ \theta(z)=\sum_{\ell\le z}\log\ell$。按五列顺序取
$$
\begin{array}{c|c|c|c}
  &\nu&h&c\\\hline
 G&2&4&0\\
 SS&3&2&8/\sqrt Q\\
 ST&11/4&0&4/\sqrt Q+16/Q^{1/4}\\
 TT&5/2&0&4/\sqrt Q+16/Q^{1/4}\\
 0&2&6&0
\end{array}
$$
对 $q>Q$，单个 top 的贡献至多
$$
   \frac{F\exp(3.11h/x+18/Q+c)}{(1-1/Q)^2}
           \frac{(\log q/x)^h}{q^\nu}.                            \tag{110}
$$
确实，$P$ 列中 $\ell>Q$ 时 $x_\ell=\ell^{-\alpha},y_\ell=\ell^{-\beta},z_\ell=\ell^{-(\alpha+\beta-\lambda)}$ 都不超过 $1/\ell$。局部因子为
$$
  1+2\left(\frac{1+x_\ell/(1-x_\ell)+y_\ell/(1-y_\ell)}{1-z_\ell}-1\right).
$$
对数至多 $2(x_\ell+y_\ell+z_\ell)(1+3/\ell)$。$G$ 列的局部对数 $2\log(1+2/(\ell-1))\le 4/\ell+8/\ell^2$。保留 $1/\ell$ 的系数 $h$，用 [EARLY (66)](EARLY.md) 及 (65) 得 $h\log(\log q/x)+3.11h/x$。二次误差至多 $18/Q$。其余幂在所有整数上用积分，$2\sum_{m>Q}m^{-3/2}\le4/\sqrt Q,\ 2\sum_{m>Q} m^{-5/4}\le8/Q^{1/4}$。最后将 top 的两个几何和乘入，得到 (110)。

置 $m=\max(h-1,0)$，$r_0=\nu-1$。用 $\theta(z)\le1.6z$ 及 $\theta(Q)\ge.6Q$（EARLY §2.2），对递减的 $(\log z)^m z^{-\nu}$ 分部求和，在 $h=0$ 时另用 $1/\log q\le1/x$。于是 (110) 右端最后一项在全部 $q>Q$ 上之和至多
$$
 \frac{1}{Q^{r_0}x}\left[
   1+\frac{1.6}{r_0}\sum_{i=0}^m
      \frac{m!}{(m-i)!(r_0x)^i}\right].
$$
常数 1 是下端的 $1.6-.6$。五列未计算尾部的上界依次小于
$$
   .000118118,\quad 1.290\cdot10^{-11},\quad 5.936\cdot10^{-11},
                 \quad 2.329\cdot10^{-9},\quad .094738 .
$$

### 2.4 重放

本目录运行 `bash code/center_tables.sh`（g++、GMP 与 Python 标准库）。两份完整收据见 [independent30](code/receipts/independent30.csv)、[concentrated](code/receipts/concentrated.csv)，表头依次含 $Q,u,l_{\max}$、处理的奇素数数、每列单位的倒数及最终 $t_0$ 的定点整数。程序按上述规则再运行一次作逐字节对照。`code/center_tables.py` 以有理数外包尾界、根式和 (109)，核 (107)。另以 $Q=61,u=9$ 独立重算首项与 90 格，并对 $q\le13$、top 幂指数 1,2、低位指数 0,1,2 的 29524 个有序对作正项下界核对。
