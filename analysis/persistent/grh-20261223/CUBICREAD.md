# 用前段系数逐颗读出三次投影

## 1. 多个近邻也能消去（P-GRH-110 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

§§1–2 只用第二族 $(3,3,3)$，即
$\mathbb Q(i,\zeta_3,9^{1/3},25^{1/3})$ 的 Dedekind zeta 的 GRH。取整数 $j$，令
$$
 \begin{gathered}
    j\ge 2^{200},\qquad X=2^j,\qquad W=1+\lfloor\lg j\rfloor,\\
    k=\left\lfloor\sqrt{j/(2^{142} W^3)}\right\rfloor,\quad
    H=2^{106} k^2 W^2,\quad h=8 kW .
 \end{gathered}                                                      \tag{3497}
$$
特别 $W\ge201,\ \ln j\le W,\ k\ge2^{17},\ H\le j/(2^{36}W)$。$p\in[X,2X)$ 为素数。**例外**指
$$
        \#\{p'\text{ 素数}:p\le p'\le p+H\}\ge k.                    \tag{3498}
$$
本篇包括 $p$ 自己，计全部素数，不检查近邻的阶。

只在 $p\equiv7\bmod12$ 时考虑模 3 的两指数轨道，见 [ORBITCOUNT §1](ORBITCOUNT.md)。令 $b(p)$ 是命中这个同余类及指定轨道并的 0、1 指示，五个单轨道也都可取。其他素数上置零。给定以下资料：

* [LARGERAY §1](LARGERAY.md) 的角色、导子等固定数据及在 $j'<X$ 的局部因子；
* $X\le p'<2X$ 中满足 (3498) 的位置的 $b(p')$。

则由下式 **逐颗取整** 得到整个 $[X,2X)$ 内的 $b(p)$。位置的素性可仅用 $\le\sqrt{2X+H}<X$ 的试除素数确定。每颗非例外只需要**较小位置**的 $b$，不用任何较大位置的轨道值。§3 证明对任一整数 $1\le D\le X^{3/4}$，要求 $p\equiv1\bmod 2D$ 的例外至多
$$
                     2^{-10k}\frac X{2D}.                           \tag{3499}
$$
同一套近邻判定对所有 $D$ 有效。此处没有要单独计算 $D$ 的分裂域。

### 1.1 逐颗的式子

对当前非例外 $p$ 取
$$
  \lambda=L=\alpha=\ln p,\quad n=m=3,\quad d=2,\quad
  T=\sqrt p/2^{49},\quad R=2^{16}T,\quad N=\lfloor 8T/h\rfloor.
$$
有 $3T\le\sqrt p/(2^{42}3^3)$，故 (3473) 成立，$e^{L-1}=p/e<X$。按 (3475) 取 $P_\theta(\alpha)$ 及同处的 $f$。记 $\mathcal T_l(\cos v)=\cos(lv)$，定义
$$
 \begin{split}
 F_N(y)&=\frac{1-\mathcal T_N(1-2\sin y)}{2N^2\sin y},\qquad F_N(0)=1,\\
 A_p(y)&=F_N(y)^h
     \prod_{\substack{1\le s\le H\\ p+s\ {\rm prime}}}
           \left(1-\frac{\sin y}{\sin(\ln(1+s/p))}\right)
            =\sum_{l} a_l e^{ily}.
 \end{split}                                                        \tag{3500}
$$
取 $y_v=\ln(v/p)$，以下 $v$ 只过素数。则
$$
 \boxed{\quad
   J_p=\frac1{f(0)}
       \Re\left\{\sum_l a_l P_l(\ln p)
                     -\sum_{v<p}b(v)f(y_v) A_p(y_v)\right\},\qquad
      |J_p-b(p)|<1/8 .
       \quad}                                                       \tag{3501}
$$
另有 $1/8$ 的绝对认证误差也足以取整。**不要求**比较表在密集处的改动只有一个方向。若两张 0、1 表满足相同的 (3475) 精度，输入相同且例外值相同，则按首个不同位置应用 (3501) 即得矛盾。

## 2. 误差与次数（P-GRH-110 续）

