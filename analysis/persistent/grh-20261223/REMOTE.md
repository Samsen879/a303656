# 用任意远处的惰性素数恢复整个有限段

## 1. 所需的两族与结论（P-GRH-60 续，CONDITIONAL）

> 对每个正奇数 $M$，令 $t=1$ 或 $t$ 为整除 $M$ 的素数正次幂。对 $(u,v)=(t,1),(1,t)$，取 $\zeta_M=\exp(2\pi i/M)$ 和正实根。数域 $\mathbb Q(\zeta_M,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_M,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

这是 P212 假设的一部分。本篇使用两族，根的分母至多一侧不为 1，圆分模数不放大。计算一个矩阵时只用给定 $M$、一轴、两个相邻分母的域。证明还用实际零点重数的 [MULTIPLICITY (869)](MULTIPLICITY.md)，那里是无 GRH 的函数恒等式。

取 $N=2M+1>2^{41}$，$M$ 奇，排除 $N$ 为完全幂。取 $A=9$ 或 $25$。对任意 $p>5$ 定义
$$
 \begin{split}
 I_t(p)&=\mathbf1_{p\equiv3\bmod4,\ M\mid p-1,\ A^{(p-1)/t}=1\bmod p}
                    \quad(p\text{ 为素数}),\\
 \lambda_1(p)&= I_1(p),\\
 \lambda_t(p)&=\frac{t I_t(p)-(t/\ell)I_{t/\ell}(p)}{\varphi(t)}
                              \qquad(t=\ell^a,\ a\ge1).
 \end{split}                                                        \tag{2332}
$$
先检 $M\mid p-1$ 才作幂运算，其余取零。合数上均为零。$\lambda_t$ 只可能为 $1,0,-1/(\ell-1)$，因 $I_t\le I_{t/\ell}$。在 $t=1$ 时无需选轴。$I_t(p)=1$ 当且仅当 $\lambda_t(p)>1/2$。

**定理。** 令 $Y\ge N$ 为任意实数，$b=\lceil\lg N\rceil$，
$$
 R=2^{16}\varphi(M)b^2+1,\qquad H=96\log(2Y).
$$
可以**只读**如下区间内的惰性素数 $p$ 及 (2332)，构造对角为零的实对称 Toeplitz 矩阵 $B_t$，边长 $R$，
$$
      (2Y)^{96j-1}<p<(2Y)^{96j+1},\qquad 1\le j<R .               \tag{2333}
$$
不读取 $p\le Y$ 的真值、素数幂的分裂系数、零点、留数或判别式。设 $\operatorname{med}$ 表示按重数排序的**特征值中位数**。有
$$
     \boxed{\qquad
        \left|-\frac{\sqrt N}{\log N}\operatorname{med} B_t
                              -\lambda_t(N)\right|<N^{-5}.
        \qquad}                                                      \tag{2334}
$$
可把右侧检验中的中位数换成中间三分之一处的任一特征值，具体范围见 §4。下文没有以巨大的域次数或未估计的起点代替 $R$。如此大的矩阵和素数区间**不是**可实际运行的前缀计算计划。

先用 $t=1$ 和 $1/2$ 门槛确定素性。若 $N$ 为素数，在每轴读出门槛通过的 $\ell^a\mid M$，将每个通过项的 $\ell$ 相乘，结果即 $M/\operatorname{ord}_N A$。因为实际阶整除 $M$，$t$ 为奇数，故 $A^{(N-1)/t}=1$ 当且仅当 $t\mid M/\operatorname{ord}_N A$。包括 $t=1$ 在内只须 $1+2\sum_{\ell\mid M}v_\ell(M)$ 个矩阵。

与 [FLATHEIGHT (2312)](FLATHEIGHT.md) 的输入完全不同，这里可以把输入限制在与待查位置相隔任意远的素数上。这个限制可以用来区分某些保留分裂计数和截断显式公式的改表与真表。它本身还不给出价格上界。

## 2. 矩阵逐项写法

### 2.1 一颗附近的干扰

对每个素数 $s\mid M$，令 $w=M/s^{v_s(M)}$，把所有满足下列条件的 $\log(k/N)$ 放进根表 $\mathcal X$，
$$
              k=s^a,\ a\ge1,\qquad 3N/4<k<4N/3,\qquad w\mid k-1.
$$
最多每颗一个。无零根，$|k-N|\ge w$，所以 $|x|=|\log(k/N)|\ge w/(2N)$。$|x|<\log(4/3)<1/2$ 时 $|\sin(2x)|\ge |x|$，由 $\sin z\ge z-z^3/6$ 于 $0\le z\le1$。取
$$
 P(y)=\prod_{x\in\mathcal X}\left(1-\frac{\sin(2y)}{\sin(2x)}\right).
$$
$P(0)=1$。在频率 $2j$、$|j|\le b$ 上展开，系数的绝对值和至多
$$
       \prod_{s\mid M,\ s\ {\rm prime}} (1+2N/w_s)
                 \le\prod_{s\mid M,\ s\ {\rm prime}}7s^{v_s(M)}
                 \le M^3 .                                         \tag{2335}
$$
这里 $w_s=M/s^{v_s(M)}$，$s\ge3$。空表时也适用。

### 2.2 核与条带

取 $2b$ 个 $[-1/(8b),1/(8b)]$ 上均匀概率密度的卷积除以在 0 的值 $c_0$，记为 $\sigma$。$c_0\ge2$，因支撑长 $1/2$，中心最大。偶性与正半轴非增由移动平均归纳，故 $0\le\sigma\le1$。令
$$
       f(x)=\sigma(x)P(x),\qquad
       G(x)=\tfrac12\big(f(x-\log N)+f(-x-\log N)\big),
             \qquad h(y)=\int_{\mathbb R} G(x)e^{iyx}dx .
$$
那么 $G$ 实偶，属于 $C_c^4$，$2G(\log N)=1$。正支撑在 $(\log(3N/4),\log(4N/3))$，因 $e^{1/4}<4/3$。写 $T=512 b$。有
$$
       \|G\|_\infty\le N^3,\qquad
       |h(y)|\le N^3 2^{-10 b}(T/|y|)^2\qquad (|y|\ge T).           \tag{2336}
$$
事实上 $\sigma$ 的变换是 $c_0^{-1}\operatorname{sinc}(y/(8b))^{2b}$，$\operatorname{sinc} z=\sin z/z$ 且在零处取 1。频移后各个 sinc 在尾段模至多 $8b/(|y|-2b)\le(8/510)T/|y|<(T/|y|)/32$。这与 (2335) 给结论。

**整个矩阵**，下标 $0\le i,j<R$，为
$$
 \boxed{\quad (B_t)_{ii}=0,\qquad
   (B_t)_{ij}=\sum_{p>5\ {\rm prime}}
             \frac{\log p}{\sqrt p}\lambda_t(p) G(\log p-|i-j|H)
             \quad(i\ne j).\quad}                                   \tag{2337}
$$
因 $G$ 的支撑，非零项都在 (2333)，特别 $p>Y$。$N$ 到 $Y$ 的间隔无需有任何先验计数。也可用不等距的实数 $z_0<\cdots<z_{R-1}$，相邻差至少 $H$，将 $|i-j|H$ 换成 $|z_i-z_j|$，只需把 (2333) 相应换到这些差的两边。后一版本无需矩阵为 Toeplitz。

## 3. 只在证明里使用真零点

### 3.1 两次相减

对固定轴和 $a=1$ 或 $a\mid t$，取
$$
      K_a=\mathbb Q(\zeta_M,A^{1/a}),\quad L_a=K_a(i),\quad
      d_a=a\varphi(M).
$$
下标 $a$ 在本节是整分母。次数分别为 $d_a,2d_a$，全虚。对任意一族按域给定的量 $v(E)$ 置
$$
 \mathscr D_t v=
     \frac1{\varphi(M)\varphi(t)}
       \sum_{a\mid t}\mu(t/a)\left(v(K_a)-\tfrac12 v(L_a)\right).
                                                                    \tag{2338}
$$
$t=1$ 也照此式。$v(E)$ 将依次为次数、常数 1、未归一的系数 $c_E(k)$ 及每个零点的重数。故 $\mathscr D_t [E:\mathbb Q]=0$，$\mathscr D_t1=\mathbf1_{t=1}/(2\varphi(M))$。每次对 $a$ 求和时，
$$
         \sum_{a\mid t}|\mu(t/a)|a/\varphi(t)\le2,
$$
因奇素数有 $(\ell+1)/(\ell-1)\le2$。

对 $x=z_i-z_j$ 用 [TRACEFIT (355)、§1.1](TRACEFIT.md) 的测试函数 $G(u-x)$，取未除次数的式子，再用 (2338)。这里逐个对上述 $K_a,L_a$ 的 Dedekind zeta 使用 §1 指明的 GRH，$a=t$ 或 $a=t/\ell$（$t=1$ 只取 1）。Gamma 项由次数项相消，判别式项由 $G(-x)=0$ 消失，极点项是
$$
   O_{ij}=2(\mathscr D_t1)\cosh(x/2)
                          \int_{\mathbb R}G(u)\cosh(u/2)\,du .
$$
即使该项极大也只占秩至多 2，因 $\cosh$ 是两个指数函数的线性组合。令 $m_E(y)$ 是 $1/2+iy$ 的重数，在所有域的纵坐标并集上取值。于是
$$
 \begin{split}
  \sum_{k\ge2}\frac{\mathscr D_t c(k)}{\sqrt k}
                [G(\log k-x)+G(-\log k-x)]
     &=O_{ij}-\sum_y h(y)e^{iyx}\mathscr D_t m(y).
 \end{split}                                                        \tag{2339}
$$
右侧零点和由 (2336) 和下一节的高度界绝对收敛。

### 3.2 算术对角与其余素数幂

若 $p\nmid30M$，则 $c_{K_a}(p^s)/(d_a\log p)$ 是 $p^s$ 的 Frobenius 作用平凡的指示；添 $i$ 后再要求 $p^s\equiv1\bmod4$。这里指 $p$ 的 Frobenius 的 $s$ 次幂，见 [SPLIT §2](SPLIT.md)。所以 $\mathscr D_t c(p)=\lambda_t(p)\log p$，而 $\mathscr D_t c(p^s)=0$ 对所有偶数 $s$。在任意位置，由剩余次数和均有 $|\mathscr D_t c(p^s)|\le4\log p$。

在 $x=0$，若 $p\nmid M$ 且有贡献，必有 $M\mid p^s-1$，即使 $p=2,3,5$ 也由素于 $p$ 的单位根约化仍互异得到。支撑内只有 $k=N$ 是 $1\bmod M$ 的数，且 $N$ 不是完全幂。若 $p\mid M$，仍须 $w_p\mid p^s-1$，故根表恰将这些项全部消去。因此 (2339) 左侧对角恒等于
$$
                   \alpha=\frac{\log N}{\sqrt N}\lambda_t(N).
$$

对 $i\ne j$，左侧只需看 $G(\log k-|x|)$。设 $r=|i-j|\ge1$，则 $k>e^{rH}/(2N)$。一次项恰是 (2337)，二次项因 $p>\sqrt{e^H/(2N)}>30M$ 全消。其余设为 $U_{ij}$，并置 $U_{ii}=0$。对任意 $Z\ge1$，
$$
   \sum_{p^s>Z,\ s\ge3}\frac{\log p}{\sqrt{p^s}}
      \le Z^{-1/8}\sum_{p\ {\rm prime}}\sum_{s\ge3}\frac{\log p}{p^{3s/8}}
      <512 Z^{-1/8}.
$$
此处包括 2。事实上几何级数放大因子 $1/(1-2^{-3/8})<5$，整数上的 $\sum_{n\ge2}(\log n)n^{-9/8}<65$，由单峰函数积分 64 再加最大值。故
$$
  |U_{ij}|\le2^{11}N^3 (2N)^{1/8}e^{-rH/8},\qquad
              \max_i\sum_j|U_{ij}|<N^{-6}/32 .                    \tag{2340}
$$
最后对两边各取 $r\ge1$，用 $e^{-H/8}\le(2N)^{-12}$。于是 $U$ 对每个单位向量的二次型模小于此界（逐项用 $2|v_i v_j|\le |v_i|^2+|v_j|^2$）。

### 3.3 低纵坐标的秩

对每个 $E=K_a,L_a$，按各自的 GRH，用 [SPLIT §§2.1、3.1 (8)](SPLIT.md) 取 $s_0=1/2+T$，$d_E=[E:\mathbb Q]\le2M^2$，得
$$
 \sum_y m_E(y)\frac{2T}{T^2+y^2}
 \le d_E\big(\log(15d_E)+\log(s_0/(2\pi))\big)
           +2/s_0+2/(s_0-1)<5d_E\log N .                         \tag{2341}
$$
确实 $s_0<N,\ b\ge42$。两侧均计重数。于是 $|y|\le T$ 的总重数，或 $|y|>T$ 上以 $(T/|y|)^2$ 加权的总重数，分别小于 $5d_E T\log N$。

对给定 $y$，记
$$
    u(y)=\sum_{a\mid t}\mu(t/a)m_{K_a}(y),\qquad
    v(y)=\sum_{a\mid t}\mu(t/a)m_{L_a}(y).
$$
两者都是 $\varphi(t)$ 的倍数。第一项正是 (869) 中单轴阶 $t$ 的循环子群的 $g^\circ$。另添 2 部得到阶 $2t$ 的循环子群，其 $g^\circ$ 是 $v-u$，因 $t$ 奇，故第二项亦得证。没有假设相减后一定非负。$\mathscr D_t m(y)$ 非零必有 $|u(y)|+|v(y)|\ge\varphi(t)$。由 (2341)，低段有效的**不同**纵坐标数满足
$$
 \#\{y:\ |y|\le T,\ \mathscr D_t m(y)\ne0\}
 \le 15\varphi(M) T\log N\sum_{a\mid t}|\mu(t/a)|a/\varphi(t)
 \le15360\varphi(M)b^2.                                            \tag{2342}
$$
这是将 $R$ 中的一个分母因子省掉的步骤。不需要假定零点单纯或两域的零点独立。

令 $w_y=(e^{iy z_i})_i$。矩阵 $w_y w_y^*$ 秩为 1。故 $O$ 减 (2339) 的低段和所得实对称矩阵 $L_0$ 秩至多 $15360\varphi(M)b^2+2<R/4$。高段和记为 $L_1$。由 (2336)、(2341) 及 (2338)，
$$
   \sum_{|y|>T} |h(y)\mathscr D_t m(y)|
       \le20 T\log N\,N^3 2^{-10b}<N^{-6}/32 .                     \tag{2343}
$$
末步用 $32\cdot20\cdot512 b^2<2^{b-1}<N$，从 $b=42$ 起核首项与相邻比。对任何正交单位组 $(v_j)$，
$$
       \sum_j|v_j^* L_1 v_j|
         \le\sum_{|y|>T}|h(y)\mathscr D_t m(y)|\,\|w_y\|^2
         <R N^{-6}/32 .
$$
这里仅用向正交组投影不增范数。没有把矩阵每个条目误差乘边长后当作特征值的逐个误差。

## 4. 中间特征值

综合 (2339)–(2343) 得
$$
             B_t+\alpha\,\mathrm{Id}=L_0-L_1-U.                   \tag{2344}
$$
把 $B_t$ 的 $R$ 个实特征值从小到大编号 $1,\ldots,R$。若第 $j$ 项 $\beta_j$ 满足
$$
         j\ge R/3,\qquad R+1-j\ge R/3 ,
$$
则 $|\beta_j+\alpha|\le N^{-6}$。否则至少有维数 $R/3$ 的空间，在它的每个单位向量上左侧二次型同号且模大于 $N^{-6}$。这是取相应一端的正交特征向量张成的空间。与 $L_0$ 的核相交后维数仍大于 $R/12$。在交集取一组正交单位基，右侧二次型模之和小于 $R N^{-6}/16$，矛盾。由 $\sqrt N/\log N<N$ 得 (2334)。

这个证明对每个 $Y$ 是确定性的。也可把实常数与矩阵按代数误差区间计算，点态容许额外 $1/4$ 的归一化误差后再与 $1/2$ 比较仍能判准。其代价可能极高。斜对角上各项非常大，最大特征值可能与问题中的价格不在一个数量级。

## 5. 对应于 (12) 的一个算术输入

固定 $n\ge42$，令 $Y=2^n$。对所有 $2^{41}<N=2M+1\le Y$、$M$ 奇、$N$ 非完全幂，逐一用 (2337) 的 $t=1$ 矩阵。保留 $-(\sqrt N/\log N)\operatorname{med} B_1>1/2$ 的 $N$，在每轴取
$$
       h_A^{\rm far}(N)=
       M\left/\prod_{\substack{\ell^a\mid M,\ a\ge1\\
             -(\sqrt N/\log N)\operatorname{med} B_{\ell^a}>1/2}}\ell\right. .
$$
此处 $\ell$ 仅为素数。以这些行及 $h_9^{\rm far},h_{25}^{\rm far}$ 为两阶，按 [COMPARABLE (2290)–(2292)、§3](COMPARABLE.md) **直接用实阶版** $X_M^*,l_M^*$，不用零点版也不用差分。所得同 top 有序异对加一次对角记为 $\mathcal Q_{\rm far}(Y)$。由 (2334) **每个有限截断**都有 $\mathcal Q_{\rm far}(2^n)=\mathcal Q^*(2^n)$。故单一未证条件可以写成
$$
       \boxed{\quad\mathbf S_{\rm GRH}^{\rm far}\colon\qquad
          \liminf_{n\to\infty}\mathcal Q_{\rm far}(2^n)
                            \le .026233381 .\quad}                  \tag{2345}
$$
于是仅在 §1 的两族 GRH 下，若 (2345) 成立，由 COMPARABLE §3、[FRONT §6.12](FRONT.md) 及 $\sqrt{.001446490823011}+\sqrt{.026233381}<.2$ 得原 D-CRIT §10 (12) 的 $B_V<1/25$。这对每个固定 parity、任意有限面板、每颗一次指定目标和同一份新旧全体历史成立。故有 (N)，P1 给 LP，另加 A2、V 给 [REPORT §3.1](REPORT.md) 的密度结论。这里没有借用其它零点假设。若要接回 T，也可在每个有限素数上端用恢复的两阶直接代回 [GRH (1)](GRH.md) 的相应有限子表，保留真实旧前缀和所有交叉；(2345) 本身不声称推出 T。

**为何还缺一步。** (2341) 将零点数和尾段控制到足以准确使用特征值的程度，未估计哪些矩阵的中间谱落在门槛的哪一边。每个 $Y$ 的输入是 $p>(2Y)^{95}$ 的远处素数，不是短轴条件下的大指标计数。若只在每个带用逐域绝对误差，矩阵中同一个系数的误差在整条平行线上重复，不能用独立误差的平均代替。下面令既有的局部替换穿过这个检验，指出完整函数方程实际多给了什么。

## 6. 更短的支撑已经能排除前述两窗替换

本节只需第一族。以下正性界单独使用时，GRH 恰在 $\zeta_{\mathbb Q(\zeta_\ell)}$ 和 $\zeta_{\mathbb Q(\zeta_\ell,9^{1/\ell})}$，亦可把第二域的 9 换成 25。应用到 (2229) 时，原来取真位置另用 [JOINTTRACE §1](JOINTTRACE.md) 登记的假设。

设 $Y\ge2^{41},\ V=\log Y,\ b=\lceil\lg Y\rceil$。$\ell\le Y$ 为奇素数，$E=\mathbb Q(\zeta_\ell,9^{1/\ell})$，$d=(\ell-1)^2$。记 $a(k)=c_E(k)/d$ 为真值。考虑任何更改 $\widetilde a$，仍只在素数幂上有支撑，且
$$
 \begin{gathered}
       0\le a(p^s)\le\widetilde a(p^s)\le\log p,\qquad
          \widetilde a(p^s)=a(p^s)\quad(p>Y),\\
       \widetilde a(P)-a(P)=\log P
                   \quad\text{对某颗素数 }3\le P\le Y .
 \end{gathered}                                                       \tag{2346}
$$
**结论。** 保持真次数、判别式和 Gamma 因子，(355) 的右边换成 $\widetilde a$。存在 Fourier 变换非负的实偶 $C_c^4$ 测试使右边严格为负，且
$$
           \operatorname{supp}g\subset
          [-1300\ell V^2,1300\ell V^2].                             \tag{2347}
$$
所以不能在这一支撑内配上任何满足 (355) 的正测度，不限于带整数重数的对称点列。这里不需要在形式对象上检验高度或包含。

### 6.1 可以核验的最小特征值

取 $2b$ 个 $[-1/4,1/4]$ 均匀概率密度之卷积，除以 0 处值，得 $S$，支撑 $[-b/2,b/2]$。任选 $1\le z\le Y$，令
$$
 W_z(x)=S(x)+\tfrac12\big(S(x-\log z)+S(x+\log z)\big),
 \qquad h_z(t)=\int W_z(x)e^{itx}dx.
$$
$W_z$ 非负，至多 2，支撑于 $[-2V,2V]$。$h_z$ 也是非负，因为变换为 $(1+\cos(t\log z))\operatorname{sinc}(t/4)^{2b}$ 乘以不超过 $b$ 的正常数。故 $|t|\ge8$ 时 $h_z(t)\le2b2^{-2b}(8/|t|)^2$。

取 $J=\lceil160\ell V\rceil+1$，$s_i=8iV,\ 0\le i<J$。定义实对称矩阵 $A_z$，每项为真域 (355) 的右端用 $g(x)=W_z(x-s_i+s_j)$ 的值，**只在 $i=j$ 时除去整个素数幂项**。这样 $A_z$ 的算术输入仅有 $k\ge Y^6$，对角只用常数与积分。令
$$
            C_z=2\sum_{k\ge2}\frac{a(k)}{\sqrt k}W_z(\log k).
$$
则
$$
        \boxed{\qquad C_z\le\lambda_{\min}(A_z)
                              < C_z+1/(8Y).\qquad}                   \tag{2348}
$$

**证明。** 由 $E$ 的 GRH 和真式 (355)，$A_z-C_z\mathrm{Id}$ 是
$$
           d^{-1}\sum_\gamma h_z(\gamma)w_\gamma w_\gamma^*,
           \qquad w_\gamma=(e^{is_i\gamma})_i
$$
（纵坐标计重数），故半正定。由 (2341) 的同一计算取 $T=8,\ d_E\le Y^2$，右端取 $5d_E V$；对 $\mathbb Q(\zeta_\ell)$ 的 Dedekind zeta 使用同一 GRH 计算。$E$ 在 $|\gamma|\le8$ 处的**不同**纵坐标数小于
$$
       40(\ell-1)V+40(\ell-1)^2 V/(\ell-1)<80\ell V.
$$
第一项付圆分域出现的全部点，余下的在 $E$ 中重数由 (869) 至少为 $\varphi(\ell)$。所以垂直于所有这些 $w_\gamma$ 的空间维数大于 $J/2$。其正交单位基上高段的二次型总和至多 $J\cdot2b2^{-2b}40V$，故有单位向量的值不超过 $160 b V 2^{-2b}<1/(8Y)$，使用 $1280 b V<Y$。这证明 (2348)。实对称矩阵可取实单位特征向量。

### 6.2 正性受损的量

取 $z=P$。将 (2346) 代入 $A_P$ 对应的规则，对角不变；非对角的差在 $r=|i-j|\ge1$ 有
$$
 \big|(\widetilde A_P-A_P)_{ij}\big|
    \le 16Y V\,Y^{1-4r}.
$$
因为仅 $p\le Y,\ k=p^s\ge Y^{8r-2}$ 有变，至多 $Y$ 颗，逐颗的幂尾用几何和放大不到 4 倍，两项的 $W_P$ 共至多 4。行绝对和至多 $64V/Y^2<1/(8Y)$。同时
$$
             \widetilde C_P-C_P\ge
                       2 W_P(\log P)\log P/\sqrt P\ge1/\sqrt Y .
$$
在 (2348) 的最小单位特征向量 $v$ 上，$\widetilde A_P-\widetilde C_P\mathrm{Id}$ 的值严格小于 $1/(4Y)-1/\sqrt Y<0$。对应实偶测试为
$$
       g(x)=\sum_{i,j}v_i v_j W_P(x-s_i+s_j),\qquad
       \widehat g(t)=h_P(t)\left|\sum_i v_i e^{its_i}\right|^2 .
$$
最远端至多 $2V+8V\lceil160\ell V\rceil<1300\ell V^2$，证毕。

在 [EVENSPECTRUM §1](EVENSPECTRUM.md) 的第一窗取任一已改位置 $P$，用该处的 $\ell$ 和 $Y=2X_0$。由 (2229)，$h_P$ 被除以 $\ell$，$\ell\Vert (P-1)/2$，所以 (2325) 一次项在本域从 0 变成 $\log P$（归一化后）。这里 $h_P$ 在叙述阶时指 9 的阶。第一窗其它变动也只能增加完全分裂指示。第二窗删除的素数全大于 $Y$，与本分母互素，(2325) 对它们的全部幂均未变。因此满足 (2346)，被 (2347) 排除。若改用 (2334)，在 $M=(P-1)/2,\ t=\ell$ 上 (2333) 的一次项也全为真，故恢复的是**改前**的分裂位。后一个检验在较大模数处读更多信息。

(2348) 将短段与远处的误差联系到 $1/(8Y)$ 的精度，仍依赖完整的长段。该结论排除了一类固定尾部的更改。它没有排除在真表中自然出现大量相同分裂位的可能，也没有从 (2348) 的逐域陈述推出 (2345) 的共同价格。

## 7. 重放与适用范围

在本目录运行

~~~sh
set -euo pipefail
python3 -I -B -S code/remote.py | cmp - code/receipts/remote.txt
OPENBLAS_NUM_THREADS=1 python3 -I -B code/remotematrix.py | cmp - code/receipts/remotematrix.txt
python3 -I -B code/remotetoy.py | cmp - code/receipts/remotetoy.txt
~~~

* 第一项用有理数检验各端点和所用的间距界。对 $3\le M\le20001$ 的 9989 个非幂候选，根表共 87 个根。对 $7\le p\le1500$ 的素数，检查 16288 个局部幂次，含 8144 个偶次。当取 $M=(p-1)/2$ 为奇数时，与 fibrekit 核对 784 个轴项，含 405 个负值。对 $7\le N\le14001,\ N\equiv3\bmod4$，正负两端误差分别加在 (2332) 真值上，恢复 1664 个素数例和 5318 个合数例，核 11720 个分母。这里没用远处素数的超长表。
* 第二项以 NumPy 2.3.5 测 (2344) 的推论。用两个指数的和及多对实频率模拟有符号低段，另加小扰动，取等距或不等距位置，再隐藏对角。边长 17 到 1169，290 例。此项只测矩阵运算。
* 第三项用 mpmath 1.3.0 测 (2339) 的符号和系数，**不作零点齐全性证明**。取 $M=3,N=7,t=1,H=\log32$，以六个半宽 $1/24$ 的均匀密度卷积，表中没有根。$K_1=\mathbb Q(\zeta_3)$，$L_1=\mathbb Q(\zeta_{12})$。按模 3 和 4 的单位类直接对 Euler 因子，未除次数的字符分解分别为 $\zeta L_{-3}$ 和 $\zeta L_{-3}L_{-4}L_{12}$。所以实际组合为 $(1,1,-1,-1)/4$。对 2、3 也用对应的局部值。检出的正纵坐标到 85 各有 23、37、41、55 个。移位为 $0,1,2,3$ 倍 $H$ 时，算术端所用非零素数幂各为 1、8、105、2410 项，移项后差的绝对值均小于 $.000093$，未作舍入修正。这是小范围数值对照，$N,H$ 不在 (2334) 的适用范围。
