# 一个模数的全部小指标在窄区间内同时配对

## 1. 允许增减都发生（P-GRH-110 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

§§1–3 用到的全部 GRH 是上述两族在奇数 $m\mid n,\ m\ge3,\ u,v\mid m$ 上的假设，其中 $n\ge3$ 为给定奇数。真域以外没有零点假设。这里 $\ln$ 均为自然对数，$X=e^\lambda$，$T=e^s$。令
$$
 \begin{split}
 d_*&=2n^2\varphi(n),\quad s\ge128,\qquad
                2^{16}d_*s^2\le\lambda\le T^{1/4},\\
 U&=d_*\big(12+\ln(15d_*)+\ln(3+T)\big),\quad
       \tau=1024 U,\quad k=1+\lceil12s\rceil,\qquad S=2k\tau,\\
 l&=\lceil\lambda\rceil,\qquad \rho=8l/T.
 \end{split}                                                       \tag{3084}
$$
有 $U\le2d_*s,\ k\le13s,\ S<\lambda,\ 4\rho<T^{-1/2}$。例如 $\lambda\ge e^{1024}$，$n\le\lambda^{1/4}$ 时可统一取 $s=\lambda^{1/8}/512$，此时 $4\ln\lambda\le s$。

在 $p\ge X$ 上允许任意改动 $3,5$ 的非零剩余类，全部域、所有幂固定使用同一次改值。在 $p<X$ 上保持整行不动。读出 [THINBAND §1](THINBAND.md) 的未分歧分裂系数，坏素数处仍取真值。这里 $X>30n$，故改动都在各域的好素数处。要求在上述各域 $E$ 上都有一个非负实测度，满足 [PASTTRACE (3075)](PASTTRACE.md) 的全部支撑于 $[-\lambda-S,\lambda+S]$ 的等式，$d,A$ 用该域真值。测度不必离散，不要求在不同域之间相容。设
$$
      M_p=(p-1)/2,\qquad
      b(p)=\big((n,M_p),\ (n,M_p/h_p),\ (n,M_p/g_p)\big),            \tag{3085}
$$
$h_p,g_p$ 是 $9,25$ 的阶，括号内为 gcd。改表用相应平方底数给 $\tilde b(p)$。这里只数 $p\equiv3\bmod4$ 的素数。

**定理。** 在 $X\le p\le e^{3/2}X$ 内任取一组 $\mathcal P$，要求每颗的 $b(p)\ne\tilde b(p)$。可以去掉至多
$$
              \boxed{\qquad 4\rho\,|\mathcal P|+\sqrt X\,T^{-3}
                                      \qquad}                       \tag{3086}
$$
颗，将余下每颗 $p$ 配到**互异**的惰性素数 $p'$，使
$$
 X\le p'\le e^2 X,\qquad |\ln(p'/p)|\le2\rho,\qquad
                 b(p')=\tilde b(p)\ne\tilde b(p').                  \tag{3087}
$$
右端位置可落在 $\mathcal P$ 内，方向不可任意倒转。即使添入任意多的其它改动，上式也必须对每个这样的集合成立。对于不同的 $n$ 没有断言同一次配对适用。§4 给 [THREECHAIN](THREECHAIN.md) 首层的具体应用。

## 2. 频率区间与小指标

### 2.1 同时估计一段频率

记 $f,h$ 为 [PASTTRACE (3072)](PASTTRACE.md) 用 (3084) 的共同 $\tau,k$ 得出的函数。对所用任一单域 $E$，$d=[E:\mathbb Q]\le d_*$，$\delta c=\tilde c-c$。有
$$
 \sup_{|\xi|\le T}\left|
   \sum_{0\le x_a\le S}\frac{\delta c(a)}{\sqrt a}
                    f(x_a)e^{-x_a} e^{i\xi x_a}\right|
        \le96U T^{-6},\qquad x_a=\ln(a/X).                           \tag{3088}
$$