在 $0\le y\le1$ 令 $\cos v=1-2\sin y$，有限等比和乘其共轭给
$$
 F_N(y)=N^{-2}\left(N+2\sum_{l=1}^{N-1}(N-l)\mathcal T_l(1-2\sin y)\right)
       =\left(\frac{\sin(Nv/2)}{N\sin(v/2)}\right)^2 .
$$
第一个等式是多项式恒等式，在负 $y$ 上同样使用。所以 $F_N$ 的频率至多 $N-1$，在 $[0,1]$ 上介于 0 和 $\min(1,(N^2\sin y)^{-1})$。按三项递推，$\mathcal T_l(1-2\sin y)$ 的 Fourier 系数绝对和至多 $7^l$，因为 $1-2\sin y$ 的该和为 3。因而 $F_N$ 的该和至多 $7^{N-1}$。

$f$ 是 [CIRCLEFILL (3463)](CIRCLEFILL.md) 的卷积密度。它在 $[-1,1]$ 以外为 0，非负，Fourier 变换也非负，故 $f(0)\ge f(y)$ 且 $f(0)\ge1/2$。若 $y_{p+t}\in(0,1]$，有
$$
       t/(6p)\le\sin y_{p+t}\le t/p.
$$
用 $\ln(1+z)\ge z/(1+z)$ 和 $\sin y\ge y/2$ 即得。特别 (3500) 里各因子的系数绝对和至多 $7p$。因 $k\le\sqrt j,\ W\le\sqrt j,\ h\le 8j,\ \ln(7p)\le2j,\ T\ge j^3$，有
$$
      |l|\le h(N-1)+k\le9T<R,\qquad
      \sum_l|a_l|\le7^{8T}(7p)^k\le e^{17T} .
$$
这里 $j^3\le2^{j/2-49}$ 从起点成立且比值递增。用 (3475) 的 $e^{-38T}$，取实部和除以 $f(0)$ 后的误差至多 $2e^{-21T}$。所有 $v<p$ 的项按原式消掉，即便 $A_p$ 在负半轴很大，也未在那里丢掉未知项。

在 $1\le t\le H$ 的素数处，$A_p(y_{p+t})=0$。在 $t>H$ 且仍在支撑内时，每个一次因子绝对值至多 $6t$。因 $N\ge4T/h$ 得
$$
 |F_N(y_{p+t})|\le \frac{6p}{N^2 t}
       \le\frac{24\cdot2^{98} k^2 W^2}{t}\le\frac{H}{4t}.
$$
余尾按**一切整数**的积分上界计
$$
  \sum_{v>p+H}\frac{f(y_v)}{f(0)}|A_p(y_v)|
       \le (6H)^k 4^{-h}\frac{H}{h-k-1}
       <2^{-10kW}.                                                   \tag{3502}
$$
最后用 $6H\le j<2^W$。$A_p(0)=1$，故 (3501) 得证。可在一个窗上先生成全部与 $b(v)$ 无关的数，再按递增次序取整。五个轨道皆如此，只有同余类 $7\bmod12$ 的素数需要读取这些位。数值试验仅检验滤波器与有限筛，尚未计算这些起点上的真预测值。

## 3. 每个候选阶上的例外（P-GRH-98 续，PROVED）

本节不需零点假设。证明 (3499)，直接在长 $U=X/(2D)$ 的实半开区间中写 $p=1+2D v$。置
$$
     A=j^2,\quad z=X^{1/64},\qquad y=X^{1/(1024 k)} .
$$
$\ln y>2\ln j$，因为 $k\le\sqrt j$ 且 $\sqrt j>4096\ln j$。先固定 $[0,H]$ 中 $k$ 个不同的整数位移，要求 $1+2Dv+s$ 对每个位移 $s$ 都是素数。只以 $A<\ell\le y,\ \ell\nmid D$ 的素数筛。每个 $\ell$ 恰好禁去 $k$ 类，因 $H<A$。所有待筛素数都大于 $y$。在仅含这些 $\ell$ 的平方自由整数上乘性延拓
$$
        g(\ell)=k/\ell,\quad b(\ell)=k/(\ell-k),\qquad
        G=\sum_{d\le z} b(d).
