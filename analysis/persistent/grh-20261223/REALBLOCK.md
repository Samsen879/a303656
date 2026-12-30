# 整批阶统计的同时表示：只用实数权，保留有序对

## 1. 矩阵和公共子空间（P-GRH-110 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

[THINREAD (3563)](THINREAD.md) 每一个位要用许多频率点。这里可以不取 Fourier 抽样，也不在高处问接近原素数大小的真实阶。对一个有限面板，用同一批实对称矩阵的二次型同时表示所有单颗统计和任意的配对。证明只在涉及 $p$ 处使用下列第二族
$$
 M=M_p=(p-1)/2,\qquad
        \mathbb Q(i,\zeta_M,9^{1/t},25^{1/t}),
                  \quad 1<t\mid M,\quad\text{即 }(M,t,t).           \tag{3577}
$$
所用零点位置均由这些 Dedekind zeta 的 GRH 按 [VERTICAL §§1–2](VERTICAL.md) 传下。

取整数 $J\ge128$，$X=e^J$，$\mathcal P$ 为任意非空的 $5<p\le X$ 惰性素数集。以下 $M$ 总依赖当前的 $p$。令
$$
 \begin{gathered}
 d_p=\varphi(M),\quad
  D_t=\frac{t^2\prod_{\ell\mid t}(1-\ell^{-2})}{\varphi(t)},\qquad
  G=\sum_{p\in\mathcal P}d_p\sum_{1<t\mid M}D_t,\\
 k=128J,\qquad N=2^{14}GkJ,\qquad B\ge 3k\quad(B\text{ 整数}).
 \end{gathered}                                                     \tag{3578}
$$
$D_t$ 是模 $t$ 的本原向量对按单位同乘分组的轨道数，每条轨道大小 $\varphi(t)$，所以 $G$ 是正整数。$\sum_{1<t\mid M}D_t\le M^2$，故 $G\le X^4,\ N\le X^5$。若 $B=3k$，则 $NB\le X^6$。

对每颗 $p$ 取任意实函数 $F$ 定义在 $M$ 的正约数对 $(l_1,l_2)$ 上，$|F|\le1$。写
$$
 \begin{gathered}
      F_p^{\rm true}=F(\operatorname{ord}_p9,\operatorname{ord}_p25),
    \qquad \mu_p(F)=\frac1{M^2}\sum_{l_1,l_2\mid M}
                         \varphi(l_1)\varphi(l_2) F(l_1,l_2).
 \end{gathered}                                                      \tag{3579}
$$
如两阶皆 1 也要规定 $F(1,1)$；该输入不在真素数处出现。$\mu_p$ 仅为均匀指数下的精确代数平均。不假定真指数服从此分布。

求和用的远处位置是 $r\equiv3\bmod4,\ r\equiv1\bmod M$ 的素数。定义
$$
    h_r[M]=\frac{M}{(M,M_r/\operatorname{ord}_r9)},\qquad
    g_r[M]=\frac{M}{(M,M_r/\operatorname{ord}_r25)},\qquad
                  M_r=(r-1)/2 .                                    \tag{3580}
$$
这只问模 $M$ 的信息。例如 $h_r[M]$ 是 $9^{M_r/M}$ 在 $r$ 处的阶，且 $h_p[M]=\operatorname{ord}_p9$。在一个方向上取本原根指数 $x$ 时，该数等于 $M/(M,x)$。令 $f_p$ 取 §2 的实非负函数，支撑在 $[-1/8,1/8]$，$f_p(0)=1$。置
$$
 \begin{split}
   W_p(x)&=\frac{\sqrt p}{2\ln p}
                  \big(f_p(x-\ln p)+f_p(-x-\ln p)\big),\\
   T_p(F)_{aa}&=\mu_p(F),\\
   T_p(F)_{ab}&=-\sum_r
        (F(h_r[M],g_r[M])-\mu_p(F))
           \frac{\ln r}{\sqrt r}\ W_p(\ln r-|a-b|B)
                     \qquad(0\le a,b<N,\ a\ne b).
 \end{split}                                                         \tag{3581}
$$
只过上述两同余条件的 $r$，从 $r\ge\exp(B-J-1)$ 至 $r<\exp(NB)$；第一列给出整个实对称矩阵。

