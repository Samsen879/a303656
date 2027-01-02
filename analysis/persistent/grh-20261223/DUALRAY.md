# 保留 Hecke 函数本身的系数，双倍的长度指数

## 1. 短窗上预测全部轨道和（P-GRH-103 续，PROVED）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

对奇数 $3\le n\mid m$，沿用 [VERTICAL (3454)–(3455)](VERTICAL.md)、[LARGERAY §3.1](LARGERAY.md) 的第二族 $(m,n,n)$ 和射线角色。只涉及
$$
            \mathbb Q(i,\zeta_m,9^{1/n},25^{1/n}).
$$
**具体依赖。** 下述对偶式本身甚至不需要该域的零点位置。用的是 [RAYGAUSS §2.1、§3](RAYGAUSS.md) 构造的真有限角色和它们的函数方程，包括根数的相位；[RAYGAUSS §2.2](RAYGAUSS.md) 中排除非零平移给主角色只用极点。下文在原 GRH 条件下把此式和已有检验并用。没有从假定的任意零点测度推导函数方程，也不把改值表视为有这种函数方程。

令
$$
 \begin{gathered}
 d=\varphi(n),\quad X=e^\lambda,\quad \lambda\ge128,\quad
 T\ge\lambda,\quad R=2^{16}T,\quad Y=Xe^{-1/4},\\
     (2^{20}T)^d Q_* \le X^2,\qquad Q_*=(900mn^3)^d.
                                                                    \tag{3525}
 \end{gathered}
$$
特别地，$mT\le X^{2/d}/(2^{30}n^3)$ 足够。以 $900mn^3$ 的 $d$ 次幂作上界是为了不逐个读导子；若用较小的真上界，§§1–3 仍要求 $d\le\lambda,\ R\le X,\ 30m<X e^{-1/16},\ 4mn^2\le X^2$。这些在 (3525) 下自动成立。

对 $|\theta|\le R,\ \lambda\le\alpha\le\lambda+1/8$，令
$$
       k=\lceil96T/d\rceil,\quad l=dk,\quad a=1/(32l),\quad
       f=\left(\mathbf1_{[-a,a]}/(2a)\right)^{*2l}.                  \tag{3526}
$$
$f$ 为概率密度，支撑在 $[-1/16,1/16]$。取任意模 $4m$ 的单位类集合 $\mathcal B$，类中均为模 $n$ 取 1，允许单类且不限模 4 的值；取模 $n$ 的任意单位同乘轨道并 $\mathcal O$。记 $b(p)$ 为同时命中 $\mathcal B,\mathcal O$ 的真指示，指数取 3、5，乘 2 不改变轨道。

**定理。** 用下面的资料可以给出 $P_\theta^{\rm dual}(\alpha)$，使
$$
 \boxed{\quad
   \left|P_\theta^{\rm dual}(\alpha)-
       \sum_{p} b(p) f(\ln p-\alpha)e^{i\theta(\ln p-\alpha)}\right|
                          \le e^{-150T}.
 \quad}                                                            \tag{3527}
$$
所需资料为

* 每个模 $4m$ 的角色 $\chi$ 及模 $n$ 的每个**非零**向量 $w$ 对应的本原射线角色 $\psi$ 的 $Q$ 和 $\epsilon_\psi$，定义见 (3127)–(3128)；
* 这些 $L(s,\psi)$ 在有理素数 $p\le Y$ 的局部因子。

素数位置可用 $Y$ 以内的素数试除。公式用有限和和绝对收敛的显式积分，若另作数值近似须加上认证误差。和 (3475) 相比，窗变短，频率与同余模数的乘积从至多 $X^{1/d}$ 的量级提高到了 $X^{2/d}$ 的量级。下文用在 $n=3$ 时可免去 (3498) 的近邻例外。

## 2. 一个非主本原角色

记
$$
 L(s,\psi)=\sum_{j\ge1}a_\psi(j)j^{-s},\qquad
 H_\theta(s)=\left(\frac{\sinh(a(s+i\theta))}{a(s+i\theta)}\right)^{2l}.
