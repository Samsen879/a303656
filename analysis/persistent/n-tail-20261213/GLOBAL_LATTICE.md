# 全部指数、全部形状的关系格大值

## 1. 设定

$\Lambda\subseteq\mathbb Z^2$ 是满秩整数格，指数 $D_\Lambda$。给它一包素数 $p\nmid15$，包内不重复，
$$
   9^u25^v=1\bmod p\quad((u,v)\in\Lambda),\qquad
   P_\Lambda=\sum_{p\text{ 在包内}}\ln p,\qquad
   \alpha_\Lambda=P_\Lambda/\sqrt{D_\Lambda}.
$$
每包有限，因格内任一非零向量给一个非零有理数减一。准确地说，$9^u25^v-1\ne0$，故只需看它的分子。允许无限多个格，一切上界先对每个有限子族证明。对完整格 $K_p=\{(u,v):9^u25^v=1\bmod p\}$，$D_{K_p}=[h_p,g_p]$。还可用矩形格 $\langle(h,0),(0,g)\rangle$ 配给真实两阶为 $h,g$ 的素数，此时指数是 $hg$。两种组织各自给互不相交的包。

## 2. 跨尺度平方和（P-NTAIL-449 · PROVED）

取 $k$ 个格，取基 $w_i,v_i$，写 $W_i=\|w_i\|_\infty\le V_i=\|v_i\|_\infty$，使
$$
          D_i/2\le W_i V_i\le2D_i,\qquad D_i=D_{\Lambda_i}.
$$
这样的基存在，见 [SKEW (L2)](SKEW.md)。写 $P_i=P_{\Lambda_i}$，则 $P_i\le6 W_i$，因为基向量 $w_i$ 所给的非零差分子绝对值至多 $225^{W_i}$。本节不同包**可以相交**。取
$$
 m=2k,\quad a=2m^3(m+1),\quad B=a^m,\quad
 W_*=10^{40}m^{12} B^6 .
$$
若
$$
  W_1\ge W_*,\qquad V_i\le k W_i,\qquad
                   W_{i+1}>a^4 V_i\quad(1\le i<k),
$$
其中中间条件用于所有 $i$，则
$$
            \boxed{\quad\sum_i\frac{P_i^2}{W_i V_i}<14400,\qquad
                           \sum_i\alpha_{\Lambda_i}^2<28800 .\quad}      \tag{G1}
$$

### 2.1 不等长的两轴

[BLOCK_INDEX (B1)](BLOCK_INDEX.md) 只须作以下调整。逐坐标上界为 $d_{2i-1}\ge d_{2i}$，相邻不同对仍有 $d_{2i}/d_{2i+1}>a^4$。则所得第 $i$ 对非零关系 $C$ 满足
$$
 \deg C\le B(1+d_{2i-1}/d_{2i}),\qquad
 h_0(C)\le\frac{B}{d_{2i}}\left(\ln\|F\|_1+10m^2\sum d_j\right).          \tag{G2}
$$
事实上该文 §§1.1–1.3 不用同对相等。§1.4 顺逆向贪心按所有坐标顺序进行，所得前缀和公式多出奇数长度前缀的非负项，即秩差乘 $\ln(d_{2i-1}/d_{2i})$。丢去即可照旧切分出单对。在 (B4) 的 $Z$ 变量上次数至多 $B$，另一变量至多 $B d_{2i-1}/d_{2i}$，高度上界的分母取较小者即可。

同一证明容许点坐标为任意有理数，因只用到 $\mathbb Q[x]$ 中的点理想。

### 2.2 以真实的两个底数分箱

若有空包可直接保留相应变量，不对它要求重数。反设 $U^2=\sum P_i^2/(W_i V_i)\ge14400$。放大 $W_i,V_i$ 的公倍数 $N$，使每个 $P_i>0$ 的
$$
   x_i=\frac{P_i N}{6U W_iV_i}\ge4,\qquad s_i=\lfloor x_i\rfloor .
$$
空包置 $x_i=s_i=0$。取双轴上界 $d_{2i-1}=N/W_i,\ d_{2i}=N/V_i$ 和全部矩形单项式，$T=\sum d_j$。在所有变量上要求第 $i$ 对在 $(1,1)$ 有重数至少 $s_i$，对其它变量恒等。给各对指数 $(b_i,e_i)$，取整向量
$$
                  L=\sum_i(b_i w_i+e_i v_i),
$$
以逐坐标 $\lfloor L/N\rfloor$ 分箱，允许负数。固定其它对时，每个坐标的范围长度最多 $2N$，故各条条件最多涉及九箱。总方程数与总未知数之比最多
$$
 9\sum_i\frac{s_i(s_i+1)}{2(d_{2i-1}+1)(d_{2i}+1)}
       \le9\sum_i x_i^2 W_i V_i/N^2=1/4 .
$$
有一非空箱，方程数至多未知数一半。行范数至多 $2^T\prod(1+d_j)\le4^T$，列数至多 $2^T$，按 [BLOCK_INDEX §2.1](BLOCK_INDEX.md) 取同像差，有非零整式 $F$ 在此箱且 $\ln\|F\|_1<7T$。

