# 全体候选共用的移位权与一条远区间的二次不等式

## 1. 结论（P-GRH-60 续，CONDITIONAL）

> 对每个正奇数 $M$ 以及每对正因子 $u,v\mid M$，取 $\zeta_M=\exp(2\pi i/M)$ 和正实根。数域 $\mathbb Q(\zeta_M,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_M,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [REMOTE](REMOTE.md) 使用远处素数的想法，但只作**一次**权的选择，选择所用的素数与随后估计同 top 对所用的素数完全分离。这里保留 T 的 (9) 中的最小值、旧新交叉、对角和有序异对，不替换成平方上包络。§5 另给价格较低的 (12) 版本，均不舍入分裂位。

取 $Y=2^b,\ b\ge42$ 为整数指数，令
$$
   \begin{gathered}
      H\ge320\log(2Y),\qquad Z_j=e^{jH},\qquad
      D_0=2^{22}Y^3 b^8,\quad R=(s+1)D_0,\quad s\ge1\ \text{为整数},\\
      10^7<N=2M+1\le Y,\qquad M\ \text{正奇},\qquad
                  N\ \text{非完全幂}.
   \end{gathered}                                                     \tag{2349}
$$
这里 $D_0$ 是秩上限，不是共同阶。$Y$ 只用于截断和给参数，不要求与 $Z_1$ 固定一个比例。令 $K=K_{M,u,v}$、$L=L_{M,u,v}=K(i)$ 为篇首两族，次数 $d$ 和 $2d$，$d=\varphi(M)uv$。$\mathcal I_{M,u,v}$ 等于 1 当且仅当 $N$ 为素数且在 $K$ 完全分裂。它不要求在 $L$ 完全分裂。

**定理。** 可取共用实权 $\omega_j,\ 1\le j<R$，使
$$
 \begin{gathered}
  0\le 1+\sum_{1\le j<R}\omega_j\cos(jx)\le 1+1/s
                                \qquad(x\in\mathbb R),\\
              \sum_{1\le j<R}\omega_j^2\le 2/s,\qquad
                          |\omega_j|\le2/s ,                         \tag{2350}\\
 \left|\widehat I_{M,u,v}-\mathcal I_{M,u,v}\right|<Y^{-20}
                                  \quad\text{对所有 }M,u,v.         \tag{2351}
 \end{gathered}
$$
令 $\omega_0=1$，$\widehat I$ 是下文 (2355) 给出的 $\omega$ 的实线性式。输入仅为以下两个集合中的素数及其一次或二次分裂测试。两集不相交。

1. **选择权**只读 $Z_j e^{-1/4}\le p^a\le Z_j e^{1/4}$、$a=1,2$ 的素数 $p$ 及 (2352)。一次对称特征分解就可固定全部权。
2. **代入线性式**只读 $Z_j/(2Y)<p<2YZ_j$ 且 $|\log(p/Z_j)|>1/4$ 的惰性素数的一次分裂位。不用第一组的任何素数。两组的 $j$ 都在 $[1,R)$，全部 $p>Y$，第二组的每条测试只看 $Z_j N$ 或 $Z_j/N$ 附近。

前述集合只规定可使用的数据，不要求枚举每个区间中的每个整数。各个 $Y,H,s$ 的计算均有限，范围极大，不能作为 B 档的可行计算。与 REMOTE 的中位数公式相比，使用的域更多，换来可以在求和与做二次型**之前**就使用同一组权，且各次权的大小有 (2350)。结论仍需要证明 §5 的联合上界。

## 2. 用哪些远处的素数选权

下面把 $E$ 用作遍历全部 $K,L$ 的指标，带所有 $(M,u,v)$ 的下标。若出现相同的域，可以重复计入。$d_E=[E:\mathbb Q]$。对 $p>Y,\ a=1,2$ 写
$$
 \begin{split}
   e_K(p^a)&=\mathbf1_{
    M\mid p^a-1,\ 9^{(p^a-1)/u}\equiv25^{(p^a-1)/v}\equiv1\bmod p},\\
   e_L(p^a)&=e_K(p^a)\mathbf1_{4\mid p^a-1}.
 \end{split}                                                         \tag{2352}
$$
先验第一项，满足才取幂。由 [P98 (Z1)](../n-tail-20261213/ZEROSETS.md) 或 (2315)，$c_E(p^a)/d_E=e_E(p^a)\log p$。因为 $p\nmid30M$，$p^a$ 次幂固定指定的单位根和两种根即为所需条件。二次项不以 $p$ 本身完全分裂为前提。

取 [REMOTE §2.2](REMOTE.md) 的 $\sigma$，此处所有 $N$ 同用 $b=\lg Y$，不取各自的二进位长。令
$$
 W(x)=\sigma(x)\left(1+2\sum_{i=1}^b\cos(2ix)\right),\quad
 B(f)=\int f(x)\cosh(x/2)\,dx,\qquad
 \widehat f(t)=\int f(x)e^{itx}\,dx .
$$
$W$ 在实轴可正可负，而 $\widehat W=\sum_{i=-b}^{b}\widehat\sigma(t+2i)\ge0$。对每个 $N$ 另取 REMOTE §§2.1–2.2 的 $P,G$，仍以本节的 $\sigma$ 作核，记为 $G_N$。式 (2335) 的支撑和根估计对 $N>10^7$ 同样成立。因 $\deg_{\sin(2x)} P\le b$ 且 $\widehat\sigma\ge0$，有
$$
             |\widehat G_N(t)|\le N^3\widehat W(t)
                                      \qquad(t\in\mathbb R).        \tag{2353}
$$
这是需要使用整个移位和来选权的理由。不能在某个 sinc 的零点直接用该项作分母。

造实对称 Toeplitz 矩阵 $A$，边长 $R$，主对角取零。第 $j$ 条平行线 $1\le j<R$ 的值为
$$
 A_j=\sum_E\left\{\frac{2 B(W)}{d_E}\cosh(jH/2)
       -\sum_{p>Y,\ a=1,2}
        \frac{\log p}{\sqrt{p^a}} e_E(p^a) W(\log(p^a/Z_j))\right\}. \tag{2354}
$$
各个 $p$ 指素数。取最小的 $R-D_0$ 个特征值对应的一组正交单位特征向量，向它们张成的空间正交投影后除以 $R-D_0$，所得矩阵记为 $C$。并列时任意选，所有选择都可用。令
$$
        \omega_j=2\sum_{i=0}^{R-1-j}C_{i,i+j}\quad(1\le j<R).
$$
也可取任一实对称 $0\le C\le\mathrm{Id}/(R-D_0)$，$\operatorname{tr} C=1$，其 $\operatorname{tr}(CA)$ 距可行最小值不超过 $Y^{-24}$。极小性是在 $A$ 的特征基上把对角各项分给尽可能低的特征值，因为对角项都在 $[0,1/(R-D_0)]$、和为 1。这也证明投影规则确实取到最小值。容差是为避免必须判定特征值相等而给出。

对 $v=(e^{ikx})_{0\le k<R}$ 有 $v^* C v=1+\sum\omega_j\cos(jx)$，介于 0 和 $R/(R-D_0)$。故 (2350) 第一行成立。其平方的圆周平均至多 $1+1/s$，另一方面恰为 $1+\tfrac12\sum\omega_j^2$。$1/s-\sum\omega_j\cos(jx)$ 是非负函数，各频率的 Fourier 系数模至多其均值 $1/s$。得 (2350) 其余两界。

## 3. 全部真指标的共同线性式

对 $j\ge1$，令
$$
 U_j(M,u,v)=\sum_{\substack{p>Y,\ p\equiv3\bmod4\\p\ {\rm prime}}}
   \frac{\log p}{\sqrt p}\ e_K(p)\, G_N(\log(p/Z_j)),\qquad U_0=0.
$$
定义
$$
  \boxed{\qquad
 \widehat I_{M,u,v}=\frac{\sqrt N}{\log N}
   \sum_{0\le j<R}\omega_j
      \left(\frac{B(G_N)}d\cosh(jH/2)-U_j(M,u,v)\right).
              \qquad}                                              \tag{2355}
$$
由于 $G_N$ 的两段支撑距 $\pm\log N$ 不超过 $1/4$，同 $j$ 的权选择所用一次项与这里的项不重合。二次项落在 $jH/2$ 附近 $1/8$ 内，或与某个整数移位同心，或与所有整数移位相隔至少 $H/2$。这证明开头的素数集分离，且适用于不同的 $N$。不要将 $j=0$ 的极点项删去。

### 3.1 同时避开多少个纵坐标

使用 GRH 的地方是以下各 $E$ 的 (355) 及高度估计。用 $T=2^{18}b,\ s_0=1/2+T<Y$。由 [SPLIT (8)](SPLIT.md) 和 $d_E\le2M^3$，逐个取第一、第二族 $(M,u,v)$ 的 GRH，
$$
   \sum_\gamma m_E(\gamma)\frac{2T}{T^2+\gamma^2}
                  \le 5 d_E\log Y.
$$
这里 $m_E$ 指重数。即使 $M$ 很小，右边用的仍是 $\log Y$。按 (2341)，每个域中 $|\gamma|\le T$ 的总重数至多 $5d_E T\log Y$。为了让 $D_0$ 只按 $Y^3$ 增长，需要按**不同**纵坐标计数。

先固定 $M$，分别看有无 $i$ 的两族。把重数按两根的分母作矩形差，
$$
       m^\circ(a,c)=\sum_{u\mid a,v\mid c}\mu(a/u)\mu(c/v)m(u,v),
                             \qquad a,c\mid M .
$$
此处各项都在同一个纵坐标处。由 [LAYERS §1.1](LAYERS.md) 的亚纯恒等式，取零点阶数再作上述差，只留下投影阶恰为 $a,c$ 的循环子群，其阶为 $[a,c]$。添 $i$ 时另有相应循环子群与 2 部的直积，仍循环。因此由 [MULTIPLICITY (869)](MULTIPLICITY.md)，两族的 $m^\circ(a,c)$ 均被 $\varphi([a,c])$ 整除。只用恒等式和整除，不对这些有符号差作非负假设，也未对各混合子域另作 GRH 假设。两次还原知任一域中的零点出现，必有一个这种差非零。

令 $J=M/\varphi(M)$。两族求和，纵坐标并集的大小至多
$$
 \begin{split}
  15\varphi(M)T\log Y\!
       \sum_{a,c\mid M}\frac{\sum_{u\mid a,v\mid c}
              |\mu(a/u)\mu(c/v)|uv}{\varphi([a,c])}
     &\le15\varphi(M)T\log Y\, J^4\sum_{a,c\mid M}(a,c)\\
     &\le15 M^2 T\log Y\, J^6 .
 \end{split}                                                        \tag{2356}
$$
第一步逐素数取 $\prod_{\ell\mid a}(\ell+1)/(\ell-1)\le J^2$，$c$ 同理，并用 $\varphi(a)\varphi(c)/\varphi([a,c])=\varphi((a,c))$。第二步用
$$
 \sum_{a,c\mid M}(a,c)
     =M\prod_{\ell^e\Vert M}\sum_{j=0}^e(2j+1)/\ell^j
      \le M\prod_{\ell\mid M}\frac{1+1/\ell}{(1-1/\ell)^2}
      \le M J^3 .
$$
这里 $(a,c)$ 只指 gcd。为证 $J\le b$，对奇素数有
$$
 J\le\Big(\sum_{r\le M,\ r\ {\rm odd}}1/r\Big)
      \prod_{\ell\ge3,\ \ell\ {\rm prime}}(1-\ell^{-2})^{-1}
       \le(1+\tfrac12\log M)\cdot\tfrac32\le b .
$$
前式逐素数取 $1+1/\ell$，后式对奇数调和和作积分比较，Euler 乘积至多全体正奇数倒数平方和。故 (2356) 对全部 $M\le Y$ 求和小于 $15\cdot2^{18}Y^3 b^8<D_0$。

### 3.2 选权步骤的总误差

令 $w_\gamma=(e^{ijH\gamma})_{0\le j<R}$。考虑一个只用于证明的半正定矩阵
$$
       S=\sum_E d_E^{-1}
          \sum_\gamma m_E(\gamma)\widehat W(\gamma)
                                 w_\gamma w_\gamma^* .
$$
取低段全部 $w_\gamma$ 的共同正交补。由 (2356) 维数至少 $R-D_0$，且因共轭对称可取实正交基。向其中任一 $R-D_0$ 维子空间投影后除以 $R-D_0$，记为 $C_0$。由 (2353) 前的 sinc 展开和 $8/(2^{18}-2)<2^{-14}$，
$$
   0\le\widehat W(\gamma)\le(2b+1)2^{-28 b}(T/|\gamma|)^2
                                      \qquad(|\gamma|\ge T).
$$
不超过 $2Y^3$ 个域，故
$$
     \sum_E d_E^{-1}\sum_{|\gamma|>T}m_E(\gamma)\widehat W(\gamma)
       \le 2Y^3(2b+1)5T\log Y\,Y^{-28}<Y^{-24}.                    \tag{2357}
$$
这里 $2^{23} b^3<Y$ 从 $b=42$ 起成立。因 $w_\gamma^*C_0 w_\gamma\le2$，$\operatorname{tr}(C_0 S)<2Y^{-24}$。

下面说明无需读一个纵坐标即可选权。$S$ 对角恒定。对第 $j\ge1$ 条线，按各域 (355) 取 $W(x-jH)$，其变换给如上外积，判别式项为零。与 (2354) 相差两项。

* 按 [TRACEFIT §5.1](TRACEFIT.md)，全虚域 Gamma 项归一化后为 $-\tfrac12\int W(x-jH)e^{-x/2}/(1-e^{-x})\,dx$。模至多 $4b e^{-jH/2}$，由 $|W|\le2b+1$、支撑长 $1/2$ 得到。
* 三次以上幂按 REMOTE §3.2 的 $512Z^{-1/8}$，使用 $Z=e^{jH}/2$，误差至多 $2^{12} b e^{-jH/8}$。一次和二次项没有省略，因为相应的素数都大于 $Y$。

乘域数并对两边 $j\ge1$ 求和，按 $e^{-H/8}\le(2Y)^{-40}$，总的行绝对和小于 $Y^{-35}$，即 $S=A+s_0'\mathrm{Id}+E_0$，其中 $s_0'$ 为未知的实常数，$\|E_0\|_{\rm op}<Y^{-35}$。所以对于 §2 容差内任一选择，
$$
 0\le\operatorname{tr}(CS)\le\operatorname{tr}(C_0 S)
                       +Y^{-24}+2Y^{-35}<4Y^{-24}.                  \tag{2358}
$$
用的是所有允许的 $C$ 迹为 1，所以未知的对角常数严格抵消。这里采用单个总和的选权，未给每个域重新选权。即使选择时多个域有同一个纵坐标，$S$ 中该点的贡献均为非负。

### 3.3 检查分裂位

固定任何 $M,u,v$。把 (355) 用于 $K,L$ 的 $G_N(x-jH)$，各按域次数归一后作差。常数项与 Gamma 项为零，极点项为 $B(G_N)\cosh(jH/2)/d$。证明与 [REMOTE §§3.1–3.2](REMOTE.md) 相同，现只减两族，不对根的分母作差。$j=0$ 时算术端是 $(\log N)\mathcal I_{M,u,v}/\sqrt N$，$j\ge1$ 时一次项是 $U_j$、二次项为零。高次幂的两侧行和小于 $Y^{-34}$，因为
$$
   2\sum_{j\ge1} 2^{11}Y^3(2Y)^{1/8} e^{-jH/8}<Y^{-34}.
$$
对该恒等式的移位矩阵乘 $C$ 取迹。由 (2353) 和 (2358)，零点侧的绝对值至多
$$
    N^3\!\sum_{E=K,L}\frac1{d_E}\sum_\gamma
         m_E(\gamma)\widehat W(\gamma)\, w_\gamma^* C w_\gamma
                       < 4 N^3 Y^{-24}.
$$
这里对 $\zeta_K,\zeta_L$ 各用其 (355) 的真实 GRH。取迹时每条非零移位的两边正好给 $\omega_j$，故
$$
 |\widehat I_{M,u,v}-\mathcal I_{M,u,v}|
         <\frac{\sqrt N}{\log N}(4 N^3 Y^{-24}+Y^{-34})
         < Y^{-20}.
$$
这证明 (2351)。在同一表中可以同时使用所有这些误差，没有平均选取候选。

## 4. 还原原 (9) 的每个有序项

对 $x,y\mid M$，置
$$
 \widehat n_{M,x,y}=
   \sum_{i\mid M/x,\ j\mid M/y}\mu(i)\mu(j)\widehat I_{M,ix,jy}.
                                                                      \tag{2359}
$$
这里 $j$ 为局部求和变量。以真值代回得 $n_{M,x,y}$。由 (2352) 在真素数 $N$ 的版本，后者恰是在该行素数上且 $x=M/h,\ y=M/g$ 的指示。$h,g$ 为 9、25 两个阶。所以
$$
      \sum n\le Y,\qquad
      \sum|\widehat n-n|\le Y^5 Y^{-20}=Y^{-15}.                   \tag{2360}
$$
首因子只用至多 $Y$ 个 $M$、每个至多 $Y^2$ 个 $(x,y)$ 及每个差至多 $Y^2$ 项。此处不作非负截断。

记 $a=(M,x,y)$。取 $h=M/x,\ g=M/y,\ D=[h,g]$。若 $D=1$ 置该行核值为零，因真素数若有阶 1 则须整除 $9-1$，这里无此情况。对两个不同行 $a,a'$ 若 $M=M'$ 则置 $K_{aa'}=0$，其余包括 $a=a'$ 用 [GRH §2](GRH.md) 的 **T 原核** $K$，即 [D-CRIT](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 的 (9) 上界。该核在形式指标上也满足
$$
                          0\le K_{aa'}\le2Y^2,
$$
因同 top 时 $\kappa_q\le4/3,\ I([r,r'])\le[r,r']\le Y^2$，最小值至多 1，单行也同样。取
$$
      \mathcal T(Y,H,s,C)=\sum_{a,a'}K_{aa'}\widehat n_a\widehat n_{a'},
       \qquad
      \mathcal T_Y^{\rm true}=\sum_{a,a'}K_{aa'}n_a n_{a'} .
$$
由 (2360) **不用任何半正定性**即有
$$
   |\mathcal T(Y,H,s,C)-\mathcal T_Y^{\rm true}|
       \le2Y^2(2Y+Y^{-15})Y^{-15}<Y^{-11}.                          \tag{2361}
$$
这对所有 $H,s$ 和容差内全部 $C$ 一致。右侧真值含从 $10^7$ 开始的每个新素数及同 top 全部双向交叉。如果固定 [BRIDGE §§11–12](BRIDGE.md) 的前缀范围，也可以只对其上端以外的新行用 (2359)，其内保留真阶，并对跨界项逐对照加，(2360) 不变。原价的已付上界不是 (2361) 的真值。

## 5. 剩下一个共同二次式

### 5.1 T 版本

固定 $H=320\log(2Y), s=1$，每次对 (2354) 按 §2 选择 $C$。在篇首 GRH 下，
$$
 \boxed{\quad {\rm T}\ \Longleftrightarrow\
     \liminf_{b\to\infty}\mathcal T(2^b,H,1,C)\le 11/250 .\quad}    \tag{2362}
$$
也可在每个 $b$ 取所有 $H,s,C$ 的下确界。确实 $\mathcal T_Y^{\rm true}$ 随 $Y$ 非减，(2361) 对所有选择同时成立。若门槛恰好取等，对每个固定有限面板，仍可增加一颗更大的惰性素数，有严格正的自项。这样的素数存在，因为任给有限个素数，取它们乘积的四倍减一，必有新素因子为 $3\bmod4$。因此对该面板的限制总和严格小于 $11/250$。反向由 T 对每个有限上端的直接应用得到。**尚未证明 (2362) 右侧。**

### 5.2 保留有序异对、对角只计一次的 (12) 版本

在 (2359) 只用 $N>2^{41}$ 的各行，其余不计。令 $X_a,l_a$ 为 [COMPARABLE (2290)–(2291)](COMPARABLE.md) 代入形式指标的向量和一次项，$D\le300001$ 时用零。置
$$
 \begin{split}
   \mathcal B(Y,H,s,C)
      &=\sum_a l_a\widehat n_a+
       \sum_{\substack{a,a'\\ M\ne M'}}
             \langle X_a,X_{a'}\rangle\widehat n_a\widehat n_{a'},\\
   &\boxed{\quad\mathbf S_{\rm GRH}^{\rm shift}\colon\quad
         \liminf_{b\to\infty}\mathcal B(2^b,320\log(2^{b+1}),1,C)
                 \le .026233381 .\quad}
 \end{split}                                                        \tag{2363}
$$
由 COMPARABLE §4，$\|X_a\|_2\le3,\ 0\le l_a\le1$，故 $\mathcal B$ 与 $\mathcal Q^*$ 相差至多 $Y^{-15}(1+9(2Y+Y^{-15}))<Y^{-11}$。后者按 (2292) 用实阶版。故与 [REMOTE §5](REMOTE.md) 相同，若 (2363) 成立，则原 (12) 对每个 parity、一次给定的全部目标和同一新旧全体历史的 $B_V<1/25$，从而有 (N)，由 P1 得 LP，再加 A2 和 V 得 [REPORT §3.1](REPORT.md) 的密度结论。使用的前缀为 [FRONT §6.12](FRONT.md) 的无条件上界。这里可以把 $\widehat I$ 乘两套差分生成的系数先按 $M$ 相加再读移位，因为这些和有限。未把不同的 $\omega$ 分别放在不同候选上。

**为何还缺联合估计。** 移位的次数多，(2350) 的平方和可按 $s$ 压得任意小，但 $R$ 同时随 $s$ 增长。仅以 Cauchy 配一个逐移位的统一界时，系数因子是 $\sqrt{2(R-1)/s}$，没有趋于零。更具体地，任一真分裂行 (2351) 同时约束所选权上的联合误差，即使两组测试在素数处不相交也不能假定它们独立。上面的恢复公式证明了 GRH 给出的精确联系，未得到对 (2362) 右侧或 (2363) 的总量控制。两条不等式不需要同时成立。

## 6. 重放

本目录运行

~~~sh
set -euo pipefail
python3 -I -B -S code/shiftweights.py | cmp - code/receipts/shiftweights.txt
OPENBLAS_NUM_THREADS=1 python3 -I -B code/shiftsim.py | cmp - code/receipts/shiftsim.txt
~~~

第一项以有理界检验 §§3–5 的常数。对 $3\le M\le799$ 的 399 个奇模数验 8773 个矩形中 (2356) 的两个约数和界。对 $7\le N\le3001$、$N\equiv3\bmod4$ 的 744 个非幂候选验 19589 个矩形，217 个素数行，全部按 (2359) 与 fibrekit 的阶一致。对素数行的 7789 个分母对另比较在该处一次和二次的第一域指示（$N$ 惰性，$(M,N+1)=1$），均吻合。这里比较的是小候选本身，不是说 (2352) 在所有远处素数的一次二次一样。

第二项用 NumPy 2.3.5 作浮点试验。模拟共享或缺失部分低零点的八张表，一组低段可能同时进入多个域。选权表是非负外积的和，恢复表各有自己的符号，两种表都隐藏对角。只按前一种矩阵选择一次权。用 48 组不同的秩和 $s$，恢复 384 个对角误差均小于 $10^{-7}$，48 个一次对角加有序异对的模拟价格误差均小于 $10^{-6}$。这只测矩阵运算，不替代实际远区间的素数和。