$$
在可去点取 1。$a_\psi$ 是 $L$ 本身的系数。给定一个 $\psi$，令
$$
 \begin{split}
   D_\psi(\theta,\alpha)
     ={}&\frac{\epsilon_\psi}{2\pi i}
       \int_{\Re s=1/2-k}
          e^{\alpha s}H_\theta(s)
          Q^{1/2-s}(2\pi)^{(2s-1)d/2}
          \left(\frac{\Gamma(1-s)}{\Gamma(s)}\right)^{d/2}\\
       &\hspace{45mm}\cdot
                  \sum_{j\le Y}\overline{a_\psi(j)}\,j^{s-1}\,ds .
 \end{split}                                                        \tag{3528}
$$
竖线向上。则
$$
 \left|D_\psi(\theta,\alpha)-
       \sum_{j\ge1}a_\psi(j)f(\ln j-\alpha)e^{i\theta(\ln j-\alpha)}\right|
                              <e^{-170T}.                           \tag{3529}
$$

### 2.1 等式及移线

从 Euler 积按各有理素数的至多 $d$ 个素理想比较，
$\sum|a_\psi(j)|j^{-2}\le\zeta(2)^d\le 2^d$。先在 $\Re s=2$ 积分 $e^{\alpha s}H_\theta(s)L(s,\psi)$，除以 $2\pi i$，Fourier 反演恰给 (3529) 中的和，因为 $H_\theta(s)=\int f(x)e^{(s+i\theta)x}\,dx$。移到 $\sigma=1/2-k$，无极点。此时由 (3127)
$$
 L(s,\psi)=\epsilon_\psi Q^{1/2-s}(2\pi)^{(2s-1)d/2}
       \left(\frac{\Gamma(1-s)}{\Gamma(s)}\right)^{d/2}
                      L(1-s,\bar\psi).
$$
该线上 $1-s=\bar s+2k$。取模和递推给
$$
 \left|\frac{\Gamma(1-s)}{\Gamma(s)}\right|^{d/2}
      =\prod_{r=0}^{k-1}((r+1/2)^2+t^2)^{d/2}
              \le(k+|t|)^l,\qquad t=\Im s.                          \tag{3530}
$$

为核实移线，$L(s,\psi)/(s+2k+1)^l$ 在两边界上模至多 $2^{d+l}Q^k$。在左边用 (3530) 和 $|s+2k+1|\ge(k+|t|)/2$，右边 $|s+2k+1|>1$。在带内按 RAYGAUSS §3.2 对完成函数的阶乘界和 [P205 §1.3](../n-tail-20261213/SPLITTING.md) 末的 $1/\Gamma$ 界，固定带宽后乘 $e^{\epsilon s^2}$ 随 $|t|\to\infty$ 一致趋零，任意 $\epsilon>0$。按 P205 §1.4 的矩形最大模再令 $\epsilon\downarrow0$，带内
$|L(s,\psi)|\le2^{d+l}Q^k|s+2k+1|^l$。又
$$
           |H_\theta(s)|\le e^{|\sigma|/16}
                  \min\{1,(32l/|t+\theta|)^{2l}\},                  \tag{3531}
$$
由均匀积分及 $\sinh$ 的两指数表示。故水平边趋零，左右都绝对可积。

### 2.2 只需一段对偶系数

用 $\sum_{j>Y}|a_\psi(j)|j^{-1/2-k}\le2^dY^{3/2-k}$。置 $W=R+k+32l\le2^{17}T$，有
$$
  \int_{\mathbb R}(k+|t|)^l
     \min\{1,(32l/|t+\theta|)^{2l}\}\,dt\le 4W^{l+1}.                 \tag{3532}
$$
确实写 $v=|t+\theta|$，在 $v\le32l$ 用 $W^l$，在 $v>32l$ 用 $(Wv/(32l))^l(32l/v)^{2l}$，积分给 $2(32l) W^l(1+1/(l-1))$。同理截到 $|t+\theta|\le U$，$U\ge32l$ 时，外段在 (3532) 中至多 $2(32l)W^l(32l/U)^{l-1}/(l-1)$。这一式也可用于给 (3528) 本身截高，只须把 $2^dY^{3/2-k}$ 换为 $2^d$。

