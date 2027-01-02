# 只用远处惰性素数的一个分裂位恢复前段

## 1. 任意奇分母（P-GRH-110 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本篇的预测方向与 [DUALRAY (3527)](DUALRAY.md) 相反。根分母可以和要查的素数同样大。对给定奇数 $n>1$，**只用第二族**
$$
     K_t=\mathbb Q(i,\zeta_n,9^{1/t},25^{1/t}),
       \quad 1<t\mid n,                                             \tag{3539}
$$
即 $(n,t,t)$ 的 Dedekind zeta 在开带内的零点假设。在每个 $F_t=\mathbb Q(\zeta_t)$ 上用 [VERTICAL (3454)–(3458)](VERTICAL.md)，把其中 $m,n$ 换成 $n,t$。射线角色的零点位置均由相应 (3539) 传下。无额外的 Artin 或 Hecke 假设。计算公式本身无需输入零点、导子或根数。

固定 $w=(w_1,w_2)\in\mathbb Z^2$，$(w_1,w_2,n)=1$，称为方向。对 $r>5$ 为惰性素数且 $r\equiv1\bmod n$，读一个 0、1 值
$$
    b(r)=\mathbf1_{\{(3^{w_1}5^{w_2})^{(r-1)/n}=1\bmod r\}} .
                                                                    \tag{3540}
$$
乘幂在单位群中，取 9、25 代替 3、5 给同一值。两坐标方向分别读一个轴的指标能否被 $n$ 整除。允许任意整数参数
$$
 \begin{gathered}
  J\ge128,\qquad X=e^J,\qquad 3\le n\le X,\quad n\ {\rm odd},\\
  d=\varphi(n),\quad s=\tau(n)-1,\quad h=16J,\quad
  N=4096dsJ,\qquad B\ge 12h,\quad H=NB .                              \tag{3541}
 \end{gathered}
$$

**定理。** 只给出满足 (3540) 位置条件且落在下列集合的 $r$ 的位 $b(r)$，
$$
   \mathcal I=\{r:\ |\ln r-uB|\le5h
                         \ \text{对某个 }1\le u<N\},                 \tag{3542}
$$
便能按 §2 的显式公式同时恢复**每一个** $5<p\le X$、$p\equiv3\bmod4$、$p\equiv1\bmod n$ 的素数的 $b(p)$。这里素数位置本身由整数筛或试除给出。区间互不相交，最小 $r\ge X^{112}$，取 $B=12h$ 时最大 $r$ 小于 $\exp(2^{20}dsJ^2)$。$B$ **没有上限**。不需要远处的其它分母或方向，不需任何素数幂的分裂位，尤其不读 $p$ 自己的高次幂。恢复大量小素数时可以重复使用同一组输入。

这条结论要求精确的远处信息。允许使用极大的有限素数表，绝非可行的前缀枚举。其用途是把全部分母的真位联系到另一批极为稀疏的素数上，给出 (3507) 所缺估计的另一种算术表述。下面也给出对误差的显式容差。

## 2. 一个没有未知参数的矩阵

令 $g$ 为 $h$ 个 $[-1,1]$ 均匀概率密度和两个 $[-2h,2h]$ 均匀概率密度的卷积。因此它是实偶函数，支撑在 $[-5h,5h]$，属 $C_c^4$。有
$$
 \begin{gathered}
   W(y)=\widehat g(y)=(\sin y/y)^h(\sin(2hy)/(2hy))^2,\qquad
           0\le W(y)\le\min(1,|y|^{-h}),\\
     0\le g(x)\le1/(4h),\qquad
       g(x)\ge1/(8h)\quad(|x|\le J).
 \end{gathered}                                                       \tag{3543}
$$
取连续延拓。最后的两界用三角形密度 $(1-|x|/(4h))_+/(4h)$ 与支撑在 $[-h,h]$ 的概率密度卷积。

