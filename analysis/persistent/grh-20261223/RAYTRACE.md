# 真零点在两根分母及圆分模数上的共同反演

## 1. 这里需要哪一段互反律（P-GRH-103 续，PROVED）

本篇**不使用 GRH**。目的是去掉 [THINBAND §4.1](THINBAND.md) 只能固定两个根分母的限制。真零点的有符号反演之前只有 [MULTIPLICITY (869)](MULTIPLICITY.md) 的整除性，以下还要在临界线上保证非负。证明只需一个较弱的互反律。对奇素数幂次数的循环扩张，只需把底域中绝对剩余次数为 1 或 2 的素理想的 Frobenius 做成同一个 ray class 映射。其它素理想的 Euler 因子在 $\Re s>1/3$ 绝对收敛，不影响临界线上的重数。

**定理。** 取任一 $1/3<\Re\rho<1$。令 $n$ 为规范模数，即 $n$ 奇或 $4\mid n$。取 $a,b\mid n$ 均为正奇数，$t=[a,b]$，设
$$
 K_{n,a,b}=\mathbb Q(\zeta_n,9^{1/a},25^{1/b}),\qquad
 \nu(n,a,b)=\operatorname{ord}_{s=\rho}\zeta_{K_{n,a,b}}(s).
$$
按 [EVENSPECTRUM §2](EVENSPECTRUM.md)，令
$$
 \bar\nu(n,a,b)=\sum_{u\mid a,\ v\mid b}\mu(a/u)\mu(b/v)\nu(n,u,v),
 \qquad
 \nu^*(n,a,b)=\sum_{t\mid m\mid n}^{\rm 规范}\mu_{\rm can}(n,m)\bar\nu(m,a,b).
$$
$\mu_{\rm can}$ 在奇部用通常 Möbius 反演，在 2 部 $1,4,8,16,\dots$ 的链上取当前项减前一项。则
$$
          \boxed{\qquad \nu^*(n,a,b)\in\varphi(t)\mathbb Z_{\ge0}.\qquad}       \tag{2820}
$$
所以在 $(n,a,b)$ 逐项整除的偏序下，一个域的重数等于它以下的全部非负层之和。只对开带内的点作此断言。未要求零点都在临界线。

下文先给出所需互反律的证明。使用 [P205 §§1.1–1.3](../n-tail-20261213/SPLITTING.md)、[SPLIT §2.3](SPLIT.md) 的格论证。§§2–4 中所有底域 $F$ 均全虚，扩域也全虚。在只用 $\mathbb Q$ 的 Dirichlet 角色情形会单列处理。本文的辅助域无零点假设。

## 2. 范数子群的指数

令 $E/F$ 为有限 Galois 扩张，$d=[E:F]$。$S$ 为非空有限有理素数集，包含 $d$ 及 $E$ 的绝对判别式的所有素因子，允许增加。令
$$
 A=\prod_{\ell\in S}\ell^{e_\ell},\quad e_\ell\ge2+v_\ell(d),\qquad
 H_E(A)=P_F(A)\,N_{E/F}I_E^S\ \subset I_F^S .
$$
这里 $I^S$ 是 $S$ 外的分式理想群，$P_F(A)$ 取生成元在每个 $\ell\in S$ 都属于 $1+A(\mathcal O_F\otimes\mathbb Z_\ell)$ 的主理想。全虚域没有实处的符号条件。我们将证明
$$
         [I_F^S:H_E(A)]\le d,\qquad
         E/F\ \text{循环时取等号}.                                  \tag{2821}
$$
$A$ 也可用更高次幂，合成域做比较时统一取足够大的次幂。

### 2.1 格、Euler 乘积与上界