将 (3530)–(3532) 合并，去掉 $(2\pi)^{-l-1}<1$，误差至多
$$
 4\,2^d e^{\alpha/2}Y^{3/2} W e^{k/16}
       \left(\frac{Q W^d}{e^\alpha Y}\right)^k
   \le e^{6\lambda} \exp(5k/16-3l\ln2)< e^{-170T}.                  \tag{3533}
$$
用了 $Q\le Q_*$、$96T\le l\le97T$、$k\le l/2$、$W\le2^{17}T\le2X$。这就证明 (3529)。如果 $R\le X$ 是另外假定的，也有最后一个 $W$ 的上界。

## 3. 去掉合数，投到素数位置

对每个角色从 $D_\psi$ 中减去 (3529) 内 $j$ 合数的和，记作 $D_\psi'$。凡有贡献的 $j$ 都满足
$$
                   Xe^{-1/16}\le j\le Xe^{3/16}<2Y.
$$
故所有合数的素因子都在 $Y$ 以下，包括重复因子及导子处的因子。$j=1$ 不在支撑中。在素数处 $a_\psi(p)$ 是 (3477) 之前所用的 $c_{\chi,w}(p)/\ln p$，因为 Euler 积的一次项只取对数级数的首次项。所有这样的素数都大于 $30m$。写
$$
     C_\chi=\sum_{b\in\mathcal B}\overline{\chi(b)},\qquad
     E_w=\sum_{z\in\mathcal O}e_n(-w\cdot z),\quad
          e_n(x)=e^{2\pi i x/n}.
$$
所求预测值取
$$
 \begin{split}
 P_\theta^{\rm dual}(\alpha)={}&
       \frac{|\mathcal O|}{n^2}
          \sum_{p\bmod4m\in\mathcal B}
                f(\ln p-\alpha)e^{i\theta(\ln p-\alpha)}\\
     &+\frac{1}{d\varphi(4m)n^2}
             \sum_{\chi}\sum_{w\ne0} C_\chi E_w D_\psi' .
 \end{split}                                                        \tag{3534}
$$
第一行直接计素数位置，恰为 $w=0$ 的全部贡献，包括可能的主角色。若 $p\equiv1\bmod n$，对应一次项等于 $\chi(p)\sum_{h\in(\mathbb Z/n)^\times}e_n(h w\cdot\mathbf x_p)$。若 $p\not\equiv1\bmod n$ 则为 0。故按 (3477) 的正交性，连同第一行即得所需指标。第二行系数绝对和至多 $4mn^2/d\le X^2$，(3529) 给 (3527)。

以上使用的函数方程与角色值均为真值。仅在有理素数上给一个候选轨道时，不能反过来给它配上任意导子、根数而要求 (3527) 成立。这里导子和根数是有限角色的输入，既不由轨道分布猜测，也不要求由一段不完整的素数样本决定。

## 4. 逐颗读模 3 与模 5 的轨道

### 4.1 模 3，全部位置

取 $n=m=3$。对每个 $p\ge e^{128}$ 的素数 $p\equiv1\bmod3$，下式可由**严格较小**的局部因子以及 §1 的有限角色资料算出 $b(p)$，不需要任何近邻例外。取 $\lambda=\alpha=\ln p$（本节 (3525) 的 $X$ 即 $p$），
$$
        T=p/2^{37},\qquad N=\lfloor T\rfloor,\qquad
        A(y)=F_N(y)^2=\sum_r A_r e^{iry},
$$
$F_N$ 同 [CUBICREAD (3500)](CUBICREAD.md)。因 $3\cdot3^3\le 2^7$ 故 (3525) 成立，且 $T\ge\lambda$。置 $y_v=\ln(v/p)$，和式 $v$ 只取素数。则
$$
  \left|\,\frac1{f(0)}\Re\left\{
       \sum_r A_r P_r^{\rm dual}(\ln p)
                  -\sum_{v<p} b(v)f(y_v)A(y_v)\right\}-b(p)\right|
                           <1/8 .                                    \tag{3535}
