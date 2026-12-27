# 只检验到接近模数平方的显式公式，仍可能漏掉稀疏改动

## 1. 检验的确切范围（P-GRH-104 · CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本篇给 [TWIN (343)](TWIN.md) 和 [PACKET (346)](PACKET.md) 的方法限制。只在真实数域和按 [REPEATED §2](REPEATED.md) 挑选改动位置时使用上述假设。**构造出的点列不是实际 Dedekind zeta 的零点。** 尤其没有把改动后的 Euler 乘积与它们配成一个满足完整函数方程的亚纯函数。

沿用 [LAYERS §§1–2](LAYERS.md) 的奇 $M$、子群 $W\le\mathcal A_M$，写 $E=E(M,W)$，$d=[E:\mathbb Q],\ A=\log|\operatorname{disc} E|$。写 $\Psi=\Gamma'/\Gamma$。设
$$
        L=\log M,\qquad L\ge L_0=2^{1024},\qquad
        B=B_M=2L-12\log L,\qquad K_M^{\rm max}=e^B=M^2/L^{12}.
$$
所以 $3L/2\le B<2L$。以下 $B$ 专指 Fourier 支撑界，不指短轴指标。对实数多重集 $\Sigma_E$ 检查下式。取**任意** $g\in C_c^4(\mathbb R)$，支撑在 $[-B,B]$，令 $h(t)=\int g(u)e^{itu}\,du$。要求
$$
 \begin{split}
 \frac1d\sum_{\gamma\in\Sigma_E}h(\gamma)
  ={}&\frac1{2\pi}\int_{\mathbb R}h(t)
        \big[A/d+\Re\Psi(1/2+it)-\log(2\pi)\big]dt \\
   &+\frac2d\int_{\mathbb R}g(u)\cosh(u/2)du
     -\frac1d\sum_{2\le k\le e^B}\frac{c_E(k)}{\sqrt k}
                             [g(\log k)+g(-\log k)] .
 \end{split}                                                      \tag{355}
$$
这里 $c_E(k)$ 是 $-\zeta'_E/\zeta_E$ 的 Dirichlet 系数。在**形式版本**中仅更换所指明的局部系数，次数、判别式及其余项不变。

结论如下。

1. 对任一 $M,W$ 的真实系数，取真零点 $1/2+i\gamma$ 的纵坐标，(355) 在开头的 $(M,u,u)$、$u\mid M$ 两族假设下成立。无须限制到 $[-B,B]$，任意紧支撑都可取，求和相应延长。
2. 在每颗 $p>5$ 上可任意重选两个非零剩余类，所有域同用；在 $p\nmid30M$ 按 LAYERS §1.1 的检验读出 $c_E(p^j)$，其余位置用真系数。存在**同时**适用于一切 $L\ge L_0,M,W$ 的对称局部有限点列 $\Sigma_E$，重数为正整数，全部视为实部 $1/2$ 上的点，精确满足 (355)。若 $m\mid M,\ W'\le W$ 且 $W'\le\mathcal A_m$，小域的点逐重数包含在大域中。更强地，在这些域上点列本身按 (350) 的双重和相容，即存在以 $(m,H)$ 为指标的共同非负整数点列供相加。且对 $1\le T\le e^{L/2}$，
$$
                \frac1d\sum_{\gamma\in\Sigma_E}
                   \frac{2T}{T^2+\gamma^2}<5L .                     \tag{356}
$$
   这一条是一个分析构造，无须给形式对象作任何 GRH 假设。
3. 可以让改动仅为 [REPEATED §§1–4](REPEATED.md) 中每个稀疏位置对两个底数同升一次幂，保留该处的分裂计数和混合高度检验。取第 2 项的点列，依然会使 (343) 和 (346) 所检验的范数无界，原 (12) 的实际局部并集也能超支。§5 给出推导。

与仅说逐模数误差太大有一处重要差别。(355) 包含了保留方向符号和极点消去后取得 (339) 所用的**全部**测试，且允许在每个域里同时更换权函数，甚至看任意高的纵坐标。缺的是把这些共同点列与真底数、完整的 Euler 乘积及任意支撑的函数方程联系起来的全局约束。仅由第 2 项列明的谱信息不能推出 (336)、(343) 或 (346) 所需的估计。

