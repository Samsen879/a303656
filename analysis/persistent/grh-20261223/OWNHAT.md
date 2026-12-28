# 附加列先求和，再与共同列一起求和

## 1. 一个因子只用一次的筛（P-GRH-32 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [WEIGHTEDSIEVE §§1–4](WEIGHTEDSIEVE.md) 的全部范围和 [PAIRGUARD §§1–3](PAIRGUARD.md) 的支撑、(1300) 的期望。只在 (1293)、(1299)、(1382) 用第一族 $(1,1,1),(f,1,1)$，其中奇导子 $f\mid m_s[d,e], f\le255255\cdot2^{2h}$，$h=14,18,24,28$，素因子 $\le2^{17}$，$d,e\in\mathcal D_{2^h}$。若用 (1447)，仍须另付 (1446)，按 WEIGHTEDSIEVE §1 使用两族 $(qd,q,1),(qd,1,q)$ 和第一族 $(1,1,1)$，只在 $k>8b_0$ 的格上改权。取 $J=226,236,246,256$，$5\le y\le9$，$18\cdot8\le k\le48\cdot8$。以下按固定 parity 和每个 $s$ 计算。各支取最大时须同时上界所有所用因子。

令 $n(D)=N_{2^{17}}(D,Y)/H$ 用 (1313) 或 (1447)，$Y\ge2^y$，$H=(Y+1)/2$。$A,L,B$ 及 $x,x_0$ 取 PAIRGUARD §2 与 WEIGHTEDSIEVE §2 的上界。$J_C$ 指每个奇 $1\le C\le Y$ 在 $P_0$ 上的权，$\mu_C=\mathbb E_s J_C$。记
$$
\begin{split}
 R_1(D_0)&=\prod_{\substack{19\le p\le2^{17}\\p\mid D_0}}
                                    \frac{p-1}{p-2},\\
 S_1^2&=\prod_{p\mid m_s}
 \begin{cases}a,&p=3,5,\\ \min(a,4(a-1)/a),&p\ge7,\end{cases}
                       \quad a=p-1,\\
 P'_z&=\#\mathcal D_z,\qquad
 R'_z=\sum_{d\in\mathcal D_z}\prod_{p\mid d}\frac{p}{p-2},\\
 U_z&=(L+x/3)/G_1(z),\qquad V_z=(1+x_0/3)/G_1(z).