证明中仅用这个 $E$ 的 $\zeta_E$ 的 GRH。先将 (3080) 换成
$$
              \sum_\gamma \frac1{1+(\gamma+\xi)^2}\le U .
$$
在 [SPLIT (6)](SPLIT.md) 取 $3/2-i\xi$ 的实部，极点项不超过 $2/3+2$，判别式项至多 $(d/2)\ln(15d)$。Euler 项不超过 $d\sum_{j\ge2}(\ln j)j^{-3/2}<5d$，因 $x\ge2$ 时该函数递减，单列 $j=2$ 后加从 1 起的积分 4 即可。按 [BANDMASS §1](BANDMASS.md) 的级数且用 $\Psi(z+1)=\Psi(z)+1/z$，
$\Re\Psi(3/2-i\xi)-\ln(2\pi)\le5+\ln(3+T)$。加总得所需上界。

在 PASTTRACE §§2–3 中用 $V(\xi+u'),J(\xi+u')$ 与 $P(\xi+z)$ 代替 $V(u'),J(u')$ 与 $P(z)$。这时真实纵坐标只在估计 $V$ 时平移成 $\gamma+\xi$，不平移极点或 Euler 系数。以上求和界给出同一个 $G'$ 测度下界和同一个外部估计。允许 (3078) 中 $Q$ 取复系数，保留正定性和 (3079)，去掉实值结论即可。两张表的预测值仍相同，因 $S<\lambda$ 时计算 $V$ 用到的全部系数未改。用两次 (3073) 及 $k-1\ge12s$ 得 (3088)。比较表只用 (3075) 和非负性。

### 2.2 在方向一致的差上取包含排除

任一有改动的数 $a\le e^{\lambda+S}$ 必为素数。事实上 $p^j$ 只有 $p\ge X$ 时可动，而 $X^2>e^{\lambda+S}$。设
$$
 w(x)=X^{-1/2}(\lambda+x)e^{-3x/2}f(x),\qquad
 \nu_z=\sum_{\substack{0\le x_p\le S\\ p\equiv3\bmod4}}
       w(x_p)\big(\mathbf1_{\tilde b(p)=z}-\mathbf1_{b(p)=z}\big)
                          \delta_{x_p}.                              \tag{3089}
$$
$z$ 取遍 $n$ 的三个正约数的有序组，可包含不可能出现的组，$\delta_{x_p}$ 表示点质量。采用 $\widehat\nu(\xi)=\int e^{i\xi x}d\nu(x)$。则
$$
       \sum_z\sup_{|\xi|\le T}|\widehat\nu_z(\xi)|
                      \le192 U T^{-5}.                              \tag{3090}
$$

确实对约数三元组 $(a,b,c)$，读 (3085) 各分量分别被它们整除的条件。等价于 $m=[a,b,c]\mid M_p$ 且 $b\mid M_p/h_p,\ c\mid M_p/g_p$。因此用第一族 $(m,b,c)$ 的 $c_E(p)/d$ 减第二族同参数的归一化系数，得该事件与惰性条件的交的指标乘 $\ln p$。两域各用一次 (3088)；$m=1$ 时事件在两表相同而不需用域。再逐分量由整除还原相等，系数是 Möbius 函数（由对不同素因子包含排除即得）。每个相等事件最多用 $n^3$ 个条件，事件数亦至多 $n^3$，且 $n^6\le d_*^3\le\lambda^3<T$，故得 (3090)。这里所有频率和同用 $w$。

## 3. 从积分误差到互异的素数

令 $K$ 为积分归一的
$$
          \left(\frac{\sin(Tx/(2l))}{Tx/(2l)}\right)^{2l}.