对实数 $z$ 形成 $N$ 阶 Hermitian Toeplitz 矩阵 $A(z)$。对角全为 0，第 $u$ 条下对角线取
$$
        A_{u0}(z)=
         -\sum_r (nb(r)-1)\frac{\ln r}{\sqrt r}\,
                      g(\ln r-u B)e^{-iz\ln r}\quad(1\le u<N),       \tag{3544}
$$
只过 (3542) 的惰性素数 $r\equiv1\bmod n$。记 $L(z)$ 为按小到大排列的第 $N/2$ 个特征值（从 1 计，含重数）。再置
$$
           R=\lceil X^{40}\rceil,\qquad K=RH,\quad
    \langle f\rangle= \frac1K\sum_{|j|<K}(1-|j|/K) f(j/H).          \tag{3545}
$$
求和权之和为 1。输出为
$$
   \boxed{\qquad
     Y(p)=\frac{\sqrt p}{g(\ln p)\ln p}
           \Re\left\langle L(z)e^{iz\ln p}\right\rangle,\qquad
     |Y(p)-(n b(p)-1)|<X^{-8}.
    \qquad}                                                         \tag{3546}
$$
用 $b(p)=\lfloor (Y(p)+1)/n+1/2\rfloor$。若计算每个 $L(z)$ 另有不超过 $X^{-2}$ 的绝对误差，最后算 $Y(p)$ 时还有 $1/4$ 的绝对误差，依然正确。这由 $8h\sqrt X<X$ 与 $n\ge3$ 得到。重特征值不要求先分离。例如对近似矩阵逐项误差小于 $X^{-2}/(2N)$，用算子范数及 §4 的子空间比较只损失 $X^{-2}/2$；另一半可在有理 Hermitian 矩阵上用惯性二分。比较实阈值时减去该阈值的单位阵倍数，在非零对角元处作合同消元；若只有非零非对角元，改用两个基向量的和或加 $i$ 倍后取和即可得到非零对角元。全零余块记为相等重数。由此无需假设单根。

## 3. 从 (3539) 到一个带符号的显式公式

### 3.1 用小次数角色得到一个位

对 $t\mid n,\ t>1$ 写 $d_t=\varphi(t),\ k_t=d/d_t$。取 $U_n=(\mathbb Z/n)^\times$，$V_t=\ker(U_n\to U_t)$，$|V_t|=k_t$。从 $U_n$ 的角色取 $\mathcal X_t$，在 $V_t$ 上给每个角色恰取一次。可行性可由逐个添生成元证明：添 $a$ 时取最小的 $b>0$ 使 $a^b$ 在旧群中，把其既定值的任意 $b$ 次根赋给 $a$，所得扩张良定义。把 $\chi\in\mathcal X_t$ 提到模 $4n$，模 4 方向平凡；记 $\chi_4$ 为模 4 的非主实角色。

在 $F_t$ 上取 VERTICAL §1 的两列本原角色：来自 $(\chi,w\bmod t)$ 和 $(\chi\chi_4,w\bmod t)$。在每个 $t$ 上 $w\bmod t\ne0$，故两者均非主。将两列取差并乘 $1/(2k_t)$，再对 $t,\chi$ 求和。用 $c(j)$ 记 (3455) 系数如此合并的结果，$A_*$ 记 $\ln Q$ 的合并，$\sigma$ 记零点测度的合并。每列的 $Q$ 至多 $(900nt^3)^{d_t}$，故
$$
   |A_*|\le 5nJ,\qquad |c(p^a)|\le n\ln p .                         \tag{3547}
$$
这里用 $\sum_{t\mid n} d_t=n$，非素数幂处为零。由 (3456) 得任意 $f\in C_c^4$ 的恒等式
$$
   \int\widehat f\,d\sigma =
       A_* f(0)-
        \sum_{j\ge2}\frac{c(j)f(\ln j)+\overline{c(j)}f(-\ln j)}
                                {\sqrt j}.                         \tag{3548}
$$
两列的 Gamma 项相同，故完全消去。真实纵坐标位于实轴，$\sigma$ 是带符号的实测度。其支撑在区间中的点数上界要加**未乘权**的两个零点数，不能用有号的质量来代替。