**定理。** 存在 $\mathbb C^N$ 中**同一个**子空间 $\mathcal U$，余维至多 $N/16$。对每个 $p\in\mathcal P$，每个满足 (3579) 前条件的 $F$，同时有
$$
 \boxed{\qquad
           \|(T_p(F)-F_p^{\rm true} I)v\|\le e^{-32J}\|v\|
                         \quad(v\in\mathcal U).
       \qquad}                                                      \tag{3582}
$$
$\mathcal U$ 不依赖将来选择的测试、系数或目标。取 Hermitian 矩阵的中间特征值，无需知道这个子空间。下文 §4 说明如何避免把误差乘以矩阵在 $\mathcal U$ 外的范数。

## 2. 消掉坏素数处的幂（P-GRH-110 续）

令 $\rho$ 为 $k$ 个 $[-1/(8k),1/(8k)]$ 均匀概率密度的卷积，取
$$
 \begin{split}
       \mathcal B_p&=\{j=l^a:a\ge1,\ l\text{ 为素数},\
                       l\mid M,\ \frac M{l^{v_l(M)}}\mid j-1,\ |\ln(j/p)|\le1/8\},\\
       f_p(x)&=\frac{\rho(x)}{\rho(0)}
              \prod_{j\in\mathcal B_p}
                    \left(1-\frac{x}{\ln(j/p)}\right)^2 .
 \end{split}                                                         \tag{3583}
$$
在正对数支撑上，有贡献的坏素数幂必在此表，见 §3.1。这里沿用 [REMOTE (2335)](REMOTE.md) 的单轴删根思路，需要单独核本原角色在坏素理想上的值。坏素数不包括 $p$，一个坏素数至多出现一次，因为相邻幂的对数间距至少 $\ln 2>1/4$。于是 $|\mathcal B_p|\le \ln(30M)/\ln2<2J$。不需在这些素数处输入本原化后的任何系数。为避免区间端点判定，等价地可把严格在支撑端点的项也照公式处理；$e^{1/8}$ 不是有理数，见 [THINREAD §2](THINREAD.md) 末的积分论证。

有
$$
 \begin{split}
     0&\le f_p(x)\le e^{6J},\qquad
     |\widehat W_p(y)|\le\sqrt X\, e^{6J}
                    \min(1,8k/|y|)^{k-4J}.                          \tag{3584}
 \end{split}
$$
确实 $\widehat\rho(y)=(\sin(y/(8k))/(y/(8k)))^k$ 非负，所以 $\rho(0)\ge \rho(x)$ 且 $\rho(0)\ge4$。若 $L_l=l^{v_l(M)}$，则 $j\ne p$ 且 $M/L_l\mid j-p$，又 $\max(p,j)<4M$，故对应分母绝对值至少 $1/(4L_l)$。多项式系数的绝对和至多 $\prod_{l\mid M}(1+4L_l)^2\le\prod_{l\mid M}L_l^6=M^6\le e^{6J}$。对 $i\le4J$，$\widehat\rho$ 的 $i$ 阶导数按 $k$ 个因子展开，每次求导有 $k$ 种选择；已求 $u$ 阶导数的因子用均匀积分界 $(8k)^{-u}$，至少 $k-i$ 个未动因子可用 $\min(1,8k/|y|)$。所以 $i$ 阶导数的界为 $8^{-i}\min(1,8k/|y|)^{k-i}$。逐项反演及两次平移给 (3584)，并且 $f_p,W_p\in C_c^4$。

## 3. 证明同时性

### 3.1 所有约数对共用一组角色

在 $(\mathbb Z/M)^2$ 上令
$$
    \mathcal F(x,y)=F(M/(x,M),M/(y,M)).
$$
其加法 Fourier 系数按 $e_M(-u x-v y)$ 的平均定义，均为实，模至多 1，对 $(u,v)$ 同乘单位不变；常数系数为 $\mu_p(F)$。其余向量按加法阶 $1<t\mid M$ 与单位轨道分组。每轨一名代表写成 $(M/t)w$，其中 $w$ 模 $t$ 本原。该轨系数记为 $a_w$。于是
$$
   \mathcal F(x,y)-\mu_p(F)=
       \sum_{1<t\mid M}\sum_{w} a_w
                 \sum_{\alpha\in U_t} e_t(\alpha w\cdot(x,y)).
                                                                    \tag{3585}
$$
$U_t=(\mathbb Z/t)^\times$。这里用的是**一条轨道取一个**射线角色的投影，方向数 $D_t$ 已计入 (3578)。