说明这里如何用 P205 的证明而不把其中的次数上界推广至任意域。对任一全虚数域 $J$，先取有理基，清分母取整基向量，再把整数环夹在所得格及其迹对偶之间。非退化性由不同嵌入线性无关得出，后者取最短的非零关系，先把自变量乘一个能区别其中两个嵌入的元素，再减去原关系的标量倍即矛盾。P205 §1.1 的素理想分解及可逆性证明只用有限格、行列式、整闭性。其 §1.2 的理想类有限性及单位对数格论证可用本域的基向量各嵌入绝对值及判别式本身取体积，不用 15 的上界。具体地，用 $C=2(1+|\operatorname{disc} J|)$，对每个整理想 $\mathfrak a$ 和每组和为零的实数 $y_i$，以 $\mathbb C^{[J:\mathbb Q]/2}$ 中半径 $C(N\mathfrak a)^{1/[J:\mathbb Q]}\exp(y_i)$ 的各圆盘之积取非零格点（半径先减半，其体积仍大于格的体积，取同余两点的差）。得到 $0\ne x\in\mathfrak a$，$(x)\mathfrak a^{-1}$ 范数至多 $C^{[J:\mathbb Q]}$，此范围理想有限。对 $\mathfrak a=\mathcal O_J$，每个 $\log|\sigma_i x|-y_i$ 在 $[-[J:\mathbb Q]\log C,\log C]$ 内。上述有限主理想各固定一个生成元，说明单位对数像在和零超平面上相对稠密，且因格离散而离散、核有限。这也给 §2.2 所需的实表示。P205 §1.3 的对偶格积分于是不改即给 $\zeta_J$ 在 1 的一阶极点，残数为正，所用只是有限基本域和高斯格的两端收敛。

对 $F$ 的任一模 $A$ 射线类角色 $\chi$，考虑
$$
       L^S(s,\chi)=\sum_{\substack{\mathfrak b\subseteq\mathcal O_F,\ \mathfrak b\ne0\\
                                  \mathfrak b\in I_F^S}}
                   \chi(\mathfrak b)(N\mathfrak b)^{-s}.
$$
射线类群有限，因为其到普通类群之核是 $(\mathcal O_F/A)^\times$ 的商。普通类任选与 $S$ 互素的逆类整理想 $\mathfrak c$，由局部指定赋值和 CRT 能办到。下面用到的有限处同时逼近也只需在整数基各坐标上先乘同一个分母，再 CRT，最后除回。写 $\mathfrak b=(x)\mathfrak c^{-1}$，$x\in\mathfrak c$ 非零，按单位除重。其权为 $\chi(\mathfrak c)^{-1}\chi((x))$，在 $x\bmod A\mathfrak c$ 的陪集上常值，$x$ 在 $S$ 不为单位时取零。由 $\mathfrak c/A\mathfrak c\simeq\mathcal O_F/A$，各类的平均权均为同一有限和乘 $\chi(\mathfrak c)^{-1}$。按 SPLIT §2.3 的 $g_\eta$ 对各陪集用 [P98 (Z9)](../n-tail-20261213/KUMMER.md)，非零频率在小端、直接格的非零向量在大端均指数下降，有限陪集和紧对数基本域不影响这一点。唯一可能的极点来自频率零，位于 1，残数为各类平均权之和乘共同系数。确实体积含 $N\mathfrak c$，恰与 $(N\mathfrak c)^s$ 在 1 处消去。若 $\chi$ 在主理想上非平凡，有限和就是零。否则非主 $\chi$ 在普通类群上求和为零。因而全部 $L^S(s,\chi)$ 在 $0<\Re s<1$ 全纯，非主者在 1 也全纯。未用其在 1 非零。

在好素数上，固定 $\mathcal O_F$ 的一个模 $\mathfrak p$ 约化到代数闭有限域的嵌入，有 $d$ 个扩张到 $\mathcal O_E$ 的约化，由 Galois 群单传递地作用。可将整数基的嵌入矩阵约化，判别式为单位，故所有行都不同，等价地模该素数后的代数在代数闭域上是各嵌入的一维因子的积。于是 $N\mathfrak p$ 次幂在其上按相对 Frobenius 置换，每个圈长等于它的阶，也是相对剩余次数。特别好素理想在 $E$ 中完全分裂时属于 $H_E(A)$。

以实数 $s\downarrow1$。下文对每组素理想先求 $\sum_{\mathfrak p}(N\mathfrak p)^{-s}$，再除以 $\log(1/(s-1))$，有限处和高幂对极限无影响。取 $\log\zeta_E(s)$，只有完全分裂的 $\mathfrak p$ 给一次项且系数为 $d$，故它们的极限为 $1/d$。若左端指数为 $h$，则属于 $H_E(A)$ 的素理想的上极限至多 $1/h$，因为按角色正交可用
$$
  \frac1h\sum_{\chi\in\widehat{I_F^S/H_E(A)}}\log|L^S(s,\chi)|
