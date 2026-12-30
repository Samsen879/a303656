# 一个复角色的零点与竖直区间内的容量

## 1. 不把共轭角色的零点加进来（P-GRH-03 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

奇数 $3\le n\mid m$。只用第二族的
$$
                K=\mathbb Q(i,\zeta_m,9^{1/n},25^{1/n})               \tag{3454}
$$
的 Dedekind zeta 的 GRH。沿用 [ORBITCOUNT §2](ORBITCOUNT.md) 的全部 $(\chi,w)$，含非本原向量和零向量，$F=\mathbb Q(\zeta_n)$，$d=\varphi(n)$。令 $\psi$ 为相应本原有限射线类角色，$e_\psi$ 在主角色为 1，在其余处为 0。写
$$
 \begin{gathered}
     -L'/L(s,\psi)=\sum_{j\ge2} c(j)j^{-s}\quad(\Re s>1),\qquad
     Q=|\operatorname{disc} F| N\mathfrak f_\psi,\quad
                       \ln Q\le d\ln(900mn^3).
 \end{gathered}                                                      \tag{3455}
$$
$c(j)$ 是**复系数**，不在此处取实部。其模在 $p^a$ 处至多 $d\ln p$，其它处为零。令 $\sigma$ 在这一个 $L$ 函数的非平凡零点纵坐标放真重数。由 (3454) 的 GRH 按 [RAYGAUSS §2.2](RAYGAUSS.md) 传下，主角色也包括在内。这些零点在临界线上，支撑点质量均为正整数。对 $g\in C_c^4(\mathbb R)$，$\widehat g(y)=\int g(x)e^{ixy}dx$，有
$$
 \begin{split}
   \int\widehat g\,d\sigma={}&
    \frac1{2\pi}\int\widehat g(y)
       [\ln Q+dP(y)]\,dy+2e_\psi\int g(x)\cosh(x/2)\,dx\\
    &-\sum_{j\ge2}\frac{c(j)g(\ln j)+\overline{c(j)}g(-\ln j)}{\sqrt j},
       \qquad P(y)=\Re\Psi(1/2+iy)-\ln(2\pi),                         \tag{3456}
 \end{split}
$$
其中 $\Psi=\Gamma'/\Gamma$。所有位置的同一个 $c(j)$ 都按这个约定。平均掉共轭角色虽然会恢复 (3124)，不同支撑点数的上界却可能多出因子 2。下文需要 (3456) 的版本。

## 2. 导子和复系数

### 2.1 先只对根的分母取射线模数

在 [RAYGAUSS §2.1](RAYGAUSS.md) 先取圆分参数为 $n$，对平移角色 $e_n(w\cdot v)$ 取模数 $(30n)^2 n\mathcal O_F$。不需在此调用子域的 GRH。其好素理想（绝对剩余次数 1 或 2）上的 Frobenius 值拉回 (3454) 后不变，因为平移分量由同一对根上的商给出。再乘 $\chi\circ N$，这一项只需模数 $4m\mathcal O_F$。二者都除 $900mn^2\mathcal O_F$，又 $|\operatorname{disc} F|\le n^d$，得到 (3455)。在 (3126) 的 Euler 比较中仍只删 $30m$ 的因子，绝对次数 1、2 的好项仍一一对应，因此 RAYGAUSS §2.2 的乘积分解与零点传递证明完全适用。此处可直接以这些提升后的角色作为 §1 输入。若有两次构造的选择，对绝对次数 1、2 处的商角色取主值，相应的比与 $\zeta_F$ 相差一个在 $\Re s>1/3$ 全纯无零的因子乘有限个坏 Euler 因子。于是商角色的 $L$ 函数在 1 有极点，由 RAYGAUSS §3 只可能是主角色。故本原化后相同。

### 2.2 从移位的乘积恢复单角色的实部

主角色情形用 [PASTTRACE (3075)](PASTTRACE.md) 于 $F$，其零点位置已由 (3454) 传下。现取非主 $\psi$。对固定实数 $t$，将该文所用的对称性改成
$$
           Z_t(s)=\Lambda_\psi(s+it)\Lambda_{\bar\psi}(s-it).