对每个 $(t,w)$，取 [FARPRIMES §3.1](FARPRIMES.md) 的两列角色，在其记号中让圆分模数为 $M$，根分母为 $t$。即在 $V_t=\ker(U_M\to U_t)$ 的每个角色上取一个延拓 $\chi$，以 $1/(2k_t)$ 乘来自 $(\chi,w),(\chi\chi_4,w)$ 的两列之差，$k_t=d_p/\varphi(t)$。再乘 $a_w$ 并全部求和。令 $\sigma_{p,F}$ 是合并后的带符号实零点测度，$c_F(j)$ 是相应的复对数导数系数。每列都非主，(3548) 原样成立，有
$$
       |c_F(l^a)|\le M^2\ln l,\qquad
       \ln Q\le \varphi(t)\ln(900Mt^3)\le5\varphi(t)J
                 \quad\text{（单列）}.                             \tag{3586}
$$
首式利用 $\sum_{t,w}\varphi(t)=M^2-1$。好素数 $l\nmid30M$ 的一次项由 (3585) 等于
$(F(h_l[M],g_l[M])-\mu_p(F))\ln l$
乘 (3580) 之前的两类指示，平方项为 0。对更高次幂只需要
$$
      c_F(l^a)\ne0,\quad l\nmid30M
        \quad\Longrightarrow\quad
                  l^a\equiv1\bmod M,\quad l^a\equiv3\bmod4.          \tag{3587}
$$
事实上在 $F_t=\mathbb Q(\zeta_t)$ 上绝对剩余次数 $f$ 为 $l$ 模 $t$ 的阶（基线 P98 的圆分分解，亦见 [PRODUCTSIEVE §2](PRODUCTSIEVE.md)）。只有 $f\mid a$ 才有贡献，故 $l^a\equiv1\bmod t$。在坏素数之外，所有延拓 $\chi$ 的乘子都是 $\chi(l^a)$，模 4 扭曲多乘 $\chi_4(l^a)$。由 $V_t$ 上正交性即得 (3587)。这里在同一个 $w$ 下从同一平移射线角色乘上这些范数角色再本原化，只用好素理想处不变的乘法。没有把 Kummer 的高次互反律当成额外结论。

**坏素数处也有同余。** 对所有素数 $l$，即使 $l\mid30M$，
$$
       c_F(l^a)\ne0\quad\Longrightarrow\quad
                 M/l^{v_l(M)}\mid l^a-1 .                           \tag{3587a}
$$
先把每个 $V_t$ 角色的一次延拓平均换成全部 $U_M$ 角色的平均。本原化后每项只是等次重复。确实同一个限制的两个延拓之商模 $t$，在 $\mathbb Q(\zeta_t)$ 上的理想范数提升平凡，因为每个好素理想的范数都等于 $1\bmod t$，而模较大导子的射线理想群已由这些好素理想生成。由 [RAYGAUSS §2.1](RAYGAUSS.md) 的唯一性，连同坏 Euler 因子也完全相同。因而这一步不会增加 (3590) 的列数。

置 $m'=M/l^{v_l(M)}$。固定模 $l^{v_l(M)}$ 和模 4 两个分量，让 $\chi'$ 遍历模 $m'$ 全部角色。对 $l$ 上方素理想 $\mathfrak p$，$\chi'\circ N$ 的导子与 $\mathfrak p$ 互素。先把固定部分本原化，再乘这个提升。在 $\mathfrak p$ 上主元单位的局部角色不变，故该处的导子指数不变。若该指数为零，在重新本原化前已可在 $\mathfrak p$ 处取值，因为两个导子的公倍数不含 $\mathfrak p$，重新本原化保留此值。于是任何非零的 $l^a$ 项随 $\chi'$ 正好多出 $\chi'(l^a)$，平均即得 (3587a)。特别，$l\nmid M$ 时支撑内若有贡献只能是 $p$，所以 $2,3,5$ 中不整除 $M$ 的没有遗漏。

### 3.2 显式公式的对角项

令 $v(y)=(e^{iaBy})_{0\le a<N}$，置
$$
          Z_{p,F}=\int \widehat W_p(y)v(y)v(y)^*\,d\sigma_{p,F}(y).
