# 同时使用完整命中数、比值约束和多陪集

## 1. 按两个半指数的乘积计价（P-GRH-33 · PROVED）

用 [CENTER §1](CENTER.md) 的记号。设 $p\ge11$ 惰性，$z_p\ne0$，两轴同一组固定 parity 和同一个固定目标。$n=(h,g),\ k=D/n,\ C=M/D$，$q=P^+(D),\ \rho=q^{v_q(n)}$。写
$$
    L=AB/\sqrt M,\qquad Z=\min\{A,Z'_1,\,1/2+L\sqrt{p/M}\}.
$$
这里 $L$ 只在本篇表示这个实数，$Z'_1$ 用 [PAIRS (101)](PAIRS.md)，也可直接删去这一项。任取 $d\mid r,\ v=(d,n),\ w=v/n$，令 $\eta_{p,d}$ 为两轴给定模 $d$ 余数时的完整条件比例。定义
$$
  W_p(d)=d^{-1}\int(D\eta_{p,d})^2\,d\mu,\qquad
  V_p(d)=W_p(d)-\frac{(E_p/n)^2}d .
$$
$\mu$ 为原 Haar。则
$$
 \begin{split}
 B_*&=\frac{CZ}{\rho}+
                \min\left(\frac{\rho L^2}C,L\sqrt Z\right),\\
 C^2 V_p(d)&\le\max\left(B_*,25 L\sqrt Z\right),\\
 C^2 W_p(d)&\le\min\left\{
       Z J_1,\quad Z^2/d+(p/M)L^2 v,\quad
       \max\left(B_*,25L\sqrt Z+Z^2/d\right)
                                  \right\}.
 \end{split}                                                       \tag{128}
$$
其中 $J_1$ 是 [PRICE §1](PRICE.md) 的条件最大值系数。特别有下列全部低位同时成立的严格界。
$$
 \boxed{\begin{array}{c|c|c}
     L\text{ 上界}& C W_p(d)\text{ 上界}
                           & q\mid n \text{ 时 } C W_p(d)\text{ 上界}\\\hline
        1/100&.515&.265\\
        1/30&.72&.72\\
        1/20&1&1
 \end{array}}                                                      \tag{129}
$$
无 GRH 输入。这里 $AB$ 小的条件没有要求 $k$ 一致有界。例如 $C=1$ 时允许 $k$ 达到 $\sqrt M/20$。注意 $W_p(d)$ 和 PRICE 中用于分裂计数的 $W$ 不同。

### 1.1 三个不等式

有 $L^2=C^3 k^2/D,\ E_p/n\le Z/C$，后者即 CENTER (104) 配合 $M=CD$。保留 (106) 中的两个界，第一式直接用未减去中心的异点对上界，得
$$
  C^2 W_p(d)\le CZ w+C^2k/d\le CZ w+L^2/(C w),\qquad
  C^2 V_p(d)\le (p/M)L^2 v .
$$
另有 $C^2 W_p(d)\le ZJ_1$，用 PRICE §1.3 的完整质量与条件最大值相乘。

再用 [P225 (C2)](../n-tail-20261213/COSETS.md)。对两个乘法子群大小 $x,y\mid p-1$，同一个非零和，任意互异有序陪集对上的命中数 $N_i$ 总和为 $E$ 时，该式给 $\sum N_i^2\le2(1+4xy/p)E+20\sqrt{xyE}$。此处取 CENTER §1.1 的 $dv$ 格，$xy=Dn/(dv),\ E=E_p$。关键是保留完整 $E_p$ 而非在此改成短轴长度。代入 $W_p(d)=v\sum N_i^2/n^2$ 得
$$
 C^2 W_p(d)
 \le 2CZ w+4Z/d+20L\sqrt{Z v/d}
 \le 2CZ w+4Z/d+20L\sqrt Z .                                     \tag{130}
$$
因 $D/p<1/(2C)$。这些不等式也允许 $E_p=0$。

### 1.2 在共同低位上换界

$0<w\le1/\rho$，因 $q\nmid d$。当 $w\ge L/(C\sqrt Z)$ 时，第一界右端是 $w$ 的凸函数，最大值在区间两端之一。左端为 $2L\sqrt Z$，右端等于 $B_*$，因为这时 $\rho L^2/C\le L\sqrt Z$。其余情形用 (130) 和第二界，得
$$
 C^2 V_p(d)\le 22 L\sqrt Z+\min\{4Z/d,(p/M)L^2 d\}
                       \le25 L\sqrt Z.
$$
最后用了 $p/M\le2.2$ 及几何平均。补回中心的平方并在第一种情形保留未减中心的原界，得 (128)。

在 (129) 中 $M\ge400$，故 $p/M\le2.0025$，$\sqrt{p/M}<1.416$。三行的 $Z$ 分别至多 $.5142,.5472,.571$，平方根小于 $.718,.74,.756$。在 $\rho=1$ 时 $B_*\le CZ+L^2/C$，在 $\rho>1$ 时 $B_*\le CZ/3+L\sqrt Z$。三行分别在 $d\ge5,3,9$ 时代入 (128) 最后一界，更小的奇数 $d$ 用 $Z^2/d+2.0025 L^2 d$，逐项有 (129)。

### 1.3 将新费用带回原历史

若取 $\gamma_p\ge\sup_{d\mid r} W_p(d)^{1/2}$，则 [CAPACITY §1.2](CAPACITY.md) 的共同阶质量可以使用 $\sum_{p:D_p=D}v_p\gamma_p$。这是由于同轮取 $d=(r_p,r_t)$，先使用 D-CRIT (4) 后在 Haar 上用 Cauchy 给出
$$
 D_pD_t\int\tau_p\tau_t\,d\mu\le d\,\gamma_p\gamma_t .
$$
故照旧用 $\mathcal E$。零目标取 $\gamma_p=1$，由 P26 (L1) 得出。没有对同一个低位选择新的目标，也没有改用其它历史。

### 1.4 自检

运行 `python3 -I -B -S code/low_projection.py`。有理比较检查 (129) 逐个范围。对 $11\le p\le140$ 的惰性素数核所有 parity 与非空非零目标。另在程序指定的 17 颗较大惰性素数上核 parity 10、目标 1，用两列剩余数排序相交得到完整解，再逐格计投影。共 33 颗、7905 个投影，13 个取凸函数界，7892 个取多陪集和方差；其中 74 个投影落在 $L\le1/100$ 内。