$$
这是非负的概率密度，Fourier 支撑在 $[-T,T]$，由 (3072) 中同一个区间卷积表示。用 $|y|\le1/\sqrt l$ 上 $\operatorname{sinc}^{2l} y\ge2/3$，以及 $|y|>4$ 上 $|y|^{-2l}$ 的积分，有
$$
 \int_{|x|>\rho}K(x)dx
    \le\frac{6\sqrt l}{2l-1}\,4^{-2l}<e^{-2\lambda},\qquad
        \sum_z\|K*\nu_z\|_\infty\le192U T^{-4}.                      \tag{3091}
$$
后一式用 Fourier 反演、$|\widehat K|\le1$ 和 (3090)。第一式使用 $l\ge\lambda\ge128$。又 $f\le1/(2\tau)$，由卷积得出。由 (3089) 和 $\sum_{a\ge X}a^{-3/2}\le 3/\sqrt X$（对整数取和），
$$
                    \sum_z\|\nu_z\|_{\rm TV}\le 6\lambda\sqrt X ,
$$
此处 $\rm TV$ 指正负两部总质量之和。没有假设修补只动少数位置。

将 $\nu_z$ 的正负两部各自按 $K$ 平移，即质量 $w(x)$ 在 $y$ 处分配密度 $w(x)K(y-x)$。在 $I=[-\rho,3/2+\rho]$ 每个 $y$，只留下 $|x-y|\le\rho$ 的密度，再把同一 $z$ 两侧可配的质量配满。具体地，两侧总密度为 $a,b$ 时，给每一对来源分配双方密度之积除以 $\max(a,b)$，分母为零则给 0。对 $y$ 积分即为非负有限配额。若只问 $0\le x\le3/2$ 上正部来源有多少未配，则总损失至多
$$
 |I|\sum_z\|K*\nu_z\|_\infty+2e^{-2\lambda}\sum_z\|\nu_z\|_{\rm TV}
                       \le 600 U T^{-4}.                            \tag{3092}
$$
第一项来自未截断的两密度之差。截掉远来源后正部缺少配额的增加至多为被截的负部，另计正部自己未送达的尾量即可。因 $\lambda\ge2^{16} s^2$，有 $12\lambda e^{-3\lambda/2}\le T^{-4}$。配到的对满足距离界，每个出现的 $x$ 均在 $[0,2]$，正负部从不同的素数来。每颗至多贡献一个正部和一个负部，配额不会在不同 $z$ 之间重复。

还需从质量转成颗数。由 (3081) 及对 $h$ 作一次绝对矩积分，
$$
 \begin{array}{ll}
 w(x)\ge\lambda/(160\sqrt X\,\tau\sqrt k)&(0\le x\le3/2),\\
 |(\ln w)'(x)|\le 3/2+1/\lambda+16\sqrt k/\tau<2 &(0\le x\le2).
 \end{array}                                                        \tag{3093}
$$
因为 $e^{9/4}<10$，且
$|f'|\le(1/2+1/(2k-2))/(\pi\tau^2)<1/\tau^2$。只保留左端在 $\mathcal P$ 的配额，每笔除以左端的 $w(x)$ 再乘 $e^{-4\rho}$，即得一个每行、每列总和均不超过 1 的矩阵。列界用 (3093) 及两端距离至多 $2\rho$。由 (3092) 矩阵总和至少
$$
 e^{-4\rho}\left(
       |\mathcal P|-\frac{96000 U\,\tau\sqrt k}{\lambda}
                            \sqrt X\,T^{-4}\right)
       \ge (1-4\rho)|\mathcal P|-\sqrt X\,T^{-3}.
$$
末步用 $U,\tau\sqrt k<\lambda$，$96000\lambda<T$。

最后取非零位置上的最大匹配。由未配的左侧各点出发，沿非匹配边向右、匹配边向左，可达右点必已配，否则沿一条简单交替路翻转就扩大了匹配。不可达左点和可达右点合起来覆盖每条边，每条匹配边恰含一个这样的点，而且这些点全都已配。因此它们的个数即匹配大小。用这些行列的和控制矩阵总和即得 (3086)–(3087)。这是这里所需的有限整化论证，不要求非零位置上预先有整数下界。