$$
$W_p$ 为实偶函数，所以这是 Hermitian 矩阵。对任一条第 $u$ 下对角线在 (3548) 中取 $f(x)=W_p(x-uB)$，$0\le u<N$。恒有 $f(0)=0$。当 $u=0$，正对数支撑满足 $|\ln(j/p)|\le1/8$，因而 $|j-p|<p/6<M$。好素数幂 $j$ 只可能为 $p$，这是 (3587) 和 $p\equiv1\bmod M$。所有坏素数幂由 (3583) 消去。由两条镜像支撑等重，
$$
                        (Z_{p,F})_{00}=\mu_p(F)-F_p^{\rm true}.       \tag{3588}
$$
当 $u\ge1$，支撑在正半轴且 $j\ge e^{B-J-1}$。素数给 (3581)，平方消去（坏素数的平方不在支撑中）。用 (3586) 和 [FARPRIMES (3551)](FARPRIMES.md) 的 $1/8$ 次幂提取，余下每个元素的误差至多
$$
         2^{12} X^{5/2} e^{6J-(B-J-1)/8}.
$$
乘 $N\le X^5$，用 $B\ge384J$，得
$$
      \|Z_{p,F}-(T_p(F)-F_p^{\rm true} I)\|_{\rm op}< e^{-34J}.
                                                                    \tag{3589}
$$
非对角上的高次项可能是复数，此处已计入误差。

### 3.3 只用一次余维

对面板内**所有** $(p,t,w,\chi)$，包括两种扭曲，取 $|y|\le16k$ 的零点对应的 $v(y)$ 的张成空间 $V$。该空间没有使用 $F$ 的值。单列的 (3458) 在 $|z|\le 16k+1$ 右边至多 $4\varphi(t)J$，用 (3586) 及 $12+\ln(4+16k)\le1.5J$。覆盖以 $32k$ 个长 1 的区间，每段点数至多 $8\varphi(t)J$。因此
$$
                  \dim V\le512 GkJ\le N/16 .                        \tag{3590}
$$
取 $\mathcal U=V^\perp$。不论 $F$ 如何改变，$Z_{p,F}$ 中这些零点的部分都在 $\mathcal U$ 上为零。

对 $j\le|y|<j+1,\ j\ge16k$，按绝对权合并后的总变差至多 $4M^2(4J+\ln(j+1))$，由 (3458) 分两侧及 $\sum_{t,w}\varphi(t)=M^2-1$。所以其余部分在全空间的算子范数至多
$$
    4 N X^{5/2} e^{6J}\sum_{j\ge16k}
             (4J+\ln(j+1))(8k/j)^{k-4J}<e^{-60J}.                  \tag{3591}
$$
例如取 $P=k-4J$，括号至多 $2j$，$\sum_{j\ge16k} j^{1-P}\le(16k)^{1-P}+(16k)^{2-P}/(P-2)\le 2(16k)^{2-P}$。代入 $P\ge124J$ 和 $\ln2>.69$ 足够。这里 $16k=2048J$，$2\ln(16k)<J$。合用 (3589) 即得 (3582)。

## 4. 同时作加法和有序配对

给定有限的 $i\mapsto(p_i,F_i)$，$p_i\in\mathcal P$，$|F_i|\le1$，记 $\alpha_i=F_{i,p_i}^{\rm true}$，$T_i=T_{p_i}(F_i)$。$i$ 可重复用一颗素数。以任意实系数给出
$$
   H(x)=c+\sum_i u_i x_i+\sum_{i,j} b_{ij}x_ix_j,\quad
   H[T]=cI+\sum_i u_i T_i+\tfrac12\sum_{i,j} b_{ij}(T_iT_j+T_jT_i).
                                                                    \tag{3592}
$$
下述结论也允许每个 $T_i$ 换成实对称矩阵 $\widetilde T_i$，**逐项**误差至多 $e^{-32J}/N$。对每个 $v\in\mathcal U$，$\|v\|=1$，
$$
  \big|v^*H[\widetilde T]v-H(\alpha)\big|
     \le 2e^{-32J}\left(\sum_i|u_i|+3\sum_{i,j}|b_{ij}|\right).     \tag{3593}
$$
证明是令 $\widetilde T_i v=\alpha_i v+w_i$，由 (3582) 和行列和界有 $\|w_i\|\le2e^{-32J}=\epsilon$。乘积对应的二次型为
$\Re\langle \alpha_i v+w_i,\alpha_j v+w_j\rangle$，故与 $\alpha_i\alpha_j$ 之差至多 $2\epsilon+\epsilon^2\le3\epsilon$。不需要 $\widetilde T_i$ 可交换，不将 $w_i$ 当成 $\mathcal U$ 的向量，也不对 $\mathcal U^\perp$ 上的特征值作大小假设。若只用 (3581) 的精确实数则 (3593) 的外因子 2 可去掉。