$$
由 [RAYGAUSS (3127)](RAYGAUSS.md) 及复共轭，$Z_t(s)=Z_t(1-s)$，在实点 $s>1$ 严格为正。全部零点为 $1/2\pm i(\gamma-t)$，$\gamma$ 按 $\sigma$ 计重。在半径 $R'$ 的圆盘上，对两个因子各自用 RAYGAUSS §3.2 末式的 $R'+|t|$，故对数最大模除以 $(R')^2$ 趋零，且该处阶乘界仍给二次倒数可和。由 [SPLIT §3.1 (6)](SPLIT.md) 的圆盘反射证明，照 RAYGAUSS §3.3 的配对，对 $x>1/2$ 在实点 $1/2+x$ 得
$$
   \int\frac{x\,d\sigma(y)}{x^2+(t-y)^2}
                =\frac12\, Z_t'/Z_t(1/2+x)
                =\Re\,\Lambda_\psi'/\Lambda_\psi(1/2+x+it).         \tag{3457}
$$
中心零点贡献照实保留。这样使用偶函数并未把 $t$ 与 $-t$ 两份实部平均。特别对所有角色有
$$
       \int\frac{d\sigma(y)}{1+(y-t)^2}
             \le \tfrac12\ln Q+d(12+\ln(3+|t|)).                    \tag{3458}
$$
主角色在 (3457) 的右边加上 $\Re(1/s+1/(s-1))$，$s=3/2+it$，即 [SPLIT (6)](SPLIT.md) 的极点。和 NEARSPLIT §2.1 一样，极点至多 $2/3+2$，Euler 项至多 $5d$，Gamma 实部先用 (3456) 的 $P$ 在 [BANDMASS §1](BANDMASS.md) 给出的 $3+\ln^+ |t|$，再以递推加至多 2。故 (3458) 成立。

### 2.3 反演

取 $x=1$，令 $G(u)=e^{|u|}g(u)$，将 (3457) 两边乘 $\widehat G(t)/\pi$ 积分。$G$ 连续、分段四阶光滑，傅里叶变换的模由 $\|G\|_1$ 以及
$(|G'(0+)-G'(0-)|+\int_{\mathbb R\setminus\{0\}}|G''|)/t^2$
分别控制，故 (3458) 保证绝对可积。用 Poisson 核
$$
             K_a(t)=a/(\pi(a^2+t^2)),\qquad
             \widehat K_a(u)=e^{-a|u|}
$$
（将后式对两半轴分别积分即可反演），左侧为 $\int\widehat g\,d\sigma$。Euler 项的实部拆成两项，$G(\pm\ln j)=j g(\pm\ln j)$；在 $3/2+it$ 上 $j^{-it}$ 与正对数相配，故得到 (3456) 的复系数方向。常数项由 $G(0)=g(0)$ 相同。Gamma 项用
$$
           K_1*P(t)=\Re\Psi(3/2+it)-\ln(2\pi).
$$
确实在 BANDMASS §1 的级数中，$K_1*K_a=K_{1+a}$。其部分和均被 $5+3+\ln^+|t|$ 控制，因每个差项的最小值在 0，上界按该处前后两段同估。故可逐项卷积，再将 $K_1$ 移给 $\widehat G$。这完成 (3456)，没有使用额外的 Hecke GRH 或外部有效零点计数公式。

## 3. 任意竖直子区间的上界（P-GRH-110 续，CONDITIONAL）

仍只用 (3454) 的 GRH。在 §1 的条件下另取
$$
 \begin{split}
    &\lambda\ge e^{32}d^2,\qquad X=e^\lambda,\quad R=2^{16}\lambda,\qquad
         A=\tfrac18\ln(\lambda/d),\\
    &d\left(\ln(900mn^3)+6+\ln(3+6R)\right)\le \lambda-4 .
 \end{split}                                                        \tag{3459}
$$
则对 $[-6R,6R]$ 内任一实区间 $I$（端点可取可舍，包括单点）和任一上述角色有
$$
           \boxed{\quad
           \sigma(I)\le\frac{\lambda-4}{2\pi}|I|
                                         +\frac{20\lambda}{A}.
                  \quad}                                           \tag{3460}
$$
这条式子需要单位长度前的精确系数。给出 $A$ 级别的余量是为了后面控制圆周上许多弧的误差。例子是 $n=3$、$m$ 为 3 的奇倍数，并且 $m\le\sqrt X/(2^{48}\lambda)$。更一般地
$$
                     m\le X^{1/d}/(2^{42} n^3\lambda)
                                                                    \tag{3461}
$$
即足以保证 (3459) 第二行，因为 $d\ge2$，$3+6R\le393219\lambda$，$42\ln2-\ln(900\cdot393219)-6>2$。

### 3.1 局部的正核

取 $B(y)=(\sin(Ay)/(Ay))^8$，$B(0)=1$，$D(y)=B(y)/\int B$。因在 $|Ay|\le1/2$ 时 $(\sin(Ay)/(Ay))^8\ge(23/24)^8>1/2$，又 $B(y)\le\min(1,|Ay|^{-8})$，
$$
   \frac1{2A}\le\int B\le\frac3A,\quad
   D(y)\ge A/6\ (|Ay|\le1/2),\quad
   \int |y|D(y)\,dy\le 3/A .
$$
最后用 $4(1/2+1/6)<3$。令 $D(y-t)=\widehat g_t(y)$，则 $g_t(x)=e^{-itx}g_0(x)$，$g_0$ 是八个均匀密度卷积乘正常数。由此 $g_t\in C_c^4$，支撑在 $[-8A,8A]$，且 $|g_t|\le1/(2\pi)$。

对 $|t|\le6R$，记 $V(t)=\int D(y-t)d\sigma(y)$。按 (3456)，先只计非算术项。由于
$$
          P(y)\le3+\ln^+|y|\le 3+\ln(3+|t|)+|y-t| ,
$$
Gamma 平均至多 $6+\ln(3+6R)$。若非主，(3459) 给非算术项不超过 $(\lambda-4)/(2\pi)$。若主，用 $\ln Q\le d\ln n$，极点项的绝对值至多 $2e^{4A}/\pi$。同样的结论来自
$$
    d(\ln n+6+\ln(3+6R))+4 e^{4A}\le\lambda-4 .
$$
确实 $n\le d^2$ 在每个奇素数幂上都成立，$d\le e^{-16}\sqrt\lambda$，$e^{4A}=\sqrt{\lambda/d}$，所以左端至多
$e^{-16}\sqrt\lambda(2\ln\lambda+19)+4\sqrt\lambda$，在 $\lambda=e^{32}$ 代入已足，除以 $\lambda$ 后递减。

### 3.2 端点的代价不按长度累积

逐项绝对值估 Euler 和，用 $\ln j\le8A$、$\sum_{j\le e^{8A}}j^{-1/2}\le2e^{4A}$，得
$$
  V(t)\le(\lambda-4)/(2\pi)+16dA e^{4A}/\pi\le\lambda,
$$
因为 $A\ge4$，$d e^{4A}/\lambda=e^{-4A}$。故区间内每个长 $1/A$ 子段的零点质量至多 $6\lambda/A$，在边上不满这一长度时以自己的中点为 $t$ 也成立。另一方面先对 $I$ 积分再估 Euler 项。每个 $e^{\pm it\ln j}$ 的积分模至多 $2/\ln j$，于是
$$
           \int_I V(t)\,dt
                   \le(\lambda-4)|I|/(2\pi)+4d e^{4A}/\pi .
$$
这一步保留了相位。

从每一端往内把 $I$ 分成长 $1/A$ 的格。对于格号 $j=0,1,\ldots$ 中的点，跑到该端之外的核质量在 $j=0$ 时至多 1，在 $j\ge1$ 时至多 $2/(7j^7)$。核和测度均非负，故
$$
    \sigma(I)-\int_I V(t)\,dt
         \le\frac{12\lambda}A
                 \left(1+\frac27\sum_{j\ge1}j^{-7}\right)
         \le\frac{16\lambda}A .
$$
用 $1+\int_1^\infty x^{-7}dx=7/6$。把两个余量相加，$4A e^{-4A}/\pi<1$，即得 (3460)。

**文献边界。** 先查 SPLIT、TRACEFIT、BANDMASS、RAYTRACE、RAYGAUSS 与库中区间零点计数、显式公式资料。没有采用外部未核实的 Hecke 函数方程、零点计数或 Beurling–Selberg 型最优常数。等式 (3457) 的圆盘论证只用于恒等式取限，(3458)、(3460) 的常数均独立列出。

## 4. 核验

~~~bash
python3 -I -B -S code/vertical.py | cmp - code/receipts/vertical.txt
~~~

3723 对 $(m,n)$ 检验射线模数的整除方向和次数界，另用有理区间复算 (3461) 以及两端的常数损失。对移位共轭乘积的 660 个有理零点样本比较 (3457) 左右形式。用 $n=3,m=15$ 和把模 5 的 2 送到 $i$ 的角色，$5<p\le10^5,\ p\equiv1\bmod3$ 的 4784 颗，以两种 $w$ 共 9568 处比较生成元、fibrekit 阶和正负 Fourier 系数的相位。没有拿有限零点样本代替真谱或检验 GRH。