$$
算它们的和，至多差不超过 $2\sum_{\mathfrak p}(N\mathfrak p)^{-2}$ 的高幂。非主项在 1 附近有上界，主项给一阶极点。这证明 $h\le d$，还说明**若取等，则 $H_E(A)$ 内未完全分裂的素理想的归一化极限为零**。

### 2.2 循环的下界

设 $G=\langle\sigma\rangle$ 阶为 $d$，对任意 $G$ 模 $B$ 写加法记号
$$
 N=1+\dots+\sigma^{d-1},\quad T=1-\sigma,\qquad
 h(B)=\frac{|\ker T/NB|}{|\ker N/TB|}.
$$
只在两个商都有限时使用。短正合列 $0\to B'\to B\to B''\to0$ 中，三者任二有定义即第三者有定义，且 $h(B)=h(B')h(B'')$。理由是按 $T,N$ 交替作复形，两个商形成六项循环正合列。连接映射是把 $B''$ 中的代表提升到 $B$，作用其原本被零化的算子，所得元在 $B'$ 中取另一商。更换提升只差相应的像，更换代表用 $NT=TN=0$。连接像为零等价于可在提升中减去一个 $B'$ 元使相应算子为零，给出这一处正合。若 $B'$ 代表在 $B$ 中是像，将原像投到 $B''$ 即从连接得到此代表。$B$ 处的正合由提升边界后相减得到。故有限时交替乘积为 1，任四项有限且另两项不相邻时亦强制它们有限。有限模 $h=1$，由两个映射的核像计数可知。正则模 $R[G]$ 的两个商都平凡，因和为零的向量都是循环差，常向量都是范数。平凡模 $\mathbb Z$ 的 $h=d$。

令 $E_\ell=E\otimes_\mathbb Q\mathbb Q_\ell$，$\mathcal O_{E,\ell}=\mathcal O_E\otimes\mathbb Z_\ell$。用有限个局部乘法群定义
$$
  J_E=I_E^S\times\prod_{\ell\in S} E_\ell^\times,\qquad
  D_E=J_E/E^\times .
$$
对角嵌入 $x\mapsto((x)^S,(x)_{\ell\in S})$ 的第一项去掉 $S$ 部分。按理想赋值有正合列
$$
  1\longrightarrow\mathcal O_E^\times
    \longrightarrow\prod_{\ell\in S}\mathcal O_{E,\ell}^\times
    \longrightarrow D_E
    \longrightarrow\operatorname{Cl}_E\longrightarrow 1 .           \tag{2822}
$$
最后一个映射用所有处的赋值取理想类，局部赋值由整数环模 $\ell^h$ 的 CRT 分解得到。具体地，按 $\ell\mathcal O_E$ 各素理想因子分解，在每个因子选一个一次而非二次可除元，逐次提出该元，剩下单位。取逆极限即为对应局部环，反转 $\ell$ 后允许负指数。任意给定的有限处赋值均可取到。主理想可用对角元消去，余下正是局部单位，且 $S$ 非空使全局单位嵌入单射。由 §2.1 最后一群有限。

先算 (2822) 的前两项。模去有限核，单位经绝对值对数得到和零超平面的满格。$G$ 在复嵌入对上自由作用，因为若某个作用将同一嵌入送到共轭嵌入，则它在 $F$ 上的限制是实的，矛盾。故单位格加一个平凡秩一格后，实表示是 $[F:\mathbb Q]/2$ 份正则表示。为得到有理等价，注意交织关系是有理线性方程，解空间上一处非零的行列式多项式在某个有理点仍非零。清分母给格的有限指数嵌入。由上面的乘法性
$$
                        h(\mathcal O_E^\times)=1/d .