**读数。** 比 (3593) 界给出的区间下端还小的特征值至多 $N/16$ 个，上端亦同。否则对应特征向量的线性包和 $\mathcal U$ 有非平凡交。特别是中间一半特征值全都满足同样精度，且不需预先求出 $\mathcal U$。例如 $\sum_{p\in\mathcal P}\mathbf1_{[h_p,g_p]=D}$ 是相应线性矩阵的任一中间特征值四舍五入得到的唯一整数，因为 $2X e^{-32J}<1/2$。只用真位置处的同余类，不读它们的阶。

## 5. 一个实对称矩阵的判据（P-GRH-126 续，CONDITIONAL）

此处 $J\ge256$ 为整数，$X=e^J$ 是面板上限。[REPORT §3.1](REPORT.md) 中的二进量 $2^j$ 暂记 $X_j$，勿代成 $X$。取 (3578) 中 $B=3k$，$\mathcal P=\{p:2^{41}<p\le X,\ p\equiv3\bmod4,\ p\text{ 素}\}$。仅需对任意大的 $J$ 定义，故可要求面板非空（例如惰性素数无穷，考虑小于某界的全部的乘积乘 4 减 1）。令
$$
       i=(p,l_1,l_2),\qquad l_1,l_2\mid M_p,\quad [l_1,l_2]>1,
       \qquad F_i(h,g)=\mathbf1_{(h,g)=(l_1,l_2)}
                  \quad\text{（此处为有序对相等）}.                   \tag{3594}
$$
在 REPORT 的定义中将 $h,g$ 代成 $l_1,l_2$，所有其它算术量照算。以 $w_i$ 记 (3507) 括号内该标签的**净**单颗价格，$p\le2^{256}$ 时为 0，即对更大的 $p$ 取
$$
    w_i=5\kappa_q I(r)\left(
    \max\left\{\frac{\mathbf1_{C^6>X_j}}{D},
    \frac{21\,\mathbf1_{P^2>MX_j^{3z},\,A>2.1X_j^z}}{10(l_1l_2)^{2/3}}\right\}
                       -\frac{L_j(C)}M\right).                       \tag{3595}