$$
$f$ 取 (3526)，Fourier 变换非负，故 $f(0)\ge f(y)\ge0$，又 $f(0)\ge8$。按 CUBICREAD §2，频率至多 $2N$，系数模和至多 $7^{2N}<e^{4T}$。$A(0)=1$，(3527) 在第一和的误差除以 $f(0)$ 后至多 $e^{-146T}$。负半轴的项全部相抵。对正整数 $t$ 且 $y_{p+t}$ 在支撑内，有 $F_N(y_{p+t})\le6p/(N^2t)$，所以剩余误差至多
$$
            72p^2/N^4 \le 72\cdot2^{152}/p^2<1/16 .
$$
这里用了 $N\ge p/2^{38}$，与素数间距无关。对允许的五个单轨道分别取整即可。若只需要惰性类，可在 $\mathcal B$ 中只留该类。

### 4.2 模 5，和原来模 3 完全相同的一份例外

取 $n=m=5$。将 [CUBICREAD (3497)–(3501)](CUBICREAD.md) 中的二进窗记为 $[X_0,2X_0)$，$X_0=2^j$，相应 $k,W,H,h$ 记作 $k_0,W_0,H_0,h_0$。这里 $j\ge2^{200}$。对其中每颗 $p\equiv1\bmod5$，置
$$
    \lambda=\alpha=\ln p,\quad T=\sqrt p/2^{49},\qquad
                    N=\lfloor8T/h_0\rfloor.
$$
有 $5\cdot5^3\le2^{19}$，故满足 (3525)。对 (3498) 以外的位置，仍用 (3500) 原式（含消去近邻的乘积）作 $A$，则
$$
  \left|\,\frac1{f(0)}\Re\left\{
       \sum_r A_r P_r^{\rm dual}(\ln p)
                  -\sum_{v<p}b(v)f(y_v)A(y_v)\right\}-b(p)\right|
                            <1/8 .                                   \tag{3536}
$$
确实 $(T,N)$ 不变，频率与系数模和的原上界 $9T,e^{17T}$ 仍成立，误差至多 $e^{-133T}$。支撑更小且 $f(y)\le f(0)$，消去项仍为零，(3502) 的整数和上界原样适用。此次可以分别取模 5 的七个轨道，预测到每颗质数。若选 $\mathcal B$ 同时覆盖模 4 的两类，$p\equiv1\bmod5$ 以外的位置均为零。

**输入次序。** 若要在一个二进窗中只读窗前的局部因子与窗中 (3498) 的例外位，逐颗处理**两种模 4 的类**。在求 (3528) 时，$Y$ 可能已超过 $X_0$。但所有 $Y$ 以内的整数以及 §3 的合数都小于 $4X_0$。因而窗内素数在所需项中至多用到一次，且严格小于当前 $p$。这些素数大于 $30m$，其 $a_\psi(v)$ 由已读轨道按 §3 的角色恒等式给出。$v\not\equiv1\bmod n$ 时该值为零。模 3 的 (3535) 在 $X_0\ge e^{128}$ 时同理，完全不读例外位。两个式子都要求在最后取整前另计数值误差，绝对误差另有 $1/8$ 仍足够。此为数学上的有限预测，不宣称在给出的起点能实际执行。

### 4.3 对同一阶的必要条件和已付例外（P-GRH-126 续，CONDITIONAL）

记 $D_p=[\operatorname{ord}_p9,\operatorname{ord}_p25]$，$M_p=(p-1)/2$，$C_p=M_p/D_p$，本段只取惰性素数。对 $\nu=3,5$ 且 $\nu\mid M_p$，令 $Z_\nu(p)$ 为轨道等于零轨道的指示。对任意奇数 $D\ge1$，
$$
  \mathbf1_{D_p=D}
       \le\mathbf1_{D\mid M_p}\!
         \prod_{\substack{\nu=3,5\\\nu\mid M_p}}
                \mathbf1_{\{Z_\nu(p)=\mathbf1_{\nu\mid M_p/D}\}} .   \tag{3537}