$$
则固定位置的计数至多
$$
                           U/G+z^4 .                                \tag{3503}
$$
用 [基线 P135，WINDOWS §2.1](../n-tail-20261213/WINDOWS.md) 的 Selberg 对角化和 [LINEPAIR §2.3](LINEPAIR.md) 的局部密度写法。具体
$g(d)\lambda_d=G^{-1}\sum_{d\mid a,\,a\le z}\mu(a)\mu(a/d)b(a)$。
由 $G$ 中保留 $vw,\ v\mid d,\ (w,d)=1,\ w\le z/d$ 得 $|\lambda_d|\le1$，且 $\lambda_1=1$。平方展开，CRT 给每个交项主项 $U g([d,e])$，误差至多 $[d,e]$。按 $1/g((d,e))=\sum_{v\mid(d,e)}1/b(v)$ 和 Möbius 反演，主项之和为 $U/G$。全部误差按绝对值至多 $z^4$，故 (3503) 可用于这里的可变 $k$。

按总积 $\prod(1+b(\ell))$ 归一化，$\ln d$ 的均值为
$\sum k\ln\ell/\ell\le2k\ln y=(\ln z)/8$。用了
$$
    \sum_{\ell\le t}\frac{\ln\ell}{\ell}\le2\ln t\qquad(t\ge2),
$$
由 $\lfloor t/\ell\rfloor\ge t/(2\ell)$ 及 $\ln(\lfloor t\rfloor!)\le t\ln t$。所以
$$
 G\ge \tfrac12\prod(1-k/\ell)^{-1}
   \ge \tfrac12\left(\frac{j}{2^{20}k W}\right)^k .                 \tag{3504}
$$
为验后一式，$(1-1/\ell)^k\ge1-k/\ell$。到 $y$ 的完整一次乘积至少为 $\sum_{v\le y}1/v\ge\ln y$。到 $A$ 的一次乘积至多 $e^4(1+\ln A)$，这由指数 $1+1/\ln A$ 处的正项级数和积分比较，两个乘积对数相差至多
$\sum_{\ell\le A}\ln\ell/((\ell-1)\ln A)\le4$，不涉及零点。删除大于 $A$ 且整除 $D$ 的素数后保留的比例至少为 $1-j/A>1/2$。又 $e^4(1+\ln A)<220 W$，$1024\cdot440<2^{20}\ln2$，得 (3504)。

位移集至多有 $\binom{H+1}k\le(6H/k)^k$ 种，用 $\ln(k!)\ge\int_1^k\ln x\,dx$。因此除以 $U$ 后总主项至多
$$
     2(6\cdot2^{20} H W/j)^k\le 2(6\cdot2^{-16})^k\le 2^{-12k}.
$$
总误差至多 $j^k X^{1/16}/U\le 2X^{-1/8}\le2^{-12k}$，因为 $k\le\sqrt j$，$k\ln j\le (\ln X)/16$ 且 $U\ge X^{1/4}/2$。上述两项之和小于 $2^{-10k}$，得证。允许位移集不含 0 只是扩大了最后的并。

## 4. 从 (2853) 中直接去掉的部分（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [STAIRCREDIT §§1–4、6](STAIRCREDIT.md) 和 [USEFIELDS](USEFIELDS.md) 所列全部继承调用，特别是 (2857) 取第一族 $(1,1,1)$；(3501) 只取第二族 $(3,3,3)$。以下保留 (2851) 的 $x_p,\alpha_p,\Gamma_p,D,H_\dagger(D)$，其中 $\Gamma_p$ 的定义用 $D/(h_p,g_p)$，不使用 (3497) 的 $k$。在每个 $j\ge2^{200}$ 窗，删去同时满足 (3498) 和
$$
       D\le X^{3/4},\qquad
       \Gamma_p\frac{X}{2D}\le 2^{5k}H_\dagger(D)                  \tag{3505}