对每个素数 $p\nmid30n$ 有
$$
 \begin{gathered}
   c(p)=(n b(p)-1)\ln p\quad
          (p\equiv3\bmod4,\ p\equiv1\bmod n),\\
   c(p)=0\quad\text{在其余位置},\qquad c(p^2)=0 .
 \end{gathered}                                                      \tag{3549}
$$
为证，$p\not\equiv1\bmod t$ 的一次系数为 0。否则由 (3477) 前的单角色恒等式，第一列的一次系数除以 $\ln p$ 为
$$
         \chi(p)\sum_{\alpha\in U_t}
                        e_t(\alpha w\cdot\mathbf x_p),
$$
$\mathbf x_p$ 为同一生成元下的指数对。第二列多乘 $\chi_4(p)$。由 $V_t$ 的正交性，$\chi$ 的平均只留下 $p\equiv1\bmod n$。此时模 $n$ 的非零余数按加法阶分为 $t>1$ 各组，故对 $t$ 求和恰给
$\sum_{j=1}^{n-1} e_n(j w\cdot\mathbf x_p)=n b(p)-1$。
平方处，无论来自一次素理想的二次项还是二次素理想的一次项，乘子的比值都为 $\chi_4(p)^2=1$，由 [RAYGAUSS §2.1](RAYGAUSS.md) 的范数扭曲和 (3455) 的本原化即得。这里只需好位置的一、二次项。精确的平方消去是只给远处素数一次项就够的原因。

### 3.2 一个共同对角项

写 $v(y)_a=e^{ia B y}$，$0\le a<N$。对 $|z|\le R$ 令
$$
  Z(z)=\int W(y-z)v(y-z)v(y-z)^*\,d\sigma(y).
$$
在 (3548) 中取 $f(x)=e^{-izx}g(x-uB)$。变换为 $e^{iu B(y-z)}W(y-z)$。取 $u=0$ 得 $Z$ 的全部对角项等于
$$
 D(z)=A_*g(0)-\sum_{2\le j\le e^{5h}}
       (c(j)e^{-iz\ln j}+\overline{c(j)}e^{iz\ln j})
                         \frac{g(\ln j)}{\sqrt j}.                    \tag{3550}
$$
取 $1\le u<N$，则无 $f(0)$ 项，无负对数项。由 (3549)，一次素数给 (3544)，平方为零（坏素数的平方小于 $e^{7h}$），高次幂用绝对和。更确切地
$$
       Z(z)=D(z)I+A(z)+E(z),\qquad \|E(z)\|_{\rm op}< X^{-10}.        \tag{3551}
$$
事实上所有未读项均有 $p^a\ge e^{7h},\ a\ge3$。由 (3547)，每项矩阵元误差至多
$$
  n e^{-7h/8}\sum_{p}\frac{(\ln p)p^{-9/8}}{1-p^{-3/8}}
                    \le 2^{12} X^{-13} .
$$
最后由 $1-2^{-3/8}>1/8$ 和 $\sum_{v\ge2}(\ln v)v^{-9/8}\le 1+\int_1^\infty(\ln x)x^{-9/8}dx=65$。乘 $N$ 给所需算子界；$s\le n,\ d\le n,\ 4096J\le X^{1/4}$，所以 $N\le X^{9/4}$。

## 4. 用中间特征值求对角项

只在这里用零点位置和局部计数，均来自 (3539)。对任一单列，由 (3458) 得 $|y-z|\le4$ 的点数按重数计至多
$$
   17\big(\tfrac12\ln Q+d_t(12+\ln(3+|z|))\big)
                           \le 17\cdot45d_tJ .
$$
其中 $|z|\le R\le2 e^{40J}$。对每个 $t$ 有 $2k_t$ 列，故这部分对 $Z(z)$ 的贡献为秩至多
$$
                  1530dsJ< N/2                                    \tag{3552}
$$
的 Hermitian 矩阵，不要求正定。一个零点一次只给一个秩一矩阵，重数或重合坐标都不破坏上界。