$$
右边先判断 $D\mid M_p$ 再取积。这是因为取指数时 2 在模 $\nu$ 下可逆，$Z_\nu(p)=\mathbf1_{\nu\mid C_p}$。特别不要求 $3$ 或 $5$ 已经整除 $D$。同一颗的两个检验并用，无须一个 $n=15$ 的频率上界。若 $\nu\nmid D$ 且 $\nu\mid M_p$，只接受零轨道，仍未检查更深的 $\nu$ 次幂。

沿用 CUBICREAD §4 的 GRH 调用和删项（STAIRCREDIT §§1–4、6 及 USEFIELDS 中的继承调用，特别 (2857) 的第一族 $(1,1,1)$）。按 [STAIRCREDIT (3508)](STAIRCREDIT.md) 取 16 片前缀。凡 $j\ge2^{200}$、$D\le X_0^{3/4}$，(3536) 尚须提供的例外位至多 (3499) 在同一 $D$ 的数目，每个 $p$ 只需一个模 5 的轨道。对于保留 (3505) 且未删的位置，(3537) 的两项均由预测给出。按 (3505) 删去例外后的 $R_D^\circ$，充分条件仍是
$$
 \boxed{\qquad
      \sqrt{\mathfrak G_{\rm ax}}+
       5\sum_D\frac{\kappa_q I(r)}{D}\,R_D^\circ
                           \le .101385176522 .
       \qquad}                                                      \tag{3538}
$$
无需再付一次例外成本，仍是 CUBICREAD §4 的 $2^{-800}$ 范数余量。此处的预测不能省掉供给模 5 例外位这项输入。(3538) 未证，尤其未对符合 (3537) 的素数的高分母部分给出总数上界。

## 5. 核对和重放

查本库 P205 §§1.3–1.4、RAYGAUSS §§2–3、VERTICAL §2.1、LARGERAY §§1、3 及 CUBICREAD §§1–4。采用 Voronoi 求和中的直接 Mellin 移线；此处所需的非主本原函数方程、导子、截高、对偶尾及有理素数的转换均已逐项给出，不另引用外部可变次数的余项。

~~~bash
python3 -I -B code/dualray.py | cmp - code/receipts/dualray.txt
~~~

复数诊断采用 mpmath 1.3.0；常数裕度、140 个 Gamma 乘积及小素数测试只用有理数和整数。为单独查相位，用 Eisenstein 整数、$r=5,7,11,13$，导子 $(r)$，取 [RAYGAUSS §4](RAYGAUSS.md) 的有限角色。在 $Q=3r^2$ 令 $c=2\pi/\sqrt Q$，把 (3528) 的窗换成 $(cn)^b e^{-zcn}$，$\Re z>0,\ b=0,1,2,4$，不截对偶和。函数方程给
$$
  \sum_{n\ge1}a_\psi(n)(cn)^b e^{-zcn}
    =\epsilon_\psi z^{-1-b}\sum_{n\ge1}\bar a_\psi(n)
       e^{-cn/z}\,b!\sum_{j=0}^b\binom bj\frac{(-cn/z)^j}{j!}.
$$
在 $b=0$ 这是 (3129) 的单位类求和，正实轴延拓到右半面；再作用 $(-\partial_z)^b$ 即得。与 (3528) 也可由 $\Gamma(s+b)/\Gamma(s)$ 直接核对。数值取三种 $z$，两边均截在 1100，48 项的计算差均小于 $10^{-62}$。将根数误作共轭则 48 项的差都大于 $10^{-8}$。这只检查相位与缩放，是数值诊断，没有把浮点误差当成 (3529) 的证明。

对 $5<p\le180000$ 的全部 8177 颗惰性素数取 $D\mid M_p$，共 63857 对。只用模 3 保留 39123 对，(3537) 保留 30969 对，真阶全在。该测试按 fibrekit 的两个阶直接核验，不声称执行了 $p\ge e^{128}$ 的预测。这种额外输入检验的是更强的一组真解析关系，不能从 [RAYFLEX (3511)](RAYFLEX.md) 反推对 (3527) 也有同样的反例。