代入真值 $A_i=9^{w_{i,1}}25^{w_{i,2}},\ D'_i=9^{v_{i,1}}25^{v_{i,2}}$。任一权 $\sum r_j/d_j<1$ 的 Hasse 导数乘回单项式，求值后除去箱下界的 $9^{N\lfloor L_1/N\rfloor}25^{N\lfloor L_2/N\rfloor}$，得到绝对值至多 $225^N\exp(8T)$ 的整数。上述乘回和约分均为 $\mathbb Z[1/15]$ 中的单位运算。由同时 Taylor 展开，它被对数为
$$
 \sum_i P_i(s_i-r_{2i-1}-r_{2i})_+
       \ge N\left(\frac{4U}{30}-6\right)\ge10N
$$
的正整数整除。这里 $s_i\ge4x_i/5$，损失用了 $P_i\le6W_i\le6V_i$。同一素数重复出现时，每一项的各对因子在同一处贡献的赋值相加。由于 $T/N\le m/W_*$，所求值只能为零，故可用 (G2)。

### 2.3 方程不能是短二项式

对 (G2) 提出的第 $i$ 对，$d=\deg C\le2kB$，用 [FIXED_LOGS §5.1](FIXED_LOGS.md) 的系数上界，
$$
 h=1+\ln\|C\|_1\le 1+2d\ln2+B(7+10m^2)mV_i/W_*
                       \le20m^4 B W_i/W_*.
$$
因此 $10^{25}d^5 h<W_i/4$。真值坐标改写为 3、5 的幂后指数向量为 $2w_i,2v_i$，由 [UNIT_RELATION (R13)–(R14)](UNIT_RELATION.md)，必有不全零的整数 $u,v$ 使
$$
             2\|u w_i+v v_i\|_\infty\le h.
$$
但把此组合与一个基向量取行列式，选使行列式非零者即得 $\|u w_i+v v_i\|_\infty\ge D_i/(2V_i)\ge W_i/4$。矛盾给第一式，第二式用 $W_iV_i\le2D_i$。

## 3. 所有位置的大值格（P-NTAIL-450 · PROVED）

现要求不同格的包两两不交。对任意 $0<\delta\le1$，
$$
     \boxed{\quad
       \#\{\Lambda:\alpha_\Lambda\ge\delta\}
           \le10^{65}\,\delta^{-12}\log_2^2(2/\delta).\quad}       \tag{G3}
$$
对完整核，这包含全部真实方向，不论其共同阶的素因子个数。对矩形格，这同时包含所有阶比，并以 $\sqrt{hg}$ 为分母。没有对 $p$ 的上界，只有对 $P_\Lambda$ 的下界。

令 $k=\lceil30000/\delta^2\rceil$，用 §2 符号。对每个入选的格，
$$
             W\ge\delta\sqrt D/6,\qquad V\le12\sqrt D/\delta,
                         \qquad V/W\le72/\delta^2\le k .
$$
故若 $D\ge(6W_*/\delta)^2$ 且相邻 $D$ 的比大于 $R=(k a^4)^2$，即满足 (G1) 的尺寸要求。不能挑到 $k$ 个这样的格。和 (B8) 同样，依次选最小剩余 $D$ 并删去 $[D,RD]$ 内的全部格。加上起始范围，共需长度比二的半开区间 $[Y,2Y)$ 至多
$$
    1+2\log_2(6W_*/\delta)+(k-1)(1+\log_2 R)\le100m\log_2 m .
$$
用 $a\le m^6,\ 6/\delta\le m,\ m\ge60000$，展开后 $m\log_2 m$ 的两大系数至多 72 与 25。

各区间用 $X=2Y,\ T=\delta\sqrt Y$。若 $X\ge10^6,\ T\ge100\ln(100X)$，则 [UNIT_RELATION (R18)](UNIT_RELATION.md) 的 $K=2/\delta^2$，$b_+\le2\log_2(2/\delta)$，用 $T$ 除去对数和即得至多 $10^{56}\delta^{-10}\log_2(2/\delta)$ 个。否则 $Y\le10^{12}\delta^{-4}$，由 $\ln(200Y)\le10Y^{1/4}$ 即知。指数至多 $X$ 的全体格至多 $X^2$ 个。事实上取基 $(a,0),(c,b)$，$a,b>0,\ 0\le c<a$，由最小横轴周期与最小正纵坐标取得，$ab$ 为指数。故数目至多 $\sum_{a\le X}a\lfloor X/a\rfloor\le X^2$。小区间满足同一个上界。

最后由 $m\le60002/\delta^2,\ \log_2 m\le16\log_2(2/\delta)$ 代入得 (G3)。这里从 $\ln X$ 换到 $\ln K$ 是必要步骤，可能出现的大值段的位置并无显式上界。

## 4. 检验与未解部分

`python3 -I -B -S code/global_lattice.py`。用 fibrekit 真实格的八个小双格系统，七个有异长轴。核 156 条条件和 92 箱，509 个导数中 341 个含负箱下界，283 个值非零且带素数因子。另验 2558 个跨尺度参数、499 个小端点及 80 个取整比较。格的长度及短向量反查见 [UNIT_RELATION §3.4](UNIT_RELATION.md)。

(G3) 是同一 $\delta$ 在**所有位置**可有多少例外。没有给定最后一个位置。真实 $\ln p$ 若只和 $\ln D$ 同量级，一颗素数单独给出的 $\delta$ 至多是该量级除以 $\sqrt D$，此时不能将 (G3) 当作稀疏估计。上述仅控制算术分布，独立于全部 targets 和先前 targets，未对任何零目标整线或低位切片套用非零目标的计数。