对 $|y-z|>4$，$j\le |y-z|<j+1$ 的每个单列总质量至多 $4d_t(45J+\ln(j+1))$。用 (3458) 在 $z\pm j$ 各一次即可。合并时可以按绝对权之和，得该带总变差至多 $4n(45J+\ln(j+1))$。用 $\|v\|^2=N$，尾部算子范数不超过
$$
   4 N n\sum_{j\ge4} j^{-h}(45J+\ln(j+1))<X^{-14}.                 \tag{3553}
$$
例如 $\ln(j+1)\le j$，$\sum_{j\ge4} j^{-h+1}\le2\cdot4^{-h+1}$，$N\le X^{9/4}$，用 $\ln4>1.38,\ J\ge128$ 即可。

秩小于 $N/2$ 的 Hermitian 矩阵在第 $N/2$ 个特征值上为零。算子误差 $\eta$ 至多将每个有序特征值移动 $\eta$：在前 $i$ 个特征向量张成的子空间上 Rayleigh 商至多增加 $\eta$，与另一矩阵最末 $N-i+1$ 个特征向量张成的子空间相交，反向也同理。由此 (3551)–(3553) 推出
$$
                     |L(z)+D(z)|<2 X^{-10}.                        \tag{3554}
$$
不必知道哪个特征值源于哪个零点。使用最小特征值会受到负权影响。带符号零点的处理也不把另一角色的零点当成同一角色的共轭对。

## 5. 取出一颗或一批小素数

由有限等比和乘其共轭，$0<|\beta|\le H$ 时
$$
 \left\langle e^{iz\beta}\right\rangle
     =\left|\frac{\sin(K\beta/(2H))}
                   {K\sin(\beta/(2H))}\right|^2
     \le\frac{\pi^2}{R^2\beta^2}.                                  \tag{3555}
$$
在 (3550) 乘 $e^{iz\ln p}$。只有 $j=p$ 的第一项有频率零，对应 $c(p)$ 而非其共轭。其它频率，包括常数项移来的一项，绝对值在 $[1/(2X),5h+J]$ 中。下界只需在 $j=p\pm1$ 处用 $\ln(1+1/p)\ge1/(p+1)$，上界小于 $H$。用 (3547)、(3543) 和 $\sum_{j\le U}j^{-1/2}\le 2\sqrt U$，(3550) 的全部系数模和至多
$$
      5nJ+20 n h e^{5h/2}<X^{43}.
$$
故非零频率的总泄漏小于 $X^{-33}$。由 (3554)
$$
    \left| \left\langle L(z)e^{iz\ln p}\right\rangle
             -c(p)g(\ln p)/\sqrt p\right|<3X^{-10}.
$$
所求的 $p$ 大于 5 且 $n\mid p-1$，所以 $p\nmid 30n$。由 (3549) 得 (3546)。上述恢复同时覆盖所有位置，未给每个素数单独重选零点。

### 5.1 从远端数据的扰动到小素数的变化

令第二份远端序列也只在 (3542) 给值，不预设它为真。由其 (3544) 得 $\widetilde A$，令
$$
        \delta(z)=\|\widetilde A(z)-A(z)\|_{\rm op},\qquad
        \mathcal D^2=\langle\delta^2\rangle .
$$
用两份 (3546) 各自取整，$E$ 为所有错误位置。则
$$
  \boxed{\qquad
        \sum_{p\in E}\frac{\ln^2 p}{p}
                \le\frac{2^{11} h^2}{n^2}\mathcal D^2 .
  \qquad}                                                         \tag{3556}
$$
确实每个错误点有 $|\widetilde Y(p)-Y(p)|>n/3$。由 (3546) 得
$$
        \left|\langle(\widetilde L-L)e^{iz\ln p}\rangle\right|
                     \ge n\ln p/(24h\sqrt p).