$$
同理 $E$ 的有理向量空间是 $[F:\mathbb Q]$ 份有理正则表示，复化后按所有嵌入置换即可，同样以有理点取交织。所以 $\ell^2\mathcal O_{E,\ell}$ 和 $\mathbb Z_\ell[G]^{[F:\mathbb Q]}$ 有同构的有限指数子模。局部单位群模 $1+\ell^2\mathcal O_{E,\ell}$ 为有限群，而后者通过通常对数和指数级数与 $\ell^2\mathcal O_{E,\ell}$ 加法群等变同构。这里 $v_\ell(k!)\le k-1$，$v_\ell(k)\le k-1$，故级数在该范围收敛，各尾项趋零，形式级数的互逆与加法公式可直接代入，包括 $\ell=2$。得到局部单位的 $h=1$，所以 $h(D_E)=d$。

现在 $J_E^G=J_F$。理想项因外面无分歧，固定理想正是整轨道取相同指数，局部项由 $E^G=F$ 的有理线性方程换基得到。还有
$$
                        D_E^G=D_F .
$$
确实 $J_F\cap E^\times=F^\times$，若 $x\in J_E$ 表示固定类，则 $z=x/\sigma(x)\in E^\times$ 且 $\prod_{i=0}^{d-1}\sigma^i(z)=1$。取
$y=\sum_{i=0}^{d-1}(\prod_{j<i}\sigma^j(z))\sigma^i(w)$，可选 $w\in E$ 使其非零，仍用不同嵌入的线性无关。则 $z\,\sigma(y)=y$，$x/y$ 为固定代表。模上的 $N$ 等于局部乘积和外面理想的相对范数。特别
$$
                     |D_F/N D_E|\ge d .
$$

从 $I_F^S$ 补各局部坐标为 1，诱导同构
$$
                 I_F^S/H_E(A)\ \simeq\ D_F/ND_E .                    \tag{2823}
$$
先注意在每个 $\ell\in S$，$1+A\mathcal O_{F,\ell}$ 的元在 $1+\ell^2\mathcal O_{F,\ell}$ 有 $d$ 次根（对数除以 $d$），故为局部范数。有限处逼近给满射，把每个 $F_\ell^\times$ 坐标同时乘一个全局元素至与 1 同余即可。这样也知 $P_F(A)$ 和 $N I_E^S$ 映到零。反之，若 $(\mathfrak b,1)=N(\mathfrak a,(z_\ell))\cdot x$，$x\in F^\times$，取 $y\in E^\times$ 使 $y z_\ell\in1+A\mathcal O_{E,\ell}$ 同时成立。把范数内的代表乘 $y$，$x$ 换成 $x/Ny$，后者在各 $\ell$ 都与 1 同余，因局部坐标等式和 Galois 乘积。外面理想正给 $\mathfrak b\in H_E(A)$。这即 (2823)，亦证完 (2821)。

### 2.3 放大模数

循环时，增加若干有理素数到 $S$ 或提高模数幂次，只是把 $H_E(A)$ 拉回新的理想群。一个方向由定义，另一个方向用 (2821) 同指数，且新群映到旧商是满射。事实上给任一旧理想，可用一个在旧 $S$ 与 1 同余的元素乘之，使新素数处赋值全为零。这个性质也适用于加辅助素数后再提高所有模数的幂次，无须事先指定一个包含所有辅助素数的模数。

## 3. 用两颗指定的素理想确定同一个角色

令 $E/F$ 循环，$d$ 是奇素数的正次幂，写 $G=\mathbb Z/d$，选定一个生成元记为 1。仍用 §2 的 $A,S$。则存在同构
$$
   I_F^S/H_E(A)\ \xrightarrow{\ \sim\ }\ G,\qquad
   [\mathfrak p]\longmapsto\operatorname{Frob}_\mathfrak p(E/F)
      \quad\text{对每个 }f(\mathfrak p/\mathbb Q)=1,2 .               \tag{2824}
$$
以下不需要剩余次数更大时的断言。

### 3.1 两个指定值的圆分辅助域

固定两个不同的 $S$ 外有理素数 $p_0,p_1$，给定 $f_0,f_1\in\{1,2\}$ 和 $z\in G$。存在 $S$ 外素数 $r\ne p_0,p_1$，$d\mid r-1$，及 $\mathbb Q(\zeta_r)$ 的循环 $d$ 次子域 $L_0$，使得在某个同构 $\operatorname{Gal}(L_0/\mathbb Q)=G$ 下，
$$
    \operatorname{Frob}_{p_0}^{f_0}=1,\qquad
    \operatorname{Frob}_{p_1}^{f_1}=z                                  \tag{2825}