\end{split}                                                        \tag{1570}
$$
这里 $p$ 只取素数，$z=2^i,\ 5\le i\le h$。按 (1308) 和 (1380) 用 $T=2(2h+10)$，$e(t)=2^{-t/2}$。定义
$$
 b_1(t)=\min\left\{ A,\ L+S_1\sqrt L\,e(t),\
      \min_z\left[U_z+S_1 e(t)
       \min\{(P'_z)^2\sqrt L,\ P'_z R'_z\sqrt{U_zV_z}\}\right]\right\}.
                                                                      \tag{1571}
$$
用 [LINEPAIR §2.2](LINEPAIR.md) 的完整格，$D=D_0\prod_i\ell_i$，可重复选素数。$t$ 为一次项格分数之和与 $T$ 的小者，允许下调，则
$$
                \sum_{\boldsymbol\ell} n(D)\prod_i w_i(\ell_i)
                      \le R_1(D_0)b_1(t)\prod_i P_i .                 \tag{1572}
$$

**证明。** 对每个 $C$，在 $3,5$ 的联合坐标按 $0\le J_C\le1$ 用 Parseval，余下至多一个禁类，(1377) 的一个禁类估计给 $\|\widehat J_C\|_1\le S_1\sqrt{\mu_C}$。于是直接计数和只用 $P_0$ 分别给 (1571) 前两项。用 LINEPAIR §2.3 的对角化，仅给 $2CD+1$ 一条式子设禁类。$\ell\mid CD_0$ 不设禁类，余下恰一个，$g(\ell)=1/(\ell-1)$。每个额外禁类的指示量 Fourier 绝对和为 1。用 (1376) 的反演把该式 $4/3$ 换为 1，得到
$$
 \sum_d|\lambda_d|\le\min(P'_z,R'_z/G),\qquad
 G_1(z)/G\le R_1(D_0)u(C).
$$
最后一项每个删除的局部至多收 $(\ell-1)/(\ell-2)$，遇 $\ell\mid C$ 可放至 $(\ell-2)/(\ell-3)$。合并所有带符号的主项以后，仅余 $\mu_C/G$ 乘各格真实质量之积。由 $u\le1+(u^3-1)/3$，
$$
 H^{-1}\sum_C\mu_C/G\le R_1 U_z,\qquad
 H^{-1}\sum_C 1/G\le R_1 V_z.
$$
误差用 (1299) 提取 $e(t)\prod_i P_i$，对 $\sum_C\sqrt{\mu_C}$ 直接用 Cauchy 或对 $\sum_C\sqrt{\mu_C}/G$ 用以上两式。前者额外乘 $(P'_z)^2$，后者乘 $P'_z R'_z$。这证明 (1572)。整个论证只用上界 $P_i$ 归一化，不要求实际质量有正下界。

## 2. 共同变量不参加第一次的平均

采用 [LINEPAIR §§3.1–3.2](LINEPAIR.md) 的正展开及 (1448)–(1451)。先用 (1307) 第一式。在 $D=q^{1+i}x d v$ 的第一端，给所有 $>2^{18}$ 的一次项保留各自完整三角格。用 $\boldsymbol\ell$ 表示 $v$ 的一次项素数，$\boldsymbol r$ 表示共同列 $d$ 的一次项素数以及仅在 $i=0$ 时的 $q$。$\boldsymbol\ell$ 不含 $q$ 的位置，即使它有与 $q$ 相同的取值。三次或更高的幂一律固定。$i>0$ 时 $q$ 固定。固定项仍按其格质量上界求和。定义
$$
 t_v=\min(T,\sum_{\ell\text{ 的位置}} t_{l,1}),\qquad
 t=\min(T,t_v+\sum_{\boldsymbol r\text{ 的位置}}t_{l,r}).             \tag{1573}
$$
$q$ 位置的第二下标为 2。记 (1380) 的表为 $b_2(t)$。在每个完整的格组合上，原价 $R(D_0)b_2(t)$ 可以改用
$$
                 R(D_0)\min\{b_2(t),\,b_1(t_v)b_1(t)\}.                 \tag{1574}
$$
三列位置之和与上长度截顶规则均不变。$D_0$ 为去掉两组变量以后的乘积，$s,R,R_1$ 对所有这些变量的取值恒定。$R$ 依然可按原有做法在各列分开上估。

**证明。** 在每个实际共同取值固定时，将第一端附加选择分成块 $\tau$。块固定 $i$、非一次的位置和取值、一次的位置和完整格、所有重数与上长度，仅让 $\boldsymbol\ell$ 变化。由 (1305) 的指数展开允许同一格的各位置独立枚举，包含取值重复的项。阈值 $a\ge z$、$Y$ 和 $H$ 在每块内相同；与变量无关的阶乘以及其它正权并入 $L_\tau$。令 $P_\tau$ 为 $\boldsymbol\ell$ 各位置质量上界之积，$M_\tau(\boldsymbol r)=\sum_{\boldsymbol\ell} n(D)\prod w_i(\ell_i)$。则 $F_x=\sum_\tau L_\tau M_\tau$，用 Cauchy 得
$$
 F_x^2\le\left(\sum_\tau L_\tau P_\tau\right)
              \sum_\tau L_\tau M_\tau^2/P_\tau.                       \tag{1575}
$$
第一因子用与旧 $B_x$ 相同的上界；在对第二因子取共同变量平均前，第一因子只依赖格、上长度、$x$ 等固定数据，特别是 $q^{-i}$ 已逐项用 $\Delta_k^i$ 上界。第二因子的每一块有两种估计。

* 由 $\sum_{\boldsymbol\ell}\prod w_i\le P_\tau$ 和 Cauchy，$M_\tau^2/P_\tau\le\sum_{\boldsymbol\ell} n(D)^2\prod w_i$。连同 $\boldsymbol r$ 求和后即为原来的 (1380)。
* 先只在 $\boldsymbol\ell$ 上用 (1572)，得 $M_\tau^2/P_\tau\le R_1(D_0)b_1(t_v)M_\tau$。此时保留的 $M_\tau$ 对两组变量仍是一次的和，按 (1572) 在联合完整格上再用一次，得到 $R_1(D_0)^2 b_1(t_v)b_1(t)$ 乘联合质量上界。每个 $\ell\ge19$ 满足 $(\ell-1)(\ell-3)<(\ell-2)^2$，故 $R_1^2\le R$。

两种估计都在同一块的共同变量求和**之后**取小。并未要求给定共同变量下的完整二阶矩可由一次矩上界的平方来控制。无一次变量时空积为 1，分数为 0。所有和可先对位置数和幂次有限截断，再由正性取极限。

## 3. 分桶与单向舍入

取整数 $0=r_0<r_1<\cdots<r_a\le T$，按 $t_v$ 所达到的最大端点分桶。首桶仍只用 $b_2(t)$。第 $j>0$ 桶将 $b_1(t_v)$ 放大到 $b_1(r_j)$。每桶的 (1574) 对 $t$ 非增，故对按次数求和后的长度列仍可用 (1309)–(1310) 的上界。具体实现先按独有分数分桶，再把 $i=0$ 的项加上 $q$ 的分数。共同列在价格上作反向平移。对每一桶用完全相同的 (1448) 中 $\lambda_s$，即按未分桶的 $b_2(52)$ 选权。$B_x$ 只计算一次。由此每个非负展开项在第二因子恰被分在一桶，放宽各列的幂次也保持了这种支配。

singlehat.py 的 $G_1$ 直接取 PAIRGUARD 的下界。求 $P'_z,R'_z$ 时把每个素数的二进对数向下取整到 $1/32$ 位，故覆盖全部所需平方自由数。乘 $p/(p-2)$ 后按 $10^{-12}$ 向上整。对 (1571) 的截距、斜率和 $e(t)$ 分别按 $10^{-50},10^{-25},10^{-25}$ 向上整，最后对所得正有理数取小。程序沿用 lineceil.hpp 的非负整数尾数运算，每个乘加均向上，输出价格的二进十六进制文本。

## 4. 独立算术检查（P-GRH-32 续）

~~~sh
python3 -I -B -S code/singlehat.py | cmp - code/receipts/singlehat.txt
bash code/ownhat.sh 226 6 0 18 1
bash code/ownhat.sh 226 6 0 18 1 30 54 76
python3 -I -B -S code/owncheck.py | cmp - code/receipts/owncheck.txt
~~~

1. 对 $i=5,\ldots,17$ 独立按整数筛枚举支撑，到 $2^{17}$ 为 23354 项，对应上界 23787。枚举 $19,23,29,31$ 的 16 个删留子集，直接将每个相交事件的 Selberg 平方求期望，逐项验证 §1 的主项和绝对和公式。
2. 在 $2CD+1$ 的有限同余检验上，把共同列取 6 个位置，独有列取 6 个位置，各自用不同正权，允许上界质量有余量。128 套、合计 640 个块直接算 (1575) 左右侧。两种积分上界分别在 628 块和 12 块取到较小值，等号归给第二种。此检验不使用任何 GRH 近似来估计字符和。
3. 用 $J=226,y=6,c=10,h=18$ 且权 (1447)。不启用新分桶时 7953 个数的整份输出 SHA-256 与 matchcells_226_6_0_5 的第二个 level 完全一致。用 $r_1=30,r_2=54,r_3=76$ 后 7821 格严格下降，其余相等，最小比值向上取到 $.931286753$。这只是给定一张表的测试，不能把个别降幅乘到整段费用上。两次重算分别用墙钟 70.31、138.17 秒，CPU 少于 23、50 秒，虚存各限 620000 KiB。

## 5. 一次转移供四个起点复用

在同一 $h,y,c$ 下 (1574) 的价格不依赖 $J$。三条长度列的上限可固定为 $8\cdot256$。给 $t=4y,\ldots,4y+5$（本节 $t$ 指实际高度的四倍），取
$$
 z_J=8(J-1)-2t-k-1,\qquad
 \xi^{-2z_J}=\xi^{-2z_{256}}2^{2(256-J)/39},\quad \xi=2^{1/312}.
                                                                    \tag{1577}
$$
其中 $J=226,236,246,256$。原门槛因子 $z_J$ 介于 0 与 $8J$ 之间，故任何大于等于 $8J$ 的长度在两种求和中均已过门槛。权本身仍在转移时乘入，已经截顶的长度不用于恢复指数。用 $J=256$ 的最后价格因子再乘上整的 $2^{2(256-J)/39}$ 逐个计算，所有长度分量仍只做非负乘加。

在试表中继续使用 §4 的参数，直接单窗与 (1577) 的 1446 对结果由于截顶后的求和顺序及幂次上整不同，不逐位相等。最大相对差向上为 $29\cdot10^{-15}$。对所有 $4\cdot5\cdot241\cdot6=28920$ 个位置核过门槛范围；对各 $J$ 和所有不同的长度，直接用整数的 312 次幂复核乘数保持上界。试表只用于校验。见 [收据](code/receipts/owntrial.txt)。

~~~sh
bash code/ownmany.sh 6 0 5 trial
python3 -I -B -S code/owntrial.py | cmp - code/receipts/owntrial.txt
~~~