### 1.1 真零点为何满足 (355)

在 [SUBFIELD §1.4](SUBFIELD.md) 只用 $(M,u,u),\ u\mid M$ 的第一族（若有 $i$ 则用第二族），得 $\zeta_E$ 的 GRH。按 [SPLIT §3.1 (6)](SPLIT.md)，有
$$
  -\zeta'_E/\zeta_E(s)=1/s+1/(s-1)
       -\sum_\rho^{\rm sym}1/(s-\rho)
       + A/2 + (d/2)(\Psi(s)-\log(2\pi)).
$$
乘 $G(s)=\int g(u)e^{(s-1/2)u}du$ 在实部 2 作逆积分。左边得 $\sum c_E(k)g(\log k)/\sqrt k$。对 $1/(s-\rho)$ 用 $\int_0^\infty e^{-(s-\rho)x}dx$，得 $\int_0^\infty g(x)e^{(\rho-1/2)x}dx$，两极点同理。常数和 Gamma 项的积分线可移至 $1/2$。再加 $g(-u)$ 所给等式，利用零点共轭对称，得到 (355)。

这里 $G$ 在闭条带上由四次分部积分给四次衰减，$\Psi$ 的极限积级数在 $1/2\le\Re s\le2$ 以 $n\le2|s|+2$ 为界分成两段，和至多按 $1+\log(2+|s|)$ 的常数倍增长。具体用 P205 §1.3 的
$\Psi(s)=-\gamma_{\rm E}+\sum_{n\ge0}(1/(n+1)-1/(n+s))$，前段逐项取 $3/(n+1)$、后段取 $2(|s|+1)/n^2$。零点和在实部 2 先配对。对于 $|\gamma|\le2(|\Im s|+2)$，各对模至多 $4/3$，对于其余，由
$2(s-1/2)/((s-1/2)^2+\gamma^2)$ 直接估，上界合用 $100(1+|\Im s|^2)/(1+\gamma^2)$。故由 SPLIT §3.1 的二次倒数可和性，配对后能逐项积分。上述 Fourier 反演可先加 $e^{-\eta|t|}$，用 $\eta/(\pi(\eta^2+x^2))$ 积分为 1 且其在 $|x|\ge a>0$ 的质量至多 $2\eta/(\pi a)$，再让 $\eta\downarrow0$。

## 2. 把正密度改成等权的点，保留所有指定频率

这是后面每个新层都要用的一步。设 $D\ge2^{40},\ L\ge1,\ L\le B\le2L$。设 $n$ 为实偶 $C^1$ 密度，至多按 $1+\log(2+|t|)$ 的常数倍增长，
$$
                  n(t)\ge DL/40,\qquad |n'(t)|\le2DL^2.
$$
存在实轴上的对称简单点列，计数测度为 $\sigma$。写 $\mathcal E=\sigma-n(t)dt$。则
$$
 \boxed{\qquad
     |\mathcal E(I)|\le3\quad\text{对每个有界区间 }I,\qquad
     \int h\,d\mathcal E=0\quad(\operatorname{supp}g\subset[-B,B]).
          \qquad}                                                 \tag{357}
$$
后一式用 (355) 的所有测试。下面同时给出误差界和不依赖有限窗口截断的构造。

### 2.1 平顶核和量化误差

用 $K_B(t)=(\cos Bt-\cos 2Bt)/(\pi B t^2)$，零处连续定义。它是频率上 $[-B,B]$ 取 1、$[B,2B]$ 及其镜像线性退至零、其余取零的偶函数的逆 Fourier 变换，直接两次积分得到。由上一节的反演 $K_B*h=h$，此处 $*$ 是卷积。对 $0\le j\le3$ 有
$$
                         \|K_B^{(j)}\|_1\le128 B^j.