$$
给 $i,i'$ 取 $a_{ii'}$ 为 $\mathfrak G_{\rm ax}$ 中对应的有序对价格，除非 $p,p'\le2^{256},\ q=q'$，否则取 0。保留所有对角项及同一颗的不同标签之间的项，后者在真值上乘以 0。设 $a=.101495495339$，
$$
       P(x)=a-\sum_i w_ix_i,\quad
       S(x)=P(x)^2-\sum_{i,i'}a_{ii'}x_i x_{i'},\qquad
       \mathcal H_J=P[\widetilde T]\oplus S[\widetilde T].           \tag{3596}
$$
这里 $P(x)$ 只在本式及下文指多项式，(3595) 仍以 $P=AB$ 指指标积。$P[\widetilde T]^2$ 即 (3592) 给 $P(x)^2$ 的矩阵。**本节只用 (3577) 的 GRH。** 有精确等价
$$
   \boxed{\qquad
      (3507)\quad\Longleftrightarrow\quad
      \text{对任意大的整数 }J,\quad
         \lambda_{N/2}(\mathcal H_J)\ge -2^{-32J}.
         \qquad}                                                    \tag{3597}
$$
$2N$ 个特征值按从小到大排列，自 1 起计。右端的“任意大”指无界子列；若左端成立，则每个 $J\ge256$ 的非空面板都满足右端。该陈述对 (3593) 允许的任一取整方式都成立。

**证明。** $I(v)\le v,\ \kappa_q\le2,\ 1\le\Gamma_p\le D$（第二种情形中 $41/16^{1/3}>16$），故
$$
    \#\{i\}\le X^3,\quad 0\le w_i\le32X,\quad
                  0\le a_{ii'}\le2X^2.                             \tag{3598}
$$
这里用 $I([r,r'])/[r,r']\le1$。即使在假标签上，若 $L_j(C)>0$，最大值至少为 $1/D=C/M$，所以 $w_i\ge0$。由 (3593)，对 $P,S$ 之一，中间比较的二次型误差都至多
$$
   2 e^{-32J}\big(64 X^4+3(32^2+2)X^8\big)
                        < e^{-23J}<2^{-32J}.                       \tag{3599}
$$
真值分别是 $a-R_J$ 及 $(a-R_J)^2-\mathfrak G_{\rm ax}$，其中 $R_J$ 是 (3507) 的括号截到 $e^J$，桥段已完整。若 (3507) 成立，两真值皆非负。故 $\mathcal U\oplus\mathcal U$ 上二次型达标，至多 $N/8$ 个特征值可能低于阈值。此论证包括 (3507) 等号成立。

反之，若 (3507) 不成立，逐项非负给出某面板 $J_0$ 满足 $a-R_{J_0}<\sqrt{\mathfrak G_{\rm ax}}$。若某面板使 $a-R_J<0$，此后 $P(\alpha)$ 一直小于等于该负值。否则从 $J_0$ 开始 $S(\alpha)$ 一直小于等于 $S(\alpha)|_{J_0}<0$。两种情形由 (3599) 知，足够大面板的一个整块在 $\mathcal U$ 上严格低于阈值，至少 $15N/16$ 个特征值严格低于阈值。矛盾。只取 $S$ 会漏掉 $R_J$ 过大的情形。

**有限精度。** 也可将 (3597) 完全写成整数比较。按 (3581) 的有限和对每个不同的矩阵元取区间中点，区间长至多 $2^{-48J}/N$，镜像共用同一数值。卷积由分段多项式积分计算，正部函数连续，求值只需对数、四则和平方根的有理区间。为免截断比较可枚举至 $3^{NB}$，对支撑外项照取正部。$p\le X$ 和 (3583) 边界见 [THINREAD §2](THINREAD.md)。候选幂可枚举至 $2p$。$w_i,a_{ii'}$ 的门限与上取整可由整数幂精确比较。最后两块的实代数系数也可直接用有理区间算到各元误差至多 $2^{-48J}/N$，对称共用中点。这在 (3599) 左端只另加 $2^{-48J}<e^{-32J}$，合起仍严格小于 $e^{-23J}$。矩阵加 $2^{-32J} I$ 后以正公分母清去分母，用 [FARPRIMES §2](FARPRIMES.md) 所述实合同消元计负惯性即可。**这不是可实际完成的桥段枚举。** (3597) 所需的符号控制仍未证明。

## 6. 数值复核与文献边界

~~~sh
python3 -I -B -S code/realblock.py | cmp - code/receipts/realblock.txt
python3 -I -B -S code/blockcompress.py | cmp - code/receipts/blockcompress.txt
~~~

* 在 $J=128,129,256,4096,10^6$ 核解析余量。用 fibrekit 在 20 万以内把 (3583) 的几何范围放宽至 $5p/6<j<7p/6$，检查 3423 个可能的坏素数幂，18 个满足 (3587a) 所需的同余，检验所有这些分母的乘积界。
* 在 $p\le149$ 按所有可能的阶对逐一计算 (3585) 的指标。测试用 $M$ 的单位轨道（含常数），用 Ramanujan 和的约数表达与素幂表达互检，共 3537 次反演。另用 $r\le12800$ 检查 (3580) 两种阶的计算共 2472 次。
* 用 64 阶不交换的实对称 Toeplitz 矩阵，低秩干扰取周期 3 的两个核，合并像至多 3 维。另在一个对角元上加减 $2^{-48}$。对含等号和单独尾部超支的 72 组缩小例子，用 $-2^{-30}$ 作偏移阈值。全矩阵逐项整数消元，和保留三个剩余类与单个特殊坐标、其它 60 维按标量处理的有理消元各算一遍。通过者的负惯性指数最大为 2，未通过者最小为 62。这里检验的是 (3592)、(3596) 的传递与 (3597) 的两种方向，**没有计算真实尺度的 (3597)**。

对照 [REMOTE §§2–3](REMOTE.md) 与 [TOEPLITZ §§2–4](TOEPLITZ.md)。那里的输入分两轴，(2668) 检原 T。这里仅在真素数的位置使用第二族 (3577)，每个任意的双轴函数由同一函数在远处的**线性**阶统计表示。于是 (3507) 的两块只到二次，不用多次乘积的全空间算子界。没有使用未经原文核实的外部有效常数或定理。