$$
的项。删去时连同其两种可能目标一起删，甚至不必要求 $p\equiv7\bmod12$。在 (2853) 中用删后集合、**原额** $H_\dagger(D)$ 定义 $R_D^\circ$。则下式仍足以推出原 (12) 及 (N)：
$$
 \boxed{\quad
     \sqrt{\mathfrak G_{\rm ax}}+
       5\sum_D\frac{\kappa_q I(r)}D R_D^\circ
                           \le .101363197428 .
       \quad}                                                       \tag{3506}
$$
这条条件仍未解决。删项只需 §3；§§1–2 的意义是保留下来的 (3505) 在 $3\mid D$ 时，逐颗的三次必要条件 (3483) 都能由 (3501) 读出，但要有 §1 的输入。

**核价。** 对任一 $D$ 的同一窗，用 $D\mid(p-1)/2$、(3499)、(3505) 得被删的 $\sum\Gamma_p\le 2^{-5k}H_\dagger(D)$。在 $2^{W-1}\le j<2^W$ 的左端检查 $k\ge W$，从 $W=201$ 起 $2^{W-1}/W^5$ 单调递增，故
$$
    \sum_{j\ge2^{200}}2^{-5k}
       \le\sum_{W\ge201} 2^W 2^{-5W}<2^{-800}.
$$
每颗直接用 (173) 的两投影，按 [ORDTRIM §§1–2](ORDTRIM.md) 的同一正核，额外范数至多 $2^{-800}\sqrt{\mathcal E(H_\dagger)}<2^{-800}$。后一严格界由 (1995)、(1997)、(2857) 和 STAIRCREDIT §4 的 18 阶平方上界作三角不等式，
$$
 \sqrt{\mathcal E(H_\dagger)}\le
      \sqrt{1218399936\cdot10^{-18}}+117/2^{27}+2^{-20}
                                     +.000000106 <1.
$$
这笔新增费用按整个范数单独加，不参与原 MIXPLAN 分配。(3338) 在 (2858) 和 (2857) 后的未用严格余量 $>.000000000000571$ 已经足够。其余完全按 (2854) 及 (3338) 的第一式。没有要求整个尾的例外集中在固定个数的窗。

**限制。** (3501) 没有从密度给出预测值的上界，也未把所有模数的分裂换成模 3。若连例外处的三次位也不提供，错误的前段值可能在 (3501) 乘到很大的系数，不能先删去费用再把这些位填零。即使提供全部五类，(3483) 仍只是 $D_p=D$ 的必要条件。例如 [THREECHAIN (3064)](THREECHAIN.md) 的保留位包含模 3，故 (3501) 不检测那张表的深层改动。

## 5. 核对与重放

查对仓库内 FIRSTCHANGE 的单边 Chebyshev 核、LARGERAY 的取整密度、P135 和 LINEPAIR 的 Selberg 平方展开。这里只借用已列明的恒等式，Fejér 核、可变阶局部权和余项均在上文展开，没有使用未核的素数组或大筛估计。

~~~bash
python3 -I -B -S code/cubicread.py | cmp - code/receipts/cubicread.txt
~~~

* 对 $W=201,\ldots,1024,2048,4096,8192$ 的 1654 个端点查 (3497) 与 (3503)–(3504) 的常数。起点 $k=188397$。$(3338)$ 后的余量乘 $10^{18}$ 下整为 571568。
* 用 Laurent 整系数核对 $N=2,\ldots,50$ 的 49 个等比和恒等式，833 个有理点的界，45 份含多个指定零点的乘积。用有理数验 54 组 Selberg 权、2160 个交项和 300 组位移。
* $10^4\le p<200000,\ p\equiv7\bmod12$，实际以 $H=48,k=6$ 检查五个三次轨道，指示顺序为两轴都为零、只第一轴零、只第二轴零、非零相等、非零相反。非例外分别 292、579、566、578、564 颗，例外 189、361、366、391、319 颗。与 $D\in\{1,3,5,7,11,21,33,55,77,105,D_p\}$ 及 $D\mid(p-1)/2$ 配对，有 16284 对，例外 6277 对。真 $D_p$ 用 fibrekit。这里故意缩小参数，只查分类与逻辑，不代入 (3499)。