## 4. (3066) 首层须在何处补偿

沿用 [THREECHAIN §§1–4](THREECHAIN.md) 的全部条件，取首层 $a=A$，$D=3^a,\ t=\ln D,\ L=\ln t,\ X=Y/2,\ \lambda=\ln X$，置
$$
     s=\lambda^{1/8}/512,\qquad n=R^2W\,3^c,\quad
     c=\max\{j\ge0:R^2W\,3^j\le\lambda^{1/4}\}.
$$
由 (3064)，$b\le c<a$，因 $R^2W Z\le B\le e^{\sqrt L/1024}$，且 $2t<\lambda<3t$。选首层位置时仍只用该文 §2 的两族 $(m,u,u)$ 加第一族 $(1,1,1)$，配对时另用 §1 对这个 $n$ 列出的两族 GRH。保持首层 (3065) 选定的 $N_A$ 颗及其全部改值，同时准许在 $p\ge X$ 的其它位置随意修补。假如满足 §1 的检验，必有至少
$$
               (1-T^{-1/2}) N_A                                     \tag{3094}
$$
个**额外**改动的互异惰性素数 $p'$，各与一颗不同的首层 $p$ 相距 $|\ln(p'/p)|\le16\lceil\lambda\rceil/T$。令 $\beta=\min(2,v_R(M_p))$。这些 $p'$ 在真表须满足
$$
 \boxed{\qquad
   (n,M_{p'})=3^c R^\beta,\qquad
       (n,M_{p'}/h_{p'})=(n,M_{p'}/g_{p'})=R^\beta .
          \qquad}                                                   \tag{3095}
$$
改值后必须破坏等式中后两个 gcd 至少一个。特别真表的两个底数在 $p'$ 都是 $R^\beta$ 次幂，且 $3$ 部分的两个阶都不小于 $3^c$。

由 (3068)，首层每颗 $R\nmid M_p/h_p$，改后 $h=g=D$，所以 $\tilde b(p)$ 恰为 (3095) 的三元组，原来与之不同；配到的 $p'$ 不可能来自首层选定的集合。首层位于 $0<x_p<\ln4<3/2$。由 (3086) 得剩余项至多
$$
         \big(4\rho+4 B K_0 t^2 T^{-3}\big) N_A<T^{-1/2}N_A ,
$$
因 $N_A\ge D/(2K_0t)$，$\sqrt X\le BDt$，$\ln(BK_0)\le\sqrt L/1024$，$s\ge 16L$，$4\rho\le64T^{-3/4}$，且 $L\ge1024^2$。这里未用 (3067) 来限制补偿的总量。

这是 (3083) 以外的情况。它允许直接在同一段附近增减，只迫使补偿在真实位置满足 (3095)。尚未排除有足够多这样的真位置。特别 $3^c$ 只有对数尺度，远没有要求补偿位置的真阶含 $3^a$。高指标处不能把 $d_*$ 当作常量丢掉。

## 5. 数值验算

    python3 -I -B -S code/nearsplit.py | cmp - code/receipts/nearsplit.txt

两次一致。用有理数核 (3084)、(3091)–(3094) 常数。对 $n=9,15,45,105,225$ 及所有不整除 $30n$ 的 $p\le1200$，用 fibrekit 读取真阶，另令两底数指数分别乘 $n,n/3$。由模幂直接读两域系数相减 596504 次，逐坐标用差分恢复 1928 组三元等号，有 267 颗次惰性位发生改动。另在长度 4 和 6 的三值表上用 $1,2,1$ 离散核，2430 组逐条比较积分分配、行列缩放和枚举右端集合所得的最大匹配，共 11052 条可用边，7194 对匹配。小表只验相减、反演和整化。没有拿实素数代入 (3084) 的极大起点。仓库内 RIGIDITY 与 FREQMATCH 处理的问题不同，未引用未核实的外部匹配或谱定理。