$$
在 (3545) 的内积下，$e^{-iz\ln p}$ 各列的 Gram 矩阵对角为 1；由 (3555) 非对角绝对行和小于 $4\pi^2 X^3/R^2<1$。逐项用 $2|ab|\le |a|^2+|b|^2$，二次型至多两倍平方范数。对偶地，上式左边的平方和至多 $2\langle|\widetilde L-L|^2\rangle\le2\mathcal D^2$，故得 (3556)。此外 $\delta(z)$ 可由 $2\sum_{u=1}^{N-1}|\widetilde A_{u0}(z)-A_{u0}(z)|$ 控制。单个分裂位相反所需的误差由 (3556) 直接下界。

### 5.2 原有改值表能通过哪些检验

[JOINTTRACE (2229)–(2231)](JOINTTRACE.md) 的真域调用及各参数沿用其 §1。其两窗内，取 $X_i$ 表示该文窗的左端。任何作用于同一窗且满足 (3525) 的分母在 $X$ 与 $X_i$ 相差常倍（例如 $X_i/2\le X\le 2X_i$）时都小于 $X_i^{.028}$。事实上 $d\le\ln X$，奇数 $n$ 有 $n\le\varphi(n)^2$，故 $n\le\ln^2(2X_i)<X_i^{.028}$。全部这样的局部投影保持原值。此处只说窗内待预测的轨道位，**不**把较早的改动作为真输入。

相反，令 $J=\lceil\ln(2X_1)\rceil$，对每个被改的 $p$ 取 (2229) 中的 $\ell$，$n=\ell$，$w=(1,0)$。仅另用第二族 $(\ell,\ell,\ell)$ 的 GRH。因两轴的真阶都被除掉了一个 $\ell$，该处 $b(p)$ 从 0 改为 1（[JOINTBINS (2221)](JOINTBINS.md) 中 $P^+(F)\le H<X_i^{.445}<\ell$，故 $\ell$ 在 $M_p$ 中只有一次）。由于 (3542) 比第二窗还远，两份远端数据完全相同，$\mathcal D=0$。故**任何一颗**这样的改值都不能同时满足 (3546) 和相同远端一次位的要求，无须对改表的零点作假设。这里 (3546) 指固定真算式对局部表的检验，不由 (2231) 推出。若希望用远端位置继续修补，(3556) 给同一分母下整批改值所需的最低矩阵偏差。这不排除有大量其它改动的表，也没有给真表的未付费用上界。

## 6. 核对与重放

已检索本库 RIGIDITY、WIDEMOMENT、CIRCLEFILL、VERTICAL、LARGERAY、RAYGAUSS 的有限支撑、谱重数与反演。这里要求远处高频块中的真素数一次项，使用带符号 Hermitian 矩阵的中间特征值。局部秩、尾界、公共对角项恢复及抽样误差按 §§3–5 直接证明，无需关于零点单性、间距或线性无关的假设。未用未核实的外部谱估计。

~~~bash
OPENBLAS_NUM_THREADS=1 python3 -I -B code/farprimes.py | cmp - code/receipts/farprimes.txt
~~~

程序以有理数核常数，再作以下检验。

* 对 $3\le n\le201$ 的奇数核对各个非零加法阶合计 27104 项，用 Ramanujan 和与 Möbius 展开比较。对惰性 $5<p\le24000$、$1<n\le199,\ n\mid M_p$ 及五个方向，直接以模幂核 20130 项，含 8052 个单轴样本与 6315 个分母有多个素因子的样本。
* 对四次单位根、正负整数权及 $N=12,16,20$ 检查 1875 个 Gaussian 整数矩阵的中间特征值与误差比较，其中 1632 个改用最小特征值会错。
* 另用 NumPy 2.3.5 作数值诊断。在七个非正交频率点上构造 1023 个 18 阶带符号矩阵，在人工整数频率格上恢复 23 个复数系数，误差小于 $10^{-9}$；反转 Fourier 方向能检出全部 22 个非实系数。此处故意检验一般复系数的 (3550)，实际 (3549) 为实数。以上不包括对 (3542) 中那些极大素数的枚举。