$$
用的是加法群，第一式右边是生成元。

确实令 $B=\mathbb Q(\zeta_d)$，$J=B(p_0^{1/d},p_1^{1/d})$，取正实根。$J/B$ 的平移群必满到 $G^2$。否则，由有限交换群角色分离，有非零 $(i,j)\bmod d$ 使 $p_0^{i/d}p_1^{j/d}\in B$。在 $p_0,p_1$ 上的赋值给出 $d\mid i,j$，因为两颗都不除 $d$，圆分多项式的根差在两处为单位。$J/\mathbb Q$ 的共轭在平移群上是单位标量作用。令 $T$ 是向量 $(1/f_0,z/f_1)$ 生成的循环子群，除法在模 $d$ 下成立。$T$ 和其指数为底素数的唯一子群 $T'$ 都正规。在 $J^T/\mathbb Q$ 完全分裂而在 $J^{T'}/\mathbb Q$ 不完全分裂的素数按 §2.1 极限为
$[J^T:\mathbb Q]^{-1}-[J^{T'}:\mathbb Q]^{-1}>0$。
这一计数只用两个全虚域的 zeta 在 1 的一阶极点。可排除 $S,p_0,p_1$、分歧素数及任何指定有限集。取这样一个 $r$。其 Frobenius 在 $J$ 是 $T$ 的生成元，$r\equiv1\bmod d$。

模 $r$ 约化后，$p_i^{(r-1)/d}$ 是 $\zeta_d$ 的对应坐标次幂。$\mathbb F_r^\times$ 循环（各阶由 $x^k-1$ 的根数界及交换群的最大阶给出），映射 $x\mapsto x^{(r-1)/d}$ 给唯一的阶 $d$ 商。由 $r$ 阶圆分域的 Frobenius 是底素数在模 $r$ 的单位，此商对应的 $L_0$ 满足 (2825)，共同的生成元倍数可由同构吸收。使用商时，圆分域的这些初等事实也可由 $\Phi_r(1+x)$ 的 Eisenstein 性质、幂基的根差直接读出。

### 3.2 把两个范数商合起来

取 $L=F L_0$。$L_0/\mathbb Q$ 在 $r$ 处全分歧，因为 $r$ 阶圆分域在此全分歧（$\Phi_r(1+x)$ 给 $r$ 在单位倍下等于 $(1-\zeta_r)^{r-1}$），子域也全分歧。$E/\mathbb Q$ 在 $r$ 无分歧，故 $L_0\cap E=\mathbb Q$。由 $L_0/\mathbb Q$ Galois，$E L/F$ 的群是 $G\times G$。用同一加法编号，令 $D$ 是对角子群的固定域，$[D:F]=d$。以下把 $S$ 增加 $r$，相应的 $A$ 提高到对 $EL/F$ 也够的幂次。无其它新坏素数，在 $S\cup\{r\}$ 外可用两个互不相交域的整基乘积给出判别式为单位的格。$p_0,p_1$ 仍为好素数。

在新的理想群 $I$ 上，$C_E=I/H_E$ 仍为原来的商。下面用理想范数模 $r$ 的阶 $d$ 商识别 $I/H_L$。此映射在 $P_F(A)$ 上平凡，在 $N_{L/F} I_L$ 上也平凡（每颗 Frobenius 的相对剩余次数次幂为零）。而且它在 $H_E$ 上已经满射。取在原 $S$ 与 1 充分同余的主元，另在 $r$ 处给任一范数的单位，由 CRT 同时实现。确实 $\mathcal O_F/r$ 是有限域的积，每个有限域到 $\mathbb F_r$ 的范数由循环群给满射，乘起来仍满。该主元的绝对范数为正且是乘法行列式，约化就是所给的范数。用 §2.3 知相应理想在 $H_E$。至此由 (2821) 即知第二个商恰为 $G$，并得满射
$$
                 I\longrightarrow C_E\times G .
$$
核包含 $H_{EL}$，但 (2821) 给该子群的指数至多 $d^2$，故核正是 $H_{EL}$。$H_D$ 也包含 $H_{EL}$，其像 $W$ 是一个阶 $d$ 的子群。

### 3.3 由图像读出所有剩余次数 1、2 的素理想

先取 $S$ 外素理想 $\mathfrak p_0$，剩余次数为 1，且 Frobenius 生成 $G$，以此固定 §3 中 $G$ 的编号。这样的素理想有无穷多个，因为不在唯一的底素数次子扩张中完全分裂的那部分极限为正，而绝对剩余次数至少 2 的素理想的和在 1 处有界。任取 $S$ 外的 $\mathfrak p_1$，绝对剩余次数 1 或 2，先设底下有理素数不同。以其真实 Frobenius 为 $z$ 做 (2825)。则两颗在 $D/F$ 都完全分裂。因而
$$
            ([\mathfrak p_0],1),\quad ([\mathfrak p_1],z)\ \in W .
$$
因为 $|W|=d$，它必是从 $G$ 到 $C_E$ 的同态 $\theta$ 的图像。

此同态必单射。设 $B=\ker\theta$ 非平凡，则在 $EL/F$ 的 Frobenius 属于 $\{(x,x):x\in B,\ x\ne0\}$ 的素理想有正的归一化极限 $(|B|-1)/d^2$，用该对角子群固定域和 $EL$ 的完全分裂之差即可。每一颗都在 $D$ 完全分裂，故其类在 $W$ 中，且第二个分量正是 $x$。于是第一类为零，即属于 $H_E$，但 Frobenius 在 $E$ 非零，违反 §2.1 的取等推论。因此 $[\mathfrak p_0]$ 生成 $C_E$，且
$[\mathfrak p_1]=z[\mathfrak p_0]$。不论辅助 $r$ 如何选，比较都落在同一个原商内。若 $\mathfrak p_1$ 与 $\mathfrak p_0$ 在同一有理素数之上，先用另一有理素数之上的度一生成元作中介，两次比较相乘即得。由此证明 (2824)。

## 4. 用在真 Kummer 域中

若 $t>1$，取 $F=\mathbb Q(\zeta_t)$，暂固定 $n,a,b$，$K=K_{n,a,b}$。由 [FLATHEIGHT (2313)](FLATHEIGHT.md) 的次数与同处的基，
$$
 \operatorname{Gal}(K/F)=
       (\mathbb Z/a\oplus\mathbb Z/b)\times U,\qquad
 U=\ker((\mathbb Z/n)^\times\to(\mathbb Z/t)^\times).                \tag{2826}
$$
平移按 $9^{1/a},25^{1/b}$ 的像除以各自原根编号，$U$ 固定 $\zeta_t$，所以是直积。所有选择都给自同构，因像都在本域且数目等于次数。对 $t\mid m\mid n$ 和 $u\mid a,v\mid b$，相应子域 $K_{m,u,v}$ 在 (2826) 中取三分量的自然商，单位送到模 $m$ 的像是满的。

统一删除包含 $2n$、域次数和绝对判别式的全部素因子的有限有理素数集 $S$。对 (2826) 每个角色 $\lambda$，在 $\Re s>1$ 取
$$
    Z_\lambda(s)=
       \prod_{\mathfrak p\nmid S}
        (1-\lambda(\operatorname{Frob}_\mathfrak p)(N\mathfrak p)^{-s})^{-1}.
$$
此处 $\mathfrak p$ 遍历 $F$ 的素理想。平移角色按阶分解成各奇素数幂阶的角色，每个非平凡分量通过对应核的固定域，后者在 $F$ 上循环且次数为这个奇素数幂。可对每一分量用 (2824)，$S$ 可包含所有子扩张的坏素数，模数幂统一取最大即可。对 $U$ 的角色直接延拓为模 $n$ 的 Dirichlet 角色，逐个加群元并为其最小的已知幂取根即得。在好素理想上取 $\chi(N\mathfrak p)$ 就是相对圆分角色的值，因单位根约化取 $N\mathfrak p$ 次幂。它是射线类角色，主元与 1 模 $n$ 同余则其范数也如此。

由此得到一个共同模数上的射线类角色 $\psi$，在所有绝对剩余次数 1、2 的好素理想上
$\psi(\mathfrak p)=\lambda(\operatorname{Frob}_\mathfrak p)$。将 $Z_\lambda$ 除以 $L^S(s,\psi)$，比值的对数级数在每个 $\sigma=\Re s>1/3$ 上绝对收敛，因为绝对值和至多
$$
    \frac{2[F:\mathbb Q]}{1-2^{-3\sigma}}\sum_{j\ge2} j^{-3\sigma}.
$$
所以 $Z_\lambda$ 在 $1/3<\Re s<1$ 有全纯延拓，使用 §2.1，无须对任一辅助域作 GRH 假设。

对 $K_{m,u,v}$，将 (2826) 中所有通过该商的角色的 $Z_\lambda$ 相乘即得删因子的该域 zeta。逐素理想看，阶为 $f$ 的元的所有角色值各取 $f$ 次单位根一样多次，正给出 $(1-(N\mathfrak p)^{-fs})^{-[K_{m,u,v}:F]/f}$。删除的局部因子及其倒数在 $\Re s>0$ 全纯无零。由 $\Re s>1$ 的恒等式延拓，在 $\rho$ 处取重数。两轴 Möbius 差只留下两个平移分量的阶恰为 $a,b$ 的角色。圆分差再只留下 $U$ 分量通过的最小规范模数为 $n$ 的角色。该最小值存在，因为 $U$ 分解为局部群的积，各局部群上可通过的指数是一个末区间，2 部用规范链。得到
$$
     \nu^*(n,a,b)=\sum_{\lambda\ \text{留下}}\operatorname{ord}_\rho Z_\lambda .
                                                                        \tag{2827}
$$
右侧每项非负。$K/\mathbb Q$ 的共轭以 $(\mathbb Z/t)^\times$ 的共同单位乘两个平移分量，$U$ 分量不动（可选平移坐标为零的提升）。在精确阶 $a,b$ 上稳定子平凡。共轭将 $F$ 的素理想作范数不变的置换，因 $S$ 按有理素数删除，整条轨道上 $Z_\lambda$ 相等。故重数被 $\varphi(t)$ 整除。

若 $t=1$ 则 $a=b=1$，只剩圆分域和 $\mathbb Q$。普通 Dirichlet 角色给相同的分解，非主角色按周期和为零在 $\Re s>0$ 全纯，主角色用真实 $\zeta_\mathbb Q$，在开带全纯。圆分差仍给最小规范模数。这样包括了 $n=1$，证完 (2820)。

## 5. 适用范围、文献和核验

射线类互反及 abelian Artin 全纯性是经典理论。查 [P205](../n-tail-20261213/SPLITTING.md)、[PARITYEDGE §2.1](PARITYEDGE.md)、[MULTIPLICITY §3](MULTIPLICITY.md)、[THINBAND §4.1](THINBAND.md) 及本地同类检索，未找到已核原文的可直接引用版本。外部定理均 **UNVERIFIED**，未作依据。上面只给本任务需要的 (2824) 及应用，未断言在剩余次数可被扩张次数的奇素因子整除时，两值指定步骤仍能照抄。辅助素数的选取仅用于等式证明，不进入任何误差常数。

~~~sh
python3 -I -B -S code/raytrace.py | cmp - code/receipts/raytrace.txt
~~~

对 $d=3,5,7,9,11,13,25,27,49$ 取 $p_0=17,p_1=19,f_0=1$，$f_1=1,2$，遍历 $z\bmod d$。以 $p_i^{f_i(r-1)/d}$ 比较，298 组全部找到 (2825) 所需的剩余类，最大所用 $r$ 为 125539。在两个循环群上另枚举 149 个图像，其中 29 个有非平凡核。对全部 $n\le128$ 的 96 个规范模数，展开单位群及其全部角色，在每个 $t\mid n$ 奇数的相对单位群上检测最小规范模数。把所有共同单位次幂平均为 Ramanujan 和，与直接对 $\varphi(m)\mathbf1_{m\mid z-1}$ 作规范差的结果比较（相对和须乘 $\varphi(t)$）。5234 项一致，另核 951 个 $(n,a,b)$ 的轨道整除。有限检查检验辅助位置、群运算和端点，不把采样当作零点非负性的证据。