$$
缩放到 $B=1$，在 $|t|\le1$ 上用 Fourier 积分给 $2^{j+1}/\pi$，其余处用 Leibniz 法则给
$|t|^{-2}\sum_{i=0}^j\binom ji(1+2^i)(j-i+1)!/\pi$，两边积分即得。

设 $A_0(t)=\int_0^t n(x)dx$，在奇的 $C^2$ 函数闭球
$\|F\|_*=\max_{j=0,1,2}B^{-j}\|F^{(j)}\|_\infty\le1$ 上取
$$
 V=A_0+F,\quad R(v)=\lfloor v+1/2\rfloor-v,\qquad
                      \mathscr T F=-K_B*R(V).
$$
$R$ 在半整数处取值对卷积无影响。$V'\ge a=DL/50,\ |V''|\le c=3DL^2$。令 $H(v)=-\tfrac12\operatorname{dist}(v,\mathbb Z)^2$，其绝对值至多 $1/8$，Lipschitz 常数 $1/2$，几乎处处导数为 $R$。因 $V$ 严格递增，按局部绝对连续性及分部积分有
$$
  K_B^{(j)}*R(V)
   =K_B^{(j+1)}*\frac{H(V)}{V'}+
                K_B^{(j)}*\frac{H(V)V''}{(V')^2}\qquad (0\le j\le2).
$$
边界项由 $1/t^2$ 衰减为零。左边连续并是卷积的第 $j$ 阶导数，因为核的相应导数可积且平移连续。

### 2.2 压缩及精确性

记 $x=B/a\le100/D,\ y=c/a^2\le7500/D$。上式给 $\|\mathscr T F\|_*\le16(x+y)<1$，且奇偶性正确。分别比较 $H,V',V''$，对倒数用 $1/a^2$、对倒数平方用 $2/a^3$ 作为导数上界，有
$$
 \|\mathscr T F-\mathscr T F_1\|_*
 \le128\left((x+y)/2+(x^2+xy)/4\right)\|F-F_1\|_*
 <\frac{2^{20}}D\|F-F_1\|_*
$$
（最后严格号针对不同函数）。由 0 迭代，几何级数给直到二阶导数均匀收敛，积分还原导数，所得极限属于闭球且为不动点。

取 $V(t)\in\mathbb Z+1/2$ 的所有点。$V$ 严格递增至两端无穷，故点列局部有限、对称且全为单点。分段求导并在跳跃处加单位点质量给
$$
      \mathcal E=(F+R(V))',\qquad F=-K_B*R(V).
$$
原函数绝对值至多 $3/2$，所以任意区间的误差至多 3，包括端点单侧极限。与 $h$ 配对，分部积分后为
$\int R(V)(K_B*h'-h')=0$，因为 $K_B$ 偶且其 Fourier 变换在所需支撑上等于 1。换序使用 $h'\in L^1$ 和 $R(V)$ 有界。这证明了 (357)。

## 3. 各个域的连续项与共同点列

以下把 $\sigma$ 看成未除次数的点质量和，密度亦同。先固定一个循环子群 $H$（用 LAYERS §1 的有理分数坐标），再按从小到大处理它出现的所有奇 $M$。其阶的奇部记为 $t_0$，所以 $t_0\mid M$。在 (349) 中用上标圆圈表示只作循环子群反演，波浪号表示两种反演均作。

### 3.1 单次反演的连续项

以 $s$ 为实纵坐标，令
$$
 \begin{split}
 P(s)&=\Re\Psi(1/2+is)-\log(2\pi),\\
 2\pi\lambda_{M,H}(s)
    &= A^\circ+d^\circ P(s)+d^\circ R_{M,H}(s),\\
 R_{M,H}(s)
    &=\frac{4\mathbf1_{H=0}}{d^\circ}\int_0^B
                    \cos(su)\cosh(u/2)\,du
          -\frac{2}{d^\circ}\sum_{2\le k\le e^B}
                  \frac{c^\circ(k)}{\sqrt{k}}\cos(s\log k)
                         \qquad(L\ge L_0).
 \end{split}                                                       \tag{358}
$$
$H=0$ 表示平凡子群。对 $L<L_0$ 令 $R_{M,H}=0$，包括 $M=1$ 在内仍用同一个 $P$，这些只是构造的初值。未要求小 $M$ 自身的真显式公式。在 $L\ge L_0$，(350) 和 Fourier 反演给
$\sum_{H\le W,\ H\ {\rm cyclic}}\int h(s)\lambda_{M,H}(s)\,ds$
等于 (355) 右端乘以 $d$。这里对 $\cos(su)$ 积分给 $(g(u)+g(-u))/2$，可见极点项需系数 4。

由 §1.1 所写级数、$0\le\gamma_{\rm E}\le1$（调和和积分比较）和 $\sum_{n\ge0}(n+1/2)^{-2}\le6$，有
$$
        -5\le P(s)\le 2+\log(2+|s|),\qquad |P'(s)|\le6.
$$
下界在 $s=0$ 取，$n\ge1$ 时各项绝对值至多 $1/(2n(n+1))$；上界取 $n\le\lceil|s|\rceil$ 的调和和，剩下的正部至多 $\sum_{n>\lceil|s|\rceil}s^2/n^3\le1/2$，$s=0$ 时该正部为零。

### 3.2 频带可以到哪里

以下两界对 $L\ge L_0$ 成立，**允许任意上述局部改动**：
$$
             |R_{M,H}|\le4096,\qquad |R'_{M,H}|\le4096 B .          \tag{359}
$$
对导数只须在绝对和中多乘 $B$。极点的界为 $4 e^{B/2}/d^\circ\le 4 L^{-6+1/4}$，用了 $d^\circ\ge\widetilde d$ 和 (352)。若 $k=\ell^v$，真域的 $|c(k)|\le d\log\ell$ 由 P205 §1.1 的剩余次数和，改动的未分歧系数亦满足此界。按 (349)
$$
  |c^\circ(k)|/d^\circ
      \le\log\ell \prod_{p\mid |H|}\frac{p+1}{p-1}
      \le 6(1+\tfrac12\log M)^2\log\ell .
$$
第二式因 2 至多贡献因子 3，对奇素数用 $(1+1/p)^2/(1-1/p^2)$，倒数平方的 Euler 乘积至多 2，再用奇数调和和。

* 若 $\ell\nmid M$，仅 $M\mid k-1$ 有贡献。这对分歧素数亦由圆分单位根在剩余域中仍互异得到。$\sum_{k=1+jM\le e^B,j\ge1}(\log k)/\sqrt k\le4/L^5$，由 $j\le M/L^{12}$ 求和。含因子 $12(1+L/2)^2$ 仍小于 1。
* 若 $\ell\mid M$，写 $D=M/\ell^{v_\ell(M)}$。仍须 $D\mid k-1$，故首个可能的 $k$ 大于 $D$。以公比 $\ell^{-1/2}$ 求和，放大至多 3 倍。对 $D\ge\sqrt M$，乘前一项的因子、$\log\ell\le L$ 及素因子个数至多 $L$，共 $\le36 L^4 e^{-L/4}<1$。这个不等式在 $L=2^{20}$ 已满足且左边递减。
* $D<\sqrt M$ 至多对应一个 $\ell$。把该 $\ell$ 分离，上式的乘积至多 $12(1+\tfrac12\log D)^2$。首个可能的 $k$ 满足 $(\log\ell)/\sqrt k\le(u+2)e^{-u/2}$，其中 $u=\log D$，因为对 $z\ge u$ 有 $ze^{-z/2}\le(u+2)e^{-u/2}$。此项总计至多 $18(u+2)^3e^{-u/2}\le18\cdot6^3 e^{-2}<540$。

这给 (359) 并留有余量。最先使用 $M^2/L^{12}$ 的地方就是 $j\le M/L^{12}$ 的绝对和。证明没有将该绝对和放大到任意长的 Euler 段。

### 3.3 为什么可以对不同模数共用同一层

仍固定 $H$，暂略其下标，$D_M=\widetilde d(M,H)$。记
$$
         (\mathscr M v)_M=\sum_{t_0\mid m\mid M}\mu(M/m)v_m,\qquad
         a_M=10D_M\mathbf1_{\log M<100}.
$$
$a_M$ 看作常密度。每一步产生一个密度 $n_M$、一份简单点列的计数测度 $\sigma_M$ 及 $\mathcal E_M=\sigma_M-n_M(s)ds$，后者在任意区间上的质量绝对值至多 3。给定所有真因子对应的数据，令
$$
 \begin{split}
  U_M &=
   \begin{cases}
   0,& L<L_0,\\
   K_{B_M}*\displaystyle\sum_{\substack{t_0\mid m\mid M\\m<M}}
                      (\mathcal E_m+a_m\,ds),& L\ge L_0 ,
   \end{cases}\\
  n_M&=(\mathscr M\lambda)_M+a_M-(\mathscr M U)_M .
 \end{split}                                                       \tag{360}
$$
此式先卷积再作 Möbius 差。不能仅将同一真因子造成的误差在所有倍数上逐次相减。$U_M$ 不用本层尚未构造的点列。

在 $L<L_0$ 时，由 (351) 有
$2\pi(\mathscr M\lambda)_M/D_M\ge L/4-7$，故 $n_M>0$，且有正常数下界。直接在 $\int_0^s n_M(x)dx\in\mathbb Z+1/2$ 处放置点，对每个区间的误差至多 1。在 $L\ge L_0$ 时，证明
$$
         n_M\ge D_M L/40,\qquad |n'_M|\le2D_M L^2 .               \tag{361}
$$
先看 $\lambda$。由 $\sum_{m\mid M}\varphi(m)=M$、(351)、(352) 和 (359)，
$$
 \frac{2\pi(\mathscr M\lambda)_M}{D_M}
    \ge L/4-7-4096 L^{1/4}\ge .23 L,\qquad
 \frac{2\pi|(\mathscr M\lambda)_M'|}{D_M}
    \le6+8192 L^{5/4}\le L^2 .
$$
$\sum\varphi(m)=M$ 可按模 $M$ 循环群的元素阶计数。其次对 $U$，区间误差 $\mathcal E_m$ 有绝对值至多 3 的原函数，故由分部积分
$$
     \|K_{B}^{(j)}*\mathcal E_m\|_\infty\le384 B^{j+1},
           \qquad j=0,1 .
$$
对数增长的密度及点列保证卷积绝对收敛，也可直接对有界原函数求导。常数满足 $\sum_{m:t_0\mid m}a_m<e^{305}$，因 $D_m\le2m^2$ 且只须 $m<e^{100}$。用 $\tau(M)\le32M^{1/4}$，这是 $\ell\ge17$ 时 $j+1\le\ell^{j/4}$，其余五个奇素数用 $j+1\le2\ell^{j/4}$ 得到，后者核 $j=1,2,3$ 后用相邻比。于是
$$
 \|(\mathscr M U)_M^{(j)}\|_\infty
 \le 384\,\tau(M)^2(2L)^{j+1}+e^{305}\tau(M)
                 < D_M/1000,\qquad j=0,1 .
$$
最后一步用 $D_M\ge M L^{-1/4}$，代入后各项除以该下界，从 $L=2^{20}$ 已小于 $1/2000$ 且递减。故 (361) 成立。所有密度偶、连续可微、增长至多为常数倍的 $1+\log(2+|s|)$，$D_M\ge2^{40}$，由 §2 可在本层取得满足 (357) 的 $\sigma_M$。这完成递归。

### 3.4 检查所有测试及叠加

对 $L\ge L_0$ 直接相加有
$$
       \sum_{t_0\mid m\mid M}\sigma_m
        =(\lambda_M-U_M)\,ds+
            \sum_{t_0\mid m\mid M}(\mathcal E_m+a_m\,ds).           \tag{362}
$$
本层 $a_M=0$ 且 $\int h\,d\mathcal E_M=0$。所有真因子项由 $U_M$ 恰好抵消，因为 $K_{B_M}*h=h$。换序也可先在有界原函数上用 $h'$ 作 $L^1$ 卷积。故与 $h$ 配对时 (362) 等于 $\int h\lambda_M$。现在对每个 $W$ 中的循环子群 $H$ 求和，所得左端就是指定的 $\Sigma_E$，右端由 §3.1 给出 (355)。点列相容性来自对同一个 $(m,H)$ 从头至尾只选一次。这是同时的等式，没有依赖一个预先选定的 $h$。

## 4. 高度尾和

令 $w_T(s)=2T/(T^2+s^2)$。积分为 $2\pi$，导数的 $L^1$ 范数是 $4/T$。在 (362) 右端，先看 $\lambda_M$。各循环子群的 $d^\circ,A^\circ$ 正合并为 $d,A$。由 (359) 和
$$
   \frac1{2\pi}\int w_T(s)\log(2+|s|)\,ds
        \le \log(2+T)+\frac2\pi\int_1^\infty \frac{\log x}{x^2}dx
        < \log(2+T)+1
$$
知除以 $d$ 后这一项至多 $A/d+3+\log(2+T)+4096$。所有 $H$ 数目不超过 $|W|$，因每个可取不同的一个生成元。其余部分取绝对值并除以 $d$ 后至多
$$
      \frac{2\pi(384\tau(M)2L+2e^{305})+12\tau(M)/T}
                 {\varphi(M)}<1.
$$
用 (360) 及 $\int w_T\,d\mathcal E_m$ 的分部积分界，再以 $\tau(M)\le32M^{1/4},\ \varphi(M)\ge M L^{-1/4}$ 比较。$A/d\le\log(15d)\le3L+\log30$，$T\le e^{L/2}$，所以得到 (356)。这一步只对已构造点列的全部纵坐标积分，没有用真实点列替换外部尾和。

## 5. 用哪一批局部改变检验 (336)、(343) 及 (346)

### 5.1 对指定单根域重新取得 (330)

给定奇数 $M$ 使 $2M+1=N$ 非真幂且 $L\ge L_0$，取 [PRIMITIVE §2](PRIMITIVE.md) 的 $v,V$，在 (355) 用
$$
      g(u)=e^{u/2}v(u-\log N),\qquad h(s)=N^{1/2+is}V(1/2+is).
$$
这是 $C_c^4$ 函数的变换；$\operatorname{supp}g\subset (0,B)$，因 $\log N+.69<3L/2$。对所有可能的 $k\ne N$，$c_E(k)g(\log k)=0$。这是 PRIMITIVE §2.1 的根表，形式改动也保留 $M\mid k-1$ 或 $\ell\mid M$ 时的相应必要条件。$g(\log N)=\sqrt N$，故只剩 $(\log N)I_N$，其中 $I_N$ 是按新的局部剩余类计算的完全分裂指示。极点项给 $(NV(1)+V(0))/d$，常数因 $g(0)=0$ 消失。对 Gamma 项，按 §1.1 的级数，$1/(j+1/2+is)$ 的实部为 $\int_0^\infty e^{-(j+1/2)x}\cos(sx)dx$，给出
$$
       -\tfrac12\int_0^\infty\frac{g(x)e^{-x/2}}{1-e^{-x}}dx
          =-\tfrac12\int\frac{v(t)}{1-e^{-t}/N}dt .
$$
换序先对有限和应用，再用 §1.1 的绝对级数界和 $g$ 远离零的支撑。

固定 $1\le R\le16$，$b=\lceil\log_2 N\rceil,\ T=16Rb\le e^{L/2}$。对 $|s|\ge T$ 有 $(T/|s|)^2\le T w_T(s)$。所以用 (331) 和 (356)，除以 $d$ 后舍掉的绝对值至多 $5 N^{-7/2}R^{-4b}T L$，小于 $R^{1-4b}/(8N^3)$，见 PRIMITIVE §2.3 的同一数值比较。故 (330) 在本篇的假设替代下**连截断常数都保持**。这证明 (340) 和 (347) 的误差推导也适用于这些形式标签。差别只在于完全分裂和方向此时读的是局部改动后的值。

### 5.2 费用无界

使用 [REPEATED §§1–4](REPEATED.md) 的无限窗，首个 $\log X\ge2^{2048}$，加上 [QUARTER §4](QUARTER.md) 的斜率排除。对每个改动位置同时把两个底数升到该处指定的幂。每个 $p\nmid30M$ 在所有域用同一对局部剩余类。$p\mid30M$ 的 Euler 因子留原值。这里只在**真表**上使用开头的 GRH，逐步为 [DIRECTIONS §2](DIRECTIONS.md) 的 $M'=Dd,\ u\mid D$ 对应 $(M',u,u)$ 的两域，经 SUBFIELD (255)–(256)，及 REPEATED §2 选取模数的 $(1,1,1)$ 两域。其它分裂计数的检验按 DIRECTIONS §4 和 REPEATED §1 限定的奇次域。这里不改变那些计数，也没有把局部底数当成真实整数。

本段改用 $E$ 表示一窗中全部改动位置。取共同 parity $10$ 和全零目标。所有 $N=p\in E$ 均有 $L\ge L_0,\ h_p=g_p=D_p>300001$，$\Gamma=1$。按 (276)，$F$ 为至少 $(\log X)^{12}$ 的最小 3 次幂，有
$$
     \mathcal N(E)>\sqrt{.13F}.
$$
在这种零型事件上，(184) 的 $\gamma=1$ 仅用活跃零线，所以 (234) 的投影范数至少为 $\mathcal N(E)$。这一步可直接用于该局部表。(338) 同时保证不被新删除条件移走。用 $R=2$，在 (341) 取全 $\Gamma$，在 (341)、(346) 只取这些候选，§5.1、(342)、(347) 给出
$$
        \mathcal B_{\rm z}(E)>\sqrt{.13F}-2^{-172},\qquad
        \mathcal P_{\rm z}(E)>\sqrt{.13F}-2^{-174}.                \tag{363}
$$
对 (346) 增加候选只增大每个非负和。对 (341) 则先对全部 $L\ge L_0$、$N\le Y$ 使用 (342)，再在非负的真指示版本（以所选局部底数为准）中保留 $E$。$L<L_0$ 的候选个数有限，若在 (341) 中也计入这些点列，它们的贡献向量范数被一固定有限数控制，不影响无界性。于是两个检验在 $Y=2^n$ 上都可越过任意固定常数。已经达到所要的局限，无须知道 $2^{39}$ 的早期谱数据。

### 5.3 对真实 GRH 的意义

第 3 节给的是正整数重数的实点列、所有列明的包含关系以及 (355) 的**频带限制**。第 5 节把它们用于局部形式表；本篇不要求这个点列也是 DIRECTIONS §4 那个形式 Euler 乘积的点列。两种保留要求不能相加。事实上前者按 §5.1 检出改后的一次项，后者与原点列完全相同。正是全函数方程或远超所列频带的测试，才有机会把这些信息联系起来。这里没有构造满足全函数方程的替代数域，亦没有证明逻辑上的 GRH 不蕴涵 (N)。

## 6. 检查与重放

先按 [LAYERS §3](LAYERS.md) 和 [REPEATED §7](REPEATED.md) 核对其有限部分。从本目录执行

~~~sh
python3 -I -B -S code/tracefit.py | cmp - code/receipts/tracefit.txt
~~~

核、压缩系数、(359)–(361) 及高度估计的常数用有理数比较。对 $t_0=1,3,5,9,15$、$t_0\mid m<600$ 奇数和 56 个模拟频率，以任意有理数输入测试 (360) 的卷积乘子与反演，28728 个层次中 13119 个须匹配的频率全部相等。再取单位圆周上 $n(t)=N(1+a\cos(2\pi f t))$ 的五个小数值例子，直接按半整数分位数与有限平顶核迭代，初始低频余差均大于 $10^{-7}$，校正后均小于 $10^{-10}$。这些周期例子没有达到 §2 的大参数下限，只作算法检查。证明 (357) 的精确性用的是实轴上的压缩论证。
